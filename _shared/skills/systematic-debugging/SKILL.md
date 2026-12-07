---
name: systematic-debugging
description: Repro-first, hypothesis-driven root-cause analysis with regression tests and blast-radius checks.
---

# Systematic Debugging

Fix root causes, not symptoms. Never guess-and-patch blindly.

## 1. Reproduce & Isolate
- Establish a deterministic, minimal reproduction command or test case before touching production code.
- Capture the exact failure signal: stack trace, exit code, structured logs, or OpenTelemetry/trace span.
- Narrow the search space using binary search (`git bisect`, toggling flags, or isolating module boundaries).

## 2. Hypothesis-Driven Investigation
- Form a specific, falsifiable hypothesis: *"X fails because Y receives Z under condition W."*
- Inspect the relevant state and data flow to confirm or refute the hypothesis. If refuted, stop and form a new one—do not stack speculative fixes.

## 3. Regression Test First
- Write a minimal failing test (unit, integration, or reproduction script) that captures the exact bug and verify it **fails** for the expected reason.
- Apply the smallest targeted fix to the root cause.
- Verify the regression test and the surrounding test suite **pass**.

## 4. Blast Radius & Prevention
- Check all callers, sibling code paths, and edge cases (nulls, concurrency, retries, error paths) for the same defect class.
- Confirm no unrelated behavior regressed, and leave a concise note or invariant check so the bug cannot silently recur.
