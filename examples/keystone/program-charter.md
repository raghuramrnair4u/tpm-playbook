# Program charter: Project Keystone (network planning re-platform)

**Version:** 1.2 · **Status:** Approved 2026-07-15 by the steering committee (v1.2 re-baselined milestones M7–M11 on 2026-10-07 after the architecture review) · **Executive sponsor:** SVP, Supply Chain Technology · **Business sponsor:** SVP, Fulfillment & Transportation Operations · **Program owner:** Principal TPM, Keystone

## 1. Problem and why now

Meridian Commerce plans its middle-mile network once a night, in Atlas, a 2011 Oracle batch system. By mid-morning the plan is stale: carrier capacity released after 10:00 goes unused, planners make about 3,400 manual overrides a day, 7.8% of accepted tenders are later cancelled, and delivery promises are only 91.2% accurate. **Why now:** the Atlas Oracle license and hardware reach end of support on 2028-01-31 (a $3.1M a year renewal), and the 2027 peak is the last one Atlas can safely carry.

## 2. Goals and success metrics

Measured at GA + 90 days (2027-12-15) against the trailing 13 weeks before Wave 0.

| Metric | Baseline | Target | Number owner |
|---|---|---|---|
| Middle-mile cost per package | $1.42 | $1.36 (about $83M annualized) | FIN |
| Carrier cancellation rate | 7.8% | 4.5% or lower | CAR |
| Delivery promise accuracy | 91.2% | 95.5% or higher | CPX |
| End-to-end re-plan latency | 24 h | 15 min or less (solver p95 ≤ 90 s per region) | PLN |
| Manual planner overrides | 3,400 a day | Under 800 a day | NOC |
| Atlas retired | — | By 2028-01-31 | PLN |

## 3. Scope

**In scope:** the middle-mile plan for 38 FCs, 12 sort centers, ~9,200 lanes and 140 carriers; carrier gateway (API + EDI bridge); Plan API consumers (TMS tendering, delivery promise); planner console; SOPs and training for 1,900 users; Atlas decommission.

**Out of scope:** last-mile routing; inbound vendor freight; international lanes; carrier rate negotiation; replacing the TMS itself; changes to FC labor planning.

## 4. Approach

Build Keystone alongside Atlas (strangler pattern). Prove it in **shadow mode**, comparing plans daily. Then run a **one-site pilot** and require **4 weeks of objective parity** before cutting over **region by region**, with exactly one plan writer per region. Atlas stays read-only as a warm fallback through the 2027 peak, then is retired in January 2028.

## 5. Milestones and exit criteria

| ID | Milestone | Date | Exit criterion |
|---|---|---|---|
| M1 | Architecture approved | 2026-09-30 | Design review sign-off by all 9 engineering VPs |
| M2 | Event backbone + schema registry in production | 2026-12-18 | 3-region clusters; passing AZ failover game day |
| M3 | Solver shadow mode, West | 2027-01-29 | Daily West plans produced, p95 ≤ 120 s |
| M4 | Top 40 carriers on gateway | 2027-02-12 | 40 carriers tendering via API or EDI bridge in production |
| M5 | Wave 0 pilot go-live | 2027-03-01 | Go/no-go passed (see the launch readiness checklist) |
| M6 | Parity exit | 2027-04-09 | Lane volume ±2% on 99.5% of lanes, cost ±1%, 4 consecutive weeks |
| M7–M10 | Waves 1–4 start | 2027-04-26 · 06-01 · 07-08 · 08-12 | Wave go/no-go passed; previous wave out of hypercare |
| M11 | Network-wide GA | 2027-09-15 | All 38 FCs and 12 SCs planned by Keystone; Atlas read-only |
| M12 | Peak readiness | 2027-10-01 | 2.5x load test and 3 game days passed |
| M13 | Atlas decommissioned | 2028-01-31 | Oracle and hardware retired; data archived |

## 6. Teams and owners

See [program/teams.md](../../program/teams.md) for all 12 organizations. Each named its single-threaded owner at kickoff on 2026-07-20. Commitments are tracked in the [dependency map](dependency-map.md).

## 7. Governance

| Forum | Cadence | Members | Decides |
|---|---|---|---|
| Steering committee | Monthly | 2 SVPs + 12 VPs | Scope, dates and budget beyond change-control limits; go/no-go for GA |
| Weekly Program Review (WPR) | Thursdays | VPs or delegates, single-threaded owners | Cross-team trade-offs; wave go/no-go |
| Dependency sync | Mondays | Single-threaded owners | Commitment changes inside float |
| Risk review | Wednesdays | TPM + engineering leads | RAID updates and owners |

**Change control:** steering approval is needed for any committed milestone moving more than 5 working days, any budget change over 2% ($0.9M), or any change to the scope lines above. The VP owners may approve smaller changes in the WPR, recorded as a change request.
**Escalation path:** owner → TPM (same day) → owning VP (48 h) → steering committee chairs (next steering, or ad hoc within 5 days).

## 8. Budget and headcount

$46.0M through 2027: engineering $31.0M, cloud $7.0M, solver licenses $2.6M, carrier incentives $2.4M, training and change management $1.5M, contingency $1.5M. About 182 engineers across 9 orgs; PLN core team of 64.

## 9. Top risks (at approval)

| Risk | Impact | Mitigation | Owner |
|---|---|---|---|
| Solver can't meet latency at scale | Pilot and GA slip | Regional decomposition; vendor engagement; hybrid fallback | PLN |
| Carrier onboarding pace | Can't retire the batch tender flow | EDI bridge; incentives; prioritize by volume | CAR |
| Plan quality not trusted by operations | Adoption fails; overrides stay high | Objective parity exit; planner champions | PLN + NOC |
| Peak freeze compresses late waves | GA inside freeze, or Atlas through a second peak | Northeast last but with fixed float; Atlas warm fallback | TPM |
| Decommission slips past the Oracle renewal | $3.1M cost | Decom runbook early; extension quote as fallback | PLN |

## 10. Decisions requested (all approved 2026-07-15)

1. Approve the $46.0M budget and the 182-engineer allocation. **Approved.**
2. Approve region-by-region cutover with Atlas read-only through peak 2027 (D-01, D-06). **Approved.**
3. Delegate change control below 5 wd and 2% to the WPR. **Approved.**
