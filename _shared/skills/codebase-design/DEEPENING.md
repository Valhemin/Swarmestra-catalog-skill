# Module boundaries that remove work from callers

## Find leaked decisions

Read two callers. Underline what both must know about ordering, error handling, retry, data shape and invalidation. If changing a rule requires coordinated edits in both, move that decision into the closest responsible module. Keep the existing project layout. A file split that leaves each caller orchestrating the same steps preserves the original problem.

## Example — cancel an order

A route and a queue consumer both check status, issue a refund and mark the order cancelled. Moving the three calls to three utility files still makes both callers responsible for partial failures.

- The HTTP handler decodes the request, obtains a verified principal and translates outcomes to the API contract. The queue adapter verifies job provenance and uses the permitted service identity. Each sends an explicit actor, scoped order ID and stable operation key to the same use case.
- The use case verifies permission and current state, owns the transition and coordinates retry. A duplicate with the same intent observes the original outcome. Reuse with a different intent returns a conflict. Scope deduplication to the authorized actor and resource. Check access before returning any saved outcome.
- The persistence adapter enforces the transition atomically. Where the project uses an outbox, commit the state change and refund intent together. The worker uses a stable provider key and reconciles ambiguous results. Keep pending refunds distinguishable from confirmed refunds.
- A second use case for returns may share the payment adapter. Keep its eligibility rules independent. Changing a cancellation window should leave return eligibility, transport and storage untouched.

Exercise HTTP and queue entry points against a shared fixture. Verify two concurrent cancellations produce one transition and one refund intent, a timeout can recover, and a different tenant sees no details or changes. Use the project's actual transaction and provider semantics.

## Router and dependency checks

Follow the existing route registry or file routing conventions. Keep path and parameter encoding in their canonical owner. Check direct links, refresh, back and forward, unknown IDs, expired sessions and denied access. Cancel stale requests or ignore responses after a route or account change. Check authorization on the operation even if a navigation guard hides the view.

Use native package exports, compiler visibility, existing lint rules or a dependency test. For a feature-based project, express its real directions, for example:

| From | Allowed | Rejected |
|---|---|---|
| App composition | Public feature entry points | Imports of feature internals |
| Orders | Public shared UI and its own domain | Private state from another feature |
| Shared UI | Tokens and platform primitives | Orders, account caches and the app router |
| Business policy | Domain types and required ports | UI and transport-specific objects |

Resolve aliases, re-exports and dynamically registered entry points with the project's resolver. Check direct edges and cycles. Prove the guard rejects a deliberately invalid fixture and accepts a public import. Include it in the supported verification command when changing enforcement. For legacy cycles, prevent new edges and migrate the affected path incrementally. Preserve existing failures as visible debt.
