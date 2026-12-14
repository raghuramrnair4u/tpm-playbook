# Keystone architecture: Atlas today, Keystone target

## Today: Atlas (nightly batch)

```mermaid
flowchart LR
  WMS[WMS<br/>flat-file extracts] -->|ETL 23:00| ORA[(Atlas<br/>Oracle RAC<br/>on-prem)]
  OMS[Order mgmt<br/>flat files] -->|ETL 23:00| ORA
  FC[Forecast files<br/>weekly] --> ORA
  ORA --> SOLVE[Batch MILP solve<br/>01:00, ~5h]
  SOLVE --> PLANF[Plan files]
  PLANF -->|SFTP 06:00| TMS[TMS tender engine]
  TMS -->|EDI 204 tenders<br/>4h batches| VAN[EDI VAN] --> CARR[140 carriers]
  CARR -->|EDI 990 / 214| VAN --> TMS
  PLANF --> XLS[Planner spreadsheets<br/>3,400 overrides/day]
  ETA[(Static lane-ETA table<br/>weekly)] --> PROM[Promise service]
```

**Properties:** one plan a day, no intraday re-plan, a single solve over the whole network, Oracle as the integration point, and no audit trail for overrides.

## Target: Keystone (event-driven, incremental)

```mermaid
flowchart LR
  subgraph Sources
    WMS2[WMS ready-to-ship events<br/>FCS]
    OMS2[Order events]
    CGW[Carrier gateway<br/>API + EDI bridge<br/>CAR]
    FCST[Forecast service<br/>FML]
  end
  Sources --> BUS[[Event backbone<br/>managed streaming + schema registry<br/>DAT]]
  BUS --> STATE[(Regional plan state store<br/>distributed SQL<br/>PLN)]
  BUS --> LAKE[(Lakehouse + feature store<br/>DAT / FML)]
  STATE --> SOLVER[Incremental solver service<br/>regional decomposition, warm start<br/>PLN on INF compute pool]
  SOLVER --> STATE
  STATE --> API[Plan API<br/>gRPC + REST<br/>PLN]
  API --> TMS2[TMS tender engine<br/>TMS]
  API --> PROM2[Promise service<br/>lane-ETA stream<br/>CPX]
  API --> CON[Planner console<br/>overrides, what-if<br/>PLN → NOC]
  TMS2 --> CGW
  STATE -. daily diff .-> PAR[Parity harness<br/>Atlas vs Keystone]
  ATLAS[(Atlas<br/>read-only after GA)] -. daily diff .-> PAR
```

## Key design decisions

| # | Decision | Why | Recorded in |
|---|---|---|---|
| D-01 | **Region is the unit of cutover**, with one writer per region (Atlas or Keystone, never both) | Avoids dual-write conflicts. Each region rolls back independently. | [Decision log](../examples/keystone/meeting-notes-and-decisions.md) |
| D-02 | **Keep an EDI bridge** behind the carrier gateway for long-tail carriers | 58 of 140 carriers can't build APIs before 2028 | Decision log |
| D-03 | **Commercial MILP solver** with regional decomposition and warm starts | A full-network solve can't meet the 90 s p95 target | Decision log |
| D-04 | **Parity thresholds** to exit shadow mode: lane volume within ±2% on 99.5% of lanes, cost within ±1%, for 4 consecutive weeks | Gives operations an objective bar instead of a debate | Decision log |
| D-05 | **West first, Northeast last**: waves ordered by risk and by distance from the peak freeze | Northeast has the highest peak share, so it gets the most time on the new system before peak | Decision log |
| D-06 | **Atlas stays read-only through peak**, decommissioned in January 2028 | Fallback reference during the first peak | Decision log |

## Non-functional targets

| Area | Target |
|---|---|
| Re-plan latency, end to end | 15 minutes or less from triggering event to tenders updated |
| Solver latency | p95 of 90 s or less per regional incremental solve, at 1x and at 2.5x volume |
| Event throughput | 60k events/s sustained (2.5x peak), with exactly-once effect at consumers |
| Availability | 99.95% for the Plan API; multi-AZ, with regional failover |
| DR | RTO 15 minutes, RPO 1 minute |
| Security | Partner auth over mTLS + OAuth 2.0 client credentials; SOC 2 controls in place before Wave 1 |
