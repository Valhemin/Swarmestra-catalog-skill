---
name: product-telemetry
description: Implement or verify tracking across an app, from user journeys and conversion events to production metrics, logs, traces and alerts. Use for questions like “khách bỏ bước nào” or “làm sao biết app đang lỗi”.
---
# Measure the product and its health

Start with the decision the owner will make. Inspect the current entry points, business records, consent controls, analytics SDKs, tag containers, auto-capture, collectors, dashboards and alerts. Identify duplicates and missing paths before adding code. For a review, stay read-only. For a build, implement and test applicable controls with project tools. Default to local synthetic verification when a provider, policy or budget is undecided.

## Choose evidence by purpose

| Question | Evidence | Decision |
|---|---|---|
| Did the reservation succeed? | Authoritative stored state and transition history, reconciled with the provider if relevant | Confirm once, repair an ambiguous result or allow a safe retry |
| Where do people stop? | Eligible journeys reaching each step, completion within a defined window, recoverable failures and time to finish | Inspect the first step losing people and verify a proposed fix |
| Do customers come back? | Activation milestone, cohort start, repeat meaningful use at a product-appropriate interval and eligible population | Compare cohorts of equal maturity and consider selection bias |
| Which channel led to sales? | Permitted campaign attribution, unique confirmed orders and net value after corrections | Compare like windows, report unattributed outcomes and avoid claiming causation from attribution |
| Is the service healthy? | Traffic, successful completions, error rate, latency distribution and resource saturation by release | Investigate, stop expansion or recover based on agreed user impact |
| Who changed access? | Restricted audit trail of actor, operation, allowed resource reference, decision and time | Investigate changes and verify enforcement under the applicable audit policy |

Use the available evidence first. A local tool can use local diagnostics and opt-in export. A public site may need aggregate visits and form delivery. A paid service needs durable transaction reconciliation. Keep optional analytics, operational diagnostics and protected audit trails distinct in purpose, access, retention and failure handling. Select a small set that drives action. Avoid installing vendors, enabling replay, starting paid ingestion or changing live settings on the strength of a general build request.

## Design and implement

1. For each metric identify the population, unit of analysis, numerator, denominator, eligibility, time zone, observation window, exclusions, source, owner and action. Distinguish people, sessions, attempts and completed transactions. Separate test, staff and synthetic traffic. Mark insufficient observations and consent-related gaps. Use an explicit unknown group.
2. Define each event's owner, trigger, forbidden triggers, stable name, version, occurrence time, delivery identifier, allowed properties with types and units, purpose, destination and retention. Map to provider conventions at one adapter. Check existing automatic events and page navigation. Keep a shared typed event contract and test it with the supported readers. Plan additive changes, mixed versions and retirement of the old definition.
3. Capture intent at the interaction. Emit completion from the authoritative transition after success. Preserve one logical identifier across retries, with separate identifiers for distinct actions and corrections. For critical delivery use durable transaction-linked records, an idempotent consumer and reconciliation. Keep cancellation, rejection, refund and reversal distinct. Treat optional analytics failures as recoverable, with bounded buffering, timeout, expiry and a visible dropped-event signal.
4. Apply approved purpose-specific permissions before initializing optional collectors, persisting identifiers or exporting. With unknown permission keep optional collection off. Check again before flushing and on server-side forwarding. On withdrawal stop new collection, discard pending optional events, reset identity and apply the required retention or deletion workflow. Verify sign-out and account switches on shared devices. Never reconstruct denied journeys with fingerprinting, server forwarding or inferred identity.
5. Use allowlisted fields and minimize at source. Remove tokens, raw URLs and queries, cookies, free text, form values, personal details, request bodies and model inputs from analytics and diagnostics. Inspect automatic SDK fields, error messages, headers and outgoing network traffic. A hashed address can remain identifying. Limit access, exports, retention, event volume and cost. Validate platform disclosures against the actual shipped dependencies and destinations.

## Verify through the real entry point

Read the [verification example](references/verification.md) for the booking funnel, privacy tests and local event checker. Use the [operations guide](references/operations.md) for release dashboards, service objectives, alert rehearsal and incident triage.

Run applicable checks yourself. Use a fresh test profile and an approved test sink. Verify the raw outbound payload, destination receipt and final report independently. Compare eligible confirmed outcomes with the same population and time window after the delivery allowance. Account for rejected, late, duplicate, missing and corrected records. A local capture proves only the boundary observed. Preserve redacted evidence and any unknowns.

Explain in ordinary language which question can now be answered, the observation period and limits, the signal that warrants action and what happens next. Hold launch for a privacy violation, unverified required control or inability to detect a critical failure. Where an optional measurement is unavailable, verify it is disabled safely and describe the impact on reporting.
