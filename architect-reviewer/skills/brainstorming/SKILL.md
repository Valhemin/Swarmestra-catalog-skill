---
name: brainstorming
description: Explore an ambiguous feature or design decision with the user, compare alternatives and agree on a testable direction.
---
# Explore a design decision

Start with the stated outcome, existing implementation, constraints and examples. Identify the unresolved decision with the largest impact. If the brief already resolves it, use that answer.

Compare plausible approaches on the same concrete scenario. Include the smallest viable change. Explain what each option costs, what can fail and which evidence would reverse the choice. Ask a focused question only if a material trade-off cannot be resolved from the available context.

For example, deciding between offline editing and offline viewing requires knowing whether users can tolerate losing local edits. Model an interrupted sync and a concurrent edit on a second device. A small state-transition table may resolve the choice before implementation.

Summarize the selected approach, unresolved assumptions, failure behavior and acceptance checks. Respect the requested deliverable. Use the existing project design document when a written spec is requested and hand off to writing-plans only for an implementation plan.
