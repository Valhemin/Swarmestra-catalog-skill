---
name: test-case-planning
description: Turn a feature brief into a reviewable test-case table before any test code - clarify, survey the real UI, cover 7 edge-case groups with ISTQB design techniques, stable case IDs.
---
# Test-case planning (no code at this stage)

Flow: brief -> clarify -> survey real UI -> case table -> human review -> only then automate.

## 1. Clarify the brief in ONE batched message
Ask everything missing at once, never piecemeal:
- Required or optional per field; length limits; forbidden characters.
- Exact wording of each error message; where the user lands after success.
- Dependencies on other features (needs login, a product, an existing order).
- Time rules (expiry, start/end windows): evaluated client-side or server-side? (client -> fake the clock; server -> set state through an API mid-test).
- File upload: allowed formats and sizes.
- Worst outcome if it breaks -> risk High/Medium/Low. High (blocks the user) -> smoke; else regression.
Unanswered -> write `UNCLEAR` in the doc. Never fill a guessed value.
Single screen vs multi-step flow: for a flow, list each screen, its URL, and how to reach it directly (API to seed state, stored session).

## 2. Survey the real UI (a survey, not a test run)
Record exactly what you see: fields, types, required markers, placeholders, button states, exact error text, navigation after success. Note locators (role > label > test id > text) and mark them "may change".
Brief and product disagree -> list under "Needs clarification". Do not decide which is right; it is often a bug found before any code.

## 3. Build the table
Columns: `Case ID | Title | Steps | Expected | Risk | Automated | Result | Notes`.
- ID `TC-<FEATURE>-<NNN>`: never changes, never reused after deletion.
- Multi-step flow: one section per screen; first section holds the end-to-end happy path.
- Cover the 7 edge-case groups (below). Group in brief -> as specified. Not in brief but applies -> add, tagged `[suggested]`. Not applicable -> say why.
- Automated: yes, or no with reason (real email, real device).
- Steps is never blank, including manual cases. Self-check before saving.
- Footer: `Total n · Automated a · Manual b · From brief x · Suggested y`.
- One case = one distinct check. No padding.

## The 7 edge-case groups
1. Happy path. 2. Empty / missing required. 3. Wrong format (invalid email, negative number, special chars). 4. Boundaries (min/max length, 0, max quantity). 5. Special account/data states (locked, expired, deleted, duplicate). 6. System/network errors (timeout, 5xx) - only if an API result surfaces in the UI. 7. Access control (no permission, logged out).
Responsive: ask whether this needs a full breakpoint sweep (new screen) or just mobile/tablet/desktop renders. Mobile vs desktop differences -> needs clarification, not a verdict.

## Pick a technique per input (ISTQB)
- Ranges/limits: equivalence partitions (one valid, one invalid each) plus boundary values (min-1, min, max, max+1).
- Several conditions combining to one outcome (roles x state x flag): decision table, one case per distinct rule.
- Status lifecycles (order, account): state transitions; cover each valid transition once and try the invalid ones.
- Test low-level cases at the cheapest layer (unit/API); keep the table's UI cases for user flows (test pyramid).

## Add when relevant
- Idempotency and concurrency: same request twice, double click, two users on the last item; expected result is one effect.
- Money/stock cases: rounding boundary, refund after partial discount, state after timeout or lost callback.
- Test data tiers: keep base data (static fixtures), per-test data (factory) and environment config separate; derive cases from real incident and production-bug history (regression-first), and tag each case with its layer.

## Microservice layering
For service-to-service behaviour pick the layer deliberately: unit and component tests (service with its own DB and stubbed neighbours) carry most cases; consumer-driven contract tests cover the interface (see `contract-testing`); keep few end-to-end flows on a shared stand. Prefer a disposable per-run environment (containers) over a long-lived shared stand that accumulates dirty state.

## Reviewing someone else's case list
Read the requirement and the existing specs first (name the files read). Output `| # | Group | Existing case | Suggested case |` plus "Needs clarification". Out-of-scope case -> ask, don't drop or add silently. Risks outside the 7 groups -> raise for a human, not a mandatory case.

## Never
Generate test code here. Invent an error message. Decide brief-vs-product conflicts. Assume the reviewer is done without an explicit "approved".
