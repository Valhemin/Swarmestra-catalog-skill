---
name: context-engineering
description: Set up project reading routes and agent instructions, or recover current facts across long sessions and handoffs.
---
# Keep a task resumable

Start from the latest user request, changes to earlier requirements and outstanding constraints. Retrieve the smallest useful source for each unresolved decision. Check the current checkout and installed version when behavior depends on a mutable file, dependency or external API.

For onboarding, AGENTS.md, CLAUDE.md or repeated navigation errors, use the [project map](references/project-map.md). Check the current host and the actual instruction scope before adding guidance.

## Select and compact

- Keep active decisions, evidence, open uncertainties and the next discriminating check. Replace repeated logs with the failing command, exit status, relevant excerpt and artifact location.
- Read adjacent callers or a full short contract when a narrow match hides invariants. Reread volatile files after edits, merges or a long pause.
- Split work only if the host allows it and separate contexts reduce interference. Give each worker a bounded question, ownership, evidence requirements and completion condition. Reconcile contradictory results at the source.
- Before compaction preserve pending writes, operation IDs, user approvals and their scope. After resuming, confirm the actual result before retrying. A summary can describe an approval but cannot create or extend it.

## Durable memory

Persist only authorized, reusable facts. Bind them to the correct project and user. Include source, revision or date, and a condition for rechecking. Prefer current evidence when a note conflicts with live state. Correct or retire superseded notes and avoid carrying sensitive excerpts forward.

A handoff should let a fresh reader answer what is required, what changed, which checks ran against which revision, what is blocked and where to continue. Test by resuming from the summary and verifying one high-impact fact against the original.
