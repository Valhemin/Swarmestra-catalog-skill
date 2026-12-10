---
name: E2E test hygiene
category: Testing
default: off
description: Browser e2e suites - Page Objects, real locators, no sleeps, independent tests, never fake a pass
when: playwright, cypress or webdriverio in the project deps, or an e2e/ folder
---
- Page Objects hold locators and intent-named methods; specs hold calls and assertions. No `expect` in Page Objects, no raw locators in specs.
- Locators by role > label > test id > text. Never invent one; read it from the real UI.
- No fixed sleeps; use auto-waiting assertions. No `.only`; every skip has a reason.
- Tests are independent and order-free; each checks one behaviour and asserts something.
- Never weaken or delete an assertion to make a test pass. A failing test is reported, not silenced.
- Expected results come from the requirement or a human, never from what the product currently does.
- Data created on shared environments is recorded for cleanup. Production runs need explicit confirmation.
- A test is done only after it has run green for real at least once.
- Web-first assertions only; each test creates its own uniquely named data via a factory or API, never shared rows.
- Retries only in CI, with trace on first retry. A pass-on-retry is flaky: quarantine it with an owner, never hide it.
- Stub third-party services at the network layer; mock the clock for time-based rules; seed state through APIs rather than long UI paths.
- Track flake rate and suite duration; failures are triaged by cause (product bug, test bug, environment, data) so they get owners.
- Do not use e2e to verify service interfaces; cover those with contract tests and keep e2e for a few critical user journeys.
