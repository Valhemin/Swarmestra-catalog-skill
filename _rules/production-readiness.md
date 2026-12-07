---
name: Production readiness
category: Quality
default: on
description: Verify API compatibility, database migrations, timeouts, security, structured logs, and deploy rollback before shipping
---
Before shipping production changes, verify backward compatibility, explicit timeouts on external/DB calls, structured logging without secrets or PII, and a clear rollback path.
