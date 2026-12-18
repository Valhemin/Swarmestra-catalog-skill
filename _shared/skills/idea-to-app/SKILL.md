---
name: idea-to-app
description: Turn a plain-language product idea into an app or website, including requests like “làm app giúp mình, mình không biết lập trình”. Infer acceptance criteria and own verification through handoff. Use for a new product, first-use checks or questions about whether the app solves the user's problem.
---
# From an idea to a working product

Use the user's language. Work at the level of the requested outcome. Keep technical decisions, task tracking and evidence with the agent. A person describing their business can start with one sentence.

## Read the intent

| Request | Delivery boundary |
|---|---|
| Explore an idea or compare options | Explain the smallest useful outcome, trade-offs and a way to test the idea. Keep this a discussion |
| Define requirements, design or prototype | Supply the requested artifact. Label simulations, sample data, missing persistence and unresolved decisions |
| Build or finish a product | Implement and test each requested journey in the current role. Carry through to a working handoff, including fixes |
| Check an existing product or assess launch | Start from the actual build and user journeys. Run safe checks. Respect review-only scope |
| Publish or change live systems | Verify target, scope, authority, readiness and recovery before acting. Honor any stricter project controls |

If intent is unclear and implementing would materially change the workspace, offer a short choice between exploring and building. A request for ideas alone ends at the discussion. A request to build already authorizes ordinary local implementation and verification within scope.

## Derive the brief

1. Read prior decisions and the existing product, instructions and tests. Identify who needs what result and why. Describe how the person starts, knows it worked, recovers from a mistake and gets help. Include the operator's side when needed for the outcome.
2. Keep a short list of requested journeys. For each, record the starting state, action, visible result, durable effect, forbidden effect and evidence needed. Mark assumptions separately. Include access boundaries, sensitive information, money, external services and supported targets when relevant. Use an existing issue or task list. For small changes keep this inline.
3. Select reversible technical defaults from the project, or a supported minimal setup for a new product. Choose tooling, storage, architecture, test types and automation yourself. Preserve the user's constraints. Explain only choices that affect their experience, ownership, cost or ability to change course.
4. Ask only when a decision changes commitments, access, safety, cost or the core outcome and the answer is unavailable. Use one concrete situation, a recommendation and its consequence. For example, “Should a booking be confirmed immediately or after you accept it? I suggest approval first while your paper calendar is still in use.” Continue independent work, isolating the unresolved behavior. Keep speculative features out of scope.

## Check the product assumption

For a new product or a change to its main use, follow the [product validation guide](references/product-validation.md). Identify the current workaround, what would improve it and a possible cost to another person. Use existing evidence. Keep untested demand or usability assumptions explicit. Continue the requested build while feedback is unavailable.

## Build and test without a technical handoff

- Trace each journey through the real entry point, reusable components, owning operation and stored result. Reuse the project's contracts and conventions. Choose one owner for each policy. Handle pending, empty, denied, interrupted and retry states where relevant. Keep privileges on a trusted boundary.
- For a new project verify one complete journey from clean setup first. Start with an empty account when supported. Use normal permissions for setup, first use and the receiving side of any handoff. Reopen the result without a developer shortcut. For existing software reproduce the current behavior and protect compatible callers. Continue through every requested journey. Carry earlier requirements forward when new details arrive. On resume check actual files and rerun the relevant baseline before relying on prior progress.
- For each critical journey derive how the owner can tell it succeeded and what should warn them of a failure. Prefer existing records and a minimal health check. Explain in everyday terms what will be measured, who receives it, how long it is retained and any cost. Keep optional product analytics and marketing off pending authorization and applicable user choices. Test rejection, withdrawal, duplicate events and a missing signal. Use the installed product telemetry guide when available.
- **Own QA by default.** Before coding each path, derive checks from the brief, including the most harmful plausible failure. Create isolated synthetic fixtures. Automate decisions, actual storage and API boundaries, and critical journeys via the normal user interface. Exercise supported clients, accessibility, abuse-resistant permissions, concurrency, performance and recovery according to risk. Test the installed build where packaging matters. Use the project's runner and inspect the actual results and state.
- Keep payments, outgoing messages and production writes isolated. Use controlled substitutes or an authorized sandbox. Record exactly which boundary was exercised. If a device, account or approval is unavailable, finish independent checks and identify the specific remaining uncertainty. Request access through the supported secure flow only when necessary. Keep secrets out of chat.
- Reproduce failures, fix their owner within scope and rerun affected tests and the relevant suite after the final edit. Preserve assertions and failure history. Match planned outcomes to executed cases including skips, retries and unrun targets. Reserve human input for decisions, subjective judgments or a specific action requiring the owner's authority. Keep routine verification with the agent.

See the [booking example](references/booking.md) for a complete path, concurrent requests, policy decisions and release gaps.

## Deliver a usable result

Open the result from the user's normal starting point and try it with safe sample data. Prefer a tested local preview, package or existing authorized test link. Provide the shortest way to experience the result, one observed outcome and any material unresolved risk in plain language. Omit internal logs unless requested. If the preview expires, say how to reopen it.

- **Preview available** requires a verified way to try the delivered scope. Describe any simulated parts.
- **Hold launch** when required journeys, business policy, build identity, safety, reliability or recovery evidence is missing or failed. Name the consequence and the smallest action to resolve it. If verification is blocked, say which result remains unknown.
- **Recommend release** only after comparing the exact candidate, supported environments, tests, security, monitoring and rehearsed recovery with the applicable criteria. A recommendation confers no permission to publish.
- **Released** requires explicit authorization and confirmation of the live version and critical journey. Check agreed health signals and support routing for the observation period. Follow authorized stop and recovery procedures on degradation. Report rollout scope and any limits on observation.

After a permitted pilot, compare the actual outcome and any harm against the baseline for a comparable audience. Explain whether to expand, adjust or gather more evidence. For follow-up problems, accept a plain description of what happened. Use existing evidence to reproduce it safely, add the missing regression, repair the cause and recheck related journeys. Keep sensitive customer details out of diagnostics.
