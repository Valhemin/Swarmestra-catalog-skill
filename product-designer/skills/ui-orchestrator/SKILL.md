---
name: ui-orchestrator
description: Coordinate a multi-screen UI audit or redesign from current product constraints through scoped implementation and visual verification.
---
# Multi-screen product work

Identify the primary user, task, screens, target devices and expected end state. For a single component or a supplied frame use the narrower component or handoff workflow. Keep decisions in the project's existing design source.

## Existing product

1. Run the relevant path with representative data. Record the first point of friction, the affected users and the observed viewport. Inspect shared components, design tokens, copy and focus behavior before proposing changes.
2. Treat each finding as a reproducible claim. Separate blocked actions, misleading feedback and visual defects. For an audit, return evidence and a prioritized remedy. For implementation, address only the requested scope.
3. Make one flow consistent end to end. Preserve saved work, deep links, keyboard order and cancellation. Prefer changing the owning component over introducing a second implementation.

## New product

Map the happy path, empty state, interruption, error and recovery. Resolve visual constraints from approved assets and audience. Sketch one representative screen at narrow and wide sizes before scaling a system across screens. Use [the design bridge](references/design-bridge.md) when converting an existing proposal to DESIGN.md. For a brief explicitly aimed at younger audiences, review the relevant [audience guidance](references/young-user-standard.md).

## Verification

Use the project's actual build and browser tools. Start from the real entry point, complete the task, retry a failed action and check the persisted result. Compare before and after using the same viewport, fixtures and theme. Check keyboard traversal, focus restoration, zoom, long text and reduced motion. State which surfaces were observed and which require access. An unavailable design plugin can be replaced by inspected project components and direct browser checks.
