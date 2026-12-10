---
name: Backend scope discipline
category: Workflow
default: off
description: Legacy-vs-new decision rules, confirm before multi-layer changes, and explicit deviation signals
when: shared team backend repo where unrequested refactors cost review time
---
- **New code follows the new pattern, legacy is frozen.** New endpoints/features go in the current architecture (e.g. `modules/<domain>/`). Legacy layers get bug fixes and small behavior changes only, in place; never port legacy code unless the task says so.
- **Decide by source of truth, in order:** user instruction → feature docs (spec → plan → tasks) → repo rules → constitution/ADRs → codebase inference (follow a pattern only when it appears in 2+ places). Do not re-ask what the docs already answer.
- **Confirm before multi-layer work.** A change touching route → service → repository → model, or with a trade-off (API shape, data source, file location, auth), gets a short summary of assumptions + options + recommendation, then wait. Small single-file changes: just do it.
- **Unknowns that change the approach** (can this field be queried? is it paginated?) → check the real source (schema, model, index mapping, upstream code) instead of guessing.
- **Signal deviations explicitly.** When a rule disagrees with nearby legacy code, follow the rule and say so in the PR: "follows rule X (file), differs from `path:fn` because Y". Never silently diverge, never refactor the legacy code outside scope.
- **Do not widen the surface unasked** (OWASP API Top 10: excessive data exposure, improper inventory): no extra response fields, query params, or endpoints beyond the request; a new endpoint keeps ownership checks and is listed in the API docs.
- **Every changed line must serve the request.** Out-of-scope bugs or dead code: report them, open a separate task.
