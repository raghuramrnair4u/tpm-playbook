---
name: escalation
description: Write a crisp escalation to a VP or exec when something is blocked or a commitment will be missed, covering the problem, impact in dates and dollars, what's been tried, options with trade-offs, a recommendation, and the specific decision needed by when. Use when a risk trigger fires, a dependency goes red, or teams can't resolve a conflict themselves.
---

# Escalation

An escalation is a **request for a decision**, not a complaint. Done well, it's the fastest way to unblock. Done badly, it burns trust. Escalate early (within 48 hours of knowing), escalate to the lowest level that can decide, and **tell the people involved before you escalate past them**.

## Gather first

- The facts: what is blocked, since when, and the evidence
- Impact on the anchor and milestones (from the WBP), on cost, and on customers
- What has already been tried, and by whom
- 2–4 real options, each with cost, impact and risk
- Who can decide, and by when the decision stops being useful

## Build it (see `template.md`)

1. **Subject:** `[Decision needed by {date}] {Program}: {the decision}`
2. **Bottom line (2 sentences):** the decision you need, your recommendation, and the deadline.
3. **Situation:** what happened, with numbers. No adjectives, no blame.
4. **Impact:** dates (in working days vs committed), dollars, customers. Use the WBP.
5. **What we've tried.**
6. **Options table:** option · cost · schedule effect · risk. Always include "do nothing".
7. **Recommendation and why.**
8. **The ask:** decider · decision · date · what happens at the deadline if there's no decision.
9. **Already aligned with:** who has seen it (the owners, their managers).

## Rules

- One escalation, one decision. Split multiple asks.
- Never surprise the owner's VP; give them the chance to fix it first (unless it's a Sev-1).
- Make it forwardable: it must stand alone for someone two levels up.
- Close the loop. Record the decision in the decision log and announce it in the status email.

## Quality bar

- [ ] The decision and deadline are in the subject line
- [ ] The impact is quantified (wd, $, customers)
- [ ] It includes do nothing, and at least one more real option
- [ ] Neutral tone; facts, not blame
- [ ] It lists who was already consulted

## Files

- `template.md`
- Worked example: `examples/keystone/escalation.md`
