# Stakeholder and communications plan: Project Keystone

## Stakeholder map

| Audience | Influence | Interest | Quadrant | What they need to decide or do | Relationship owner |
|---|---|---|---|---|---|
| SVP Supply Chain Technology (exec sponsor) | High | High | Manage closely | Scope, date and budget beyond control limits; solver fallback (D-07) | TPM |
| SVP Fulfillment & Transportation Ops (business sponsor) | High | High | Manage closely | GA go/no-go; benefits sign-off | TPM |
| 12 VPs | High | Medium–High | Manage closely | Staff commitments; wave go/no-go; escalations | TPM, plus a single-threaded owner per VP |
| Single-threaded owners (14) | Medium | High | Keep informed | Deliver dependency contracts | TPM |
| Keystone engineers (~180) | Low | High | Keep informed | Build; on-call; hypercare | Engineering managers |
| Planners and dispatchers (1,900) | Low | High | Keep informed | Training; new SOPs; feedback | NOC training lead |
| FC and SC site leaders (50) | Medium | Medium | Keep satisfied | Site readiness; hypercare staffing | SCO + NOC |
| Carriers (140) | Medium | Medium | Keep satisfied | Integration changes; cutover dates | CAR carrier managers |
| Finance (FP&A) | High | Medium | Keep satisfied | Budget, benefits methodology | TPM + FIN |
| Internal audit / SOC 2 | Medium | Low | Monitor | Control evidence | SEC |

## Communications matrix

| Audience | Artifact | Cadence | Owner | Channel | Drives |
|---|---|---|---|---|---|
| Steering committee | [Executive brief](executive-brief.md) | Monthly, plus ad hoc for decisions | TPM | Meeting, with doc pre-read | Decisions beyond control limits |
| VPs + owners | [WPR](weekly-program-review.md) and [WBR](weekly-business-review.md) | Weekly, Thursday | TPM | 45 min meeting, doc read in the first 10 min | Cross-team trade-offs, wave go/no-go |
| All stakeholders (~300) | [Status email](weekly-status-email.md) | Weekly, Friday 15:00 PT | TPM | Email + wiki | Awareness; asks |
| Single-threaded owners | [Dependency map](dependency-map.md) | Weekly, Monday | TPM | 30 min sync | Commitments |
| Engineering leads | [RAID log](raid-report-week50.md) | Weekly, Wednesday | TPM | 30 min review | Risk owners and next steps |
| Planners | Release notes, training, office hours | Per wave + weekly during hypercare | NOC training | LMS, site huddles | Adoption |
| Carriers | Carrier bulletin | T-6 weeks, T-2 weeks, T-0 per wave | CAR | Carrier portal + email | Integration readiness |
| Finance | Benefits tracker | Monthly | FIN | Spreadsheet + review | Savings validation |

## Launch and cutover moments (every wave)

| When | Audience | Message | Channel | Owner |
|---|---|---|---|---|
| T-6 weeks | Carriers in region | Cutover date, what changes (nothing for EDI carriers), contacts | Carrier bulletin | CAR |
| T-4 weeks | Site leaders, planners | Training schedule, hypercare plan, SOP changes | Site huddles, LMS | NOC |
| T-1 week | VPs, steering | Go/no-go result and readiness scorecard | WPR + email | TPM |
| T-0 (cutover day) | Command center, VPs | Hourly checkpoint updates; go/rollback calls | Bridge + chat channel | TPM + NOC |
| T+1 day | All stakeholders | Cutover summary, issues, metrics vs baseline | Email | TPM |
| T+2 weeks | VPs | Hypercare exit decision | WPR | NOC |

## Bad-news protocol

1. **Severity 1 during a cutover** (plan not produced, tenders not flowing): NOC duty manager pages the TPM and PLN on-call **immediately**. The TPM calls the VP Network Operations within **15 minutes** with the rollback recommendation.
2. **A committed milestone will slip more than 5 wd:** the TPM calls the executive sponsor **before** it appears in any written status, within **24 hours** of knowing.
3. **Written follow-up** to the VPs within **4 hours** (Severity 1) or in the next status email (milestone slip), using the [escalation](escalation.md) format.
4. Never let a VP learn about their own team's slip from the status email. Owners and their VP see it first.
