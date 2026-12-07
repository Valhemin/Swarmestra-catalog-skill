---
name: context-engineering
description: Curate high-signal context, isolate sub-agent state, verify dependency versions, and avoid context drift.
---

# Context Engineering

Treat the context window as a finite, high-signal working set—not a dump. Every irrelevant line degrades reasoning and increases hallucination.

## 1. Curate Over Compact
- **Search before reading**: Use `rg`/`grep` or symbol search to locate exact files and line numbers before opening any file.
- **Progressive disclosure**: Read only the relevant function or line range (typically 40–150 lines). Never read whole files or dump large build logs into context.
- **Never re-read**: Do not re-read files you just edited or already inspected in the current turn unless external changes occurred.

## 2. Ground in Installed Versions
- Before writing code against a framework, SDK, or CLI, inspect the project's manifest (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`) or lockfile to confirm the **exact installed major/minor version**.
- Check local type definitions (`node_modules`, `.d.ts`, docstrings) rather than guessing APIs from memory.

## 3. Sub-Agent & Handoff Isolation
- Isolate independent research, exploration, or parallel file edits into sub-agents with a **fresh context** and a tight, self-contained brief (goal, target files, constraints, expected output).
- When handing off or summarizing state, pass **structured facts only**: file paths with line numbers, verified behaviors, exact command outputs, and open blockers—never raw transcripts.

## 4. Prevent Context Drift
- Anchor long tasks to an explicit checklist or spec; re-verify constraints before final edits.
- Summarize or discard stale exploration results once the root cause or implementation path is confirmed.
