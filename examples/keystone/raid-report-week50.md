# RAID health: status date 2026-12-11

Open items: Assumption 2, Dependency 1, Issue 2, Risk 11.

## Top risks (probability × impact)

| ID | Risk | Owner | P | I | Score | Due | Milestones | Mitigation |
|---|---|---|---|---|---|---|---|---|
| R-01 | Solver p95 misses 90 s target for pilot | PLN | H | H | 9 | 2027-01-29 | M3, M5 | Regional decomposition (done); warm start lands 2026-12-18; vendor specialist on site 2027-01-04; fallback decision D-07 by 2027-01-08 |
| R-02 | Carrier onboarding pace too slow for M4 | CAR | H | M | 6 | 2027-02-12 | M4, M8 | Request 4 contract engineers (A1); prioritize carriers by West volume; carrier incentive tranche 2 released |
| R-03 | Duplicate or out-of-order carrier events cause double tenders | PLN | M | H | 6 | 2027-02-19 | M3 | Idempotency keys on event ID + version; 10M-event replay test in shadow mode |
| R-09 | Key-person dependency on 2 solver specialists | PLN | M | H | 6 | 2027-02-26 | M3, M5 | Pairing rotation; runbooks for solver tuning; vendor support contract upgraded |
| R-05 | Parity exit criteria not met within 4 weeks of pilot | PLN | M | H | 6 | 2027-04-09 | M6, M7 | Parity harness lands 2027-02-04 for 3 weeks of shadow data before pilot; daily parity triage |

## Open issues

- **I-01 Schema registry split-brain in AZ failover test** (DAT, due 2027-01-06): Quorum + leader-election timeout fix in review; failover game day is exit criterion
- **I-02 6 open engineer roles in Carrier Integration** (CAR, due 2026-12-18): Contractor request A1; internal transfer of 1 engineer from TMS

## Hygiene

- Overdue: none
- Not updated in 14+ days: R-06 (PLN, 2026-11-20), R-10 (PLN, 2026-11-20), A-01 (FIN, 2026-11-02)

## Dependency margin

Margin = working days between the committed date and the need-by date that protects the committed milestones.

| ID | Provider → consumer | Deliverable | Committed | Need-by | Margin (wd) | Status |
|---|---|---|---|---|---|---|
| DEP-01 | DAT → PLN | Schema registry HA with passing AZ failover game day | 2027-01-06 | 2027-01-11 | 3 | 🟡 |
| DEP-07 | TMS → PLN | Tender engine consumes Plan API | 2027-02-11 | 2027-02-24 | 8 | 🟢 |
| DEP-11 | NOC → PLN | Planner SOPs and training curriculum | 2027-02-04 | 2027-02-24 | 13 | 🟢 |
| DEP-14 | SCO → PLN | Sort center SOPs and sort-plan integration | 2027-01-28 | 2027-02-24 | 18 | 🟢 |
| DEP-02 | DAT → PLN | WMS and OMS streams landing in lakehouse | 2026-12-31 | 2027-02-11 | 28 | 🟢 |
| DEP-03 | DAT → FML | 41 TB historical backfill | 2027-02-16 | 2027-03-26 | 28 | 🟢 |
| DEP-04 | FML → PLN | Forecast models validated on lakehouse features | 2027-03-16 | 2027-04-23 | 28 | 🟢 |
| DEP-06 | SEC → CAR | Carrier gateway pen test with no open critical or high findings | 2027-01-06 | 2027-02-24 | 33 | 🟢 |
| DEP-08 | FCS → PLN | WMS ready-to-ship outbound events | 2026-12-29 | 2027-02-24 | 38 | 🟢 |
| DEP-13 | FIN → PLN | Benefits baseline methodology signed off | 2027-01-29 | 2027-03-26 | 39 | 🟡 |
| DEP-10 | INF → PLN | Multi-region infrastructure and DR proven | 2027-02-09 | 2027-04-09 | 42 | 🟢 |
| DEP-12 | SEC → PLN | SOC 2 control evidence for Keystone services | 2027-02-24 | 2027-04-23 | 42 | 🟢 |
| DEP-05 | CAR → PLN | Top 40 carriers live on gateway | 2027-02-12 | 2027-04-23 | 49 | 🟡 |
| DEP-09 | CPX → PLN | Promise service consumes lane-ETA stream | 2027-02-04 | 2027-04-23 | 55 | 🟢 |
