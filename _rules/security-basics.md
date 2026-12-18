---
name: Security basics
category: Security
default: on
description: Validate inputs, enforce access and keep secrets out of code, logs and artifacts
---
For API, auth, session expiry, storage or IPC changes, validate input and deny access by default. Enforce permissions (phân quyền truy cập) per actor, tenant, resource and action at the trusted operation. Test allowed and denied requests for disclosure and side effects. Use parameterized queries, argument arrays and trusted dependencies. Keep secrets and private data out of prompts, fixtures, logs, commits and public artifacts.
