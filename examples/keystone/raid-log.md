# RAID log: Project Keystone, reviewed 2026-12-09 (risk review), updated 2026-12-11

**Source of record:** [`data/raid-log.csv`](../../data/raid-log.csv) · **Generated health report:** [raid-report-week50.md](raid-report-week50.md)

## Top risks

| ID | Risk | P | I | Trigger | Mitigation (with dates) | Owner | Milestones | Due |
|---|---|---|---|---|---|---|---|---|
| R-01 | Solver p95 misses the 90 s target for the pilot | H | H | p95 above 120 s on 2027-01-22 | Regional decomposition (done, 260 → 210 s); warm start lands 2026-12-18; vendor specialist on site 2027-01-04; **fallback decision D-07 by 2027-01-08** | PLN | M3, M5 | 2027-01-29 |
| R-02 | Carrier onboarding pace too slow for M4 | H | M | Below 2.0 a week for 2 consecutive weeks (**fired in weeks 49–50**) | Ask A1: 4 contract engineers; West carriers first; incentive tranche 2 released | CAR | M4, M8 | 2027-02-12 |
| R-03 | Duplicate or out-of-order carrier events cause double tenders | M | H | Any duplicate tender in the replay test | Idempotency keys on event ID + version; 10M-event replay in shadow mode | PLN | M3 | 2027-02-19 |
| R-09 | Key-person dependency on 2 solver specialists | M | H | Either unavailable for more than 1 week | Pairing rotation; tuning runbooks; vendor support upgraded | PLN | M3, M5 | 2027-02-26 |
| R-05 | Parity exit not met within 4 weeks of the pilot | M | H | Parity below 99.5% of lanes in pilot week 2 | Parity harness by 2027-02-04 gives 3 weeks of shadow data before the pilot; daily triage | PLN | M6, M7 | 2027-04-09 |
| R-04 | Peak freeze compresses Wave 4 Northeast | M | H | GA float below 5 wd at any WPR (today: 8) | Hold the buffer; pre-stage Northeast training in July; Atlas warm fallback (D-06) | NOC | M10, M11 | 2027-08-12 |

Lower-scored risks (R-06 cross-region lanes, R-07 security queue, R-08 forecast accuracy, R-10 decommission vs Oracle renewal, R-11 planner adoption) are in the CSV.

## Open issues

| ID | Issue | Impact | Next step | Owner | Due |
|---|---|---|---|---|---|
| I-01 | Schema registry split-brain in the AZ failover test on 2026-12-03 | M2 +10 wd; 3 wd margin left to the pilot | Quorum and leader-election timeout fix in review; **a passing failover game day is the exit criterion** | DAT | 2027-01-06 |
| I-02 | 6 open engineer roles in Carrier Integration | Main driver of R-02 | Contractor ask A1 (decision 2026-12-18); 1 internal transfer from TMS | CAR | 2026-12-18 |

## Assumptions to verify

| ID | Assumption | Verify by | If false |
|---|---|---|---|
| A-01 | Carrier rate cards stay stable through Wave 2 | 2027-03-31 (rate negotiations close) | Re-run the benefits model; savings target may move ±$6M |
| A-02 | 24 concurrent solver tokens are enough at peak | 2027-03-01 (measured in shadow mode) | Buy +16 tokens ($0.6M; quote on file) |

## Changes this week

- **Opened:** none. **Closed:** R-12 (Plan API schema churn) after the v1 contract freeze on 2026-12-07.
- **Escalated:** R-02's trigger fired → [escalation](escalation.md) sent 2026-12-10.
- **Score changed:** R-07 security queue H → L probability after the pen test slot was secured.
- **Hygiene:** R-06, R-10 and A-01 haven't been updated in more than 14 days. Owners were chased, with updates due 2026-12-16.
