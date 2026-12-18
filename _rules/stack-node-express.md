---
name: Node + Express
category: Stack
default: off
description: Express middleware, asynchronous failures and request lifecycle
source: https://github.com/PatrickJS/awesome-cursorrules @ b044f956 (CC0-1.0)
when: express in package.json
---
- Check Express major version, middleware order, module format and the existing error strategy. Ensure rejected handler promises reach error middleware exactly once. Forward failures from detached callbacks explicitly.
- Bound payloads, validate request parameters and authorize resource access before effects. Keep error responses consistent and redact internal details. Handle already-sent headers and client disconnects.
- Keep request work nonblocking. Set deadlines on outbound calls and check idempotency before retries. Release resources during graceful shutdown.
- Use the real middleware chain to test route ordering, missing resources, invalid input, failed dependencies and asynchronous errors.
