---
name: Logging and PII
category: Security
default: on
description: Structured logs with trace ids, no PII/secrets in logs, evidence, docs or transcripts
---
- Use the project's structured logger, never `console.log`/`print` in production paths.
- Levels: `error` = needs investigation (5xx, integration failure, data corruption); `warn` = recovered/degraded path; `info` = business events (state transitions, payments, auth); `debug` = dev only.
- Log at boundaries: entry/exit of critical endpoints, state transitions, background job start/complete/fail, external calls (status + latency, not full bodies).
- Always include context ids (`user_id`, `order_id`, `request_id`/trace id) so a request can be followed across services and queues.
- NEVER log: passwords (even hashed), tokens, API keys, OTPs, full national id/phone/address, card/bank data, full request bodies that contain PII. Log field names, masked values, or derived data (`email_domain`).
- Redact at the logger level too (filter on `Authorization`, JWT patterns, email, phone, keys named token/secret/cookie), including tracebacks. Quiet HTTP client logs that print URLs with query strings.
- Wrap secrets in a type whose `repr`/`toString` hides the value; never put secrets in error details returned to callers.
- Evidence, progress notes, test fixtures and commit messages go to git and transcripts: same rules apply. Test data uses fake emails/phones.
