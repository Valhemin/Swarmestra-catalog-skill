---
name: secure-implementation
description: Design and implement secure application features, API permissions, session handling, data protection and CI secrets. Verify controls with isolated tests.
---
# Secure the feature at its trusted boundary

Use while designing or changing application code. For a records-only audit, evaluate the evidence provided and keep the review read-only. For package tampering, signing or update delivery, use the client release workflow when available.

## Start from a sensitive action

Identify the asset, authorized actor, source of identity, entry points, trust transitions, stored copies and external effects. State what must hold even when the UI is bypassed, a session expires or a dependency is offline. Use the project's requirements and applicable versioned [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) controls. Prioritize by exposure, impact and recoverability.

For example, exporting private notes must enforce workspace membership at submission, background execution and download. A removed member must lose access under the project's revocation policy. Consider queued work, cached responses, temporary files and links already issued. Choose how to expire or reauthorize downloads before implementing the flow.

## Implement controls where the decision is made

1. **Identity and access.** Use the maintained identity provider or framework. Validate session lifetime and revocation. Derive actor and tenant from trusted context. Deny by default. Check the operation, object scope and allowed fields before revealing data or returning cached results. Keep request and worker paths consistent. Include scope and current state in protected writes.
2. **Inputs and outputs.** Validate size, type, range, allowed fields and permitted transitions. Bound resource use and deadlines. Use parameterized database operations and structured process arguments. Encode output for its destination. Keep internal exceptions out of client errors. Apply the [boundary checks](references/boundaries.md) relevant to the actual stack.
3. **Data lifecycle.** Minimize collected and returned fields. Define retention and cleanup for stored copies, diagnostic traces and backups. Use supported secure transports and managed key storage. Keep credentials outside source and bundles. Log the decision, safe identifiers and correlation ID with sensitive values redacted.
4. **Build and operation.** Review new dependencies and privileges, production defaults, secret injection, isolation of untrusted jobs and the release artifact. Check required controls in the release configuration. If a real secret is exposed, redact it, involve the owner for revocation and rotation, and verify invalidation and dependent service recovery within authorization.

## Prove the control

Use controlled identities, synthetic data and the normal service, command or IPC interface in an isolated environment. Pair each important positive case with the nearest denial. Verify returned fields, authoritative state, emitted effects, caches and sanitized audit events. For revocation, start with an allowed request, revoke the test permission, then recheck replay, subsequent reads and queued actions.

Match each material control to the enforcement point and a regression test. Record what passed, failed or could not be exercised against the specific revision. A missing critical check remains a release blocker. Preserve existing behavior for authorized users.
