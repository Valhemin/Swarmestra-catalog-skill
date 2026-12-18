---
name: Logging and sensitive data
category: Security
default: off
description: Use structured logs and trace IDs while keeping private data and secrets out of diagnostics
when: services, workers or APIs that write logs
---
- Use the project's structured logger. Include a timestamp, operation, opaque correlation ID, outcome and latency. Minimize personal identifiers. Keep routine events separate from failures requiring intervention.
- Capture access decisions, administrative changes and important state transitions. Record exception context once at the handling boundary. Preserve cause chains internally and give callers a safe error code.
- Redact credentials, cookies, tokens, personal details, raw payloads and URL parameters at the source and logger. Sanitize control characters. Apply the same policy to traces, fixtures and shared evidence.
- Exercise a failure with synthetic sensitive values. Check that diagnostics still correlate across services and sensitive values stay absent.
