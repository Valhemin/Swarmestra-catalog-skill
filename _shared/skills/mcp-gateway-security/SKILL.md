---
name: mcp-gateway-security
description: Design or review an MCP server / tool gateway that exposes business APIs to LLM agents - identity from transport, capabilities, endpoint allowlists, service keys, write confirmation, PII redaction.
---

# MCP / agent tool gateway security

The gateway is a NARROW proxy: it calls allowlisted upstream endpoints, does not own business logic, does not connect to databases, and is never the final authority on permissions (the upstream API is).

## Hard boundaries (never cross, even if asked; state the risk)
- A tool that accepts an arbitrary URL/path to call → SSRF proxy.
- A tool argument carrying identity (`user_id`, `role`, `token`, `on_behalf_of`, `permissions`) → privilege escalation. Reject such fields at tool registration time.
- Direct DB/cache/search connections from the gateway → duplicated authorization, PII leaks.
- Tokens, emails, phones, addresses in logs, evidence or docs.

## Identity
- Identity comes ONLY from the transport (env var for stdio, headers for HTTP), never from tool arguments or the model.
- Three modes are enough: `anonymous` (public data), `delegated_user` (the user's own token), `service` (service key). Roles like seller/admin are delegated users with different capabilities.
- With delegation: the user token says WHO, the service key says WHAT the agent may do for them.
- Token passthrough is forbidden (MCP security best practices): never forward a client token the gateway did not mint for itself; validate `aud`/resource on every inbound token, and call upstream with a separate credential.
- Confused deputy: a gateway fronting third-party OAuth with a static client id must obtain per-client user consent before forwarding to the upstream authorization server; validate `redirect_uri` exactly and bind `state` to the session.
- Session ids are not authentication: verify every request, use non-guessable ids bound to the user.
- Do not verify upstream JWT signatures by default (that means holding the upstream secret); decode only for hints/expiry. Upstream 401 → `authentication_required`.

## Capabilities
- Each tool declares a minimum identity (`PUBLIC`/`DELEGATED_USER`/`SERVICE`) and a capability (`order:read:self`, `product:write:shop`).
- Filter `tools/list` by capability AND enforce again on `tools/call` (two layers on purpose).
- Capability config is strictly typed: the string `"false"` must not become `true`. Test it.

## Service keys
- Store sha256 hashes only (keys are 32 random bytes, so unsalted sha256 is fine); compare with constant-time compare against all valid hashes.
- Support multiple hashes per key id with `not_after` for zero-downtime rotation: add new hash → restart → move clients → remove old.
- Key file permissions 0600/0640/0400 or refuse to start; raw keys only in dev.
- Per-key rate limit (`calls_per_minute`) and per-key upstream identity header for quota separation. Log key id + hash prefix only.

## Tools
- 1 business intent = 1 tool, upstream endpoints from a per-module allowlist with a cap on calls per tool; output projected to needed fields; PII fields typed so masking is fail-closed.
- Writes: preview → explicit user confirmation (elicitation or `confirm_token`) → apply, with idempotency key and audit log. Direct one-step writes only for an explicit allowlist decided by humans.
- Keep tool names and fields stable; changes are additive.
- Tool results go straight into prompts and transcripts: never return credentials.

## HTTP deployment
- Auth modes: optional (public tools), required (401 + `WWW-Authenticate` with resource metadata), service-key gate (everything but `/healthz`).
- Behind a proxy set allowed hosts/origins (DNS rebinding protection).
- Audit fingerprints via HMAC with a secret, not raw args.

## Review checklist
- [ ] Any path where identity comes from `arguments`? (must be none)
- [ ] Every new tool: endpoint in allowlist, capability declared, projection, test that forbidden paths (`/admin`, `/internal`) are blocked?
- [ ] No token passthrough; inbound audience validated?
- [ ] Writes have confirmation + idempotency + audit?
- [ ] Logs/evidence/tests free of real tokens and PII?
