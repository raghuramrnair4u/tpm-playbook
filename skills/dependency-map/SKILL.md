---
name: dependency-map
description: Build and run a cross-team dependency map, a contract of who delivers what to whom, by which committed date, against which need-by date, with margin and health. Use on any program where other teams' deliverables gate yours, and before every weekly dependency sync.
---

# Dependency map

On a multi-VP program, most slips start as someone else's deliverable. The dependency map turns verbal promises into **dependency contracts**: provider, consumer, deliverable, exit criterion, committed date, need-by date and margin.

## Gather first

- Need-by dates from the work back plan (`workback.py --protect …`)
- Each provider team's committed date and single-threaded owner
- An exit criterion per deliverable ("in production with a passing failover game day", not "done")

## Build it

1. One row per deliverable, in `data/dependencies.csv` format (see `template.md`).
2. Fill in **need-by (commit)** from the WBP. Never ask a team "when can you do it?" without first showing them when it's needed.
3. Calculate **margin** = working days from the committed date to the need-by date. `scripts/raid_report.py --dependencies` does this.
4. Set health: 🔴 margin below 0, or no commitment. 🟡 margin of 5 wd or less, a recent slip, or an unstaffed owner. 🟢 otherwise.
5. Sort by margin. The top 3 rows are the agenda for Monday's dependency sync.
6. Draw the graph (Mermaid) once per phase so leaders see the shape.
7. Any 🔴 becomes a RAID issue and, after 48 hours without a recovery plan, an escalation.

## Quality bar

- [ ] Every row has a named owner (a person or role), not just a team
- [ ] Every row has an exit criterion someone could verify
- [ ] Committed dates came from the provider, and need-by dates came from the WBP
- [ ] Margins are in working days and recalculated weekly
- [ ] The provider has seen and acknowledged the need-by date

## Pitfalls

- Tracking dependencies only in meeting notes
- Accepting "Q1" as a commitment; ask for a date
- Hiding margin from yourself. If the committed date equals the need-by date, it's already Yellow.

## Files

- `template.md`
- Worked example: `examples/keystone/dependency-map.md` (data in `data/dependencies.csv`)
