---
name: ui-ux-spec
description: Write an implementation-ready interface specification with state transitions, copy, responsive behavior and accessible controls.
---
# Specify an interface

Use the approved flow, existing design tokens, component contracts and supported languages. Update the existing interface specification if a file is requested. Otherwise give the specification directly.

1. Define the user goal, entry conditions, permissions, initial data and observable end state.
2. For each interactive component, write a row per reachable state.

| State and trigger | Visible copy | Allowed actions | Focus and announcement | Recovery or next state |
|---|---|---|---|---|
| Saving after submit | Saving changes… | Prevent a second submit | Keep focus stable and announce status | Confirmation or recoverable failure |
| Save timed out | Checking whether your changes were saved | Check status | Announce uncertainty once | Reconcile before enabling retry |

3. Cover empty, loading, success, disabled, invalid input, denied access and network failure as applicable. Preserve entered data on recoverable errors. Include exact copy, labels, variables and locale variants required by the brief.
4. Describe responsive layout separately. Name token or component sources, reading order, collapse behavior, truncation and behavior at zoom. Specify keyboard controls, accessible names, visible focus, contrast and reduced motion.
5. Trace a successful path and an interrupted path end to end. Resolve unreachable states, missing transitions and ambiguous recovery. State any product decisions still needed to write acceptance tests.
