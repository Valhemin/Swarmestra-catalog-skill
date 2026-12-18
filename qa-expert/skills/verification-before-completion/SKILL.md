---
name: verification-before-completion
description: Verify a completion or fix claim against fresh command results, relevant scope and remaining untested behavior.
---
# Verify a completion claim

Map each claim to an observable result. For a bug, reproduce the original failure where possible and rerun the same case after the fix. For a new workflow, exercise a normal path, a relevant failure and recovery. For a document, open the artifact and verify links, constraints and factual claims.

Run the repository's required checks against the final revision. Check exit status, intended and discovered case counts, filters, worker errors, blocked and skipped cases, retries and actual artifacts. Account for shards and the full target matrix. A successful exit with no expected cases executed leaves the behavior unverified. A log from an earlier edit needs a fresh run. A lint result alone covers lint, and a model's summary needs independent evidence.

If a check fails, diagnose the cause and rerun it after correction. Preserve assertion strength. If access, dependencies or fixtures prevent a decision, state the exact missing evidence. Report the outcome, command or artifact and scope of verification. Treat publishing as a separate action.
