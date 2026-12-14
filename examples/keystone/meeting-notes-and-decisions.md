# Dependency sync: Monday 2026-12-14

**Attendees:** single-threaded owners for DAT, CAR, TMS, FCS, SEC, NOC, SCO, FIN (delegate), PLN; Keystone TPM · **Pre-read:** [dependency map](dependency-map.md), [work back plan](work-back-plan.md) · **Notes by:** Keystone TPM

## Decisions
1. The exit criterion for DEP-01 (schema registry HA) is a **passing AZ failover game day on 2027-01-05**, not "fix merged". → recorded in the dependency map
2. The parity harness (PLN) will start against the staging registry on 2027-01-04, so it doesn't wait for the production exit. This adds about 2 wd of margin on the pilot path. → WBP note on T11
3. The carrier onboarding queue is ordered by **West volume first**, then by total volume. → CAR backlog

## Action items

| # | Action | Owner | Due |
|---|---|---|---|
| 1 | Book the AZ failover game day; invite PLN on-call and the TPM | DAT EM, Streaming Platform | 2026-12-16 |
| 2 | Name the FIN owner for DEP-13 (benefits methodology) | VP Finance, via FIN delegate | 2026-12-18 |
| 3 | Confirm the TMS → CAR engineer transfer start date (2027-01-04) | TMS EM, Tendering | 2026-12-16 |
| 4 | Share the pen test scope with CAR, so carrier API credentials can be rotated after testing | SEC Engineering Manager | 2026-12-15 |
| 5 | Update DEP-01, DEP-05 and DEP-13 in the dependency map | Keystone TPM | 2026-12-14 |

## Key discussion
- DAT confirmed that the root cause (quorum settings plus a short leader-election timeout) is understood and the fix is small. The risk is in **proving** it, which is why the game day is the exit.
- TMS raised that DEP-07 has 8 wd of margin and asked not to lend engineers to CAR beyond the one transfer. Agreed; this is captured as option C in the escalation.
- NOC asked whether CR-004 (what-if moved to v1.1) changes training. Answer: one module moves to the v1.1 refresher. NOC acknowledged.

## Open questions

| Question | Owner | Resolve in | By |
|---|---|---|---|
| Does SCO hypercare staffing come from program or SCO budget? (RACI row 11) | TPM + FIN | WPR | 2027-01-07 |
| Can the EDI bridge's p95 tender latency reach 5 min for the 6 largest EDI carriers? | CAR | Dependency sync | 2027-01-11 |

---

# Keystone decision log

| ID | Date | Decision | Context | Alternatives rejected | Decider (forum) | Status |
|---|---|---|---|---|---|---|
| D-01 | 2026-08-20 | **Region is the unit of cutover**, with exactly one plan writer per region | Lanes cross regions; dual writes caused conflicts in a 2025 prototype | Lane-by-lane cutover (too many boundary conflicts); big-bang (no rollback) | VP Planning Systems (design review) | Decided |
| D-02 | 2026-09-10 | **Keep an EDI bridge** behind the carrier gateway indefinitely | 58 of 140 carriers can't build APIs before 2028 | Mandate APIs (carrier attrition); keep the EDI VAN (4-hour batches defeat the purpose) | VP Carrier Relations (WPR) | Decided |
| D-03 | 2026-09-24 | **Commercial MILP solver** with regional decomposition and warm start | Full-network solve takes hours; need p95 ≤ 90 s | Open-source solver (2–4x slower in benchmark); pure heuristic (8–12% worse cost in simulation) | VP Planning Systems (design review) | Decided |
| D-04 | 2026-09-24 | **Parity exit thresholds:** lane volume ±2% on 99.5% of lanes, cost ±1%, 4 consecutive weeks | Operations needs an objective bar before trusting the new plan | Judgment-based exit (contested); 8 weeks (too slow for the peak timeline) | TPM, accountable (WPR) | Decided |
| D-05 | 2026-10-07 | **Wave order: West → Central → Southeast → Northeast** | Northeast has the highest peak share and weather risk; West has the most API carriers | Northeast first (highest risk with the least-proven system); by volume (Central first: no API carriers) | Steering committee | Decided |
| D-06 | 2026-10-07 | **Atlas stays read-only and warm through peak 2027**; decommission in January 2028 | Fallback reference during the first Keystone peak | Decommission at GA (no fallback); keep Atlas writable (dual-write risk) | Steering committee | Decided |
| D-07 | 2026-12-15 → 2027-01-08 | **Solver fallback:** if p95 > 120 s on 2027-01-22, the pilot runs on the hybrid (MILP for the top 1,500 lanes + heuristic) | Solver on the critical path with 0 margin | Let the pilot move; buy tokens only | SVP Supply Chain Tech (steering, WPR) | Proposed |
| D-08 | 2026-12-17 | **CR-004:** what-if scenarios move to console v1.1 | Frees 2 engineers for D-07 | See the [change request](change-request.md) | VP Planning Systems + VP Network Ops (WPR) | Proposed |
| D-09 | 2026-12-18 | **Fund 4 carrier contract engineers** ($380K, contingency) | Onboarding pace 1.5 a week vs 2.0 needed | Do nothing; borrow from TMS; cut M4 to 30 carriers | VP Carrier Relations + VP Finance ([escalation](escalation.md)) | Proposed |
