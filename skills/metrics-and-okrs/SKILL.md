---
name: metrics-and-okrs
description: Define a program's metric tree (output metrics, controllable input metrics, guardrails and leading program-health indicators) plus quarterly OKRs, with definitions, owners, baselines and data sources. Use when setting success criteria, preparing a WBR, or when teams argue about whether the program is working.
---

# Metrics and OKRs

Programs fail quietly when they measure activity ("launched X") instead of outcomes, or outcomes they can't influence this quarter. Build a **metric tree**: the outputs the business cares about, the inputs the teams control, the guardrails that must not get worse, and the leading indicators that predict delivery.

## Gather first

- Charter goals and baselines
- The data source, refresh cadence and owner for each candidate metric
- Known seasonality (peak periods distort baselines)

## Build it

1. **Output metrics (3–6):** the business results. They lag, and you report them, not drive them weekly.
2. **Input metrics:** what teams control and what moves the outputs (e.g. share of tenders sent within 5 minutes).
3. **Guardrails:** what must not get worse (e.g. on-time departures, planner overtime).
4. **Program-health indicators:** leading signals of delivery (solver p95, carriers onboarded, training completion).
5. **Write a definition for every metric:** formula, inclusions and exclusions, source, refresh cadence, owner, baseline window and target.
6. **OKRs per quarter:** 2–4 objectives, each with 2–4 key results that are measurable and dated. Score them 0–1.0 at quarter end.

## Quality bar

- [ ] Every output metric has at least one input metric a team owns
- [ ] Every metric has a written definition and a single owner
- [ ] Baselines avoid seasonal distortion (or state the adjustment)
- [ ] Guardrails exist for the obvious failure mode
- [ ] Key results are outcomes or measurable deliverables with dates, not tasks

## Pitfalls

- Too many metrics. If it doesn't change a decision, drop it.
- Vanity inputs (number of meetings, tickets closed)
- Changing a definition mid-program without re-baselining

## Files

- `template.md`
- Worked example: `examples/keystone/metrics-and-okrs.md`
