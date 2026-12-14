# TPM Playbook

**Every artifact a Technical Program Manager produces, as a Claude skill, a reusable template and a fully worked example, all on one realistic, highly complex program.**

The worked examples follow **Project Keystone**, a fictional supply-chain re-platform with **12 VP-level organizations**, ~180 engineers, a $46M budget, a commercial MILP solver on the critical path, 140 external carriers, and a hard wall at the peak code freeze. Every example (the charter, the work back plan, Friday's status email, the escalation, the go/no-go checklist) draws on **the same program facts and the same calculated schedule**, so you can see how the artifacts connect week to week.

> Keystone, Meridian Commerce, Atlas and every person-role, number and date are fictional. They exist to show the craft, not to describe any real company.

### ▶ Watch the narrated overview (3½ minutes)

[![TPM Playbook: 3-minute overview video](docs/tpm-playbook-overview.jpg)](https://raghuramrnair4u.github.io/#projects)

Plays on [raghuramrnair4u.github.io](https://raghuramrnair4u.github.io/#projects), or download [docs/tpm-playbook-overview.mp4](docs/tpm-playbook-overview.mp4) (9.3 MB). It covers what's inside, how the work back plan works, the weekly rhythm, and how to use the skills with Claude.

---

## The artifacts

| Phase | Artifact | When you need it | Skill | Template | Keystone example |
|---|---|---|---|---|---|
| Start | **Program charter** | Getting a program approved | [skill](skills/program-charter/SKILL.md) | [template](skills/program-charter/template.md) | [example](examples/keystone/program-charter.md) |
| Start | **PR/FAQ (working backwards)** | Aligning leaders on the outcome | [skill](skills/prfaq-narrative/SKILL.md) | [template](skills/prfaq-narrative/template.md) | [example](examples/keystone/prfaq-narrative.md) |
| Plan | **Work back plan (WBP)** ⭐ | "Can we hit the date?" and "when must X land?" | [skill](skills/work-back-plan/SKILL.md) | [template](skills/work-back-plan/template.md) | [narrative](examples/keystone/work-back-plan.md) · [calculated](examples/keystone/work-back-plan-calculated.md) |
| Plan | **RACI matrix** | Ownership and decision rights | [skill](skills/raci-matrix/SKILL.md) | [template](skills/raci-matrix/template.md) | [example](examples/keystone/raci-matrix.md) |
| Plan | **Dependency map** | Cross-team contracts with need-by dates | [skill](skills/dependency-map/SKILL.md) | [template](skills/dependency-map/template.md) | [example](examples/keystone/dependency-map.md) |
| Plan | **Metrics and OKRs** | Defining success and the metric tree | [skill](skills/metrics-and-okrs/SKILL.md) | [template](skills/metrics-and-okrs/template.md) | [example](examples/keystone/metrics-and-okrs.md) |
| Plan | **Stakeholder and comms plan** | Who hears what, when | [skill](skills/stakeholder-comms-plan/SKILL.md) | [template](skills/stakeholder-comms-plan/template.md) | [example](examples/keystone/stakeholder-comms-plan.md) |
| Plan | **Annual operating plan** | Headcount and budget asks with funding tiers | [skill](skills/annual-operating-plan/SKILL.md) | [template](skills/annual-operating-plan/template.md) | [example](examples/keystone/annual-operating-plan.md) |
| Run | **RAID log** | Risks, assumptions, issues, dependencies | [skill](skills/raid-log/SKILL.md) | [template](skills/raid-log/template.md) | [log](examples/keystone/raid-log.md) · [generated report](examples/keystone/raid-report-week50.md) |
| Run | **Weekly status email** | Friday update to 300 stakeholders | [skill](skills/weekly-status-email/SKILL.md) | [template](skills/weekly-status-email/template.md) | [example](examples/keystone/weekly-status-email.md) |
| Run | **Weekly Program Review (WPR)** | VP execution review with decisions | [skill](skills/weekly-program-review/SKILL.md) | [template](skills/weekly-program-review/template.md) | [example](examples/keystone/weekly-program-review.md) |
| Run | **Weekly Business Review (WBR)** | "Are the numbers moving?" | [skill](skills/weekly-business-review/SKILL.md) | [template](skills/weekly-business-review/template.md) | [example](examples/keystone/weekly-business-review.md) |
| Run | **Escalation** | A decision is needed from above | [skill](skills/escalation/SKILL.md) | [template](skills/escalation/template.md) | [example](examples/keystone/escalation.md) |
| Run | **Executive brief** | Monthly steering committee | [skill](skills/executive-brief/SKILL.md) | [template](skills/executive-brief/template.md) | [example](examples/keystone/executive-brief.md) |
| Run | **Meeting notes and decision log** | After every meeting; "why did we decide that?" | [skill](skills/meeting-notes-and-decisions/SKILL.md) | [template](skills/meeting-notes-and-decisions/template.md) | [example](examples/keystone/meeting-notes-and-decisions.md) |
| Run | **Change request** | Changing committed scope, date or budget | [skill](skills/change-request/SKILL.md) | [template](skills/change-request/template.md) | [example](examples/keystone/change-request.md) |
| Launch | **Launch readiness (go/no-go)** | 2–6 weeks before any launch | [skill](skills/launch-readiness/SKILL.md) | [template](skills/launch-readiness/template.md) | [example](examples/keystone/launch-readiness.md) |
| Launch | **Cutover runbook** | Minute-by-minute launch execution and rollback | [skill](skills/cutover-runbook/SKILL.md) | [template](skills/cutover-runbook/template.md) | [example](examples/keystone/cutover-runbook.md) |
| Learn | **Postmortem (COE)** | After an incident, rollback or miss | [skill](skills/postmortem-coe/SKILL.md) | [template](skills/postmortem-coe/template.md) | [example](examples/keystone/postmortem-coe.md) |
| All | **Program orchestrator** | Entry point: loads context, routes, enforces consistency | [skill](skills/tpm-program-orchestrator/SKILL.md) | — | — |

## The example program in 60 seconds

| | |
|---|---|
| **Goal** | Replace a nightly-batch planning system with an event-driven platform that re-plans the middle-mile network in ≤ 15 minutes |
| **Scale** | 38 fulfillment centers · 12 sort centers · ~9,200 lanes · 140 carriers · 1,900 planners · 3.8M packages a day |
| **Teams** | 12 VP orgs: Planning Systems, Forecasting & ML, Transportation Tech, Carrier Relations, Fulfillment Tech, Sort Center Ops, Customer Promise, Data Platform, Cloud Infra & SRE, Security, Finance, Network Ops |
| **Hard problems** | MILP solver latency at network scale · exactly-once events · strangler migration with parity gates · carrier EDI-to-API · 41 TB backfill · peak freeze |
| **Status (week 50)** | 🟡 GA 2027-09-15 holds with 8 working days of float; the pilot holds with **0 days** of margin; the solver is the critical path |

Start with the [program fact sheet](program/README.md), then the [teams](program/teams.md), [architecture](program/architecture.md), [technical challenges](program/technical-challenges.md) and [week-50 status snapshot](program/status-snapshot.md).

## The TPM operating rhythm

| Day | Ritual | Artifact |
|---|---|---|
| Monday | Dependency sync | Dependency map, meeting notes |
| Tuesday | Re-run the work back plan | WBP calculated view |
| Wednesday | Risk review | RAID log and health report |
| Thursday | WPR + WBR | WPR doc, WBR doc, decision log |
| Friday | Status email | Weekly status email |
| Monthly | Steering committee | Executive brief, change requests |

## Scripts (Python 3, standard library only)

```bash
# Work back plan: need-by dates (backward from anchors), forecast (forward from today), float, critical path, Gantt
python3 scripts/workback.py data/work-back-plan.csv --holidays data/holidays.csv \
  --status-date 2026-12-14 --gantt --out examples/keystone/work-back-plan-calculated.md

# Need-by dates that protect committed milestones (what you hold other teams to)
python3 scripts/workback.py data/work-back-plan.csv --holidays data/holidays.csv --status-date 2026-12-14 \
  --protect T22=2027-02-26 --protect T24,T14,T18,T20,T07,T32=2027-04-23

# RAID health and dependency margin
python3 scripts/raid_report.py data/raid-log.csv --dependencies data/dependencies.csv \
  --holidays data/holidays.csv --status-date 2026-12-11

# Zip each skill for upload
python3 scripts/package_skills.py
```

## Using the skills with Claude

Each folder in `skills/` is a self-contained skill: a `SKILL.md` (instructions, with a name and description in the front matter) plus a `template.md`.

- **Claude Code:** copy the folders into `~/.claude/skills/` (all projects) or `.claude/skills/` in a project. Then ask, for example, *"write this week's status email from these notes"*, or *"build a work back plan for a launch on 2027-06-30"*.
- **Claude apps that support custom skills:** run `python3 scripts/package_skills.py` and upload the zips from `dist/`.
- **Without skills:** each `SKILL.md` also works as a checklist for doing the artifact by hand.

Start with **`tpm-program-orchestrator`**. It asks for (or reads) your program fact sheet first, so every artifact uses the same facts.

## Repository layout

```
program/            The fictional program: fact sheet, teams, architecture, challenges, week-50 snapshot
skills/<artifact>/  SKILL.md + template.md for each TPM artifact (20 skills)
examples/keystone/  Each artifact filled in for Keystone (all consistent with program/ and data/)
data/               Work back plan, RAID log, dependencies and holidays as CSV
docs/               Overview video and poster; docs/video-src/ rebuilds the video
scripts/            workback.py · raid_report.py · package_skills.py
```

## About

Built by **Raghuram Nair**, Senior Technical Program Manager, from 17 years of running cross-functional supply-chain, pricing, GenAI and data-platform programs. Portfolio: [raghuramrnair4u.github.io](https://raghuramrnair4u.github.io).

Licensed under the [MIT License](LICENSE).
