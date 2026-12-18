---
name: requesting-code-review
description: Prepare a focused review request for a diff or worktree, including scope, expected behavior, risks and existing checks.
---
# Request a focused review

Identify what changed and who should inspect it. Use the comparison requested by the user. For branch work confirm the base and head. For uncommitted work include staged and unstaged differences and relevant new files. Exclude unrelated local changes and private configuration.

Prepare a self-contained brief:

- Intended behavior, constraints and the expected behavior on failure.
- Exact revision range or worktree scope. Identify callers, stored data or UI paths affected.
- Specific areas of uncertainty, tests run, their results and remaining gaps.
- Ask for severity, location, failure scenario, evidence and the smallest correction. Request a clear indication of unverified areas.

Use an independent reviewer when available and authorized. Otherwise return the brief or perform a separate local review if requested. Distinguish prepared, sent and reviewed. Check each proposed fix against the current code before acting on it.
