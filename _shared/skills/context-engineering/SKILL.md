---
name: context-engineering
description: Curate high-signal context, isolate sub-agent state, verify dependency versions, and avoid context drift.
---

# Context Engineering

Treat the context window as a finite, high-signal working set—not a dump. Attention degrades as irrelevant tokens accumulate ("context rot"). Optimize **signal per token**, not raw token volume.

## 1. Search-Before-Read Protocol
1. **Locate first**: Run `rg -n` / `grep -rn` or symbol search to find exact file paths and line numbers before opening any file.
2. **Read narrowly**: Open only the target function or block (`StartLine`..`EndLine`, typically 40–150 lines). Never read entire multi-hundred-line files unless editing the whole file.
3. **Never re-read**: Do not re-read a file you just edited or already inspected in this session unless an external process modified it.
4. **Filter noisy outputs**: Pipe long test/build logs through `tail -n 60` or `rg -n "FAIL|ERROR|error:"` instead of pasting megabytes of stdout.

## 2. Version-Grounding Protocol (Zero Stale-API Hallucination)
Before calling any framework, SDK, or CLI API:
- Read the project's manifest (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`) and lockfile (`package-lock.json`, `uv.lock`, `pnpm-lock.yaml`) to confirm the **exact installed major/minor version**.
- Inspect local type definitions (`node_modules/**/*.d.ts`, `.pyi` stubs, or source docstrings) for exact signatures, option names, and deprecations—never rely on memorized training-cutoff defaults.

## 3. Sub-Agent Isolation & Brief Template
When a task splits into independent research, multi-file audits, or parallel implementation, spawn a sub-agent with a **fresh context** using this exact brief structure:
```text
Goal: <1-sentence outcome>
Scope: <exact files/dirs owned; what NOT to touch>
Constraints: <runtime/version/style/non-goals>
Done when: <exact command or output expected back>
```

## 4. Structured Handoff & Compaction Contract
When summarizing progress or handing off between agents/turns, pass **only verified facts**:
- Modified/inspected files with exact line ranges (`path:L10-L45`)
- Exact commands run and their observed exit code + key output
- Confirmed root causes, open blockers, and next concrete step
- **Never** pass raw conversation transcripts, speculative guesses, or unverified file paths.

## 5. Anti-Patterns to Reject
- **Context poisoning**: Keeping disproven hypotheses, failed stack traces, or wrong-file contents in the active prompt.
- **Global prompt bloat**: Stuffing domain-specific instructions into root `CLAUDE.md`/`AGENTS.md` instead of scoped skills/rules loaded on demand.
- **Silent drift**: Starting implementation on a long task without re-checking the original spec/constraints before the final edit.
