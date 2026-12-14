# Cutover runbook: Wave 0 pilot (sub-region W-1: FC-W03 + SC-W01), Monday 2027-03-01

**Status:** Draft v0.3, 2026-12-11. Rehearsal 1 in staging on 2027-02-10; rehearsal 2 on 2027-02-17 (timings below are targets until then).
**Bridge:** Keystone cutover bridge · **Channel:** #keystone-cutover · **Why Monday 05:00 PT:** lowest weekly volume (Sunday outbound is about 40% of a weekday), and both carrier tender windows are after 08:00.

## Roles

| Role | Who | Responsibility |
|---|---|---|
| Incident commander (IC) | PLN Sr. Engineering Manager | Runs the bridge; calls checkpoints |
| TPM | Keystone TPM | Timekeeper; stakeholder comms; RAID updates |
| Business owner | VP Network Operations (delegate: West Regional Ops Director) | **Rollback authority** |
| Tech leads | PLN (solver, Plan API), TMS (tendering), CAR (gateway), DAT (streaming), INF (SRE) | Execute and verify steps |
| Site leads | FC-W03 Outbound Manager; SC-W01 Site Leader | Floor readiness; first-departure confirmation |
| Planner champion | W-1 shift champion | Console validation; override triage |
| Scribe | PLN TPM-delegate | Timestamped log |

## Timeline

| When | Activity |
|---|---|
| T-7 days (2027-02-22) | Go/no-go prep; final carrier reminder; freeze non-pilot changes to Keystone, TMS and the gateway |
| T-3 days (2027-02-26) | **Go/no-go** at 10:00 PT ([launch readiness](launch-readiness.md)) |
| T-1 day (2027-02-28) | 18:00: shadow plan for 03-01 reviewed (parity ≥ 99.0%); on-call confirmed; site huddles |
| T-0 (2027-03-01) | 05:00–09:30: cutover (below) |
| T+24 h (2027-03-02) | 09:00: Day-1 review; T+1 comms |
| T+2 weeks (2027-03-12) | Hypercare exit review |

## Steps (T-0, times PT)

| # | Time | Action | Owner | Verification | Rollback step |
|---|---|---|---|---|---|
| 1 | 05:00 | Open bridge; roll call; confirm go/no-go conditions still true | IC | All roles present; no open Sev-1/2 | — |
| 2 | 05:10 | Snapshot Atlas W-1 plan and the Keystone state store | PLN + INF | Snapshot IDs logged | Snapshots are the rollback source |
| 3 | 05:20 | Set Atlas W-1 to **read-only** (writer flag off) | PLN | Atlas write attempts rejected (test write) | Writer flag on (R2) |
| 4 | 05:25 | Set Keystone W-1 writer flag **on** | PLN | Keystone accepts W-1 events; flag audit log | Writer flag off (R3) |
| 5 | 05:30 | Trigger full W-1 re-plan in Keystone | PLN | Plan produced; solver time logged (target ≤ 90 s) | — |
| 6 | 05:40 | **Checkpoint A** | IC | See checkpoints | Rollback if a trigger fires |
| 7 | 05:45 | Switch TMS W-1 lanes to consume the Plan API (flag) | TMS | Tender queue shows Plan API source for 214 lanes | TMS flag back to SFTP plan (R4) |
| 8 | 06:00 | Tenders for the first wave of pickups sent (11 API carriers + 6 EDI-bridge) | TMS + CAR | 100% of tenders acknowledged (990 or API ack) within 15 min | Re-send from the Atlas snapshot plan (R5) |
| 9 | 06:15 | Switch the promise service W-1 lanes to the live lane-ETA stream (flag) | CPX | ETA freshness under 15 min on the promise dashboard | CPX flag back to the static table |
| 10 | 06:30 | **Checkpoint B** | IC | See checkpoints | |
| 11 | 06:30–08:30 | Planner champion validates the console; first event-driven re-plans (ready-to-ship surges) | NOC | ≥ 3 incremental re-plans with p95 ≤ 90 s; overrides logged with reasons | — |
| 12 | 08:45 | First trailer departures from FC-W03 confirmed against the Keystone plan | Site leads | Departures match the plan; no missing loads | — |
| 13 | 09:00 | **Checkpoint C: point of no return for the day** | Business owner | See checkpoints | After 09:00, rollback is end-of-day only (R6) |
| 14 | 09:30 | Close bridge; hypercare begins; T+0 comms sent | TPM | Comms sent | — |

## Checkpoints

| Checkpoint | Time | Go criteria | Decision by |
|---|---|---|---|
| A: plan produced | 05:40 | W-1 plan produced in ≤ 20 min; lane coverage 100%; parity vs Atlas snapshot ≥ 99.0% | IC (recommend) → business owner |
| B: tenders flowing | 06:30 | ≥ 98% of tenders acknowledged; no duplicate tenders; gateway error rate < 1% | IC → business owner |
| C: floor executing | 09:00 | First departures on plan; no Sev-1/2 open; planner override rate < 2x the Atlas baseline | Business owner |

## Rollback triggers (any one, agreed with VP Network Operations)

- No W-1 plan within **20 minutes** of step 5
- Parity below **97%** of lanes against the Atlas snapshot
- Tender acknowledgment below **95%** after 15 minutes, or **any** duplicate tender
- Any **Sev-1** (no plan, no tenders, or data loss) not mitigated within **15 minutes**

## Rollback procedure (target: Atlas restored as writer in ≤ 60 minutes)

| # | Action | Owner | Target time |
|---|---|---|---|
| R1 | Business owner calls rollback; IC announces it on the bridge and channel | Business owner + IC | 0 min |
| R2 | Atlas W-1 writer flag on; restore from the step-2 snapshot if needed | PLN | 10 min |
| R3 | Keystone W-1 writer flag off; Keystone stays in shadow | PLN | 12 min |
| R4 | TMS flag back to the Atlas plan source | TMS | 20 min |
| R5 | Cancel or re-send affected tenders with carrier notification | TMS + CAR | 45 min |
| R6 | Promise service flag back; confirm customer ETAs are stable | CPX | 50 min |
| R7 | Confirm Atlas plan executing; TPM sends the rollback comms; postmortem opened | TPM | 60 min |

## Comms

| When | Audience | Message | Channel |
|---|---|---|---|
| 05:00, 05:40, 06:30, 09:00 | VPs + steering chairs | Checkpoint result (go or rollback) in one line | #keystone-cutover + SMS for rollback |
| 09:30 | All stakeholders | Cutover complete or rolled back; what's next | Email |
| T+1 day | All stakeholders | Day-1 metrics vs Atlas baseline; issues | Email |

## Hypercare handoff

Two weeks (2027-03-01 → 2027-03-12), 24×7 command center staffed by NOC with PLN, TMS and CAR on-call. Daily 09:00 review of parity, cancellations, overrides and incidents. **Exit criteria:** no Sev-1 or Sev-2 in the last 5 days; parity ≥ 99.5%; override rate at or below 1.2x the Atlas baseline; open defects triaged with owners. The exit decision is made in the WPR on 2027-03-11.
