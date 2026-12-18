# From the first build to a controlled deployment

Start from the repository's actual delivery channel, supported platforms, observed usage and owner constraints. Use the hosting and deployment features already available. A local-only product can ship a verified package. A static site can use a small managed host. Introduce new services only for a concrete requirement. Keep resource creation, spending and production changes within explicit authorization.

## Prepare before launch

| Area | Verify against the candidate |
|---|---|
| Ownership and access | Control of domain, hosting, source, signing, billing and recovery accounts. Confirm least privilege, strong authentication, backup access and a working recovery contact. Test owner access through the approved sign-in flow |
| Environments | Separate development, test and production identities, stores, queues, OAuth clients, storage buckets, analytics destinations and payment or messaging credentials. Check required settings and fail clearly on a missing secret. Compare configuration names and safe values without exporting secrets |
| Delivery | From a clean checkout run the same checks as CI, dependency and secret scans, supported target builds, signed package or provenance checks. Promote an immutable artifact. Check that untrusted branches cannot read production credentials. Prevent concurrent promotions, stale deploys and repeated migrations |
| Public entry | Check DNS ownership, TLS issuance and renewal, redirects, canonical host, cache invalidation, headers, secure cookies, allowed origins, authentication callbacks, deep links and direct reload. Test dynamic and private content against stale or shared caches. Verify deliberate search visibility for public pages and access controls on previews |
| Runtime | Validate startup and configuration, readiness before accepting work, liveness, timeouts, graceful draining, cold start and resource ceilings. Avoid restart loops caused by a temporary downstream outage. Exercise a dependency outage, cancellation and retry in staging |
| Data | Verify access isolation, encryption and retention. Rehearse upgrade, compatibility, interrupted migration and recovery. Restore a backup into an isolated target and check representative records. Compare actual recovery time and data loss with the owner's tolerance. Plan reconciliation of writes made after the snapshot |
| Integrations | Verify sender ownership and delivery to a test inbox where applicable. Test callback signatures, delayed or repeated events, refunds and failed fulfillment in provider sandboxes. Check allowlists, rate limits, expiry, quota and provider outage behavior. A fake success leaves provider receipt unverified |
| Visibility and privacy | Match actual SDKs, destinations, stored fields, retention, consent choices and deletion paths to approved policy and disclosures. Verify required alerts, last update, log access and redaction. Keep optional measurement disabled until authorized and tested |
| Cost and abuse | Estimate request, compute, media, storage, egress, monitoring, model and messaging costs for typical and peak use. Check quotas, safe request limits, per-tenant budgets and alerts. Test a bounded overload and a safe degradation path. Billing notifications may arrive after usage |
| Support | Test sign-in recovery, help links, error messages and contact routing with synthetic data. Identify who can halt traffic, restore service, reconcile affected records and communicate an incident. Keep a concise runbook available during an outage |

## Tailor the checks

- **Web and API.** Use the real public route in an authorized staging environment. Check asset versions after a rollout and rollback, privileged endpoints, browser compatibility and a submitted record after reload. Verify health through the entry proxy as well as from the process.
- **Background work.** Verify schedules, time zones, single execution where required, duplicate jobs, poison messages, dead-letter handling, safe replay, alert on a missed run and drain before termination.
- **Mobile and desktop.** Test the signed distributable on supported targets, fresh install, upgrade, offline use, local data migration, permission refusal, crash diagnosis with private symbols, update rejection and forward repair. Verify store privacy disclosures and staged distribution controls.
- **AI services.** Compare model, prompt and tool versions against held-out cases. Exercise unavailable providers, tool permission boundaries and bounded usage. Verify graceful fallback, escalation and a way to disable an unsafe path.

## Check the actual launch scope

Review each relevant area against the product's audience, markets, channel and promises. Keep an explanation for exclusions. Use an owner and a retest condition for unresolved requirements. Verify obligations against current authoritative sources with the appropriate reviewer when needed.

- **User access and support.** Exercise first use, sign-in and recovery, account closure, supported languages and critical tasks with keyboard, zoom and relevant assistive technology. Verify routes for reporting problems or requesting an accessible alternative. Record the precise human judgment still needed.
- **Personal data and commercial commitments.** Match published notices, consent, retention, export, deletion and restored backups to observed behavior. Check licensing and distribution rights for code, assets and data. For paid products verify the displayed price and currency, receipts, renewal or cancellation, refunds, disputes and reconciliation with the provider in test mode.
- **Incident drill.** Simulate a critical outage or suspected disclosure with synthetic records. Check detection, acknowledgment, escalation if the first responder is unavailable, scoped containment, evidence preservation, recovery and a customer update draft. Identify who determines any notification duty and timing. Recheck the affected user journey and add a regression case. [NIST incident response guidance](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- **Promotion and handover.** Immediately before release, compare resolved target, revision, artifact, flags, configuration and migration state with the tested snapshot. Stop on a mismatch, a superseding deployment, an expired exception or missing critical evidence. Reassess affected checks after a change. Keep recovery access independent of the affected application.

## Make the launch decision

1. Identify each required check, exact artifact and configuration, environment, expected outcome, evidence, observation time and owner. For a first launch ask practical questions only where essential, such as how many appointments the shop can reconstruct if data is lost. Derive technical procedures from the answer. Record unmeasured assumptions.
2. Hold if a required check fails, evidence is stale or missing, or consequences cannot be contained. For a genuinely optional dependency, rehearse the disabled path and explain the reduced feature set. Distinguish a verified preview, a prepared candidate and a live release.
3. For an explicitly authorized deployment, use the [rollout and recovery sequence](rollout.md). Verify the active version, routing, one permitted synthetic journey, durable outcome and expected alerts at each step. Observe user impact and delayed work before expanding. Stop on agreed thresholds or lost visibility. Confirm recovery independently.
4. Give the owner an accessible entry point, current status, what to watch and whom to contact. Verify how to renew certificates and credentials, update dependencies, check backup freshness and budget, and repeat recovery drills under the project's operating schedule.

[GitHub environment protection](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments) · [Kubernetes probes](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/) · [AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html) · [Stripe webhooks](https://docs.stripe.com/webhooks)
