---
name: contract-testing
description: Consumer-driven contract tests and compatibility checks for service and API boundaries, so services deploy independently without shared end-to-end stands.
---

# Contract testing

Use when two services (or a frontend and its API) evolve separately and break each other on deploy.

## Method
- The consumer records the requests it makes and the response fields it actually uses (consumer-driven contract, e.g. Pact). Only used fields are pinned, so providers stay free to add fields.
- The provider verifies every published consumer contract in its own CI against a real provider instance (Pact replays each recorded request and checks the response contains at least the expected data; stub the provider's own downstream calls); a red verification blocks the merge.
- Publish contracts to a broker keyed by version/branch. Before deploy ask "can I deploy this version to this environment" (consumer and provider versions both verified) instead of running a shared end-to-end stand.
- Messages and events get contracts too: schema registry with a compatibility mode (backward for consumers-first, full when both sides roll independently); never reuse or retype a field number or name.
- HTTP APIs: diff the OpenAPI/proto spec on each PR and fail on breaking changes (removed field, narrowed type, new required input, changed enum meaning).

## Rules
- Breaking change = expand-and-contract: add the new shape, migrate consumers, then remove the old after the contract broker shows no consumer uses it.
- Contract tests check shape and semantics of the interface, not business logic; keep them fast and deterministic.
- Fixtures come from provider states ("order 42 exists, status paid") set up through an API or seed, never shared mutable data.
- Provider-side error cases (404, 409, 5xx, timeout) are part of the contract the consumer relies on.
