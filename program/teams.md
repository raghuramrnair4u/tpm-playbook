# Keystone: the 12 VP-level organizations

Keystone can't ship without commitments from 12 VP organizations. Nine are engineering orgs and three are business or operations orgs. Each has a short code that the RAID log, dependency map and work back plan use.

| Code | Organization | VP | Engineers on Keystone | What Keystone needs from them | Their biggest competing priority |
|---|---|---|---|---|---|
| PLN | Planning Systems (Keystone core) | VP, Planning Systems | 64 | Event-driven plan engine: plan state store, incremental solver, Plan API, parity harness, planner console | Keeping Atlas alive through peak 2026 |
| FML | Forecasting & ML | VP, Forecasting & ML | 18 | Demand and capacity forecasts rebuilt on lakehouse features; feature store parity | New-store demand models for retail |
| TMS | Transportation Technology | VP, Transportation Technology | 26 | Tender engine consumes the Plan API instead of nightly SFTP plan files | Load-building optimization |
| CAR | Carrier Integration & Relations | VP, Carrier Relations | 14 (6 open roles) | Carrier gateway (API + EDI bridge); onboarding the top 40 carriers; carrier communications | Annual rate negotiations (Jan–Mar) |
| FCS | Fulfillment Technology | VP, Fulfillment Technology | 15 | Ready-to-ship events from the warehouse management system (WMS); FC cutoff signals | Robotics rollout at 6 FCs |
| SCO | Sort Center Operations | VP, Sort Center Operations | — (ops) | Sort-plan integration, SOP updates, site readiness and hypercare staffing at 12 SCs | Peak 2026 execution |
| CPX | Customer Promise | VP, Customer Promise | 12 | Promise service consumes the live lane-ETA stream | Checkout latency program |
| DAT | Data Platform | VP, Data Engineering | 16 | Streaming platform, schema registry, lakehouse ingestion, 41 TB backfill | Company-wide warehouse migration |
| INF | Cloud Infrastructure & SRE | VP, Infrastructure | 11 | Multi-region clusters, DR (RTO 15 min / RPO 1 min), solver compute pool, 2.5x load tests | Data-center exit program |
| SEC | Security, Identity & Compliance | CISO | 6 | Carrier gateway threat model and pen test, mTLS/OAuth for partners, SOC 2 evidence | Audit season (Q1) |
| FIN | Supply Chain Finance (FP&A) | VP, Finance, Supply Chain | — | Benefits baseline methodology, savings validation, budget tracking, carrier incentive approval | Annual operating plan close |
| NOC | Network Operations | VP, Network Operations | — (ops) | 1,900 planners and dispatchers trained; SOPs; cutover and hypercare staffing; NOC command center | Daily network execution |

## How the dependencies flow

```mermaid
flowchart LR
  DAT[DAT<br/>Streaming + lakehouse] --> PLN[PLN<br/>Keystone core]
  FCS[FCS<br/>WMS events] --> PLN
  CAR[CAR<br/>Carrier gateway] --> PLN
  FML[FML<br/>Forecasts] --> PLN
  INF[INF<br/>Cloud + DR] --> PLN
  SEC[SEC<br/>Security + SOC 2] --> CAR
  SEC --> PLN
  PLN --> TMS[TMS<br/>Tender engine]
  PLN --> CPX[CPX<br/>Delivery promise]
  PLN --> NOC[NOC<br/>Planners + SOPs]
  PLN --> SCO[SCO<br/>Sort centers]
  FIN[FIN<br/>Benefits + budget] -. validates .-> PLN
```

## Working agreements

- Every cross-team deliverable has a **named single-threaded owner** (a manager or senior engineer), a **committed date** and a **need-by date** from the work back plan. See [dependency-map](../examples/keystone/dependency-map.md).
- A commitment can change only in the Monday dependency sync or the Thursday WPR, never in a side channel.
- Any slip that eats more than 5 working days of a task's float, or that touches a milestone, is escalated within 48 hours using the [escalation](../skills/escalation/SKILL.md) format.
