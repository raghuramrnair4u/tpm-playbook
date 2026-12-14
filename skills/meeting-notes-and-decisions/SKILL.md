---
name: meeting-notes-and-decisions
description: Turn a program meeting (dependency sync, WPR, design review, steering) into crisp notes, with decisions, action items with owners and dates, and open questions, and maintain the program decision log (ADR-style records of what was decided, why, by whom, and the alternatives rejected). Use after any program meeting, or when someone asks "when did we decide that, and why?".
---

# Meeting notes and decision log

Programs forget their own decisions. Six months later, someone reopens a settled question, or nobody remembers why region-by-region cutover was chosen. Notes capture **decisions and actions**, not transcripts. The decision log keeps the **why**.

## Gather first

- The agenda, attendees and pre-read
- A transcript or raw notes, if available
- The existing decision log (to number new entries and link superseded ones)

## Build the notes (see `template.md`)

1. **Header:** meeting, date, attendees (roles), and links to the pre-read.
2. **Decisions:** numbered, one line each, linked to their decision log entry.
3. **Action items:** a table of action, owner, due date. Each must be verifiable.
4. **Key discussion:** 3–6 bullets with only the reasoning someone absent would need.
5. **Open questions:** with an owner and the forum where they'll be resolved.
6. Send within 2 hours. Ask attendees to correct within 24 hours, after which the notes stand.

## Maintain the decision log

For each decision: ID · date · title · context · decision · alternatives rejected and why · decider · forum · status (proposed / decided / superseded by D-xx) · consequences or follow-ups.

## Rules

- Write decisions in the past tense, unambiguously: "Region is the unit of cutover." Not "we discussed cutover options".
- No action item without an owner and a date.
- Never delete a decision. Supersede it, with a link.
- Attribute decisions to roles, not quotes from individuals.

## Quality bar

- [ ] Decisions are distinguishable from discussion at a glance
- [ ] Every action item has one owner and a date
- [ ] Every decision log entry has alternatives and a decider
- [ ] Superseded decisions link forward

## Files

- `template.md`
- Worked example: `examples/keystone/meeting-notes-and-decisions.md`
