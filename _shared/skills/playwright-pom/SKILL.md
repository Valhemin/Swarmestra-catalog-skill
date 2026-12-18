---
name: playwright-pom
description: Build Playwright end-to-end tests with page objects, reliable locators, isolated fixtures and assertions on user-visible outcomes.
---
# Test a real browser journey

Read the runner config, suite conventions, target environment, existing fixtures and requirement. Inspect the actual route or rendered component to verify accessible names and roles. Reuse existing case IDs when a tracker exists. Keep assertions tied to the outcome.

## Set up the right boundary

- Use a fresh browser context and isolated app records per test and worker. Reuse authorized session fixtures for prerequisites. Exercise actual login when authentication is under test. Keep saved sessions, tokens, traces and personal data private.
- Seed unrelated prerequisites through the supported factory or API. Keep first-party behavior real for the path being verified. Control external services such as billing or email. Record the IDs of owned fixtures and clean them up on failure too.
- Match the existing page and component object pattern. Group repeated locators with meaningful actions. Keep business outcomes clear at the test site. For a single-use interaction prefer a direct locator to a pass-through wrapper.

## Exercise failure and recovery

For a rejected login, start with a known active test account. Submit an invalid fixture password, check the accessible error, verify the protected view stays unavailable and verify the user can retry. Submit valid credentials, confirm the expected destination and signed-in identity, then reload and check the session if persistence is required. Isolate lockout and expiry scenarios.

Prefer role and accessible name, visible label or an agreed test ID. Scope ambiguous locators to their region. Use auto-waiting assertions such as `await expect(page.getByRole('alert')).toBeVisible()`. Wait for the specific user outcome. Use a controlled clock for time-dependent behavior and observable signals for asynchronous work. Avoid fixed delays, broad timeouts and unchecked clicks.

## Establish the result

1. Run project checks and the focused spec from its normal entry point. Run the affected suite, including the supported browser or device matrix, after the final change. Preserve existing assertions during a page-object migration.
2. Compare planned and discovered cases with machine-readable results. Check exit status, environment, browser versions, skipped tests, worker failures and retries. A missing environment, filtered suite or zero expected tests executed leaves coverage unverified.
3. For a retry-only pass preserve the first failure and trace, reproduce with fresh data, vary order and parallelism, and inspect waits, shared records and clock assumptions. Fix the cause and repeat the original run. Keep retries visible. Never silence a failure by disabling a case or refreshing snapshots without reviewing actual behavior.
4. Inspect sensitive traces locally and cite sanitized evidence. For production data or external actions verify explicit authorization and fixture boundaries first.

[Playwright best practices](https://playwright.dev/docs/best-practices) · [Retries](https://playwright.dev/docs/test-retries) · [Accessibility](https://playwright.dev/docs/accessibility-testing)
