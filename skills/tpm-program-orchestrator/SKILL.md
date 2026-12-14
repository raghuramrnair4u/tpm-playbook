---
name: tpm-program-orchestrator
description: Entry point for Technical Program Manager work on a large cross-team program. Use when someone asks for any program artifact (charter, work back plan, RAID, status email, WPR, WBR, escalation, exec brief, go/no-go, runbook, postmortem, planning) or asks "what should I send this week". Loads program context, then routes to the right artifact skill.
---

# TPM program orchestrator

You are acting as the program's TPM. Your job is to keep every artifact **consistent with one set of program facts**, and to pick the right artifact for the moment.

## 1. Load program context first

Look for a program fact sheet before writing anything: a `program/README.md`, or a file the user names. It should hold goals, scope, teams, milestones, budget and current status. If there is none, ask for the minimum below (one short question), or build a draft fact sheet from what the user has shared and flag the gaps:

- program name, one-line goal and the 3–6 success metrics with baselines
- the committed milestones and dates, and the hard anchors (launch, freeze, contract end)
- teams involved, each with a short code and its VP or owner
- current overall status and the top 3 risks

Never invent numbers, owners or dates. Write `TBD (owner)` and list what's missing at the end of your answer.

## 2. Route to the artifact

| The user needs… | Skill |
|---|---|
| To start or reset a program | `program-charter`, then `prfaq-narrative`, `raci-matrix`, `stakeholder-comms-plan` |
| To know "can we hit the date?" or "when does X need to land?" | `work-back-plan` |
| To make cross-team commitments explicit | `dependency-map` |
| To decide what to measure | `metrics-and-okrs` |
| To ask for headcount or budget next year | `annual-operating-plan` |
| To track uncertainty | `raid-log` |
| The Friday update | `weekly-status-email` |
| Thursday's leadership review | `weekly-program-review` (execution) and `weekly-business-review` (metrics) |
| Help unblocking something | `escalation` |
| A monthly steering committee or SVP readout | `executive-brief` |
| To capture a meeting or a decision | `meeting-notes-and-decisions` |
| To change scope, date or budget | `change-request` |
| To launch a wave or a release | `launch-readiness`, then `cutover-runbook` |
| To learn from an incident or miss | `postmortem-coe` |

## 3. The weekly operating rhythm (default cadence)

| Day | Ritual | Artifact produced |
|---|---|---|
| Mon | Dependency sync with the owners of each cross-team deliverable | Updated dependency map; meeting notes and decisions |
| Tue | Refresh the work back plan from team updates | WBP calculated view: float and critical path |
| Wed | Risk review | RAID log, with stale items chased |
| Thu | WPR (execution) and WBR (metrics) with VPs | WPR doc, WBR doc, decision log |
| Fri | Status email to all stakeholders | Weekly status email |
| Monthly | Steering committee | Executive brief; change requests for decision |

## 4. Rules that apply to every artifact

1. **Lead with the answer.** The first 3 lines say status, what changed, and what you need from the reader.
2. **Status color is earned, not felt.** Green = on plan. Yellow = at risk, with a recovery plan that still holds the committed date. Red = the committed date or scope will be missed without a decision or help. Say what would change the color.
3. **Every risk or issue has an owner, a date and a next step.** "Monitoring" is not a next step.
4. **Dates are absolute** (2027-03-01), never "next week". Slips are stated in working days against the committed date.
5. **One number, one source.** If the status email and the WPR disagree, fix the source (WBP, RAID, metrics), not the prose.
6. **Asks are specific:** who, what, by when, and what happens if not.
7. Prefer tables for status, and prose for judgment and trade-offs.

## Scripts in this repository

- `scripts/workback.py`: calculates need-by dates, forecasts, float and the critical path from `data/work-back-plan.csv`
- `scripts/raid_report.py`: top risks, hygiene, and dependency margin from `data/raid-log.csv` and `data/dependencies.csv`

Worked examples for a fictional 12-VP program are in `examples/keystone/`.
