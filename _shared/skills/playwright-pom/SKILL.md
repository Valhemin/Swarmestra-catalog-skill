---
name: playwright-pom
description: Write, refactor and run Playwright e2e tests with Page Objects - real locators only, one behaviour per test, case-ID annotations, run green before handoff.
---
# Playwright e2e with Page Objects

## Before writing
- Read the requirement and the case table; expected result unclear -> ask, never define it yourself.
- Login needed? Use the existing auth fixture/storage state. Test data from one data file per feature.
- Dependencies set up by priority: existing Page Object > simple API call > full UI path.
- Never invent a locator: reuse surveyed ones, open the real app (codegen), or ask for the exact label.

## Page Object
- One class per feature/screen, extends the base page. Locators `private readonly`.
- Public methods named for business intent (`login()`, `addToCart()`), never `clickButton2`.
- Assertion targets exposed through getters (`getErrorMessage()`). NO `expect()` inside a Page Object.
- Locator priority: getByRole > getByLabel > getByTestId > getByText. No CSS/XPath chains unless nothing else works.

## Spec
- Body = Page Object calls + `expect`. No raw locators (lint it).
- Name = behaviour + expected result. Tag `@smoke` (main flow, fast) or `@regression`.
- Annotate the case ID from the table (`annotation: [{ type: 'case', description: 'TC-LOGIN-001' }]`); never invent an ID.
- Independent tests, any order, no shared data between tests. Each test checks one behaviour and has an assertion.
- Auto-waiting assertions only; no `waitForTimeout`. No `test.only`; `test.skip` needs a reason.
- Multi-step flow: write the end-to-end spec first, then per-screen edge cases entering via direct state setup.
- Isolation: each test builds its own data through a factory/API with unique values (no shared rows) and gets a fresh browser context.
- Prefer web-first assertions (`await expect(locator).toBeVisible()`), never `expect(await locator.isVisible())`.
- Created real data -> record it (type, id, how to delete) for cleanup.

## Refactoring a generated raw spec
Move locators into the Page Object, group consecutive actions into intent methods, keep test names and assertion intent. Never weaken an assertion to make it pass; if the refactor breaks it, report.

## Run
1. `tsc --noEmit` + lint clean.
2. Run the single spec for real against the target env. Never hand off a test that has not passed once.
3. Full suites: ping the environment first; down -> report "environment down, not run" instead of a wall of timeouts.
4. Production target -> confirm first (tests create real data). Never commit a temporary base URL.
5. Read the machine summary (JSON reporter), not raw logs or traces. Group failures by cause; read at most a couple of diagnostics per cause.
6. Keep the case table in step with the specs in the same change (every automated row has a spec, every spec id has a row).

## Flakiness policy
- Retries only in CI (1-2) with `trace: 'on-first-retry'`; a test that passes on retry is flaky, not green: report it.
- Quarantine a flaky test (tagged, tracked with an owner and deadline, run outside the blocking gate); never silently retry or skip it. Fix causes: shared state, unawaited async, time, network, order.
- Shard large suites across CI machines and merge the reports; keep workers independent.

## Feature removed or redesigned
Ask first: removed (delete specs, pages, archive cases) or redesigned (update in place)? Never delete on assumption.

## Stability extras
- Stub or record third-party calls (payment, SMS, maps) at the network layer; assert on your own contract, not the vendor sandbox's uptime.
- Mock the clock for time rules; seed state through API, not through long UI paths. Track suite duration and flake rate per test as metrics; a test above its time budget is split or moved down the pyramid.
