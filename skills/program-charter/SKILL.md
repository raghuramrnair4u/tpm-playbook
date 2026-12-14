---
name: program-charter
description: Write a program charter that gets a multi-team program formally approved, covering problem, goals and metrics, scope, milestones, teams and owners, governance, budget, top risks and the decisions being asked for. Use when starting or resetting a program, or when sponsors ask "what exactly are we signing up for".
---

# Program charter

The charter is the contract between the sponsors and the program. Every later artifact (WBP, RAID, status) traces back to it. Keep it to **2–3 pages**: a charter nobody finishes reading is not a contract.

## Gather first

- The business problem in numbers (cost, defects, latency, revenue at risk) and why now (a forcing function)
- The 3–6 success metrics: baseline, target, measurement date and the owner of each number
- In scope and **explicitly out of scope**
- Hard anchors and committed milestones
- Teams, VPs and single-threaded owners
- Budget by line, and headcount by team
- Top 5 risks, with mitigations
- The decisions the sponsors must make to approve it

## Build it

1. Write the **problem and why now** first. If you can't state it in 3 sentences with numbers, stop and get the data.
2. Set the **success metrics** as outcomes, not activities ("carrier cancellations 7.8% → 4.5%", not "launch the carrier gateway"). Each needs a baseline method that Finance or the metric owner agrees to.
3. Draw the **scope line**, then list the things people will assume are included but aren't.
4. List **milestones** with exit criteria, not just dates. Run `work-back-plan` before committing to them.
5. Define **governance**: steering committee, WPR, escalation path and the change-control threshold.
6. End with **decisions requested**, numbered, each with a recommendation.

## Quality bar

- [ ] The problem is quantified, with a forcing function
- [ ] Every metric has a baseline, target, date and owner
- [ ] The out-of-scope list has at least 3 items
- [ ] Every milestone has an exit criterion, not only a date
- [ ] Every team has a named single-threaded owner
- [ ] The change-control threshold is defined (what needs steering approval)
- [ ] The decisions requested are explicit and numbered

## Pitfalls

- A solution-first charter ("build a platform") with no measurable outcome
- A scope that grows by omission; write the out-of-scope list
- Committing dates before the dependency owners have seen the work back plan
- Governance in which "everyone is informed" and nobody decides

## Files

- `template.md`
- Worked example: `examples/keystone/program-charter.md`
