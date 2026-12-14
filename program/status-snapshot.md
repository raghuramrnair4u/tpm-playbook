# Status snapshot: week 50 (as of Friday 2026-12-11)

Every week-50 example (status email, WPR, WBR, exec brief, escalation) is written from this snapshot.

## Overall: 🟡 Yellow (unchanged)

GA on 2027-09-15 holds with **8 working days of float**. The Wave 0 pilot on 2027-03-01 holds with **0 days of margin**. Three upstream milestones are slipping. The program is Yellow, not Red, because the work back plan shows none of those slips reaches GA yet.

| Dimension | Status | Why |
|---|---|---|
| Schedule | 🟡 | M2 +10 wd, M3 +17 wd, M4 +14 wd. Pilot and GA hold. |
| Technical | 🔴 | Solver p95 is 210 s against a 90 s target (West, 1x volume) |
| Dependencies | 🟡 | Schema registry HA fix (DAT); 6 open engineer roles in CAR |
| Budget | 🟢 | $14.2M spent of $46.0M. Forecast at completion is $47.1M (+2.4%), inside the $1.5M contingency. |
| Benefits | 🟢 | $83M annualized savings case unchanged. FIN is re-baselining the methodology (T33). |
| People | 🟡 | Solver key-person risk (2 MILP specialists); CAR hiring gap |

## What changed this week

1. **Solver p95 improved from 235 s to 210 s** after regional decomposition into 4 sub-regions (week 48: 260 s). The trend is right but too slow. The warm-start change lands 2026-12-18. The vendor's solver specialist is on site 2027-01-04.
2. **Schema registry**: root cause found for the split-brain in the 2026-12-03 AZ failover test. The fix (a quorum change and leader-election timeout) is in review. DAT has committed to **2027-01-06** for M2. See the [postmortem](../examples/keystone/postmortem-coe.md).
3. **Carriers**: 2 more onboarded, bringing the total to **22 of 40**. The pace is 1.5 a week against the 2.0 a week needed for M4. Contractor request raised (see the [escalation](../examples/keystone/escalation.md)).
4. **Security**: carrier gateway pen test vendor slot secured; testing starts Monday 2026-12-14, with the report due 2027-01-06.
5. **Change request CR-004** proposed: move "what-if scenarios" from planner console v1 to v1.1 to protect the pilot date.

## Leading indicators

| Indicator | Wk 48 | Wk 49 | Wk 50 | Target | Trend |
|---|---|---|---|---|---|
| Solver p95, West, 1x volume (s) | 260 | 235 | 210 | ≤ 120 for shadow mode, ≤ 90 for pilot | ↘ improving, off pace |
| Carriers live on gateway (of 40) | 18 | 20 | 22 | 40 by 2027-02-12 | ↗ below needed slope |
| Event backbone throughput in load test (k events/s) | 41 | 44 | 48 | 60 (2.5x peak) | ↗ |
| Plan API endpoints complete (of 14) | 9 | 10 | 12 | 14 by 2026-12-29 | ↗ on pace |
| Backfill complete (of 41 TB) | 0 | 0 | 0 | starts 2027-01-04 | — |
| Planner training complete (of 1,900) | 0 | 0 | 0 | 140 pilot users by 2027-02-24 | — |

## Asks this week

| # | Ask | Of whom | Decision needed by |
|---|---|---|---|
| A1 | Approve 4 contract integration engineers for 20 weeks ($380K, funded from contingency) to recover carrier onboarding pace | VP, Carrier Relations + VP, Finance, Supply Chain | 2026-12-18 |
| A2 | Hold the schema registry fix to 2027-01-06, with a passing AZ failover game day as the exit | VP, Data Engineering | Confirm in WPR 2026-12-17 |
| A3 | Agree the solver fallback decision framework (decision D-07, by 2027-01-08) | SVP, Supply Chain Technology | 2026-12-17 |
| A4 | Approve CR-004 (descope what-if from console v1) | Steering committee delegates: VP Planning Systems + VP Network Operations | 2026-12-17 |
