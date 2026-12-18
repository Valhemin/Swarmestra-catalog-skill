---
name: codebase-design
description: Design modular code, shared components and thin routers. Review implementation boundaries, public contracts and code comments.
---
# Keep one owner per decision

Start with the user action and the change that should be possible in one place. Follow the repository's terminology, module layout and dependency rules. Keep a local change local when its behavior already has one clear owner.

For naming, control flow, errors, comments and public API documentation use the [implementation guide](references/implementation.md).

1. **Trace the path.** Read applicable project instructions, route registration, the nearest working example and its tests. Trace a real request through view or handler, policy and storage. Search imports, exports, registrations, alternate clients and jobs for other implementations of the decision. Include old records and public consumers outside the workspace.
2. **Choose the owner.** Group behavior by the reason it changes. A module should hide real knowledge such as retry order, validation or state transitions behind a small public contract. Keep adapters at the edges. A router resolves a route, validates parameters and dispatches. Place authoritative access checks before protected reads and writes on every path. See [boundary examples](DEEPENING.md).
3. **Reuse deliberately.** Start with the existing public API. Compose compatible behavior. If two examples only look alike, keep their policies separate. For design tokens, variants, state ownership and visual checks use [component decisions](references/components.md). For a costly or ambiguous split, [compare two designs](DESIGN-IT-TWICE.md).
4. **Change safely.** Characterize existing behavior, including errors and side effects. Introduce a compatible entry point when needed, migrate affected consumers in scope and search for bypasses. Retain supported external contracts. Remove an obsolete path only after checking callers and data compatibility. Keep unrelated refactors out of a bug fix.
5. **Prove locality.** Exercise the owner through its public contract and the real user flow. For a shared change check a second consumer and a similar case that must behave differently. Re-run the project's import, cycle, type and behavior checks. If a boundary keeps breaking, use the [enforcement recipe](DEEPENING.md) to prevent recurrence.

A maintainer should be able to name the decision, the implementation that owns it and the check that catches regression. Cite any remaining duplicate or untested external caller when it affects the result.
