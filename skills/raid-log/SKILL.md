---
name: raid-log
description: Create, update or review a RAID log (Risks, Assumptions, Issues, Dependencies) with owners, triggers, mitigations and dates, and produce the weekly RAID health report. Use for program risk management, weekly risk reviews, or when asked "what could go wrong" or "what's blocking us".
---

# RAID log

**Risk:** might happen; has a probability and a trigger. **Issue:** is happening now. **Assumption:** believed true and not yet verified, with a date to verify it. **Dependency:** something another team must deliver (detail lives in the dependency map).

## Gather first

- The WBP (tasks with float of 5 wd or less are risk candidates)
- The dependency map (🟡/🔴 rows)
- Engineering leads' "what keeps you up at night" (ask in the Wednesday review)
- The charter's assumptions

## Build it

1. One row per item in `data/raid-log.csv` format (see `template.md`).
2. Every **risk** needs: probability (H/M/L), impact (H/M/L), the milestones it threatens, a **trigger** (an observable event that turns it into an issue), a mitigation with dates, and an owner.
3. Every **issue** needs: impact, an owner, a next step and a due date.
4. Every **assumption** needs: a date by which it is verified, and what happens if it's false.
5. Generate the health report:
   ```bash
   python3 scripts/raid_report.py raid-log.csv --dependencies dependencies.csv --holidays holidays.csv --status-date YYYY-MM-DD
   ```
6. In the weekly review: walk the top 5 by score, chase stale items (more than 14 days without an update), close or convert items, and promote issues with no recovery plan to an escalation.

## Quality bar

- [ ] Every open item has an owner, a due date and an update in the last 14 days
- [ ] Every risk has an observable trigger, not just "if it slips"
- [ ] Mitigations are actions with dates, not "monitoring"
- [ ] Each risk links to the milestones it threatens
- [ ] Closed items stay in the log with a closing note (that's the audit trail)

## Pitfalls

- A risk register nobody reads. Keep it to what changes a decision.
- Score inflation, where everything is High/High. Calibrate against the WBP: does it threaten the anchor?
- Hiding issues as risks to avoid escalating them

## Files

- `template.md`
- Worked example: `examples/keystone/raid-log.md`; generated report `examples/keystone/raid-report-week50.md`; data `data/raid-log.csv`
