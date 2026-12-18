# Choose tests by product and consequence

Identify active surfaces from manifests, routes, deployed services, schemas, supported clients, build targets and CI jobs. Combine the relevant rows. A mobile checkout with a background payment callback needs mobile, service, transaction and worker coverage. Prefer production-like local fixtures and the installed tools.

## Required behavior inventory

Start from the critical journeys, previous defects and irreversible effects. Trace entry, decision, persistence and recovery. For each risk identify preconditions, the expected user outcome, authoritative final state, forbidden effects, platform, check ID and command. Cover existing supported data and alternate entry points when a shared contract changes. Mark gaps explicitly and prioritize the highest-impact missing test first.

| Product signal | Fast checks on changes | Integration and release checks |
|---|---|---|
| Web or single-page app | Component states, input validation, keyboard, focus, errors, semantic roles, responsive layout and localized text | Real browser through login, deep links, navigation history, submit, reload, session expiry and retry. Check supported engines, themes and stable visual baselines |
| Public or content site | Links, routing, metadata, canonical URL, structured data, rendered copy and form validation | Built pages, direct navigation, redirects, error pages, consent, sitemap and real form delivery to a safe sink |
| Backend, API or multi-tenant SaaS | Schema and field rules, access decision table, pagination, error mapping and cache keys | Real routing, session expiry, tenant and object isolation, old clients, persistence, cancellation, timeout and duplicate requests |
| Database or migration | Constraints, serialization and compatibility fixtures | Real target engine, representative upgrade, concurrent writers, interrupted backfill and retry, reconciliation, rollback or forward repair |
| Payments, balances or stock | Currency precision, rounding boundaries, state transitions, refunds and limits | Signed sandbox events, duplicate or reordered callbacks, lost response, concurrent last item, one business effect and reconciled totals. Isolate payments and notifications |
| Queue, webhook or automation | Event schema, idempotency scope, ordering and retry limits | Restart between commit and acknowledgment, delayed events, poison message handling, dead-letter recovery and safe replay |
| Desktop or Electron | IPC contracts, sender permissions, file handling, window state and migrations | Launch packaged app with a clean profile, offline use, relaunch, supported OS integration, upgrade with user data, invalid update rejection and interrupted recovery |
| Mobile | State restoration, offline queue, device permission states and platform adapters | Supported OS and device classes, deep links, background/resume, rotation, low connectivity, upgrade and denied permissions. Use physical devices for hardware-dependent paths |
| CLI, SDK or reusable library | Argument parsing, exit codes, output channels, API compatibility and typed examples | Install the built artifact into a clean consumer, run representative commands, check paths with spaces, cancellation, missing input and supported runtimes |
| Data pipeline or analytics | Schema, nullability, uniqueness, relationships, timezone, units and data freshness | Isolated source-to-destination run, late records, deduplication, resume, backfill, rerun equivalence, count and aggregate reconciliation |
| AI, retrieval or agent tools | Schema, permission scope, tool arguments, redaction and deterministic calculations | Held-out positive and near-miss tasks, multilingual variants, repeated trials, cancellation, unavailable tools, real final state, forbidden effects, cost and latency limits |
| Tracking, analytics or monitoring | Event schemas, permitted destinations, identity reset, rejection, withdrawal, error redaction and deduplication | Capture outbound events during the actual journey. Reconcile eligible totals after delayed delivery, compare client and server sources, simulate an exporter outage and verify an alert reaches an isolated recipient |
| Infrastructure or release automation | Config validation, dependency policy, permission and secret checks, change plan | Disposable environment, built artifact identity, health signal, least privilege, resource cleanup, degraded dependency, recovery rehearsal and staged rollout |

## Cover what crosses the rows

- For sensitive actions test valid, expired, revoked and wrong-scope identities against the actual trusted operation. Inspect storage, messages, audit events, caches and response fields. Include sensitive-data redaction in logs and diagnostic artifacts.
- For high-impact writes exercise duplicate, concurrent and interrupted operations. Control ordering and time with barriers or test clocks. Simulate a crash or timeout at the boundary where the result becomes ambiguous. Check final counts and identities.
- For a supported matrix, run each critical combination the contract requires. Use representative pairs for lower-risk combinations after checking known interactions. For shared controls verify a second consumer and a deliberately different behavior. Protect old versions while supported.
- Test nonfunctional objectives with realistic payloads, workload mix and target environments. Measure thresholds from the product contract. Include responsiveness, resource use, latency, reliability, accessibility and recovery where relevant. Avoid deriving thresholds from a single passing run.

## Example — checkout with a lost confirmation

A member submits one order and sees a timeout. Retry uses the same operation key. Independently assert the same order ID, one inventory decrement and one payment intent in the sandbox. Replay the callback after a worker restart and confirm a single receipt. A different account cannot see the original order. On the actual client reopen order history and verify the status. Inject a stale client response after switching accounts and confirm private fields stay hidden.

Unit checks cover eligibility and rounding. Integration checks cover concurrent transactions and message delivery. Contract checks cover the supported payload versions. A browser or device journey verifies the visible recovery. Test each property at the boundary that can prove it.
