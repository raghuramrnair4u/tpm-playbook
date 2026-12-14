# Work Back Plan: Project Keystone, status date 2026-12-14

**Owner:** Principal TPM, Keystone · **Re-run:** weekly, Tuesdays · **Source:** [`data/work-back-plan.csv`](../../data/work-back-plan.csv) → `scripts/workback.py` · **Full calculation:** [work-back-plan-calculated.md](work-back-plan-calculated.md)

## 1. Verdict

**Network-wide GA on 2027-09-15: at risk, thin buffer.** Forecast ready 2027-09-02, with **8 working days of float**.
**Wave 0 pilot on 2027-03-01: holding with 0 days of margin.**

The critical path runs through **solver v1 → shadow mode → pilot → parity exit → the four regional waves → GA**. The task with the least margin is **solver v1** (T08, PLN): forecast 2027-02-09 against a need-by of 2027-02-09 to hold the pilot. The next tightest is the **schema registry HA fix** (T02, DAT), with 3 working days of margin.

## 2. Anchors

| Anchor | Date | Why it can't move | Who can move it | Forecast | Float (wd) |
|---|---|---|---|---|---|
| M11 Network-wide GA, Atlas read-only | 2027-09-15 | Every region needs at least 4 weeks on Keystone before the peak code freeze | SVP Supply Chain Tech + SVP Fulfillment & Transportation Ops | 2027-09-02 | 8 |
| M12 Peak readiness certified | 2027-10-01 | Two weeks of change-free soak before the 2027-10-15 freeze | VP Infrastructure | 2027-09-01 | 21 |
| M13 Atlas decommissioned | 2028-01-31 | The Oracle renewal ($3.1M a year) triggers on 2028-02-01. No changes allowed until the freeze lifts on 2028-01-06. | VP Planning Systems + VP Finance | 2028-01-26 | 3 |

## 3. Critical path

> "The solver is the date. If solver v1 isn't fast enough by early February, the pilot moves, and every week the pilot moves comes straight out of our 8 days of GA buffer once the waves start."

`T08 Solver v1 (PLN) → T12 Shadow mode West (PLN) → T22 Pilot go/no-go → T23 Pilot go-live (fixed 2027-03-01) → T24 Parity exit → T25 Wave 1 (fixed start 2027-04-26) → T26 Wave 2 → T27 Wave 3 → T28 Wave 4 → T29 GA`

Why the pilot has 0 margin while GA has 8: the pilot date is a **committed slot** (sites, carriers and 140 trained planners are booked for 2027-03-01). Upstream of a fixed slot, float is buffer before the slot, not permission to slip. The waves run back-to-back with no gaps, so any slip from Wave 1 onward goes straight to GA.

## 4. What each team owes

Teams are held to the **commit** need-by date (protects the pilot on 2027-03-01 and Wave 1 on 2027-04-26). The **latest** column (protects only the hard anchors) is the TPM's buffer and is not shared as a commitment.

