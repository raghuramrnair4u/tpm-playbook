# Dependency map: {Program}, as of {YYYY-MM-DD}

## Summary
{N} dependencies: 🟢 {n} · 🟡 {n} · 🔴 {n}. Tightest: **{DEP-xx}** ({provider} → {consumer}), {n} wd margin.

## Dependency contracts (sorted by margin)
| ID | Provider → consumer | Deliverable and exit criterion | Owner | Committed | Need-by | Margin (wd) | Health | Notes |
|---|---|---|---|---|---|---|---|---|

## Graph
```mermaid
flowchart LR
  A[Provider<br/>deliverable] -->|need-by date| B[Consumer]
```

## Changes since last week
| ID | Change | Why | Action |
|---|---|---|---|

---
CSV columns: `id,provider,consumer,deliverable,wbp_task,owner_role,committed_date,need_by_commit,need_by_latest,status,notes`
