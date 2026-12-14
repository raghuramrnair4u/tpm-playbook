# Keystone: the eight hard problems

Each challenge has a single-threaded owner, a measurable exit bar and a RAID entry. The TPM's job is not to solve these, but to make sure each one has an owner, an exit bar, a date and a fallback, and that leadership sees the trend early.

| # | Challenge | Why it's hard | Exit bar | Owner | Fallback | RAID |
|---|---|---|---|---|---|---|
| T1 | **Strangler migration with a dual run** | Atlas and Keystone must run side by side for months. Their plans have to be compared lane by lane, and the business has to trust a new plan before it acts on it. | Parity: lane volume within ±2% on 99.5% of lanes and cost within ±1%, for 4 consecutive weeks (D-04) | PLN | Stay in shadow mode and extend the pilot; never cut over on judgment alone | R-05 |
| T2 | **Solver latency at network scale** | A MILP over ~9,200 lanes × 140 carriers × time windows. A full solve takes 5 hours. Keystone needs a 90 s p95 incremental solve per region, at 2.5x peak. | p95 of 90 s or less per region at 1x (pilot) and at 2.5x (peak readiness) | PLN (+ solver vendor) | Hybrid: MILP for the top 1,500 lanes, greedy heuristic for the long tail (decision D-07, due 2027-01-08) | R-01 |
| T3 | **Exactly-once effects on an event backbone** | Carrier status events arrive late, duplicated or out of order. A double-processed capacity release would tender the same truck twice. | Idempotent consumers keyed on event ID and version; replay tests show zero duplicate tenders across 10M replayed events | PLN + DAT | Re-plan from a state-store snapshot | R-03 |
| T4 | **Carrier connectivity** | 140 carriers. 60% are on EDI with 4-hour batches, and the long tail can't build APIs. Onboarding is part technical, part commercial. | Top 40 carriers (82% of volume) live on the gateway by M4; the EDI bridge's p95 tender latency is 5 minutes or less | CAR | The EDI bridge stays permanently for the long tail (D-02); incentives of $2.4M | R-02 |
| T5 | **Data backfill and forecast model migration** | 41 TB and 3 years of history move from Oracle to the lakehouse. Forecast models are retrained on new features, and accuracy must not regress. | Forecast weighted MAPE no worse than Atlas + 0.5 pts on a 13-week backtest | FML + DAT | Keep Atlas forecasts feeding Keystone through Wave 2 | R-08 |
| T6 | **Region-by-region cutover with one writer** | Lanes cross region boundaries. During migration, a West→Central lane is planned by two systems. | Cross-region lanes are pinned to the origin region's planner; a boundary reconciliation job runs hourly with zero unresolved conflicts for 5 days | PLN | Freeze cross-region lanes in Atlas until both regions have cut over | R-06 |
| T7 | **Peak capacity and resilience** | All four waves must finish before the 2027-10-15 code freeze. The first Keystone peak sees 2.5x volume. | 2.5x load test passed; 3 game days (AZ loss, region loss, solver pool exhaustion) passed; RTO 15 min / RPO 1 min proven | INF | Atlas read-only stays warm through peak (D-06); a manual plan-freeze procedure | R-04 |
| T8 | **Partner security and compliance** | 140 external carriers authenticate into a new gateway that carries driver PII and tender data. SOC 2 scope expands. | Pen test with no open critical or high findings; mTLS + OAuth for all API carriers; SOC 2 control evidence accepted | SEC | API onboarding paused per carrier until it passes; EDI bridge continues | R-07 |

## Where each challenge sits on the critical path

- **T2 (solver) is on the critical path today.** Solver v1 (T08 in the work back plan) drives shadow mode (M3), the pilot go/no-go and the pilot itself. The pilot date of 2027-03-01 holds with **zero days of margin**.
- T4 (carriers) is a milestone miss (M4, +14 wd) but **not yet** a GA risk: Wave 1 needs only the West carriers, and the top 40 aren't needed until 2027-04-23.
- T7 (peak) sets the hard wall. Everything must fit before 2027-10-15, which is why Wave 4 has no slack behind it.
