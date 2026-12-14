# Work Back Plan: {Program}, status date {YYYY-MM-DD}

**Owner:** {TPM} · **Re-run:** weekly, every {day} · **Source:** `{plan.csv}` → `workback.py`

## 1. Verdict

**{Anchor name} on {date}: {On track | At risk | Will miss}.** Forecast ready {date}, with {N} working days of float.
The critical path runs through **{task chain in plain words}**. The task with the least margin is **{task}** ({owner}, {N} wd).

## 2. Anchors

| Anchor | Date | Why it can't move | Who can move it | Forecast | Float (wd) |
|---|---|---|---|---|---|
| {GA} | {date} | {reason} | {exec} | {date} | {n} |

## 3. Critical path

{One sentence a VP can repeat.}

`{T08 owner} → {T12 owner} → … → {anchor}`

## 4. What each team owes (need-by dates)

Teams are held to the **commit** need-by date. The **latest** column is the TPM's buffer and is not shared as a commitment.

| Team | Deliverable | WBP task | Committed | Need-by (commit) | Margin (wd) | Need-by (latest) |
|---|---|---|---|---|---|---|
| {code} | {deliverable} | {Txx} | {date} | {date} | {n} | {date} |

## 5. Changes since last week

| Task | Was | Now | Slip (wd) | Effect on anchor |
|---|---|---|---|---|
| {Txx} | {date} | {date} | {+n} | {none, float absorbs it / anchor moves} |

## 6. Buffer policy

- Program buffer: {N} wd before {anchor}, owned by {TPM}.
- Trigger: if anchor float drops below {N} wd, escalate within 48 hours and bring recovery options to the next WPR.

## 7. Decisions needed

| # | Decision | Options | Recommendation | Owner | By |
|---|---|---|---|---|---|

---

## CSV columns (for `scripts/workback.py`)

```csv
id,task,owner,duration_wd,predecessors,status,remaining_wd,actual_finish,not_before,must_finish_by,milestone,baseline_finish
T01,Example task,TEAM,20,,in_progress,8,,,,M1,2027-01-15
T02,Next task,TEAM2,10,T01,not_started,,,,,,2027-01-29
T03,Launch,TEAM,1,T02,not_started,,,,2027-02-26,GA,2027-02-26
```
