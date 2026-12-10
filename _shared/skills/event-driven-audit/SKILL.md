---
name: event-driven-audit
description: Audit or design Kafka/queue producers and consumers - delivery guarantees, idempotency, DLQ, partitions, consumer groups, schema evolution, observability.
---

# Event-driven messaging audit (Kafka, BullMQ, SQS, RabbitMQ)

Verify each item in code/config (grep, read init files), mark PASS/FAIL, file FAILs with severity.

## Producer
- [ ] Message key = stable entity id (order_id...), never a timestamp or constant (constant key = one hot partition).
- [ ] Idempotent producer enabled (`enable.idempotence` / `idempotent: true`); `acks: all`.
- [ ] Send result handled: failure is logged + retried or alerted, never ignored. `send` wrapped so broker downtime does not crash the service.
- [ ] Payload under broker max size; large lists fanned out; compression for payloads > few KB.
- [ ] Headers carry `event_type`, `source_service`, `timestamp`, trace id.
- [ ] State change + publish consistency: use an outbox table (or publish after commit + reconcile) so a crash cannot commit without publishing or vice versa.
- [ ] Outbox relay (polling publisher or CDC) is at-least-once: rows marked sent only after broker ack, published in per-aggregate order, old rows purged (transactional outbox, microservices.io).

## Consumer
- [ ] Manual commit AFTER processing succeeds (auto-commit or commit-before-await = lost messages on crash). **HIGH**
- [ ] Handler does NOT swallow errors (`catch { log }` without rethrow commits a failed message). **HIGH**
- [ ] Non-idempotent work (notifications, charges, counters, fan-out) dedupes by message/trigger id (unique index or `SETNX`). **HIGH**
- [ ] Inbox/dedup record (unique message id) committed in the same transaction as the effect, so a crash between effect and dedup write cannot double-apply.
- [ ] State-machine updates guarded `WHERE state = expected` so replays cannot skip states.
- [ ] Poison messages: bounded retries with backoff then DLQ; one bad message must not block a partition.
- [ ] Max processing time < `max.poll.interval.ms` (else rebalance → redelivery loop).
- [ ] `earliest` offset reset only when replaying is intended (new group replays whole retention).
- [ ] Ordering: sequential per partition when order matters; concurrent only for order-independent work.
- [ ] Unknown `event_type` → ignore + log, not throw.

## Topics, groups, config
- [ ] Partition count ≥ expected consumer instances.
- [ ] Retention fits replay risk (short for dangerous-to-replay state topics).
- [ ] DLQ topic per business-critical topic.
- [ ] Consumer group ids unique per consumer AND per environment (`-staging`/`-prod` if brokers are shared). **HIGH**
- [ ] Broker URLs/credentials from env; TLS/SASL in prod; unique `clientId` per service.

## Schema / contract
- [ ] `event_type` or version field; never remove/rename fields without a version bump.
- [ ] Contract test asserting payload shape between producer and consumer.

## Observability
- [ ] Producer logs key/message id; trace id flows producer → consumer.
- [ ] Consumer lag monitored; alert when a consumer stops polling for N minutes.

## Architectural smells
- Messaging used as sync RPC (`send` then wait for reply) → use HTTP/gRPC.
- Cron jobs holding business logic or writing another service's data → cron only triggers; owner service does the work.
- Same service producing and consuming its own trigger topic for no reason.

## Output
A table: item | PASS/FAIL | severity (HIGH = data loss or wrong state, MED = scale/ops, LOW = nice-to-have) | file:line | fix.
