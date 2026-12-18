---
name: test-case-planning
description: Own verification when a user asks to check an app, even without a test plan. Choose and run unit, integration, contract and E2E tests by project type and risk. Reconcile runner reports.
---
# Design tests around decisions and effects

Read the requirement, public interfaces, nearby tests and relevant incident history. Establish expected outcomes independently of the implementation. Identify existing fixtures, supported clients, data owners, release criteria and how to run the tests. In planning mode deliver scenarios. When implementing, use the scenarios in the project suite.

Select [project profiles](references/project-profiles.md) from the actual entry points and risk. For automated checks, CI scheduling, report validation and test quality, follow the [automation guide](references/automation.md). When implementation is requested, execute the supported checks and diagnose failures instead of handing the user a list of commands.

## Own the technical work

When the user supplies only an idea or symptom, derive a risk inventory from their goal, authoritative examples and supported behavior. Translate each important outcome into at least one observable check before looking at implementation details. Choose the stack-appropriate test layers, environments, fixtures and quality targets yourself. For a disputed business rule ask what should happen in a concrete example. Keep testing everything independent of that answer.

| Scope | Agent responsibility |
|---|---|
| Plan or explain | Supply prioritized, verifiable examples. Keep planned and executed work distinct |
| Build, repair or “test it for me” | Prepare isolated data, write missing checks within scope, run the applicable suite, diagnose failures, fix authorized defects and retest. A test-only request permits checks and evidence. Product changes require that scope |
| Candidate review | Compare the required inventory to complete results on the actual build and supported targets. Hold any critical unverified path |
| Access or device unavailable | Exercise the nearest safe boundary, clearly label the substitute and finish other checks. Ask for the minimum secure access only if essential. A simulated provider or viewport leaves real delivery or physical device behavior unverified |

Keep subjective validation, accessibility judgments beyond tooling and owner-only actions specific. For example, ask whether the shop accepts late cancellations. Keep clock setup, concurrency and rollback testing with the agent. Prefer an approved device lab or sandbox where available. Give the user an outcome in their language and a way to try it, with the exact consequence of any remaining gap.

## Decide what can go wrong

Trace actor, action, data, state transitions, side effects and recovery. Prioritize irreversible changes, unauthorized access, financial impact, data loss, broken primary journeys and common regressions. Resolve material ambiguity in the expected behavior. Keep incidental UI text flexible unless exact wording is part of the requirement.

| Risk | Most direct check | Extra evidence when needed |
|---|---|---|
| Policy, parsing, calculations | Unit or property test for an invariant and boundary examples | Compare with hand-verified values, including units, timezone and rounding |
| UI states, focus, validation | Component test using accessible controls | Keyboard, screen reader, narrow layout or real device for behavior the runner cannot observe |
| Query, file, migration, transaction or IPC | Integration test with the real adapter and an isolated resource | Upgrade from supported old data, interrupted recovery, two independent writers |
| Versioned API or event | Contract tests from both sides, including an older consumer | Recorded fixture decoded by the real reader, error shapes and mixed-version rollout |
| Critical user outcome | End-to-end journey from the normal entry point | Verify visible result, fresh read of stored state, denial and recovery |
| Operational limit or degraded dependency | Controlled failure or representative load within approved limits | Compare latency, saturation, errors, correctness and recovery with baseline |

Use the lowest layer that can observe the failure. Add a cross-layer check for important wiring. Preserve existing end-to-end coverage. Use coverage gaps to find missing behavior and inspect what the assertions actually protect.

## Choose fixtures and assertions

- Partition valid and invalid inputs. Check the boundary itself and the nearest values on both sides. For permissions, combine actor, tenant, action and state in a decision table. For lifecycles include invalid and repeated transitions.
- Isolate accounts, clocks, storage, workers and external integrations. Stub third-party side effects at the boundary. Use the real component under test. Exercise retries, cancellation and timeouts where relevant. Synchronize concurrent requests explicitly.
- For each case capture the initial state, action, expected response, final state and effects that must never occur. Include cleanup, risk, layer and evidence. Reuse the existing tracker and stable IDs when present. Flag unknown behavior and proposals separately. Keep plan, actual execution, retry history and omissions distinguishable.

## Example — redeem a single-use code

For a contract valid until but excluding 12:00 UTC, set a controlled clock just before expiry and at the boundary. Use independent valid fixtures for each test. Verify a successful redemption writes one credit, expired or wrong-tenant attempts write none and a second redemption cannot add another credit. Start two independent transactions at the same time against one valid code. Require one winner, the documented rejection or replay for the other, one credit and one consumption record. Confirm a lost response followed by a retry under the supported key preserves the result.

Prove the case detects the intended defect with a failing baseline or a controlled change in a disposable copy. Run focused checks and affected journeys after the final edit. A case that only fails because setup is broken leaves the intended behavior unverified.
