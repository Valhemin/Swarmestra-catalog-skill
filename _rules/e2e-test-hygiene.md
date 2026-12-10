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
