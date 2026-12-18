# Select checks from the actual data flow

## Browser and identity

Use the project's maintained authentication and session libraries. For cookie sessions use appropriate Secure, HttpOnly and SameSite settings, narrow cookie scope and framework CSRF protection for state changes. Rotate the session identifier after authentication or privilege changes. Enforce expiry and logout on the trusted side. Restrict credentialed cross-origin requests to approved origins. Keep sensitive responses out of shared caches.

Test a normal login and logout, a session that expires between form load and save, and an account switch with a pending response. Check that the old identity cannot read new data and the new identity cannot see the prior user's cached response. Verify a rejected write leaves server state unchanged.

## API, background work and storage

Use the same policy owner for route, job and alternate clients. Bind lookups, writes, pagination and deduplication to the right scope. Avoid exposing protected fields through errors, counts or cached results. Define the authorized identity for a queued job and what happens if the requesting user's rights change.

| Example for a private export | Result to confirm | State to inspect |
|---|---|---|
| Active member requests their own data | Only permitted fields returned | One authorized job, bounded retention |
| Member of a different tenant requests that export | Project-defined denial without private metadata | No data returned or new job created |
| Rights removed while work is queued | Policy enforced before materialization and retrieval | No unauthorized download or notification |
| Retried request after timeout | Documented replay or conflict | No duplicate delivery or cross-account result |
| Worker or storage failure | Recoverable redacted error | Temporary data expires and no false success event |

Use approved paths and storage APIs, generated object names and explicit bounds for uploads. For server-initiated network requests, constrain destinations, redirects and resource use to the supported integration. Use safe libraries for rendering untrusted data. Test expected rejection with harmless fixtures.

## Dependencies and delivery

Review lockfile changes against the intended package, maintained source, version and transitive dependencies. Use the project's secret, dependency, static-analysis and artifact checks. Review unresolved results for actual exposure and fixes. Record tool errors, stale inputs or uncovered components separately from clean results. Require a named owner, scope and expiry for project-approved exceptions.

Minimize CI permissions. Separate untrusted changes from privileged build and release jobs. Pin executable workflow dependencies to reviewed immutable revisions where supported. Use short-lived scoped credentials. Keep secrets out of command output, debug logs, caches, test captures and build layers. Inspect the final package inventory, including generated files. Verify the artifact digest, source revision and builder against trusted provenance independently of the artifact.

[OWASP threat modeling](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html) · [Session management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [Secrets](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) · [SLSA verification](https://slsa.dev/spec/v1.2/verifying-artifacts)
