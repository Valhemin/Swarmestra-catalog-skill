---
name: spec-driven-dev
description: Enforce Specification-Driven Development (SDD), YAGNI architectural governance, and verification gates before coding.
---

# Specification-Driven Development (SDD)

Never jump straight from a vague request into production code. Prevent "vibe architecting" by locking down contracts, boundaries, and verification criteria first.

## 1. Specification Gate (Before Coding)
For any non-trivial change, define:
- **Inputs & Outputs**: Exact types, schemas, CLI flags, or API contracts.
- **Invariants & Failure Modes**: What must always hold true, and how errors/timeouts/invalid inputs must fail (fail closed, explicit errors, no silent fallbacks).
- **Non-Goals**: What is explicitly out of scope for this change.
- **Hidden Assumptions**: Surface ambiguities (auth, concurrency, backwards compatibility, data migration) and resolve them before writing code.

## 2. YAGNI & Architectural Governance
- **Minimum viable abstraction**: Do not introduce new layers, generic factories, feature flags, or third-party dependencies unless a concrete, immediate requirement demands them.
- **Reuse existing patterns**: Follow the repository's established helpers, error conventions, and module boundaries.
- **Prompt-Architecture Coupling**: Treat agent rules, schemas, and workflow specs as architectural artifacts—keep them versioned, minimal, and consistent with the codebase.

## 3. Execution & Verification Gate
- Break implementation into small, verifiable increments.
- Define the exact **Done Gate** upfront: which unit tests, type-checks, linters, or E2E checks must pass after the final edit.
- No task is complete until the Done Gate commands have been run post-edit and observed passing.
