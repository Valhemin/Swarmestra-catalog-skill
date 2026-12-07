---
name: ai-code-review
description: Senior AI-era code review and de-slopping focused on correctness, security boundaries, concurrency, and maintainability.
---

# AI-Era Code Review & De-Slopping

Review code with the skepticism of a senior engineer auditing stochastic/AI-generated output: syntax may look clean while subtle logic, security, or architectural flaws hide underneath.

## 1. High-Risk Defect Checklist
- **Hallucinated or stale APIs**: Verify every imported package, method signature, and config key exists in the installed dependency version.
- **Trust boundaries & security**: Check input validation, path traversal, command/SQL injection, authz checks, and secret handling. Never trust data from files, URLs, or tool outputs.
- **Silent failure & error swallowing**: Flag empty `catch` blocks, ignored return values, or broad fallbacks that mask real errors.
- **Concurrency & state**: Check for race conditions, missing locks/atomicity, stale closures, leaked timers/listeners, and non-idempotent retries.
- **Performance & queries**: Flag N+1 queries, unbounded loops/allocations, blocking sync I/O on hot paths, and missing pagination/limits.

## 2. De-Slop & Maintainability
- Remove dead code, unused imports, redundant wrappers, and verbose "what" comments that restate the code.
- Flag duplicated logic that should share a local helper, and overly deep nesting that should use early returns.

## 3. Structured Review Output
Group findings strictly by severity with file path, line range, and a concrete minimal fix:
- **Blocker**: Correctness bug, security vulnerability, data loss, or broken contract (must fix).
- **Major**: Performance issue, missing edge-case handling, or architectural drift (should fix).
- **Nit**: Naming, minor simplification, or style polish (optional).
