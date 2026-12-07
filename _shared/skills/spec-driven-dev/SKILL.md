---
name: spec-driven-dev
description: Enforce Specification-Driven Development (SDD), YAGNI architectural governance, and verification gates before coding.
---

# Specification-Driven Development (SDD)

Never jump straight from a vague request into production code. "Vibe architecting" creates hidden coupling, silent edge-case bugs, and throwaway abstractions. Lock down contracts, invariants, and verification gates first.

## 1. Compact Spec Template (Before Coding)
For any non-trivial feature, refactor, or API change, write a 10–20 line spec before touching code:
```markdown
- **Goal**: <measurable outcome>
- **Contracts (Inputs/Outputs)**: <types, schemas, CLI flags, HTTP status codes>
- **Invariants**: <what must ALWAYS hold true (e.g., idempotency, authz, monotonicity)>
- **Failure Modes**: <timeouts, invalid input, partial failure -> fail closed / explicit error>
- **Non-Goals**: <what is explicitly out of scope>
- **Done Gate**: <exact test, type-check, lint, or build commands that must pass>
```

## 2. Ambiguity & Assumption Gate
Before writing code, surface hidden assumptions around:
- **Auth & Trust Boundaries**: Who can call this? What inputs are untrusted?
- **State & Concurrency**: What happens on concurrent requests, retries, or partial writes?
- **Compatibility**: Are existing callers, stored data, or migrations affected?
If an ambiguity changes the architecture or user-visible behavior, resolve it first—never guess silently.

## 3. YAGNI Decision Ladder
Apply the simplest solution that satisfies the current spec:
1. **Reuse** an existing helper, module, or pattern in the repository.
2. **Inline** a small, local function if used in one place.
3. **Extract** a shared helper only when 2+ real call sites share identical logic.
4. **Abstract** (interfaces, plugins, config schemas, new dependencies) **only** when a concrete, immediate requirement demands it—never for hypothetical future flexibility.

## 4. Architectural Boundary Checks
- Keep transport/UI, domain logic, and persistence separated cleanly.
- Treat agent prompts, schemas, and rules as architectural artifacts: version them, keep them minimal, and review them with the same rigor as code.

## 5. Anti-Patterns to Reject
- **Premature abstraction**: Generic factories, unused feature flags, or wrapper classes around a single implementation.
- **Silent fallback**: Catching errors and returning `null`/`[]`/`true` to hide a broken invariant.
- **Unverified Done**: Claiming completion without running the Done Gate commands after the final edit.
