---
name: work-back-plan
description: Build or update a Work Back Plan (WBP), a schedule worked backward from a fixed launch date or hard anchor to the latest date each task and cross-team dependency must finish. Use for "can we hit the date", "when does team X need to deliver", re-plans after a slip, and setting need-by dates for dependencies.
---

# Work Back Plan (WBP)

A work back plan starts from the date that cannot move (launch, code freeze, contract end, regulatory deadline) and works **backward** through the task chain. The result is the latest date every task and dependency must finish to protect that date. Compared with a **forward** forecast from today, it shows float and the critical path.

Use it to answer three questions:
1. **Can we make the date?** (forecast vs need-by for the anchor)
2. **What does each team owe, by when?** (need-by dates become dependency commitments)
3. **Where is the risk?** (lowest float = critical path; that's where the TPM spends their week)

## Gather first

- **Anchors:** hard dates and why each is hard (e.g. GA 2027-09-15 because of the 2027-10-15 peak code freeze)
- **Committed milestones** that must also be protected (pilot date, wave starts)
- **Task list:** ID, name, owning team, duration in working days, predecessors (finish-to-start), status, remaining days for in-flight work, and actual finish for done work
- **Fixed-start slots:** operations calendars, change windows and freezes (`not_before`)
- **Calendar:** holidays and blackout periods
- Ask each owner for a **duration they will commit to**, not the best case

## Build it

1. Put the tasks in a CSV with the columns from `template.md` (or `data/work-back-plan.csv`).
2. Run the calculator:
   ```bash
   python3 scripts/workback.py plan.csv --holidays holidays.csv --status-date YYYY-MM-DD --gantt --out wbp-calculated.md
   ```
3. Run it again with `--protect` to get need-by dates that protect **committed** milestones, not only the hard anchors:
   ```bash
   python3 scripts/workback.py plan.csv --holidays holidays.csv --status-date YYYY-MM-DD \
     --protect T22=2027-02-26 --protect T24,T14=2027-04-23
   ```
   - **Need-by (commit):** the date you hold teams to.
   - **Need-by (latest):** the last responsible moment before a hard anchor moves. Keep it private; it's your buffer.
4. Write the WBP narrative with `template.md`: anchor and verdict, critical path, need-by table per team, buffer policy, and decisions needed.
5. Feed every need-by date into the dependency map, and every task with float of 5 working days or less into the RAID log.

## Quality bar

- [ ] Every anchor has a reason, and an owner who can move it
- [ ] Every task has one owning team, a duration in working days and explicit predecessors; no orphan tasks
- [ ] In-flight tasks use **remaining** duration, not the original estimate
- [ ] Both need-by views exist (commit-protecting and anchor-protecting) and the narrative says which one teams are held to
- [ ] Buffer is explicit and owned by the TPM, not hidden inside task estimates
- [ ] The critical path is named in one sentence that a VP can repeat
- [ ] Slip is stated in working days against the committed baseline
- [ ] The plan is re-run weekly; the status date is on the page

## Pitfalls

- **Working forward only.** A forward plan tells you when you'll finish. Only the backward pass tells you what each team owes to protect the date.
- **Calendar days.** Use working days and a holiday file, or float will be wrong around holidays.
- **Treating fixed operational slots as movable.** Model them with `not_before`. Float rises upstream of a fixed slot, and that slack is buffer before the slot, not permission to slip.
- **Sharing the "latest" need-by date with teams.** It becomes the new commitment and your buffer disappears.
- **One giant task per team.** Break out any task longer than 30 working days that has internal hand-offs.

## Files

- `template.md`: the WBP narrative and CSV column template
- Worked example: `examples/keystone/work-back-plan.md` and the generated `examples/keystone/work-back-plan-calculated.md`
