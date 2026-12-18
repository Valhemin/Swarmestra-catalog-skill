---
name: contract-testing
description: Test compatibility between API or message consumers and providers during a schema, version or implementation change.
---
# Verify the consumer contract

Identify the active versions, public boundary, supported clients and failure semantics. Trace fields and behavior that each real caller relies on. Derive expected outcomes from requirements and known-good examples independently of the implementation.

1. Define isolated provider states, such as a paid order visible to one tenant. Exercise requests against the real boundary with controlled downstream dependencies. Check response shape, statuses, error meanings, ordering and relevant effects. Cover omitted fields, explicit nulls, unfamiliar enum values, expired permissions and timeouts.
2. Run the oldest supported consumer against the new provider and the new reader against saved old payloads. Where versions coexist, check both deployment orders. For events verify actual decoding with the supported schema versions and compatibility policy. Preserve existing field identities.
3. Use the repository's contract runner, schema diff or versioned broker. Pin the fields the consumer uses and check semantics through the real client. A compatible schema may still change authorization, retries, pagination or data visibility.
4. For an implementation replacement, feed both paths the same sanitized inputs and controlled dependency results in isolated fixtures. Capture effects as intents. Never replay live charges, notifications or writes to compare implementations. Normalize only documented nondeterminism such as generated IDs while checking reference relationships. Compare status, fields, ordering, side effects and recovery. Turn unexplained differences into regression cases.
5. For a rename, introduce dual readers and compatible outputs, switch producers and retire the old shape after supported consumers have migrated. Verify downgrade or forward repair, watch decode errors by version and record untested combinations. Publish contracts externally only through an authorized workflow.
