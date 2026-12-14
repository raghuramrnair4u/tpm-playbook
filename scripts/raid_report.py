#!/usr/bin/env python3
"""RAID and dependency health report for a weekly status or WPR.

    python3 scripts/raid_report.py data/raid-log.csv \
        --dependencies data/dependencies.csv --holidays data/holidays.csv \
        --status-date 2026-12-11

Prints Markdown: top risks by score, overdue and stale items, open issues, and
dependency margin (committed date against the need-by date that protects the
committed milestones). Standard library only; reuses the working-day calendar
from workback.py.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from workback import Calendar  # noqa: E402

LEVEL = {"High": 3, "Medium": 2, "Low": 1, "": 0}
CLOSED = {"Closed", "Retired"}


def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("raid")
    ap.add_argument("--dependencies")
    ap.add_argument("--holidays")
    ap.add_argument("--status-date", default=dt.date.today().isoformat())
    ap.add_argument("--stale-days", type=int, default=14)
    a = ap.parse_args()
    today = dt.date.fromisoformat(a.status_date)
    hol = {dt.date.fromisoformat(r["date"]) for r in read(a.holidays)} if a.holidays else set()
    cal = Calendar(hol)
    rows = [r for r in read(a.raid) if r["status"] not in CLOSED]

    out = [f"# RAID health: status date {today.isoformat()}", ""]
    counts: dict[str, int] = {}
    for r in rows:
        counts[r["type"]] = counts.get(r["type"], 0) + 1
    out.append("Open items: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())) + ".")

    risks = sorted((r for r in rows if r["type"] == "Risk"),
                   key=lambda r: (-LEVEL[r["probability"]] * LEVEL[r["impact"]], r["due"]))
    out += ["", "## Top risks (probability × impact)", "",
            "| ID | Risk | Owner | P | I | Score | Due | Milestones | Mitigation |", "|---|---|---|---|---|---|---|---|---|"]
    for r in risks[:5]:
        score = LEVEL[r["probability"]] * LEVEL[r["impact"]]
        out.append(f"| {r['id']} | {r['title']} | {r['owner']} | {r['probability'][0]} | {r['impact'][0]} | {score} | "
                   f"{r['due']} | {r['milestone'].replace(';', ', ')} | {r['mitigation_or_next_step']} |")

    issues = [r for r in rows if r["type"] == "Issue"]
    if issues:
        out += ["", "## Open issues", ""]
        for r in issues:
            out.append(f"- **{r['id']} {r['title']}** ({r['owner']}, due {r['due']}): {r['mitigation_or_next_step']}")

    overdue = [r for r in rows if r["due"] and dt.date.fromisoformat(r["due"]) < today]
    stale = [r for r in rows if r["last_update"] and (today - dt.date.fromisoformat(r["last_update"])).days > a.stale_days]
    out += ["", "## Hygiene", ""]
    out.append("- Overdue: " + (", ".join(f"{r['id']} (due {r['due']})" for r in overdue) or "none"))
    out.append(f"- Not updated in {a.stale_days}+ days: " +
               (", ".join(f"{r['id']} ({r['owner']}, {r['last_update']})" for r in stale) or "none"))

    if a.dependencies:
        deps = read(a.dependencies)
        out += ["", "## Dependency margin", "",
                "Margin = working days between the committed date and the need-by date that protects the committed milestones.", "",
                "| ID | Provider → consumer | Deliverable | Committed | Need-by | Margin (wd) | Status |",
                "|---|---|---|---|---|---|---|"]
        def margin(d):
            return cal.between(dt.date.fromisoformat(d["committed_date"]), dt.date.fromisoformat(d["need_by_commit"]))
        for d in sorted(deps, key=margin):
            m = margin(d)
            flag = "🔴" if m < 0 else ("🟡" if m <= 5 or d["status"] != "Green" else "🟢")
            out.append(f"| {d['id']} | {d['provider']} → {d['consumer']} | {d['deliverable']} | {d['committed_date']} | "
                       f"{d['need_by_commit']} | {m} | {flag} |")
    print("\n".join(out))


if __name__ == "__main__":
    main()
