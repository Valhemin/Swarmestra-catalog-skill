---
name: token-architecture
description: Define primitive, semantic and component tokens, resolve theme aliases and document state variants for components or slides.
license: MIT
metadata:
  author: claudekit
  version: "1.0.0"
---
# Token architecture

Start with the supplied component or token. Trace an actual component across themes before proposing new variables. Start with the host project's naming convention and build pipeline.

| Decision | Read when needed |
|---|---|
| Where the three layers belong | [Architecture](references/token-architecture.md) |
| Scales, palette and type | [Primitives](references/primitive-tokens.md) |
| Meaning across themes | [Semantic aliases](references/semantic-tokens.md) |
| Local overrides | [Component tokens](references/component-tokens.md) |
| Hover, focus, disabled and combinations | [States](references/states-and-variants.md) |
| Prop and accessibility contracts | [Component specs](references/component-specs.md) |
| Utility mapping in a Tailwind project | [Tailwind integration](references/tailwind-integration.md) |

Walk one value from primitive through semantic role to component usage. For example, button.primary.background can reference action.primary, which resolves to blue.700 in a light theme and blue.300 in a dark theme. Pair it with the corresponding foreground in each theme.

For a migration, list old names and consumers, retain aliases during rollout, detect cycles and unresolved references, and verify computed values in each theme and state. Use the project's installed generator if available. Otherwise map the source tokens to CSS variables and inspect the rendered result.

For branded slides, apply the same resolved color, typography and spacing roles to the title, chart, caption and source. Use the requested deck format and one primary claim per slide. Render a dense slide and a sparse one to check contrast, chart labels, overflow and font substitution before reusing a layout.
