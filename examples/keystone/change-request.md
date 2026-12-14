# CR-004: Move "what-if scenarios" from planner console v1 to v1.1

**Requester:** Principal TPM, Keystone (with the EM for the planner console) · **Raised:** 2026-12-11 · **Approval level:** WPR, by VP Planning Systems + VP Network Operations. Scope change within one deliverable, no milestone moves, cost-neutral. · **Status:** Proposed, for decision in the WPR on 2026-12-17.

## Change

| | Before | After |
|---|---|---|
| Console v1 (T19, due 2027-02-11) | Plan view, override with reason codes, plan explanation, **what-if scenarios** | Plan view, override with reason codes, plan explanation |
| Console v1.1 (2027-05-14) | Bulk overrides, saved views | **What-if scenarios**, bulk overrides, saved views |
| PLN staffing | 2 engineers on what-if in January–February | The same 2 engineers on the solver hybrid fallback (D-07) |

## Why

Solver v1 is the critical path with **0 days of margin** to the pilot. The hybrid fallback (D-07) needs about 3 engineer-weeks, and it has to start now to be ready if the trigger fires on 2027-01-22. The only PLN engineers with solver context and free capacity are the 2 building what-if, which also depends on solver internals. Pilot planners ranked what-if **7th of 9** console features in the November survey. Override with reason codes and plan explanation ranked 1st and 2nd.

## Impact analysis

| Dimension | Impact |
|---|---|
| Schedule (WBP re-run) | T19 console v1: 30 → 20 wd, margin to the pilot 8 → ~18 wd. The hybrid fallback becomes buildable by 2027-02-05 without touching the solver critical path. **No milestone moves.** |
| Cost | Neutral (re-sequencing within the PLN team) |
| Benefits | No effect on charter metrics. Planners can't model scenarios during the pilot; they use reason-coded overrides instead. |
| Risk | Reduces R-01 (solver). Slightly raises R-11 (planner adoption): mitigated by including what-if in v1.1 before Wave 1 (2027-04-26). |
| Teams affected | NOC: acknowledged 2026-12-14 (training curriculum drops 1 module). SCO: no effect. PLN: proposer. |

## Alternatives considered

| Option | Why not |
|---|---|
| No change | Leaves the fallback unbuilt; if the solver trigger fires on 2027-01-22, the pilot moves |
| Pull 2 engineers from the parity harness instead | The parity harness has only 3 wd of margin and is itself on the pilot path |
| Add 2 contractors to the solver team | No contractor can learn the solver internals in time (estimated 6–8 weeks to ramp) |

## Recommendation

Approve. It moves a low-ranked feature by 3 months to protect the pilot date, at no cost, and v1.1 still lands before Wave 1.

## Approvals

| Approver | Decision | Date |
|---|---|---|
| VP Planning Systems | Pending | WPR 2026-12-17 |
| VP Network Operations | Pending | WPR 2026-12-17 |

## Follow-up updates (on approval)
- [ ] Charter v1.3 (scope note) · [ ] WBP: T19 duration 30 → 20; new task T35 hybrid fallback · [ ] RAID: R-01 mitigation, R-11 note · [ ] Decision log D-08 · [ ] Week 51 status email
