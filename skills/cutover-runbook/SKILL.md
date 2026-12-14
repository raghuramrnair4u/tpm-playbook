---
name: cutover-runbook
description: Write a cutover or migration runbook for a launch window, covering roles, the T-minus timeline, step-by-step actions with owners and verification, go/no-go checkpoints, rollback triggers and procedure, comms and the hypercare handoff. Use for system migrations, regional cutovers, data migrations or any launch that must be executed minute by minute.
---

# Cutover runbook

A runbook turns the launch day into a sequence anyone on the bridge can follow at 03:00. Every step has an owner, a verification and a time, and **rollback is planned with the same care as the cutover**.

## Gather first

- Launch readiness status (all must-haves ✅)
- The system steps (flags, writer switch, data sync), with the engineers who own them
- Operational constraints (shift changes, carrier pickup windows, freezes)
- Rollback triggers agreed with the business owner

## Build it (see `template.md`)

1. **Roles:** incident commander (IC), TPM (comms and timekeeper), tech leads per system, business owner (rollback authority), scribe.
2. **T-minus timeline:** T-7 days, T-1 day, T-0 hour by hour, T+1 hour, T+24 hours.
3. **Steps table:** # · time · action · owner · verification · rollback step.
4. **Checkpoints:** explicit go or rollback calls at fixed points, each with numeric criteria.
5. **Rollback triggers:** objective thresholds (e.g. plan not produced within 20 minutes; tenders failing above 2%), plus the "point of no return" if one exists.
6. **Rollback procedure:** steps, owners and the target time to restore.
7. **Comms:** who is told what at each checkpoint, in which channel.
8. **Hypercare handoff:** exit criteria, staffing and duration.

## Rules

- Rehearse it. A dry run in staging is required, and its timing feeds the real timeline.
- Every step has a verification someone can see, not "done".
- The business owner holds the rollback decision. Tech leads recommend.
- The scribe logs every step with a timestamp. That log feeds the postmortem if one is needed.

## Quality bar

- [ ] Every step has an owner, a time, a verification and a rollback counterpart
- [ ] Rollback triggers are numeric and pre-agreed
- [ ] The runbook was rehearsed, with actual timings recorded
- [ ] Comms cadence and channels are defined

## Files

- `template.md`
- Worked example: `examples/keystone/cutover-runbook.md`
