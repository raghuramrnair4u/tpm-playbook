# RACI: Project Keystone

R = Responsible · A = Accountable (exactly one) · C = Consulted · I = Informed. "TPM" is the Keystone program office. Team codes are in [program/teams.md](../../program/teams.md).

| # | Deliverable or decision | PLN | FML | TMS | CAR | FCS | SCO | CPX | DAT | INF | SEC | FIN | NOC | TPM | Decided in |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Keystone architecture and design | A/R | C | C | C | C | | C | C | C | C | | | I | Design review |
| 2 | Event backbone and schema registry | C | | | | | | | A/R | C | I | | | I | Dependency sync |
| 3 | Incremental solver and Plan API | A/R | C | C | | | | C | | C | | | | I | WPR |
| 4 | Forecast models on lakehouse | C | A/R | | | | | | C | | | | | I | WPR |
| 5 | Carrier gateway and onboarding | C | | C | A/R | | | | | C | C | C | | I | WPR |
| 6 | Tender engine on Plan API | C | | A/R | C | | | | | | | | | I | Dependency sync |
| 7 | WMS ready-to-ship events | C | | | | A/R | | | C | | | | | I | Dependency sync |
| 8 | Promise service on lane-ETA stream | C | | | | | | A/R | | | | | | I | Dependency sync |
| 9 | Multi-region infrastructure, DR, load tests | C | | | | | | | | A/R | | | | I | WPR |
| 10 | Security review, pen test, SOC 2 evidence | R | | | R | | | | | R | A | | | I | Risk review |
| 11 | SOPs, training, hypercare staffing | C | | | | | R | | | | | | A/R | C | WPR |
| 12 | Benefits methodology and savings validation | C | | | C | | | | | | | A/R | | C | Steering committee |
| 13 | Work back plan, RAID, status reporting | C | C | C | C | C | C | C | C | C | C | C | C | A/R | — |
| 14 | **Parity exit decision (M6)** | R | C | | | | C | | | | | C | C | **A** | WPR |
| 15 | **Wave go/no-go (M5, M7–M10)** | R | | C | C | C | C | C | | C | C | | R | **A** | WPR |
| 16 | **Rollback of a wave during hypercare** | R | | C | | | C | | | C | | | **A** | R | Command center |
| 17 | **Scope or date change beyond control limits** | C | C | C | C | C | C | C | C | C | C | C | C | R | Steering committee (A: executive sponsor) |
| 18 | Atlas decommission | A/R | | | | | | | C | R | C | C | | I | Steering committee |

## Notes on contested rows

- **Row 14, parity exit:** PLN proposed owning it. Operations wanted a neutral owner. Resolved at the WPR on 2026-09-24: the TPM is accountable, and the objective thresholds come from decision D-04, so the decision is mechanical, not political.
- **Row 16, rollback:** the VP of Network Operations is accountable, because operations bears the risk during hypercare. PLN executes the rollback. Rollback triggers are pre-agreed in the [cutover runbook](cutover-runbook.md).
- **Row 17:** the steering committee decides, and the executive sponsor (SVP, Supply Chain Technology) is the single accountable role.

## Open disputes

| Row | Dispute | Proposed resolution | Owner | Resolve by |
|---|---|---|---|---|
| 11 | SCO asks for hypercare staffing to be funded from the program budget | Fund 2 weeks per wave from the training and change line ($1.5M); anything beyond comes from the SCO operating budget | TPM + FIN | WPR 2027-01-07 |
