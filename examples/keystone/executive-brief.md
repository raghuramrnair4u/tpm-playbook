# Project Keystone: steering committee brief, December 2026

*Pre-read for the steering committee on 2026-12-15. Audience: SVP Supply Chain Technology, SVP Fulfillment & Transportation Operations, and the 12 VPs.*

## Bottom line

Keystone is **Yellow**. **GA on 2027-09-15 and the $83M savings case hold**, with 8 working days of schedule buffer and spend 2.4% over budget (inside contingency). The one thing that matters: **the planning engine isn't fast enough yet**. It's improving weekly, but it's now the critical path to the 2027-03-01 pilot, with no margin. We ask the committee to **endorse a pre-agreed fallback** so we never have to choose between the pilot date and plan quality in a hurry.

## Commitments scorecard

| Commitment | Committed | Forecast | Status |
|---|---|---|---|
| **Date:** network-wide GA | 2027-09-15 | Ready 2027-09-02 (8 wd buffer) | 🟡 |
| **Date:** Wave 0 pilot | 2027-03-01 | 2027-03-01, no margin | 🟡 |
| **Scope:** 38 FCs, 12 SCs, 140 carriers, Atlas retired by 2028-01-31 | As chartered | As chartered; minor console feature moved to v1.1 (pending) | 🟢 |
| **Budget** | $46.0M | $47.1M (+$1.1M, inside the $1.5M contingency) | 🟢 |
| **Benefits** | ~$83M a year; cancellations 7.8% → 4.5% | Unchanged; methodology being re-baselined by Finance (sign-off 2027-01-29) | 🟢 |

## Since the November steering committee

- **Carrier gateway** carries 31% of volume for 22 carriers. Early data: those carriers cancel **6.1%** of loads vs **9.6%** on the old EDI batches. Finance is validating this; if it holds, it's independent evidence for the savings case.
- **Planning-engine speed** improved from 312 s to 210 s per regional re-plan (target: 90 s).
- **The real-time data backbone** passed load tests at 48k events/s (target 60k). A resilience test found a failover defect **before** anything depended on it. Fix due 2027-01-06.
- **2027 plan** submitted: $32.1M; in-year savings about $33M; ramp-down to 48 sustaining engineers by Q4.

## Risks that could move a commitment

| Risk | Commitment at risk | Fallback | We'll know by |
|---|---|---|---|
| Planning engine stays above 120 s | Pilot date, then GA | **Hybrid engine:** full optimization for the 1,500 lanes carrying ~85% of volume, a fast heuristic for the rest. Prototype runs at ~70 s; estimated cost is 6–8% of savings on the long-tail lanes only. | 2027-01-22 |
| Carrier onboarding capacity | Wave 2 (June) | 4 contract engineers ($380K, decision by 2026-12-18) | 2027-01-31 (pace check) |
| Late waves squeezed by the peak freeze | GA; Atlas runs through another peak ($0.9M extension) | Hold the 8-day buffer; the Northeast (last wave) trains in July; Atlas stays a warm fallback through peak | Every WPR (trigger: buffer below 5 days) |

## Decisions requested

| # | Decision | Options | Recommendation | If no decision |
|---|---|---|---|---|
| 1 | Endorse the **engine fallback rule**: if speed is above 120 s on 2027-01-22, switch to the hybrid engine for the pilot | (a) endorse the rule; (b) decide on 2027-01-22 with the data; (c) protect quality, let the pilot move | **(a)**: a pre-agreed rule removes the temptation to slip quietly. The hybrid can be switched off per region later. | The decision lands in late January under pressure, with less time to build the hybrid |
| 2 | Note the **$1.1M budget variance** (solver licenses $0.6M, carrier contractors $0.4M, cloud $0.1M) inside contingency | Note / object | **Note.** Contingency falls from $1.5M to $0.4M after both items. | — |

## Appendix

```mermaid
gantt
  dateFormat YYYY-MM-DD
  axisFormat %b %y
  title Keystone milestones (forecast)
  section Build
  Data backbone (M2)          :active, 2026-09-28, 2027-01-06
  Planning engine v1          :crit, 2026-10-01, 2027-02-09
  Shadow mode West (M3)       :crit, 2027-02-10, 2027-02-24
  Carrier onboarding (M4)     :2026-08-31, 2027-03-05
  section Rollout
  Pilot (M5)                  :milestone, crit, 2027-03-01, 0d
  Parity exit (M6)            :2027-03-15, 2027-04-09
  Wave 1 West                 :2027-04-26, 2027-05-28
  Wave 2 Central              :2027-06-01, 2027-07-07
  Wave 3 Southeast            :2027-07-08, 2027-08-11
  Wave 4 Northeast            :2027-08-12, 2027-09-01
  GA (M11)                    :milestone, 2027-09-15, 0d
  section Peak
  Peak readiness (M12)        :milestone, 2027-10-01, 0d
  Code freeze                 :2027-10-15, 2028-01-05
  Atlas decommission (M13)    :2028-01-06, 2028-01-26
```

Links: [WPR](weekly-program-review.md) · [Work back plan](work-back-plan.md) · [RAID](raid-log.md) · [2027 plan](annual-operating-plan.md)
