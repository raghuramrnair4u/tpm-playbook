---
name: weekly-business-review
description: Prepare a Weekly Business Review (WBR) that inspects a program's business metrics (outputs, inputs, guardrails) week over week, against plan and against last year, and explains every material variance. Use for the weekly metrics review, when launching a program's metrics into a business review, or when someone asks "are the numbers moving?".
---

# Weekly Business Review (WBR)

The WPR asks "are we executing?". The WBR asks "**is it working?**". It's a metrics-first deck or doc, read with discipline: every material variance gets an explanation, and an owner if it needs action.

## Gather first

- The metric definitions (from `metrics-and-okrs`)
- This week, last week, a 6-week trend, plan or target, and last year's same week
- Known events: holidays, peak, outages, launches, waves
- Anomaly explanations from the metric owners, **before** the meeting

## Build it (see `template.md`)

1. **Callouts at the top (3–5):** the variances that matter, each with a cause and an action.
2. **Output metrics table:** week, WoW, vs plan, YoY, and a 6-week trend.
3. **Input metrics:** the controllable drivers. This is where actions come from.
4. **Guardrails:** confirm nothing is getting worse.
5. **Segment view:** by region or wave (cutover regions vs not yet migrated), so the program's effect is separated from seasonality.
6. **Anomalies:** metric, size, cause (or "unknown, investigating, owner, date").

## Rules

- Variance thresholds are agreed upfront (e.g. ±0.5 pts or ±5%). Anything outside them needs an explanation.
- "Seasonality" isn't an explanation unless you compare against last year's same week.
- Don't celebrate inputs while outputs are flat. Say so.
- Before launch, use the WBR to lock baselines and practice the definitions, so the first post-launch week isn't a debate.

## Quality bar

- [ ] Every number has a definition, source and owner
- [ ] Every out-of-threshold variance has a cause or a named investigation
- [ ] Migrated vs non-migrated segments are shown once launches begin
- [ ] Callouts lead to actions with owners and dates

## Files

- `template.md`
- Worked example: `examples/keystone/weekly-business-review.md`
