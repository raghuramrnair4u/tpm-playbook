#!/usr/bin/env python3
"""Work Back Plan (WBP) calculator.

Reads a task list with durations, predecessors and hard date anchors, then:

  * works BACKWARD from each anchor (e.g. GA date, peak code freeze) to give every
    task a "need-by" start and finish: the latest dates that still protect the anchor;
  * works FORWARD from the status date to give every open task a forecast start and finish;
  * reports float (working days between forecast finish and need-by finish),
    the critical path into each anchor, and any anchor that is already at risk.

Standard library only. Usage:

    python3 scripts/workback.py data/work-back-plan.csv \
        --holidays data/holidays.csv --status-date 2026-12-14 \
        [--protect T22=2027-02-26 --protect T24,T14=2027-04-23] \
        [--out examples/keystone/work-back-plan-calculated.md] [--gantt]

--protect adds temporary anchors so need-by dates protect COMMITTED milestones
(e.g. a pilot date), not only the hard anchors. Use it to set dependency
need-by dates you can hold other teams to; use the plain run to see the last
responsible moment before a hard anchor moves.

CSV columns (header row required):
    id, task, owner, duration_wd, predecessors, status, remaining_wd,
    actual_finish, not_before, must_finish_by, milestone
  duration_wd     working days for the whole task
  predecessors    ';'-separated ids (finish-to-start)
  status          done | in_progress | not_started
  remaining_wd    working days left (in_progress only)
  actual_finish   YYYY-MM-DD (done only)
  not_before      optional earliest start (e.g. after a code freeze)
  must_finish_by  optional hard anchor date (YYYY-MM-DD)
  milestone       optional milestone id shown in the report (e.g. M5)
  baseline_finish optional committed finish date; the report shows slip against it
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import sys
from dataclasses import dataclass, field

D = dt.date


def parse_date(s: str) -> D | None:
    s = (s or "").strip()
    return D.fromisoformat(s) if s else None


class Calendar:
    """Monday-Friday working calendar minus holidays."""

    def __init__(self, holidays: set[D]):
        self.holidays = holidays

    def is_wd(self, d: D) -> bool:
        return d.weekday() < 5 and d not in self.holidays

    def roll_fwd(self, d: D) -> D:
        while not self.is_wd(d):
            d += dt.timedelta(days=1)
        return d

    def roll_back(self, d: D) -> D:
        while not self.is_wd(d):
            d -= dt.timedelta(days=1)
        return d

    def add(self, d: D, n: int) -> D:
        """Move n working days from working day d (n may be negative)."""
        step = 1 if n >= 0 else -1
        d = self.roll_fwd(d) if n >= 0 else self.roll_back(d)
        for _ in range(abs(n)):
            d += dt.timedelta(days=step)
            while not self.is_wd(d):
                d += dt.timedelta(days=step)
        return d

    def between(self, a: D, b: D) -> int:
        """Signed working days from a to b (0 when equal)."""
        if a == b:
            return 0
        sign = 1 if b > a else -1
        lo, hi = (a, b) if b > a else (b, a)
        n, d = 0, lo
        while d < hi:
            d += dt.timedelta(days=1)
            if self.is_wd(d):
                n += 1
        return sign * n


@dataclass
class Task:
    id: str
    name: str
    owner: str
    dur: int
    preds: list[str]
    status: str
    remaining: int | None
    actual_finish: D | None
    not_before: D | None
    anchor: D | None
    milestone: str
    baseline: D | None = None
    succs: list[str] = field(default_factory=list)
    es: D | None = None
    ef: D | None = None
    ls: D | None = None
    lf: D | None = None
    driver: str | None = None
    feeder: str | None = None
    fixed_start: bool = False
    float_wd: int | None = None


def load(path: str) -> dict[str, Task]:
    tasks: dict[str, Task] = {}
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            t = Task(
                id=r["id"].strip(),
                name=r["task"].strip(),
                owner=r["owner"].strip(),
                dur=int(r["duration_wd"]),
                preds=[p.strip() for p in (r.get("predecessors") or "").split(";") if p.strip()],
                status=r["status"].strip(),
                remaining=int(r["remaining_wd"]) if (r.get("remaining_wd") or "").strip() else None,
                actual_finish=parse_date(r.get("actual_finish", "")),
                not_before=parse_date(r.get("not_before", "")),
                anchor=parse_date(r.get("must_finish_by", "")),
                milestone=(r.get("milestone") or "").strip(),
                baseline=parse_date(r.get("baseline_finish", "")),
            )
            tasks[t.id] = t
    for t in tasks.values():
        for p in t.preds:
            if p not in tasks:
                sys.exit(f"{t.id}: unknown predecessor {p}")
            tasks[p].succs.append(t.id)
    return tasks


def topo(tasks: dict[str, Task]) -> list[str]:
    order, seen, stack = [], set(), set()

    def visit(i: str):
        if i in stack:
            sys.exit(f"dependency cycle through {i}")
        if i in seen:
            return
        stack.add(i)
        for p in tasks[i].preds:
            visit(p)
        stack.discard(i)
        seen.add(i)
        order.append(i)

    for i in tasks:
        visit(i)
    return order


def schedule(tasks: dict[str, Task], cal: Calendar, status_date: D) -> list[str]:
    order = topo(tasks)
    today = cal.roll_fwd(status_date)
    # Forward pass: forecast.
    for i in order:
        t = tasks[i]
        if t.status == "done":
            t.ef = t.actual_finish
            t.es = cal.add(t.ef, -(t.dur - 1))
            continue
        start = today
        for p in t.preds:
            nxt = cal.add(tasks[p].ef, 1)
            if t.feeder is None or tasks[p].ef > tasks[t.feeder].ef:
                t.feeder = p
            if nxt > start:
                start, t.driver = nxt, p
        if t.not_before and cal.roll_fwd(t.not_before) > start:
            start, t.driver, t.fixed_start = cal.roll_fwd(t.not_before), None, True
        if t.status == "in_progress":
            t.es = today
            t.ef = cal.add(today, (t.remaining or t.dur) - 1)
        else:
            t.es = start
            t.ef = cal.add(start, t.dur - 1)
    # Backward pass: need-by dates.
    project_end = max(t.anchor for t in tasks.values() if t.anchor)
    for i in reversed(order):
        t = tasks[i]
        lf = cal.roll_back(t.anchor) if t.anchor else None
        for s in t.succs:
            cand = cal.add(tasks[s].ls, -1)
            lf = cand if lf is None or cand < lf else lf
        t.lf = lf or cal.roll_back(project_end)
        left = t.remaining if t.status == "in_progress" and t.remaining else t.dur
        t.ls = cal.add(t.lf, -(left - 1))
        if t.status != "done":
            t.float_wd = cal.between(t.ef, t.lf)
    return order


def critical_chain(tasks: dict[str, Task], end_id: str) -> list[str]:
    """Follow the predecessor that finishes last. Past a fixed-start task the
    chain continues as its feeding chain, which has extra float."""
    chain, cur = [], end_id
    while cur:
        chain.append(cur)
        cur = tasks[cur].driver or tasks[cur].feeder
    return list(reversed(chain))


def label(t: Task) -> str:
    fl = "done" if t.status == "done" else f"{t.float_wd} wd"
    fixed = f", fixed start {t.es.isoformat()}" if t.fixed_start else ""
    return f"{t.id} {t.owner} ({fl}{fixed})"


def fmt(d: D | None) -> str:
    return d.isoformat() if d else ""


def report(tasks, order, cal, status_date, gantt=False) -> str:
    open_tasks = [tasks[i] for i in order if tasks[i].status != "done"]
    min_float = min(t.float_wd for t in open_tasks)
    out = [f"# Work back plan: calculated view (status date {status_date.isoformat()})", ""]
    out.append("Generated by `scripts/workback.py`. Need-by dates are worked BACKWARD from the anchors; "
               "forecast dates are worked FORWARD from today. Float is working days of slack "
               "between forecast finish and need-by finish (negative means the anchor is at risk).")
    out += ["", "## Anchors", "", "| Anchor | Task | Must finish by | Forecast finish | Float (wd) | Verdict |",
            "|---|---|---|---|---|---|"]
    anchors = [t for t in tasks.values() if t.anchor]
    for t in sorted(anchors, key=lambda x: x.anchor):
        fl = t.float_wd if t.float_wd is not None else 0
        verdict = "On track" if fl > 10 else ("At risk: thin buffer" if fl >= 0 else "MISSES ANCHOR")
        out.append(f"| {t.milestone or t.id} | {t.name} | {fmt(t.anchor)} | {fmt(t.ef)} | {fl} | {verdict} |")
    out += ["", "## Critical path into each anchor", "",
            "Each chain follows the predecessor that finishes last. Float can rise upstream of a task with "
            "a fixed start date (an operations calendar slot): that slack is the buffer before the slot.", ""]
    for t in sorted(anchors, key=lambda x: x.anchor):
        chain = critical_chain(tasks, t.id)
        out.append(f"- **{t.milestone or t.id} {t.name}:** " + " → ".join(label(tasks[c]) for c in chain))
    out += ["", "## Every task", "",
            "| ID | Milestone | Task | Owner | Dur (wd) | Status | Need-by start | Need-by finish | Forecast start | Forecast finish | Baseline finish | Slip (wd) | Float (wd) |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for i in order:
        t = tasks[i]
        slip = cal.between(t.baseline, t.ef) if t.baseline else ""
        slip = f"+{slip}" if isinstance(slip, int) and slip > 0 else slip
        fl = "done" if t.status == "done" else (f"**{t.float_wd}**" if t.float_wd <= min_float + 5 else str(t.float_wd))
        out.append(f"| {t.id} | {t.milestone} | {t.name} | {t.owner} | {t.dur} | {t.status.replace('_', ' ')} | "
                   f"{fmt(t.ls)} | {fmt(t.lf)} | {fmt(t.es)} | {fmt(t.ef)} | {fmt(t.baseline)} | {slip} | {fl} |")
    out += ["", f"Bold float = within 5 working days of the tightest chain ({min_float} wd).", ""]
    if gantt:
        out += ["## Gantt (forecast)", "", "```mermaid", "gantt", "    dateFormat YYYY-MM-DD",
                "    title Keystone forecast schedule", "    axisFormat %b %y"]
        by_owner: dict[str, list[Task]] = {}
        for i in order:
            by_owner.setdefault(tasks[i].owner, []).append(tasks[i])
        for owner, ts in by_owner.items():
            out.append(f"    section {owner}")
            for t in ts:
                tag = "done, " if t.status == "done" else ("crit, " if t.float_wd is not None and t.float_wd <= min_float + 5 else "")
                name = t.name.replace(":", " -").replace(",", "").replace("(", "").replace(")", "")[:48].strip()
                out.append(f"    {name} :{tag}{t.id}, {fmt(t.es)}, {fmt(cal.add(t.ef, 1))}")
        out += ["```", ""]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("--holidays", help="CSV with a 'date' column")
    ap.add_argument("--status-date", default=D.today().isoformat())
    ap.add_argument("--out")
    ap.add_argument("--gantt", action="store_true")
    ap.add_argument("--protect", action="append", default=[],
                    help="IDS=DATE: tasks (comma-separated) that must finish by DATE")
    a = ap.parse_args()
    hol: set[D] = set()
    if a.holidays:
        with open(a.holidays, newline="", encoding="utf-8") as f:
            hol = {D.fromisoformat(r["date"]) for r in csv.DictReader(f)}
    cal = Calendar(hol)
    tasks = load(a.plan)
    for spec in a.protect:
        ids, _, day = spec.partition("=")
        when = D.fromisoformat(day)
        for i in ids.split(","):
            t = tasks[i.strip()]
            t.anchor = min(t.anchor, when) if t.anchor else when
    sd = D.fromisoformat(a.status_date)
    order = schedule(tasks, cal, sd)
    text = report(tasks, order, cal, sd, a.gantt)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"wrote {a.out}")
    else:
        print(text)


if __name__ == "__main__":
    main()
