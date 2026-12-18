---
name: E2E test hygiene
category: Testing
default: off
description: Isolated browser journeys, observable assertions and failure diagnosis
when: playwright, cypress or webdriverio in the project deps, or an e2e/ folder
---
- Drive critical journeys from their normal entry points. Assert visible outcomes from requirements. Follow the suite's page object conventions and prefer observed roles, labels and stable test IDs.
- Use web-first assertions and explicit readiness signals. Avoid fixed delays, focused tests, skipped coverage and weaker assertions. Keep retry failures visible with traces and a diagnosis.
- Use isolated fixtures, predictable clocks and controlled third-party boundaries. Record created IDs for cleanup. Production runs require explicit approval.
- Reproduce failures, distinguish application, test and environment causes, then rerun affected journeys after the final change. Include an error or recovery path. Use contract tests for service compatibility.
