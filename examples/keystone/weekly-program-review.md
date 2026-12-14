# Keystone Weekly Program Review: Thursday 2026-12-17 (data as of week 50 close, 2026-12-11)

**Overall:** 🟡 Yellow · **Anchor:** GA 2027-09-15, 8 wd float · **Pilot:** 2027-03-01, 0 wd margin · **Previous:** 🟡

## 1. Decisions needed today

| # | Decision | Options | Recommendation | Decider | Deadline |
|---|---|---|---|---|---|
| 1 | **Solver fallback framework (D-07)**: what we do if p95 is above 120 s on 2027-01-22. The steering committee endorsed a pre-agreed trigger rule on 2026-12-15; today we confirm which option it triggers and the build start. | (a) keep tuning and move the pilot by up to 3 weeks; (b) hybrid: MILP for the top 1,500 lanes (about 85% of volume), greedy heuristic for the long tail; (c) +16 solver tokens ($0.6M) and parallel sub-region solves | **Agree now:** trigger (b) automatically if 2027-01-22 p95 is above 120 s. Start building (b) behind a flag now (3 engineer-weeks, funded by CR-004). Hold (c) for peak capacity only. | SVP Supply Chain Tech | Today; final call 2027-01-08 |
| 2 | **CR-004**: move console "what-if" from v1 to v1.1 (2027-05) | Approve / reject | **Approve.** Pilot planners ranked what-if 7th of 9 features. Frees 2 PLN engineers for decision 1. Console margin goes from 8 to ~18 wd. | VP Planning Systems + VP Network Ops | Today |
| 3 | **Schema registry date**: confirm 2027-01-06, with a passing AZ failover game day as the exit | Confirm / re-plan | **Confirm**, with a 2027-01-05 game day and the TPM on the bridge | VP Data Engineering | Today |
| 4 | **Carrier contractors (A1)**: 4 engineers, 20 weeks, $380K from contingency | Approve / internal transfer only / defer | **Approve.** The internal transfer covers 1 of the 6 open roles; without contractors, M4 moves to about 2027-03-26. | VP Carrier Relations + VP Finance | 2026-12-18 |

## 2. Critical path

**Solver v1 → shadow mode → pilot go/no-go → pilot → parity exit → Waves 1–4 → GA.** Solver v1 lost 5 wd this week (forecast 2027-02-02 → 2027-02-09) and now meets its need-by date with **0 days** to spare. Schema registry HA (DAT) feeds the same chain through the parity harness, with 3 wd of margin. GA float is unchanged at 8 wd because the pilot is a fixed slot. If the pilot moves, every day comes out of that 8. Full detail: [work back plan](work-back-plan.md).

## 3. Milestones

| ID | Milestone | Committed | Forecast | Δ (wd) | Status | Path to green |
|---|---|---|---|---|---|---|
| M2 | Event backbone + schema registry | 2026-12-18 | 2027-01-06 | +10 | 🟡 | Game day passes 2027-01-05 |
| M3 | Solver shadow mode, West | 2027-01-29 | 2027-02-24 | +17 | 🟡 | p95 ≤ 120 s by 2027-01-22, or hybrid (D-07) |
| M4 | Top 40 carriers live | 2027-02-12 | 2027-03-05 | +14 | 🟡 | Contractors (decision 4); pace ≥ 2.0 a week from January |
| M5 | Wave 0 pilot | 2027-03-01 | 2027-03-01 | 0 | 🟡 | Green when solver margin ≥ 5 wd |
| M6 | Parity exit | 2027-04-09 | 2027-04-09 | 0 | 🟢 | — |
| M7 | Wave 1 West | 2027-04-26 | 2027-04-26 | 0 | 🟢 | — |

## 4. Team status

