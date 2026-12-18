---
name: data-integrity
description: Preserve database invariants under concurrent updates, retries and partial failure. Use for transaction or idempotency design.
---
# Protect a state transition

State the invariant, authoritative records, ownership boundary and legal transitions. List every writer, including backfills and retries. For each failure point define what the caller observes and what is durable.

## Commit

- Prefer constraints, a guarded atomic update or a transaction covering the full invariant. Include owner, state, version and time conditions as appropriate. For the last seat, decrement only if availability is positive and persist the reservation in the same commit. Test with independent concurrent clients.
- Map a failed guard to the existing API contract. Distinguish a replay of a successful operation from an actual conflict. Keep resource visibility scoped to the caller.
- Scope the idempotency key to caller and operation. Bind it to a canonical request fingerprint. Reserve it atomically with the effect where possible. A repeated identical request should return the stored result. A changed payload with the same key is a conflict. Define in-progress handling and retention using the actual retry window.
- When a committed change requires an event, persist an outbox record in the same transaction. Relay with acknowledgment and make consumers idempotent. Best-effort notifications cannot carry required state.

## Recover

Across independent stores use a durable operation state with explicit pending, confirmed and compensated outcomes. Record progress before advancing. Resume from the last committed step. Only expose intermediate states the domain permits. If correctness requires atomic visibility, choose a storage boundary that provides it.

For an ambiguous provider outcome, reconcile by operation ID before issuing another write. Compare internal records with authoritative statements. Use compensating entries for corrections and route unexplained mismatches to an owner. Preserve the original ledger.

## Demonstrate the invariant

Run two simultaneous requests for the last seat. Assert one reservation, one unavailable response and zero seats remaining. Drop the successful response, repeat its key and check the same reservation identity. Interrupt the relay after publish but before acknowledgment and verify exactly one downstream business effect. Include stale callbacks, process restart and a retry after the deduplication window.
