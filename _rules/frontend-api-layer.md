---
name: Frontend API layer
category: Structure
default: off
description: Frontend apps that call an external backend - typed service layer, no raw fetch in components, stay on the existing stack
when: web frontend (React/Next/Vue/Svelte) that calls a separate backend API
---
- Locate the existing client, request types and server boundary before adding a call. Reuse the project's configuration and supported transport. Keep service credentials server-side.
- Validate external responses. Map auth expiry, validation, empty results, timeout and offline errors into distinct UI states. Avoid exposing raw server messages.
- Scope cache keys by user and parameters. Invalidate on confirmed writes. Prevent a late response from replacing current state after navigation or account changes.
- Preserve user input when requests fail. Retry writes only with a safe idempotency contract. Test double submission, recovery, cancellation and out-of-order responses using realistic fixtures.
