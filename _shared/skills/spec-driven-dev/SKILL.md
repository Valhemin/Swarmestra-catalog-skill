---
name: spec-driven-dev
description: Specify a feature, API or migration with ambiguous contracts, invariants or recovery behavior before implementation.
---
# Define a testable contract

Inspect the feature request, existing callers, public tests and stored data. Reuse the current specification or issue when available. Keep a small contract inline unless a durable document is requested or required by the project.

- Define the user outcome and entry point. Include one normal input and exact output. Derive acceptance examples independently of the implementation.
- Trace route, state, policy and side effects to existing owners. Name which decision is shared, which variation is local and which caller must retain its behavior. Identify the test or dependency rule that enforces the boundary.
- Identify constraints that must survive invalid input, expired permissions, partial failure, cancellation and retry. For each important invariant, give an observable check.
- Describe compatibility for the oldest supported caller and existing records. For migrations specify rollout order, fallback and the last reversible step.
- Resolve uncertainties that affect user behavior or data safety. Label reversible assumptions and record how to confirm them.

Example — submitting an order with a stable operation key returns its ID. A timeout followed by the same request returns the same ID with one stored order. Changing the cart under the same key returns the documented conflict. A legacy client receives its supported response fields.

Trace each scenario through the real interface. Link the requirement to its fixture, assertion and relevant verification command. Mark any missing test environment or undecided behavior before claiming implementation coverage.
