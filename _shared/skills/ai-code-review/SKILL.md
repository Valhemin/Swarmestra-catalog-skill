---
name: ai-code-review
description: Senior AI-era code review and de-slopping focused on correctness, security boundaries, concurrency, and maintainability.
---

# AI-Era Code Review & De-Slopping

Audit code with the skepticism of a senior engineer reviewing stochastic/AI-generated diffs: syntax and formatting often look spotless while subtle logic, security, or architectural defects hide underneath.

## 1. High-Risk Defect Taxonomy
1. **Hallucinated or Stale APIs**: Verify every new import, method name, flag, and config key exists in the installed dependency version (check `package.json`/lockfile/`.d.ts`).
2. **Trust-Boundary & Security Flaws**: Check input validation, path traversal (`../`), SQL/command injection, SSRF, authn/authz enforcement, and secret exposure in logs/responses.
3. **Silent Error Swallowing**: Flag empty `catch {}`, `|| true`, broad fallbacks returning default values, or unlogged rejections that mask real failures.
4. **Concurrency & Resource Leaks**: Check for TOCTOU races, non-atomic read-modify-write, missing locks, unclosed streams/handles, leaked timers/listeners, and non-idempotent retries.
5. **Performance & Hot-Path I/O**: Flag N+1 queries, unbounded loops/in-memory buffering, blocking sync I/O on request paths, and missing pagination or timeouts.
6. **Contract & Edge-Case Drift**: Check null/empty/zero/unicode inputs, timezone/DST boundaries, off-by-one pagination, and backward compatibility with existing callers/data.

## 2. De-Slopping Rules
- Flag and remove dead code, unused imports, redundant pass-through wrappers, and over-engineered abstractions with a single caller.
- Remove verbose "what" comments that merely restate the next line; keep only non-obvious "why" comments and public docstrings.
- Consolidate duplicated blocks into one parameterized local helper.

## 3. Structured Review Output Template
Group findings strictly by severity, citing exact `file:line`, impact, and a minimal concrete fix:
```markdown
### Blocker (must fix before merge)
- `[file:L10-L25]` <defect + concrete failure scenario> -> **Fix:** <minimal change>

### Major (should fix)
- `[file:L40]` <performance/edge-case/maintainability issue> -> **Fix:** <minimal change>

### Nit (optional)
- `[file:L55]` <naming/simplification>
```
If no issues are found, state **No Blockers/Majors** and list the exact files and checks verified.
