# Launch readiness: Wave 0 pilot (FC-W03 + SC-W01), go/no-go 2027-02-26

**Scope:** 1 fulfillment center (FC-W03), 1 sort center (SC-W01), 214 lanes, 17 carriers (11 on API, 6 via EDI bridge), 140 planners and dispatchers. Keystone becomes the **only plan writer** for the West sub-region W-1; Atlas is read-only for it (D-01).
**Decider:** Keystone TPM (accountable; RACI row 15), with VP Network Operations and VP Planning Systems.
**Status as of:** 2026-12-11 (tracked weekly from T-6 weeks on 2027-01-15; standing WPR item from 2027-02-04)

## Summary

24 criteria: ✅ 3 · 🟡 13 in progress · ⚪ 6 not started · 🔴 2 at risk. **Must-haves at risk: 2** (solver latency; schema registry HA).

## Criteria

| # | Workstream | Criterion | Must/should | Owner | Evidence | Due | Status |
|---|---|---|---|---|---|---|---|
| 1 | Technology | Solver p95 ≤ 90 s for W-1 at 1x volume, 5 consecutive days in shadow mode (or hybrid per D-07) | Must | PLN | Solver dashboard | 2027-02-19 | 🔴 210 s |
| 2 | Technology | Plan API v1 in production with an SLO of 99.95% | Must | PLN | SLO report | 2027-02-12 | 🟡 12 of 14 endpoints |
| 3 | Technology | Schema registry HA, with a passing AZ failover game day | Must | DAT | Game day report | 2027-01-06 | 🔴 I-01 fix in review |
| 4 | Technology | TMS tender engine consumes the Plan API for W-1 lanes; 1-day replay matches Atlas tenders within 1% | Must | TMS | Replay diff | 2027-02-11 | 🟡 |
| 5 | Technology | Ready-to-ship events live at FC-W03 | Must | FCS | Event lag dashboard | 2026-12-29 | ✅ live 2026-12-02 |
| 6 | Technology | Idempotency replay test: 10M events, zero duplicate tenders | Must | PLN | Test report | 2027-02-12 | ⚪ |
| 7 | Data | Shadow parity ≥ 99.0% of W-1 lanes for 15 consecutive business days | Must | PLN | Parity harness report | 2027-02-24 | ⚪ harness lands 2027-02-04 |
| 8 | Data | Forecast feed for W-1: Atlas forecasts bridged into Keystone (lakehouse models come in Wave 1) | Must | FML | Feed validation | 2027-02-05 | 🟡 |
| 9 | Performance | Load test at 2.5x W-1 volume passes | Should | INF | Load test report | 2027-02-12 | ⚪ |
| 10 | Resilience | Regional failover tested; RTO ≤ 15 min | Should | INF | Game day report | 2027-02-03 | 🟡 booked |
| 11 | Security | Carrier gateway pen test: no open critical or high findings | Must | SEC | Pen test report | 2027-01-06 | 🟡 starts 2026-12-14 |
| 12 | Security | All 11 API carriers on mTLS + OAuth client credentials | Must | CAR + SEC | Gateway config audit | 2027-02-12 | ✅ |
| 13 | Partners | All 17 W-1 carriers notified at T-6 weeks, with cutover date and contacts | Must | CAR | Bulletin + acknowledgments | 2027-01-18 | ⚪ |
| 14 | Partners | 6 EDI carriers certified on the EDI bridge with p95 tender latency ≤ 5 min | Must | CAR | Certification log | 2027-02-12 | 🟡 4 of 6 |
| 15 | Operations | 140 pilot users certified on the console | Must | NOC | LMS report | 2027-02-24 | 🟡 curriculum outline done |
| 16 | Operations | SOPs updated for planning, dispatch and sort (SC-W01) | Must | NOC + SCO | SOP sign-off | 2027-02-12 | 🟡 |
| 17 | Operations | Hypercare staffing: 2 weeks, 24×7 command center | Must | NOC | Roster | 2027-02-19 | 🟡 funding dispute (RACI row 11) |
| 18 | Operations | Planner champions named (1 per shift) | Should | NOC | Roster | 2027-02-05 | ✅ |
| 19 | Support | PLN, DAT, TMS and CAR on-call rotations in place for hypercare; runbooks reviewed | Must | PLN | PagerDuty schedules + runbook review | 2027-02-19 | ⚪ |
| 20 | Support | Sev-1/Sev-2 definitions and paging tested end to end | Must | TPM + NOC | Test page log | 2027-02-19 | ⚪ |
| 21 | Rollback | Rollback to Atlas for W-1 **tested** in staging; ≤ 60 min to restore Atlas as writer | Must | PLN | Rollback drill report | 2027-02-17 | 🟡 runbook drafted |
| 22 | Rollback | Rollback triggers agreed by VP Network Operations | Must | TPM | Signed runbook | 2027-02-17 | 🟡 draft in [cutover runbook](cutover-runbook.md) |
| 23 | Comms | Internal launch comms at T-1 week and T+1 day; site huddles scheduled | Should | TPM + NOC | Comms plan | 2027-02-19 | 🟡 |
| 24 | Business | Benefits measurement for W-1 agreed with FIN (control group: W-2 sub-region) | Should | FIN | Methodology doc | 2027-01-29 | 🟡 DEP-13 owner pending |

## Exceptions and waivers

None yet. Pre-agreed: if criterion 1 is met through the **hybrid solver** (D-07), it counts as met, provided criterion 7 (parity) is also met using the hybrid's plans.

## Go/no-go decision

- **Decision:** to be made on 2027-02-26 at 10:00 PT
- **Decider:** Keystone TPM, with VP Network Operations and VP Planning Systems
- **Next checkpoint:** readiness review in the WPR on 2027-01-21, and weekly after that
