---
name: postmortem-coe
description: Write a blameless postmortem, also called a correction of errors (COE), for an incident, failed test, missed milestone or launch problem, covering summary, impact, timeline, root cause via 5 whys, what went well, lessons, and corrective actions with owners and dates. Use after any Sev-1/Sev-2, rollback, failed game day, or a significant program miss.
---

# Postmortem / correction of errors (COE)

The goal is to **prevent recurrence**, not to assign blame. A good COE finds the mechanism that let the problem happen and fixes that mechanism. On programs, run COEs for missed milestones and process failures too, not only outages.

## Gather first

- A timestamped timeline (chat, bridge log, alerts, deploy history)
- Impact data: duration, customers or partners affected, dollars, schedule
- The people involved (for facts, not fault)
- Related prior incidents

## Build it (see `template.md`)

1. **Summary (3–5 sentences):** what happened, impact, root cause, and the key fix.
2. **Impact:** quantified. Customer, partner, financial, schedule (in working days against milestones).
3. **Timeline:** UTC or a single stated time zone, from first trigger to resolution, including detection and escalation times.
4. **Root cause: 5 whys.** Keep asking why until you reach a **mechanism** (a missing test, an unsafe default, a process gap). "Human error" is never a root cause; ask why the system allowed it.
5. **What went well:** keep it, it's evidence for what to repeat.
6. **Lessons learned.**
7. **Corrective actions:** each with a type (prevent / detect / mitigate / process), owner, due date and tracking ticket. Prioritize mechanisms over training or "be careful".
8. **Program impact:** WBP, RAID and dependency changes.

## Rules

- Blameless language: roles, not names; "the configuration allowed", not "X forgot".
- Detection time matters as much as the fix. Ask why it wasn't caught earlier.
- Corrective actions get tracked to closure in the RAID log or the WPR.

## Quality bar

- [ ] The impact is quantified
- [ ] The 5 whys reach a mechanism, not a person
- [ ] Every action has an owner, a date and a type
- [ ] At least one action improves detection
- [ ] The program plan updates are listed

## Files

- `template.md`
- Worked example: `examples/keystone/postmortem-coe.md`
