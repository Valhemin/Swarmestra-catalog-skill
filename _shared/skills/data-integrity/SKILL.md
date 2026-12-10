---
name: data-integrity
description: Concurrency-safe and retry-safe writes for backends - optimistic lock guards, multi-document updates without transactions, idempotency, async side effects, reconciliation.
---

# Data integrity for state-changing endpoints

Use when a handler changes state (orders, refunds, inventory, payments, approvals) or updates more than one record.

## 1. Guarded single-document update (optimistic lock)
Every state-changing `findOneAndUpdate` / `UPDATE ... WHERE` carries the guards that apply:

| # | Guard | Example | Required when |
|---|---|---|---|
| 1 | Primary key | `_id: id` | always |
| 2 | Ownership | `shop_id`, `user_id`, `tenant_id` | resource has an owner (prevents cross-tenant writes) |
| 3 | State precondition | `status: 'pending'` / `$in` | action belongs to a state machine (prevents double processing) |
| 4 | Time/event precondition | `shipped_at: {$ne: null}`, `deadline > now` | action depends on an upstream event or deadline |

No match → return `null` → service throws **409 Conflict** (`invalid_state_for_action`). Concurrency and idempotent retries share this one error.

## 2. Multi-record update without transactions
Order matters:
1. Guarded update of the PRIMARY record (step 1 above). Fails → stop, nothing dirty.
2. Bulk update RELATED records filtered by their current state (`{parent_id, status: 'from'}`) so a retry is a no-op. Never `$inc` related records without a state filter.
3. Side effects (notifications, events, audit, emails) fire-and-forget or via a queue/outbox. Never `await` them inside the business flow; they must not fail or block the response.

Anti-patterns: related records before primary; primary update without state guard; unfiltered bulk update; awaiting notifications in the request path.

If a real transaction is available and the team uses it, prefer it; otherwise this pattern plus a reconcile script.

## 3. Recovery
- Partial state (step 1 committed, step 2 failed) is acceptable because step 2 is retry-safe.
- Detect: log the failure with ids; alert on error rate.
- Repair: a `reconcile-<domain>` script finds primaries in the new state whose related records are still old, and re-runs step 2.

## 4. Idempotency for non-idempotent operations
Payment captures, refunds, `$inc` counters, sending messages, webhooks, consumer handlers:
- Accept an idempotency key (header or derived from event id); store it with a unique index or `SETNX` + TTL; return the stored result on replay.
- Key semantics (Stripe idempotency keys): scope per client + endpoint; store a hash of the request payload with the key; same key + different payload → 422, same key still in flight → 409; replay returns the first stored response, including its error. Expire keys after a window (e.g. 24h).
- Consumers of at-least-once delivery: an inbox table with a unique message id, written in the SAME transaction as the effect, makes redelivery a no-op (inbox pattern, microservices.io).
- Webhooks: verify signature, dedupe by provider event id, process async, reply 2xx fast.

## 5. Review checklist
- [ ] Every state update has PK + ownership + state (+ time) guards?
- [ ] `null` result maps to 409, not 404/500?
- [ ] Related updates filtered by state (retry-safe)?
- [ ] Side effects async and outside the critical path?
- [ ] Non-idempotent ops dedupe by key?
- [ ] Counters/inventory via atomic operators, never read-modify-save?
- [ ] Idempotency key bound to payload hash and scoped per client?
- [ ] Reconcile path exists for partial failures?
