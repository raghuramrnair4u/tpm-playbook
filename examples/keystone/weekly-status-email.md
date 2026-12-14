**Subject:** [Keystone] Week 50 status: 🟡 Yellow: pilot holds, but the solver now has zero days of margin

**To:** keystone-stakeholders@ · **Cc:** SVP Supply Chain Technology, SVP Fulfillment & Transportation Ops
**Sent:** Friday 2026-12-11, 15:00 PT

---

**TL;DR**
- 🟡 **Yellow (unchanged).** GA on 2027-09-15 holds with 8 working days of float. The pilot on 2027-03-01 holds, but solver v1 is now the critical path with **0 days of margin**.
- Solver p95 improved from **235 s to 210 s** (target 90 s). The trend is right but too slow. The fallback decision framework goes to the SVP on Thursday.
- **Top ask: VP Carrier Relations + VP Finance**, approve 4 carrier contract engineers ($380K, from contingency) **by 2026-12-18**.

**Asks**

| # | Ask | Owner | By | If not |
|---|---|---|---|---|
| A1 | Approve 4 contract integration engineers for 20 weeks ($380K, contingency) | **VP Carrier Relations + VP Finance, Supply Chain** | 2026-12-18 | M4 slips to about 2027-03-26; full-network carriers become a Wave 2 risk |
| A2 | Confirm 2027-01-06 for the schema registry HA fix, with a passing failover game day | **VP Data Engineering** | WPR 2026-12-17 | Pilot margin (3 wd) is gone; parity harness slips |
| A3 | Agree the solver fallback framework (decision D-07 on 2027-01-08) | **SVP Supply Chain Technology** | WPR 2026-12-17 | We decide under pressure in late January, with no fallback built |
| A4 | Approve CR-004: move console "what-if" to v1.1 | **VP Planning Systems + VP Network Ops** | WPR 2026-12-17 | 2 engineers stay off solver performance |

**Milestones**

| ID | Milestone | Committed | Forecast | Δ (wd) | Status |
|---|---|---|---|---|---|
| M2 | Event backbone + schema registry in production | 2026-12-18 | 2027-01-06 | +10 | 🟡 |
| M3 | Solver shadow mode, West | 2027-01-29 | 2027-02-24 | +17 | 🟡 |
| M4 | Top 40 carriers live | 2027-02-12 | 2027-03-05 | +14 | 🟡 |
| M5 | **Wave 0 pilot go-live** | 2027-03-01 | 2027-03-01 | 0 (no margin) | 🟡 |
| M11 | **Network-wide GA** | 2027-09-15 | ready 2027-09-02 | 8 wd float | 🟡 |

The M2–M4 slips don't move the pilot or GA because they had float. See the [work back plan](work-back-plan.md).

**Top risks and issues**

| ID | Risk or issue | Trend | Next step (date) | Owner |
|---|---|---|---|---|
| R-01 | Solver p95 210 s vs 90 s target | ↘ improving, off pace | Warm start lands 2026-12-18; vendor specialist on site 2027-01-04; D-07 2027-01-08 | PLN |
| I-01 | Schema registry split-brain in failover test | → | Fix in review; failover game day 2027-01-05 | DAT |
| R-02 | Carrier onboarding pace 1.5 a week vs 2.0 needed | ↗ worse | Ask A1 decision 2026-12-18 | CAR |

**What changed this week**
- Solver: regional decomposition into 4 sub-regions took p95 from 235 s to **210 s** (week 48: 260 s).
- Schema registry: root cause found (quorum misconfiguration plus a short leader-election timeout). [Postmortem](postmortem-coe.md) published.
- Carriers: +2 this week, now **22 of 40** live.
- Plan API: 12 of 14 endpoints complete, on pace for 2026-12-29.
- Event backbone load test: **48k events/s** (target 60k at 2.5x peak).
- CR-004 raised to protect the pilot (descope console what-if to v1.1).

**Next week**
- Mon 2026-12-14: carrier gateway pen test starts (SEC)
- Thu 2026-12-17: WPR, with decisions on A2, A3 and A4
- Fri 2026-12-18: solver warm-start change lands; A1 decision due

**Links:** [Work back plan](work-back-plan.md) · [RAID](raid-log.md) · [Dependency map](dependency-map.md) · [WPR doc](weekly-program-review.md)

*Status key: 🟢 on plan · 🟡 at risk, with a recovery plan that holds the committed date · 🔴 committed date or scope will be missed without a decision*
