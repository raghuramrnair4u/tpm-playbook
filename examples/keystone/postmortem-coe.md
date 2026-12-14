# Postmortem: schema registry split-brain during the AZ failover game day

**Date of event:** 2026-12-03 · **Severity:** Sev-2 (pre-production; no customer impact) · **Author:** Keystone TPM, with the DAT Streaming Platform team · **Status:** Published 2026-12-11; review in the WPR on 2026-12-17

## Summary

During the planned availability-zone (AZ) failover game day for the new event backbone, the schema registry elected **two leaders** (a split-brain) when the zone came back. For just over 2 hours (10:31–12:41), producers in different zones registered conflicting schema versions. Lakehouse ingestion stopped for nearly 3 hours (10:47–13:35), because consumers rejected the messages they couldn't deserialize. **No customer or carrier impact**: no production consumer depended on the backbone yet. The root cause was a quorum setting copied from a single-zone test template, combined with a leader-election timeout shorter than the cross-zone network recovery time. The fix and a repeat game day are required before milestone M2.

## Impact

| Dimension | Impact |
|---|---|
| Customers / partners | None (pre-production) |
| Financial | About 40 engineer-hours of investigation and recovery |
| Schedule | M2 moved 2026-12-18 → 2027-01-06 (+10 wd). Margin from schema registry to the pilot fell to 3 wd. GA float unchanged (8 wd). |
| Data | 1.9M test events quarantined; replayed after recovery; zero loss (verified by count reconciliation) |

## Timeline (PT)

| Time | Event |
|---|---|
| 10:00 | Game day starts; zone us-west-a isolated as planned |
| 10:02 | Registry fails over to a leader in us-west-b, as expected ✅ |
| 10:31 | Zone us-west-a network restored |
| 10:31:40 | The us-west-a registry node's election timeout (30 s) expires before it sees the us-west-b leader; it elects itself leader. **Split-brain begins.** |
| 10:33 | Producers in us-west-a register schema v14 of `carrier.capacity.released`; us-west-b registers a different v14 |
| 10:47 | Lakehouse consumers start failing deserialization; consumer lag alert fires (**16 min to detect**) |
| 11:05 | DAT on-call joins; suspects the consumers, not the registry |
| 12:20 | Two leaders identified from the registry metrics |
| 12:41 | us-west-a node fenced; single leader restored |
| 13:35 | Conflicting v14 schemas reconciled; consumers restarted; lag cleared |
| 13:37 | Game day halted; event declared Sev-2 by the TPM |

## Root cause: 5 whys

1. **Why did consumers fail?** They received messages encoded with two different schemas that shared a version number.
2. **Why were there two schemas with the same version?** Two registry nodes were leader at the same time and both accepted registrations.
3. **Why were there two leaders?** The returning node's leader-election timeout (30 s) was shorter than the cross-zone network recovery (~70 s), and the quorum was set to **1**, so a single node could elect itself.
4. **Why was quorum set to 1?** The production configuration was cloned from the single-zone integration-test template, where quorum = 1 is correct.
5. **Why didn't review catch it?** The infrastructure-as-code review checklist has no multi-zone settings check, and there was no automated policy for quorum in multi-zone deployments.

**Root cause (mechanism):** production configurations can inherit single-zone defaults with no automated guard, and the election timeout wasn't derived from measured cross-zone recovery times.

## What went well

- The failure was found **in a planned game day, before any consumer depended on the backbone**. This is exactly why the M2 exit criterion included a failover test.
- The quarantine and replay design lost zero events.
- The TPM declared a Sev-2 and opened this postmortem the same day, so the schedule impact was in the WPR within 48 hours.

## Lessons learned

- Resilience tests belong in milestone exit criteria. Keep them there for M12 (peak readiness).
- Our detection looked at the symptom (consumer lag), not the cause (leader count). It took 1 h 33 min to find the cause.

## Corrective actions

| # | Action | Type | Owner | Due | Ticket |
|---|---|---|---|---|---|
| 1 | Set registry quorum to a majority (3 of 5 nodes across 3 zones); election timeout 120 s, based on measured recovery | Prevent | DAT | 2026-12-22 | DAT-4412 |
| 2 | Policy-as-code check: block multi-zone deployments with quorum < majority | Prevent | INF | 2027-01-08 | INF-2290 |
| 3 | Alert on **leader count ≠ 1** for the registry (page within 1 minute) | Detect | DAT | 2026-12-18 | DAT-4413 |
| 4 | Registry runbook: split-brain diagnosis and fencing steps | Mitigate | DAT | 2026-12-22 | DAT-4414 |
| 5 | Add multi-zone settings to the infrastructure-as-code review checklist | Process | INF | 2026-12-18 | INF-2291 |
| 6 | Repeat the AZ failover game day as the M2 exit criterion | Process | DAT + TPM | 2027-01-05 | KEY-118 |
| 7 | Audit the other Keystone stateful services (plan state store, solver pool) for inherited single-zone defaults | Prevent | PLN + INF | 2027-01-15 | KEY-119 |

## Program impact

- **WBP:** T02 forecast 2026-12-18 → 2027-01-06 (+10 wd vs baseline); pilot margin on this chain is 3 wd.
- **RAID:** issue I-01 opened; R-03 (event correctness) reviewed, no change.
- **Dependencies:** DEP-01's exit criterion now explicitly includes the passing game day.
