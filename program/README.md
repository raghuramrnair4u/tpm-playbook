# Project Keystone: program fact sheet

> **Fictional program.** Meridian Commerce, Project Keystone, Atlas and every team, number and date here are invented to show how TPM artifacts fit together on a realistic, highly complex program. Any resemblance to a real company or system is coincidental.

This page is the **single source of truth** for every worked example in `examples/keystone/`. If an example disagrees with this page, this page wins.

## One-line summary

Replace **Atlas**, Meridian Commerce's 2011 nightly-batch network planning engine, with **Keystone**, an event-driven planning platform that re-plans the middle-mile network in minutes. Cutover runs region by region across 38 fulfillment centers, 12 sort centers and 140 carriers, finishing before the 2027 peak code freeze.

## Why now

| Problem today (Atlas) | Effect |
|---|---|
| One nightly plan (01:00 batch, ~5 hour run) | The plan is stale by mid-morning. Carrier capacity released after 10:00 can't be used. |
| Planners patch the plan in spreadsheets | ~3,400 manual overrides a day, inconsistent decisions, no audit trail |
| Carriers get tenders in 4-hour EDI batches | Late tenders and late cancellations. 7.8% of accepted tenders are later cancelled. |
| Delivery promise uses a weekly static lane-ETA table | Promise accuracy is 91.2%. Customers see dates the network can't hit. |
| Oracle RAC and hardware reach end of support | The license renewal on 2028-01-31 costs $3.1M a year. The hardware is out of vendor support. |

## Goals and success metrics

Measured at GA + 90 days (2027-12-15) against the trailing-13-week baseline before Wave 0.

| Metric | Baseline | Target | Owner of the number |
|---|---|---|---|
| Middle-mile cost per package | $1.42 | $1.36 (about $83M annualized at 3.8M packages a day) | Finance (FIN) |
| Carrier cancellation rate (accepted tenders later cancelled) | 7.8% | 4.5% or lower | Carrier Relations (CAR) |
| Delivery promise accuracy | 91.2% | 95.5% or higher | Customer Promise (CPX) |
| End-to-end re-plan latency | 24 hours (nightly) | 15 minutes or less; solver p95 of 90 seconds or less per region | Planning Systems (PLN) |
| Manual planner overrides | 3,400 a day | Under 800 a day | Network Operations (NOC) |
| Atlas decommissioned | Running | Retired by 2028-01-31 (avoids the $3.1M renewal) | Planning Systems (PLN) |

## Scope

**In scope:** the middle-mile network plan (FC → sort center → carrier linehaul) for 38 fulfillment centers (FCs), 12 sort centers (SCs), about 9,200 lanes and 140 middle-mile carriers. The top 40 carriers carry 82% of volume. Also in scope: the planner tooling, SOPs and training for about 1,900 planners, dispatchers and network operations center (NOC) staff.

**Out of scope:** last-mile routing, inbound vendor freight, international lanes, and the carrier rate-negotiation process (Keystone consumes rates; it does not set them).

**Volume:** 3.8M packages a day on average, with an 8.9M peak day. Peak readiness is certified at 2.5x average volume.

## Sponsors and governance

| Role | Who |
|---|---|
| Executive sponsor | SVP, Supply Chain Technology |
| Business sponsor | SVP, Fulfillment & Transportation Operations |
| Program owner | Principal TPM, Keystone (the author of these artifacts) |
| Steering committee | Both SVPs plus the 12 VPs in [teams.md](teams.md). Meets monthly. |
| Program review | Weekly Program Review (WPR), Thursdays. VPs or their delegates. |
| Working cadence | Monday dependency sync, Wednesday risk review, Friday status email |

## Budget and people

| Line | 2026–2027 budget |
|---|---|
| Engineering (loaded) | $31.0M |
| Cloud infrastructure | $7.0M |
| Solver licenses (commercial MILP) | $2.6M |
| Carrier onboarding incentives | $2.4M |
| Training and change management | $1.5M |
| Contingency | $1.5M |
| **Total** | **$46.0M** |

About 182 engineers across 9 engineering orgs, plus about 40 operations, finance and program staff. The core Keystone platform team (PLN) has 64 engineers.

## Milestones (committed baseline)

| ID | Milestone | Committed date | Status, week 50 |
|---|---|---|---|
| M0 | Charter approved | 2026-07-15 | Done |
| M1 | Architecture and design review approved | 2026-09-30 | Done 2026-10-07 (5 working days late) |
| M2 | Event backbone and schema registry in production | 2026-12-18 | At risk: forecast 2027-01-06 (+10 wd) |
| M3 | Solver shadow mode in West | 2027-01-29 | At risk: forecast 2027-02-24 (+17 wd) |
| M4 | Top 40 carriers live on the carrier gateway | 2027-02-12 | At risk: forecast 2027-03-05 (+14 wd) |
| M5 | Wave 0 pilot go-live (FC-W03 + SC-W01) | 2027-03-01 | Holding, 0 days of margin |
| M6 | Parity exit (4 consecutive weeks within thresholds) | 2027-04-09 | On track |
| M7 | Wave 1 West cutover starts (10 FCs, 3 SCs) | 2027-04-26 | On track |
| M8 | Wave 2 Central cutover starts (11 FCs, 3 SCs) | 2027-06-01 | On track |
| M9 | Wave 3 Southeast cutover starts (9 FCs, 3 SCs) | 2027-07-08 | On track |
| M10 | Wave 4 Northeast cutover starts (8 FCs, 3 SCs) | 2027-08-12 | On track |
| M11 | **Network-wide GA, Atlas set read-only** | **2027-09-15** | Forecast ready 2027-09-02 (8 wd float) |
| M12 | Peak readiness certified (2.5x load test, game days) | 2027-10-01 | On track (21 wd float) |
| — | Peak code freeze | 2027-10-15 → 2028-01-05 | Fixed |
| M13 | Atlas decommissioned | 2028-01-31 | Thin: 3 wd float inside a fixed window |

Dates and float come from `scripts/workback.py` run on `data/work-back-plan.csv`. See [the calculated work back plan](../examples/keystone/work-back-plan-calculated.md).

## Read next

- [teams.md](teams.md): the 12 VP-level organizations and what Keystone needs from each
- [architecture.md](architecture.md): Atlas today and Keystone target state
- [technical-challenges.md](technical-challenges.md): the eight hard problems
- [status-snapshot.md](status-snapshot.md): where the program stands in week 50 (as of 2026-12-11)
