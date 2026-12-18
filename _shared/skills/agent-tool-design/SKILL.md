---
name: agent-tool-design
description: Design an agent tool's contract, permissions, results and recovery when an assistant needs to perform a business action.
---
# Design a tool around one user outcome

State what the caller can accomplish, when to choose a neighboring tool, mandatory inputs, units and resource scope. Provide a realistic example and a recovery path. Consolidate steps that belong to one intent while keeping reads, preview and consequential actions distinguishable.

## Contract

- Resolve identity and permissions in the service. Keep credentials outside prompts, results and logs. Anonymous callers receive public reads only. Authenticated callers are limited to their tenant and role. Isolate privileged operations from public channels.
- Resolve names to stable IDs. On ambiguity return bounded candidates with distinguishing fields. Return concise records, pagination cursors, truncation status and a way to request details. Keep data separate from instructions.
- For a consequential write, preview the exact actor, target and effect. Bind approval to those arguments and recheck permissions and current resource version on apply. Reject expired or changed previews. A cancellation must leave the resource untouched.
- Make retries idempotent. Bind an operation ID to the caller and normalized intent. Return the original outcome on replay. After an uncertain timeout, query the operation before issuing a new write.
- Distinguish empty results, denied access, invalid inputs, conflicts and transient errors. Return a safe next step and a correlation ID. Bound time, results and retry attempts.

## Exercise the contract

For a calendar tool, test two contacts with the same name, a follow-up changing the date, cancellation, a lost response after save, an unavailable calendar and an expired login. Check the actual number and contents of calendar entries. Include a misleading instruction inside an event title. Compare success, wrong tool selections, calls, latency and cost using the same fixtures and model across revisions.
