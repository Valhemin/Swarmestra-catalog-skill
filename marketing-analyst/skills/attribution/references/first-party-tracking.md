# Verify first-party attribution

The original attribution examples credit Tessa Kriesel for first-touch measurement, CRM reconciliation and account reporting. This adaptation uses consent-scoped joins and synthetic verification.

## Decide if linkage is needed

Start with the channel question. For campaign totals, use approved aggregate counts where possible. Inventory business records, first-party events, automatic tags, webhooks and existing destination mappings. Identify which data is collected before permission, after permission, at login, at logout and after withdrawal. Inspect cross-domain redirects for leaks. If purpose, authority or scope is unclear, keep optional joins disabled.

## A hosted booking example

1. In an isolated shop, use an approved campaign code from a bounded list. Store the permitted campaign, time, source and expiry with the first-party journey. Reject free text and personal values in campaign fields. Preserve a separate last-touch value if needed. Exclude internal and checkout redirects from acquisition classification.
2. Create the hosted booking through the supported integration. Keep the provider's object reference and the authorized campaign association in a restricted server-side store scoped to the shop and test environment. Prefer an existing native link. Keep personal, session, device and analytics identifiers out of outbound URLs, UTMs and referrers.
3. Authenticate callbacks using the provider's documented procedure. Check provider account, environment, object binding, freshness where supported and allowed state transition. Validate the resulting reservation or payment against the authoritative source. Handle duplicate, delayed and out-of-order delivery. Apply the business update independently of optional reporting.
4. At export time verify that collection and the join were authorized and remain eligible. Produce one permitted outcome for the confirmed transaction. Reconcile cancellation, partial refund or reversal against its original record. Keep unknown sources explicit. Unsupported joins stay unknown even when an adjacent click appears to match.
5. For approved identity-aware measurement, use the provider's own scoped opaque identifier contract. Verify actual merge and reset behavior with separate test identities. Avoid inferring shared identity from an address, email domain, IP or device. Suppress joins on withdrawal and apply the required deletion workflow. Test two people using the same browser.

## Reconcile before use

| Fixture | Expected result |
|---|---|
| Campaign visit, successful booking, repeat callback | One stored booking and one eligible conversion credited to that campaign |
| Direct visit, no permitted association | Booking appears in operational totals. Optional attribution remains unknown or excluded under policy |
| Denied or withdrawn while checkout is open | Booking still works. No optional export, buffered replay or downstream identity merge |
| Wrong shop or unrelated provider object | No cross-shop association or state change |
| Cancellation followed by a delayed confirmation | Reconcile to current authoritative state. Prevent duplicate revenue or a stale transition |
| Two platforms both credit a single sale | Preserve the two claims with their sources. Count one sale in the ledger |

Check the actual sink after its processing window. Compare cohorts, eligibility, currency, refunds, timezone, retention and match rates. A synthetic campaign verifies plumbing. Assess incrementality with an appropriate experiment. Use a controlled CRM preview before any authorized write. Record source, method, confidence, timestamp and verified account scope. Monitor the unknown share and delivery delay after rollout.

[GA4 identity lifecycle](https://developers.google.com/analytics/devguides/collection/ga4/user-id) · [Preventing personal data in Analytics](https://support.google.com/analytics/answer/6366371?hl=en) · [Stripe callback verification](https://docs.stripe.com/webhooks)
