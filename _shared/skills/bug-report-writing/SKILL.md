---
name: bug-report-writing
description: Turn a reproducible failure into a developer ticket with environment, minimal steps, expected behavior, actual result and redacted evidence.
---
# Write a reproducible issue

Identify the smallest failing journey. Check existing issues and separate product behavior from test setup, network and environment failures. If reproduction is incomplete, state the observed symptom and missing evidence as a triage note.

- Title the issue with the action, condition and visible symptom. Explain user impact, frequency with a denominator, and any workaround.
- Record build, browser or device, environment and starting state. Use a fixture label or account role. Redact personal data, tokens and session identifiers from links, screenshots and traces.
- Give numbered steps starting from a clean state and the smallest triggering input. Quote the expected behavior from the requirement, then state the actual result and first point of divergence.
- Include the strongest evidence and a nearby passing control. Group variants only when the failure and remedy are shared. Label suspected causes as hypotheses.

Replay the instructions as a second user would. After a fix, verify the original case and one adjacent case on the candidate build. Return the draft or retest outcome. Create, reopen or close an external ticket only with authorization.
