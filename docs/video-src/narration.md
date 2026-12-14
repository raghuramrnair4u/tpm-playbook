# TPM Playbook: narration script (about 3 minutes 15 seconds)

Read at a relaxed pace, about 145 words a minute. Pause for a beat at each scene break.

**1. Title**
This is the TPM Playbook: every artifact a Technical Program Manager produces, packaged as Claude skills, templates and worked examples.

**2. The problem**
Big programs run on artifacts: charters, plans, risk logs, status emails, reviews and escalations. Writing them isn't the hard part. Keeping them consistent is: the same facts, every week, across twelve VP-level teams.

**3. What's inside**
The playbook has twenty skills across the whole lifecycle: start, plan, run, launch and learn. An orchestrator skill loads your program facts first, then routes to the right one. Each skill tells Claude what to gather, how to build the artifact, and the quality bar it has to pass.

**4. Project Keystone**
Every skill comes with a worked example on one realistic, fictional program: Project Keystone. It replaces a nightly batch planning system with real-time re-planning across twelve VP organizations, thirty-eight fulfillment centers and a hundred and forty carriers, with hard technical problems and a peak code freeze it can't miss.

**5. The work back plan**
At the heart of the playbook is the work back plan. You start from the date that can't move: here, general availability on September fifteenth. A backward pass gives every task its latest finish, its need-by date. A forward pass from today gives the forecast. The gap between them is float. Keystone has eight working days of it, and the chain with the least float, the critical path, runs straight through the solver.

**6. The script**
You don't calculate this by hand. A small Python script reads the plan from a spreadsheet file, counts working days and holidays, and writes the report: each anchor's forecast, its float, and the critical path, task by task, plus a Gantt chart.

**7. Dependency margin**
Then it turns float into commitments. The risk report ranks every cross-team dependency by its margin, so the riskiest ones, like the schema registry with three days to spare, lead Monday's agenda.

**8. The weekly rhythm**
The skills follow a weekly rhythm: dependency sync on Monday, plan refresh on Tuesday, risk review on Wednesday, program and business reviews on Thursday, and the status email on Friday, which answers three questions in its first three lines: are we OK, what changed, and what do you need from me?

**9. Getting started**
Using it takes three steps. Clone the repository. Copy the skills into Claude Code, or package them for any Claude app that supports skills. Then start with the orchestrator and your program's fact sheet.

**10. Demo**
Here's what that looks like. Paste in your notes and ask for this week's status email. Claude reads the program facts, picks the status email skill, checks the risk report, and drafts an update where every number matches the plan.

**11. One story**
That consistency is the point. One failed test on December third shows up, with the same numbers, in the postmortem, the work back plan, the dependency map, the program review, the status email and the executive brief.

**12. Close**
The TPM Playbook is open source and free to use. The link is on screen. Try it on your next program.
