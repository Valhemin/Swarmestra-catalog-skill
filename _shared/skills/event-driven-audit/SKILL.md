---
name: event-driven-audit
description: Review queue and event processing for lost, duplicate or reordered messages, offset commits, outbox consistency and replay.
---
# Audit message delivery

Choose a business outcome and trace one message from the source transaction to its last durable effect. Record the broker, client version, event ID, aggregate ID, schema, ordering requirements, retry policy and retention. Use redacted evidence from code, configuration and isolated tests.

## Trace the boundaries

1. **Producer.** Locate the state commit and publication. Verify how a crash between them is repaired. A transactional outbox stores the event with the state change. A relay may send again if it stops after delivery and before recording acknowledgement.
2. **Broker.** Identify the actual ordering unit and delivery guarantees. Check partition and offset handling for Kafka, acknowledgment and redelivery for RabbitMQ, visibility timeout and deletion for SQS, or stalled-job recovery for BullMQ. Match settings to the installed broker.
3. **Consumer.** Commit the event ID and local effect atomically when possible. An external effect needs its own stable operation key and a reconciliation path. Advance a checkpoint only past contiguous completed work. Prevent an older event from regressing current state.
4. **Recovery.** Bound retries with backoff. Quarantine permanent failures with a redacted reason, owner, replay procedure and retention policy. Confirm old payloads remain readable after the next deployment.

## Exercise failure windows

In an isolated fixture pause immediately after the business commit, after broker acknowledgment and after the consumer effect. Restart at each point and replay the same event. Include an out-of-order event and an unreadable payload. Assert the final business count, state version, checkpoint and recoverable failure record.

For each boundary give evidence, impact, missing checks and the smallest corrective change. Monitor oldest pending event, retry age, duplicate suppression and time to business completion. Treat missing telemetry as unknown.
