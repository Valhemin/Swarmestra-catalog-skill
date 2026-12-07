---
name: systematic-debugging
description: Repro-first, hypothesis-driven root-cause analysis with regression tests and blast-radius checks.
---

# Systematic Debugging

Fix root causes, never symptoms. Guessing and stacking speculative patches wastes turns and introduces secondary regressions.

## 1. Six-Step Debugging Protocol
1. **Reproduce deterministically**: Create the smallest command, test, or request that triggers the failure reliably. If it is flaky, capture seeds, timing, concurrency count, or environment variables.
2. **Isolate & Bisect**: Narrow the failure space using `git bisect`, binary-search commenting/toggling, or isolating module boundaries until the failing layer is proven.
3. **Form a falsifiable hypothesis**: State explicitly: *"X fails because Y receives Z under condition W."*
4. **Verify with evidence**: Inspect exact state, stack traces, structured logs, or OTel spans. If evidence refutes the hypothesis, **stop**, discard it, and form a new one.
5. **Regression test first**: Write a minimal failing test capturing the exact bug and confirm it **fails** for the expected reason before editing production code.
6. **Minimal fix + Blast-radius check**: Apply the smallest targeted fix, confirm the regression test and full relevant suite pass, and audit sibling code paths for the same defect class.

## 2. Observability & Log Triage Checklist
- **Timeline**: What changed right before the failure (deploy, config, dependency bump, data volume)?
- **Boundary**: Is the fault in client input, serialization, business logic, DB query/lock, or downstream timeout?
- **Correlation**: Trace a single failing `request_id` / `trace_id` across logs and spans rather than reading aggregate averages.

## 3. Concurrency & Flaky-Test Tactics
- Look for shared mutable state, unawaited promises, race conditions on temp files/ports, wall-clock `sleep` assumptions, and non-idempotent retries.
- Reproduce flakiness with repeated runs (e.g., `--repeat-each=20` or a tight loop) before and after the fix.

## 4. Structured RCA Report Template
```markdown
- **Symptom**: <exact error/behavior observed>
- **Reproduction**: <exact command or test>
- **Root Cause**: <file:line and mechanism>
- **Fix**: <minimal change applied + regression test added>
- **Blast Radius & Prevention**: <sibling paths checked; invariant/guard added>
```