| Team | Status | This week | Risk or ask |
|---|---|---|---|
| PLN | 🔴 tech / 🟡 schedule | Solver p95 235 → 210 s; Plan API 12 of 14 endpoints; state store 8 days from done | Decisions 1 and 2 |
| DAT | 🟡 | Root cause for the split-brain; fix in review; lakehouse ingestion on track for 2026-12-31 | Decision 3 |
| CAR | 🟡 | +2 carriers (22 of 40); 2 offers pending | Decision 4 |
| SEC | 🟢 | Pen test started 2026-12-14; report due 2027-01-06 | — |
| TMS | 🟢 | Plan API client built against v1 contract stubs | — |
| FCS | 🟢 | Ready-to-ship events live at 31 of 38 FCs | — |
| FML | 🟢 | Feature store parity design approved | Starts when lakehouse ingestion lands |
| CPX | 🟢 | Lane-ETA consumer design approved | — |
| INF | 🟢 | Multi-region cluster templates ready; DR game day booked for 2027-02-03 | — |
| NOC | 🟢 | Pilot curriculum outline done; 140 pilot users named | — |
| SCO | 🟢 | SC-W01 sort-plan mapping 60% done | Hypercare funding dispute (RACI row 11), resolve 2027-01-07 |
| FIN | 🟡 | Asked to re-baseline the savings methodology | **Name an owner for DEP-13 by 2026-12-18** |

## 5. Top risks and issues

| ID | Item | Score | Trend | Next step (date) | Owner |
|---|---|---|---|---|---|
| R-01 | Solver p95 misses the pilot target | 9 | ↘ improving, off pace | Warm start 2026-12-18; vendor specialist 2027-01-04; D-07 | PLN |
| I-01 | Schema registry split-brain | — | → | Game day 2027-01-05 | DAT |
| R-02 | Carrier pace | 6 | ↗ worse (trigger fired) | Decision 4 | CAR |
| R-09 | Solver key-person dependency | 6 | → | Third engineer paired from 2026-12-14 | PLN |
| R-05 | Parity exit within 4 weeks | 6 | → | Parity harness 2027-02-04 | PLN |

Generated detail: [raid-report-week50.md](raid-report-week50.md)

## 6. Health indicators

| Indicator | Wk 48 | Wk 49 | Wk 50 | Target |
|---|---|---|---|---|
| Solver p95, West 1x (s) | 260 | 235 | 210 | ≤ 120 shadow / ≤ 90 pilot |
| Carriers live (of 40) | 18 | 20 | 22 | 40 by 2027-02-12 |
| Event throughput (k/s) | 41 | 44 | 48 | 60 |
| Plan API endpoints (of 14) | 9 | 10 | 12 | 14 by 2026-12-29 |

## 7. Upcoming gates and dates

- 2026-12-18: solver warm start lands; A1 decision
- 2026-12-21 → 2027-01-01: reduced staffing (holidays); on-call only for Keystone pre-production
- 2027-01-05: schema registry failover game day · 2027-01-06: M2; pen test report
- 2027-01-08: D-07 final call · 2027-01-22: solver trigger check
- 2027-01-14: steering committee (monthly)

## 8. Action items from the last WPR (2026-12-10)

| # | Action | Owner | Due | Status |
|---|---|---|---|---|
| 1 | Root cause for the schema registry failover failure | DAT | 2026-12-11 | ✅ Done ([postmortem](postmortem-coe.md)) |
| 2 | Options analysis for the solver fallback | PLN | 2026-12-16 | ✅ Done (decision 1) |
| 3 | Quote for +16 solver tokens | PLN | 2026-12-16 | ✅ $0.6M on file |
| 4 | Carrier contractor business case | CAR + TPM | 2026-12-14 | ✅ Done ([escalation](escalation.md)) |

## Appendix A: Solver performance detail

| Change | Date | p95 (s) |
|---|---|---|
| Baseline single-region MILP | 2026-11-23 | 312 |
| Tighter time windows | 2026-11-27 | 260 |
| Lane pruning and pre-solve reductions | 2026-12-03 | 235 |
| Regional decomposition into 4 sub-regions | 2026-12-09 | 210 |
| + warm start from last plan (expected) | 2026-12-18 | ~150 (vendor estimate) |
| + vendor parameter tuning (expected) | 2027-01-08 | ~110–130 |
| Hybrid long-tail heuristic (if triggered) | 2027-02-05 | ~70 (prototype) |
