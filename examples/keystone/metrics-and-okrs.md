# Metrics and OKRs: Project Keystone

## Metric tree

```mermaid
flowchart LR
  CPP[Cost per package<br/>$1.42 → $1.36]:::o
  CXL[Carrier cancellation rate<br/>7.8% → 4.5%]:::o
  PRM[Promise accuracy<br/>91.2% → 95.5%]:::o
  OVR[Planner overrides<br/>3,400 → under 800/day]:::o
  CPP --- LF[Linehaul load factor]
  CPP --- LATE[Late-capacity utilization]
  CXL --- TND[Tender lead time]
  CXL --- API[Share of volume on carrier API]
  PRM --- ETA[Lane-ETA freshness]
  PRM --- RPL[Re-plan latency p95]
  OVR --- EXP[Plan explainability coverage]
  OVR --- TRN[Planners trained and certified]
  classDef o fill:#e8eefc,stroke:#3557b7
```

## Definitions

| Metric | Type | Definition | Source | Cadence | Owner | Baseline | Target |
|---|---|---|---|---|---|---|---|
| Middle-mile cost per package | Output | Linehaul + sort-to-carrier handling cost ÷ packages shipped. Excludes last mile and fuel surcharge variance above ±5%. | Finance cost ledger | Weekly (WBR), monthly close | FIN | $1.42 | $1.36 |
| Carrier cancellation rate | Output | Accepted tenders cancelled by Meridian or the carrier less than 12 h before pickup ÷ accepted tenders | TMS | Daily | CAR | 7.8% | ≤ 4.5% |
| Delivery promise accuracy | Output | Orders delivered on or before the promised date ÷ orders delivered | Promise service + carrier scans | Daily | CPX | 91.2% | ≥ 95.5% |
| Manual planner overrides | Output | Plan edits by planners per day, all reasons | Atlas audit table, then the Keystone console | Daily | NOC | 3,400/day | < 800/day |
| Linehaul load factor | Input | Cube used ÷ cube available on departed trailers | TMS + yard | Daily | PLN | 71% | ≥ 78% |
| Late-capacity utilization | Input | Capacity released after 10:00 and used the same day ÷ capacity released after 10:00 | Carrier gateway | Daily | PLN | 12% | ≥ 60% |
| Tender lead time p90 | Input | Pickup time minus tender time, 90th percentile | TMS | Daily | TMS | 9.5 h | ≥ 14 h |
| Share of volume on carrier API | Input | Packages tendered via API ÷ all packages | Carrier gateway | Weekly | CAR | 0% | ≥ 70% at GA |
| Re-plan latency p95 | Input | Triggering event to tenders updated, end to end | Keystone tracing | Real time | PLN | 24 h | ≤ 15 min |
| On-time trailer departures | Guardrail | Trailers departing within 15 min of schedule ÷ scheduled | Yard system | Daily | SCO | 93.5% | No worse than −0.5 pts |
| Planner overtime hours | Guardrail | Overtime hours of planning staff per week | Workforce system | Weekly | NOC | 2,100 h | No worse than +10% during hypercare |
| Solver p95 per region | Health | 95th-percentile incremental solve time | Keystone metrics | Daily | PLN | 210 s (week 50) | ≤ 90 s |
| Carriers live on gateway | Health | Top-40 carriers tendering in production | Carrier gateway | Weekly | CAR | 22 | 40 by M4 |
| Parity | Health | Share of lanes where Keystone volume is within ±2% of Atlas (shadow) | Parity harness | Daily | PLN | n/a | ≥ 99.5%, 4 weeks |

**Baseline window:** trailing 13 weeks before Wave 0, **excluding** peak weeks 46–52, with a seasonality adjustment agreed with FIN (DEP-13).

## OKRs: Q1 2027

**O1. Prove Keystone produces a plan operations will trust**
- KR1: Solver p95 at or below 120 s in West shadow mode by 2027-01-29, and at or below 90 s by 2027-02-24. Owner: PLN
- KR2: 15 consecutive business days of West shadow plans with ≥ 99.0% lane parity before pilot go-live. Owner: PLN
- KR3: Wave 0 pilot live on 2027-03-01 at FC-W03 and SC-W01, with zero Sev-1 incidents in the first 14 days. Owner: TPM

**O2. Connect the carrier network**
- KR1: 40 of 40 top carriers live on the gateway by 2027-03-05 (stretch: 2027-02-12). Owner: CAR
- KR2: Pen test closed with no critical or high findings by 2027-01-06. Owner: SEC

**O3. Ready the people**
- KR1: 140 pilot planners certified by 2027-02-24, and the curriculum for 1,900 users published by 2027-03-31. Owner: NOC
- KR2: Benefits methodology signed by FIN by 2027-01-29. Owner: FIN
