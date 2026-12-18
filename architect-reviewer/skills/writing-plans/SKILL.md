---
name: writing-plans
description: Turn an agreed specification into an ordered implementation plan with file ownership, dependencies and observable acceptance checks.
---
# Implementation plans

Start from the agreed behavior and constraints. Use the project's existing plan location when the task calls for a file. For an inline plan answer directly.

1. Trace a representative request from entry point through business logic, storage and visible result. Identify existing implementations to reuse. Verify real file names, interface types and available test commands.
2. Order increments by their dependencies. Keep each independently testable. For each increment name the behavior, owned paths, affected callers, expected failure before the change, minimal implementation and observable passing condition.
3. For persisted or distributed changes, cover existing data, mixed versions, retries, monitoring and reversal. Name which steps can proceed independently and which need an earlier contract.
4. Map each user requirement to a check. Walk through a failure, interrupted work and a retry. Remove steps unrelated to the decision or existing constraints.

Example for an API migration: first replay the old client fixture against the current server. Add a compatible field and check that both clients can read the response. Switch the new consumer after the compatibility test passes. Keep the previous read path available until the agreed retirement condition holds.

End with open decisions and their impact. Execute only when requested. Any delegation or repository publication follows the user's scope and host permissions.
