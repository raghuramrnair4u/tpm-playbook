---
name: weekly-status-email
description: Write the weekly program status email that 300 stakeholders can scan in 60 seconds, covering overall status and why, what changed, milestones, top risks, asks with owners and dates, and next week. Use every Friday, or whenever someone asks for "a status update" on a cross-team program.
---

# Weekly status email

The status email is read on a phone, between meetings, by people who skim. It must answer in the first 3 lines: **Are we OK? What changed? What do you need from me?**

## Gather first

- The WBP calculated view (anchor float, slips this week)
- The RAID health report (top risks, issues)
- The dependency map (🟡/🔴)
- Health indicators and their trend
- Asks: who, what, by when, and the consequence if not

## Build it (see `template.md`)

1. **Subject:** `[{Program}] Week {N} status: {🟢|🟡|🔴} {Overall}: {the one thing that matters}`
2. **TL;DR (3 bullets max):** status and why; the biggest change; the top ask.
3. **Asks:** a table of who, what and by when. Bold the reader's name or role.
4. **Milestones:** only the next 3–5, plus any that changed. Show committed vs forecast and slip in working days.
5. **Top risks and issues:** at most 3–5, each with its trend (↗ ↘ →) and the next step with a date.
6. **What changed this week:** 3–6 bullets with numbers.
7. **Next week:** the key events and decisions.
8. **Links:** WBP, RAID, dependency map, WPR doc. Detail lives there, not in the email.

## Rules

- Color definitions are fixed (see the `tpm-program-orchestrator` skill). Never go Green → Red without a Yellow week unless something genuinely new happened; if so, say what.
- State slips in working days against the **committed** date.
- No surprises: anyone named in a risk or ask has seen it before the email goes out.
- If nothing changed, say so in one line. Don't pad.
- Keep it to one phone screen above the fold, and under 400 words in total.

## Quality bar

- [ ] The first 3 lines answer status, change and ask
- [ ] Every ask has an owner, a date and a consequence
- [ ] Numbers match the WBP, RAID and WBR exactly
- [ ] Every acronym is defined once, or linked
- [ ] Links work and point to the source of truth

## Files

- `template.md`
- Worked example: `examples/keystone/weekly-status-email.md`
