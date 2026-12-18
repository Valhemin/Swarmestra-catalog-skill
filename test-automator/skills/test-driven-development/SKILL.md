---
name: test-driven-development
description: Implement a behavior change with a failing regression case, a minimal passing fix and a verified refactor.
---
# Test-driven changes

Choose a behavior observable through a real entry point. Reuse the test runner and fixture conventions. For splitting a complex scenario see [writing good tests](writing-good-tests.md).

1. **Red.** Express the requirement as a failing example. Run that exact case and verify the expected assertion fails. A syntax error, missing dependency or unrelated failure is a setup issue.
2. **Green.** Make the smallest implementation change that satisfies the contract. Rerun the new case and neighboring cases, including a boundary or failure input.
3. **Refactor.** Improve structure while keeping tests passing. Run the impacted suite after the last edit.

When code already exists, preserve it. For an existing fix, reproduce the old behavior against an isolated baseline when possible. If the new test passes immediately, check whether it would detect the original bug. Report any missing baseline evidence explicitly.

Use independent expected values. Exercise the actual persistence or concurrency boundary for a transaction rule. In a disposable copy, a small change to a critical condition should make the targeted test fail for the intended reason. Keep any such probe out of the product.

For a retry bug, simulate a confirmed write with a lost response and a second request. Assert the resulting record count and returned identity. Checking only the return code would miss duplicate writes.
