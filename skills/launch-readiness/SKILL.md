---
name: launch-readiness
description: Build a launch readiness review and go/no-go checklist for a release, pilot or migration wave, with objective entry criteria per workstream (tech, data, ops, partners, security, support, comms, rollback), owners, evidence, status, and the go/no-go decision record. Use 2–6 weeks before any launch or cutover, and for the go/no-go meeting itself.
---

# Launch readiness and go/no-go

Go/no-go is a decision made against **criteria agreed in advance**, with evidence. The checklist is built weeks before the launch so gaps surface while there's time to fix them. On the day, the meeting confirms the evidence, not opinions.

## Gather first

- Launch scope: sites, users, partners, features and flags
- Exit criteria from earlier gates (parity, load tests, security)
- The rollback plan and triggers (see `cutover-runbook`)
- The owner for each workstream

## Build it (see `template.md`)

1. **Workstreams:** technology · data · performance and resilience · security and compliance · operations readiness (SOPs, training, staffing) · partners (carriers, vendors) · support and on-call · communications · rollback.
2. For each, write **objective criteria** ("140 pilot users certified", not "users trained"), with an owner, the evidence required and the due date.
3. Classify each criterion as **must-have** (a blocker) or **should-have** (it can launch with a mitigation and an owner).
4. Track it weekly from T-6 weeks; it's a standing WPR item from T-3 weeks.
5. At go/no-go: walk only the exceptions, record the decision (Go / Go with conditions / No-go), the conditions, the decider, and the next checkpoint.

## Decision rules

- Any must-have not met → **No-go**, unless the accountable decider explicitly waives it in writing with a mitigation.
- "Go with conditions" needs each condition to have an owner and a deadline before which it's checked.
- The rollback must be **tested**, not just written.

## Quality bar

- [ ] Every criterion is objectively verifiable, with evidence linked
- [ ] Must-haves and should-haves are explicit
- [ ] Rollback is tested, with triggers agreed by operations
- [ ] Decision, decider and conditions are recorded

## Files

- `template.md`
- Worked example: `examples/keystone/launch-readiness.md`