| Team | Deliverable | Task | Committed | Need-by (commit) | Margin (wd) | Need-by (latest) |
|---|---|---|---|---|---|---|
| PLN | Solver v1: regional decomposition + warm start | T08 | 2027-02-09 | 2027-02-09 | **0** | 2027-03-08 |
| DAT | Schema registry HA, passing failover game day | T02 | 2027-01-06 | 2027-01-11 | **3** | 2027-02-05 |
| PLN | Parity harness | T11 | 2027-02-04 | 2027-02-09 | 3 | 2027-03-08 |
| TMS | Tender engine consumes Plan API | T16 | 2027-02-11 | 2027-02-24 | 8 | 2027-03-22 |
| PLN | Planner console v1 | T19 | 2027-02-11 | 2027-02-24 | 8 | 2027-03-22 |
| NOC | Planner SOPs and training curriculum | T21 | 2027-02-04 | 2027-02-24 | 13 | 2027-03-22 |
| SCO | Sort center SOPs and sort-plan integration | T34 | 2027-01-28 | 2027-02-24 | 18 | 2027-03-22 |
| DAT | WMS/OMS streams in lakehouse | T03 | 2026-12-31 | 2027-02-11 | 28 | 2027-02-24 |
| DAT | 41 TB historical backfill | T04 | 2027-02-16 | 2027-03-26 | 28 | 2027-04-07 |
| FML | Forecast models validated on lakehouse | T07 | 2027-03-16 | 2027-04-23 | 28 | 2027-05-05 |
| SEC | Carrier gateway pen test, no open critical/high findings | T15 | 2027-01-06 | 2027-02-24 | 33 | 2027-03-22 |
| CAR | Top 40 carriers live (milestone M4) | T14 | 2027-02-12 (forecast 2027-03-05) | 2027-04-23 | 35 vs forecast | 2027-05-05 |
| FCS | WMS ready-to-ship events | T17 | 2026-12-29 | 2027-02-24 | 38 | 2027-03-22 |
| FIN | Benefits baseline methodology | T33 | 2027-01-29 | 2027-03-26 | 39 | 2027-04-07 |
| INF | Multi-region infrastructure and DR | T20 | 2027-02-09 | 2027-04-09 | 42 | 2027-04-21 |
| SEC | SOC 2 control evidence | T32 | 2027-02-24 | 2027-04-23 | 42 | 2027-05-05 |
| CPX | Promise service consumes lane-ETA stream | T18 | 2027-02-04 | 2027-04-23 | 55 | 2027-05-05 |

Margins come from `workback.py --protect T22=2027-02-26 --protect T24,T14,T18,T20,T07,T32=2027-04-23`. Note that M4 (top 40 carriers) is a **milestone miss without a schedule effect**: Wave 1 needs only West carriers, and the full 40 aren't needed until 2027-04-23. It stays Yellow because the onboarding pace, not the date, is the risk (R-02).

## 5. Changes since last week

| Task | Was | Now | Slip (wd) | Effect |
|---|---|---|---|---|
| T02 Schema registry HA (DAT) | 2026-12-18 | 2027-01-06 | +10 vs baseline | Failover test found a split-brain (I-01). 3 wd margin left to the pilot. |
| T08 Solver v1 (PLN) | 2027-02-02 | 2027-02-09 | +5 | Consumed the last of the pilot margin. Now on the critical path. |
| T14 Top 40 carriers (CAR) | 2027-02-26 | 2027-03-05 | +5 | M4 slip grows to +14 wd. No effect on the pilot or GA yet. |
| T11 Parity harness (PLN) | 2027-01-29 | 2027-02-04 | +4 | Driven by T02. Still feeds 3 weeks of shadow data before the pilot. |

## 6. Buffer policy

- Program buffer: 8 wd before GA, owned by the Keystone TPM. Not allocated to any team.
- **Trigger:** if GA float drops below 5 wd, or the pilot margin goes negative, escalate within 48 hours with recovery options. Both triggers are one bad week away, which is why the program is Yellow.
- Recovery levers, in order: (1) descope from non-critical tasks to free solver capacity (CR-004), (2) hybrid solver fallback (D-07), (3) start Wave 1 with 6 FCs instead of 10 and add a Wave 1b, (4) move GA inside the freeze window. Option 4 needs SVP approval and is not recommended.

## 7. Decisions needed

| # | Decision | Options | Recommendation | Owner | By |
|---|---|---|---|---|---|
| D-07 | Solver fallback if p95 is still above 120 s on 2027-01-22 | (a) keep tuning and move the pilot; (b) hybrid MILP for the top 1,500 lanes plus a heuristic for the long tail; (c) buy +16 solver tokens ($0.6M) and parallelize | Agree the framework now; take (b) if the trigger fires; keep (c) as a peak-only option | SVP Supply Chain Tech | 2027-01-08 |
| CR-004 | Move "what-if scenarios" from planner console v1 to v1.1 | Approve or reject | Approve: frees 2 PLN engineers for solver performance; console margin rises from 8 to about 18 wd | VP Planning Systems + VP Network Ops | 2026-12-17 |
