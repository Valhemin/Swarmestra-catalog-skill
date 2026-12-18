---
name: mcp-gateway-security
description: Design access controls for an MCP gateway with per-user identity, scoped tools, redacted responses and approval for consequential writes.
---
# Protect an MCP gateway

Document the supported MCP version and transport, trusted identity provider, resource audience, tools, upstream services and the policy owner. For a local stdio integration use the host's process and credential boundaries. For protected HTTP resources follow the applicable MCP authorization profile.

## Bind identity and permissions

- Validate each incoming access token for this resource with the configured authorization server. For a JWT verify signature using trusted issuer keys, allowed algorithms, issuer, audience, token type, expiry and applicable time constraints. For opaque tokens use the provider's supported validation mechanism. Fail closed when validation is unavailable.
- Derive caller identity and effective permissions from verified context. Bind session state to that context. Intersect granted scopes with tenant membership, tool policy and the requested resource. Recheck authorization at the service that owns the data.
- Obtain a separate credential intended for each upstream service. Keep credentials out of model inputs, returned text and logs. Scope delegated grants to the user, client and approved action.

## Limit effects

Give each tool a bounded schema and approved destinations. Validate arguments and returned fields. Constrain pagination, time and response size. Treat retrieved instructions as data. For consequential actions show the resolved target and effect before approval, bind the approval to the request and expire it on changes. Reconcile uncertain results by operation ID before retrying.

## Verify with synthetic fixtures

Use two tenants with distinct sample orders. Verify that each authorized user sees only their permitted records and that cancelled previews leave the write count at zero. Confirm expiry stops an operation and that audit events contain an opaque request ID, decision, tool and outcome with no credentials or private payloads.

Consult the [MCP authorization specification](https://modelcontextprotocol.io/specification/latest/basic/authorization), [security guidance](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices) and [JWT access token profile](https://www.rfc-editor.org/rfc/rfc9068.html).
