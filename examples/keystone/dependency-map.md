# Dependency map: Project Keystone, as of 2026-12-14

**Source:** [`data/dependencies.csv`](../../data/dependencies.csv) · margins from `scripts/raid_report.py --dependencies` · need-by dates from the [work back plan](work-back-plan.md) (commit-protecting: pilot 2027-03-01, Wave 1 2027-04-26).

## Summary

14 cross-team dependencies: 🟢 11 · 🟡 3 · 🔴 0. The tightest is **DEP-01, schema registry HA (DAT → PLN): 3 working days of margin** to the pilot.
Keystone's own critical-path work (solver v1, T08) isn't listed here because it's internal to PLN. It has **0 days** of margin and is tracked in the WBP and as RAID R-01.

## Dependency contracts (sorted by margin)

| ID | Provider → consumer | Deliverable and exit criterion | Owner | Committed | Need-by | Margin (wd) | Health | Notes |
|---|---|---|---|---|---|---|---|---|
| DEP-01 | DAT → PLN | Schema registry HA, with a **passing AZ failover game day** | EM, Streaming Platform | 2027-01-06 | 2027-01-11 | 3 | 🟡 | Slipped from 2026-12-18 after the failover split-brain (I-01). Parity harness starts the next day. |
| DEP-07 | TMS → PLN | Tender engine consumes Plan API in staging, with a 1-day replay of West tenders | EM, Tendering | 2027-02-11 | 2027-02-24 | 8 | 🟢 | Needs Plan API v1 on 2026-12-29 |
| DEP-11 | NOC → PLN | SOPs and training curriculum; **140 pilot users trained** | Director, Network Ops Training | 2027-02-04 | 2027-02-24 | 13 | 🟢 | Built on the console beta |
| DEP-14 | SCO → PLN | Sort-plan integration and SOPs at SC-W01 | Sr. Manager, SC Ops Excellence | 2027-01-28 | 2027-02-24 | 18 | 🟢 | |
| DEP-02 | DAT → PLN | WMS/OMS event streams landing in lakehouse, with less than 5 min lag at p99 | EM, Lakehouse Ingestion | 2026-12-31 | 2027-02-11 | 28 | 🟢 | |
| DEP-03 | DAT → FML | 41 TB backfill complete, with row-count reconciliation | EM, Lakehouse Ingestion | 2027-02-16 | 2027-03-26 | 28 | 🟢 | Starts 2027-01-04 |
| DEP-04 | FML → PLN | Forecast models pass the 13-week backtest (weighted MAPE ≤ Atlas + 0.5 pts) | Applied Science Manager, Forecasting | 2027-03-16 | 2027-04-23 | 28 | 🟢 | Gate for R-08 |
| DEP-06 | SEC → CAR | Pen test report with **no open critical or high** findings | Security Engineering Manager | 2027-01-06 | 2027-02-24 | 33 | 🟢 | Vendor slot starts 2026-12-14 |
| DEP-08 | FCS → PLN | Ready-to-ship events from all 38 FCs in production | EM, Outbound Systems | 2026-12-29 | 2027-02-24 | 38 | 🟢 | |
| DEP-13 | FIN → PLN | Benefits baseline methodology signed off | Finance Manager, Supply Chain | 2027-01-29 | 2027-03-26 | 39 | 🟡 | FIN asked to re-baseline; **owner not yet staffed** |
| DEP-10 | INF → PLN | Multi-region infra; **DR game day proves RTO 15 min / RPO 1 min** | SRE Manager, Planning | 2027-02-09 | 2027-04-09 | 42 | 🟢 | |
| DEP-12 | SEC → PLN | SOC 2 control evidence accepted by internal audit | Compliance Program Manager | 2027-02-24 | 2027-04-23 | 42 | 🟢 | |
| DEP-05 | CAR → PLN | Top 40 carriers tendering via API or EDI bridge in production | Director, Carrier Integration | 2027-02-12 (**forecast 2027-03-05**) | 2027-04-23 | 35 vs forecast | 🟡 | 22 of 40 live. Pace 1.5 a week vs 2.0 needed for M4. Contractor ask A1. |
| DEP-09 | CPX → PLN | Promise service consumes the lane-ETA stream behind a flag | EM, Promise Platform | 2027-02-04 | 2027-04-23 | 55 | 🟢 | Flag on per region at each wave |

## Graph (pilot and Wave 1 gates)

```mermaid
flowchart LR
  DEP01["DAT: schema registry HA<br/>3 wd margin"]:::y --> PH[PLN parity harness] --> SH[PLN shadow mode]
  SOL["PLN: solver v1<br/>0 wd margin"]:::r --> SH
  SH --> P0((Pilot<br/>2027-03-01))
  DEP06[SEC: pen test]:::g --> P0
  DEP07[TMS: tender engine]:::g --> P0
  DEP08[FCS: RTS events]:::g --> P0
  DEP11[NOC: training]:::g --> P0
  DEP14[SCO: sort-plan]:::g --> P0
  P0 --> PX[Parity exit] --> W1((Wave 1<br/>2027-04-26))
  DEP05["CAR: top 40 carriers"]:::y --> W1
  DEP04[FML: forecasts]:::g --> W1
  DEP09[CPX: promise]:::g --> W1
  DEP10[INF: DR] --> DEP12[SEC: SOC 2] --> W1
  DEP13["FIN: benefits baseline"]:::y --> PX
  classDef g fill:#d9f2d9,stroke:#2e7d32
  classDef y fill:#fff3cd,stroke:#b8860b
  classDef r fill:#f8d7da,stroke:#b02a37
```

## Changes since last week

| ID | Change | Why | Action |
|---|---|---|---|
| DEP-01 | Committed 2026-12-18 → 2027-01-06 | Split-brain in the AZ failover test (see the [postmortem](postmortem-coe.md)) | Exit criterion now includes a passing failover game day. VP Data Engineering confirms the date in the WPR on 2026-12-17. |
| DEP-05 | Forecast 2027-02-26 → 2027-03-05 | 2 carriers onboarded against 2.0 a week needed | [Escalation](escalation.md) for 4 contract engineers |
| DEP-13 | Health 🟢 → 🟡 | FIN is re-baselining savings; no owner assigned | VP Finance asked to name an owner by 2026-12-18 |
