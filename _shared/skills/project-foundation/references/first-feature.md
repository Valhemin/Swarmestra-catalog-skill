# Example — save a private draft

A signed-in user saves an edited note and sees it after reopening. A rejected save preserves the edit locally and leaves the stored version unchanged. This example assumes optimistic versioning and tenant isolation. Choose the actual product's contract first.

## Map one request

| Decision | Owner | Contract |
|---|---|---|
| Layout, focus and pending feedback | Draft editor using the shared form controls | Preserve unsaved input during a conflict. Derive the button state from the active request |
| URL and transport | Draft route and existing client | Parse the draft ID and expected version. Map typed errors to the agreed response |
| Access and policy | Save operation on the trusted service | Derive actor and tenant from the session. Authorize the draft before exposing its version |
| Atomic update | Draft repository | Scope the update by tenant, ID and expected version. Advance the version once or report a conflict |

Keep the domain rule independent of the view and transport. An editor and quick-save action can call the same operation. The common button knows its disabled and pending state. Only the draft feature knows the save endpoint or conflict policy.

## Turn decisions into checks

1. With version 7 stored, save valid content once. Verify version 8 and the exact content via a fresh read. Check an empty or oversized value according to product limits.
2. Submit two different edits against version 7 in a disposable database. Assert one success and one conflict, version 8, and persisted content matching the winner. Control the start with a synchronization point.
3. Try the same operation with a different tenant's test identity. Check the documented denial, absence of private fields and absence of writes or notifications. Preserve expected audit records.
4. Drive the editor from the actual route. On conflict keep the draft and expose the recovery action. Resolve the conflict, save, reopen and verify keyboard focus and visible content. Verify one other user of any changed shared control.
5. Run the packaged app with a clean test profile. Verify a missing required setting produces an actionable redacted error. After configuration, repeat a save and reopen. Document commands that actually passed.

## Keep the project map short

For this example the agent entry points to the architecture page. That page names the editor route, save operation, repository, version rule, dependency direction and checks. Each reference uses the actual path or symbol. A developer changing the conflict rule should find the same decision and test from either user entry point.
