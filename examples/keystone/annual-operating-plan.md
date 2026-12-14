# 2027 operating plan: Project Keystone

*Draft for the 2027 planning close, 2026-12-11. Figures in $M.*

## 1. Summary

Keystone asks for **$32.1M and 182 engineers in 2027** (ramping to 48 sustaining engineers by Q4) to cut all 38 FCs and 12 sort centers over from Atlas before the 2027 peak freeze, and to retire Atlas by 2028-01-31. This is **$1.1M (2.4%) above the approved program budget**, covered by contingency. The return is **about $33M of in-year savings in 2027** and **about $83M annualized** from 2028, plus $3.1M a year of avoided Oracle cost. The one risk that matters: **solver performance**, which sits on the critical path to the 2027-03-01 pilot.

## 2. Look back: 2026

| Item | Plan | Actual (to 2026-12-11) | Variance and cause |
|---|---|---|---|
| M0 Charter | 2026-07-15 | 2026-07-15 | — |
| M1 Architecture approved | 2026-09-30 | 2026-10-07 | +5 wd: solver decomposition design needed a second review |
| M2 Event backbone + schema registry | 2026-12-18 | Forecast 2027-01-06 | +10 wd: split-brain found in the failover test (I-01). Caught before any consumer depended on it. |
| Carrier gateway platform | 2026-10-30 | 2026-10-30 | — |
| Carriers live (of 40) | 24 by year end | 22 (forecast 26 by year end) | Ahead of plan in count, but the 2027 pace needs 2.0 a week. CAR is 6 engineers short. |
| 2026 spend | $15.6M | $14.2M (forecast $15.0M) | −$0.6M: hiring lag in CAR and PLN |

## 3. 2027 goals

| Quarter | Milestones | Metric targets (program-wide unless noted) |
|---|---|---|
| Q1 | M3 shadow mode (2027-01-29), M4 top-40 carriers, **M5 pilot 2027-03-01** | Solver p95 ≤ 90 s; parity ≥ 99.0% in shadow mode |
| Q2 | M6 parity exit (2027-04-09), **M7 Wave 1 West (2027-04-26)**, **M8 Wave 2 Central (2027-06-01)** | West: cancellations ≤ 5.5%, overrides < 1,500/day |
| Q3 | **M9 Wave 3 (2027-07-08), M10 Wave 4 (2027-08-12), M11 GA (2027-09-15)** | Network: cost per package ≤ $1.39 by end of Q3 |
| Q4 | M12 peak readiness (2027-10-01); peak on Keystone; decommission prep | All six charter targets measured at GA + 90 (2027-12-15) |

## 4. Resource plan

**Engineers (average FTE in quarter)**

| Team | Q1 | Q2 | Q3 | Q4 | Notes |
|---|---|---|---|---|---|
| PLN | 64 | 64 | 58 | 30 | Sustaining team of 30 from Q4 |
| FML | 18 | 14 | 8 | 4 | |
| TMS | 26 | 18 | 12 | 4 | |
| CAR | 14 (+4 contractors) | 14 (+4) | 10 | 4 | Contractors through 2027-05-07 (ask A1) |
| FCS | 15 | 8 | 4 | 2 | |
| CPX | 12 | 10 | 6 | 2 | |
| DAT | 16 | 12 | 8 | 2 | |
| INF | 11 | 11 | 11 | 0 | Moves into the INF baseline in Q4 |
| SEC | 6 | 4 | 2 | 0 | |
| **Total** | **182** | **155** | **119** | **48** | |

**Spend**

| Line | 2027 | Run-rate from 2028 |
|---|---|---|
| Engineering (loaded) | 21.4 | 9.6 (48 sustaining) |
| Cloud | 5.2 | 4.8 |
| Solver licenses (incl. +16 tokens if needed) | 1.9 | 1.3 |
| Carrier incentives | 1.6 | 0 |
| Training and change management | 1.2 | 0.1 |
| Contractors (A1) | 0.4 | 0 |
| Contingency remaining | 0.4 | — |
| **Total** | **32.1** | **15.8** |

## 5. Funding tiers

| Tier | Funding | Delivered | Cut or delayed | Consequence |
|---|---|---|---|---|
| 100% | $32.1M | Full plan; GA 2027-09-15 with 8 wd buffer | — | — |
| 90% | $28.9M | Pilot, Waves 1–3 | Wave 4 Northeast moves to after peak (2028-02); no carrier contractors | Northeast runs on Atlas through peak; Oracle extension $0.9M; about $9M of 2027 savings lost |
| 80% | $25.7M | Pilot, Waves 1–2 | Waves 3–4 after peak; planner console v1.1 cut | About $16M of 2027 savings lost; Atlas runs to mid-2028 (+$1.6M); a second dual-run peak |

## 6. Benefits and ROI

| | 2027 in-year | Annualized (2028+) | Methodology owner |
|---|---|---|---|
| Middle-mile savings | ~$33M (waves phase in from June; first month at 50%) | ~$83M | FIN (DEP-13; sign-off 2027-01-29) |
| Avoided Oracle and hardware | — | $3.1M | FIN |
| **Net of run-rate** | | **~$70M a year** | |

## 7. Risks and assumptions

- **Solver performance** (R-01): if the hybrid fallback (D-07) is needed, savings fall by an estimated 6–8% on the long-tail lanes it covers.
- **Carrier rates stable through Wave 2** (A-01): rate negotiations close 2027-03-31.
- **Peak freeze dates unchanged** (2027-10-15 → 2028-01-05).

## 8. Asks

1. Fund 2027 at **$32.1M** (100% tier). Recommendation: approve. The 90% tier costs more in lost savings (~$9M) than it saves ($3.2M).
2. Approve **48 sustaining engineers** in the 2028 baseline (PLN 30, other orgs 18).
3. Approve **4 carrier contract engineers** ($380K) now, from contingency (see the [escalation](escalation.md)).
