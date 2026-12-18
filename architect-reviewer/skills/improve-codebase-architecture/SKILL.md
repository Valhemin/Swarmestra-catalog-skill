---
name: improve-codebase-architecture
description: On explicit request, identify concrete module boundaries to simplify and compare small migration options with the current design.
disable-model-invocation: true
---
# Review module boundaries on explicit request

Find a change that is hard to make safely and follow it from a public entry point to its observable result. Use the project glossary, architecture decisions, recent changes and tests where available. Preserve the requested scope.

1. Identify which callers know about the same internal detail and where they must change together. Cite concrete files and symbols. Include behavior relied upon by existing callers.
2. Apply the deletion test mentally. If a module disappeared, would its callers have to duplicate decisions? Identify where a smaller public contract could hide real complexity. Compare against keeping the design.
3. For each credible alternative, trace one change and one failure through it. Compare affected callers, coupling, ownership, migration cost, observability and testability. Call out conflicts with recorded decisions.
4. Recommend the smallest reversible experiment. Specify a compatibility test at the public interface, a migration order and a rollback trigger. If the evidence favors the current design, explain what future change would justify revisiting it.

Return findings in the requested format. Use the [HTML layout guide](HTML-REPORT.md) only for an explicitly requested visual document. Keep analysis separate from authorization to implement, update project records or publish.
