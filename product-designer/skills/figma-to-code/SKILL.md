---
name: figma-to-code
description: Implement a specified Figma frame using available design data, assets and existing components. Check visual fidelity.
---

# Implement a Figma frame

Record the frame or node, revision, dimensions and supplied assets. Use the available authorized Figma integration or exported design data. If only screenshots are available, label inferred measurements and missing variants. Preserve existing tool configuration.

## Protocol

1. **Inspect existing code first** — check project components, tokens, design system.

2. **Read the available design data** — do not just collect tokens:
   - Layer structure, grouping, naming — these reveal intent
   - Auto-layout direction, gap, padding, alignment — map to flexbox/grid
   - Constraints (left/right/center/stretch) — map to responsive behavior
   - Component variants and properties — map to props
   - Spacing rhythm — infer scale, don't hardcode pixel values
   - Typography hierarchy — map to semantic tags (h1/h2/p, not just font-size)
   - Design tokens (colors, spacing, typography) — map to CSS variables

3. **Responsive assessment (mandatory):**
   - Use project breakpoints and test narrow, intermediate and wide layouts, including just before and after the relevant transition
   - Figma is often desktop-only — proactively propose responsive adaptations if mobile not designed
   - Flag layouts that will break on small screens and propose fixes
   - Prefer fluid/relative units (%, rem, fr) over fixed px for layout dimensions

4. **Component and style decomposition:**
   - Compare repeated elements by meaning, state and interaction. Reuse a primitive or variant where contracts match. Keep feature-specific behavior local.
   - Separate concerns: layout wrapper / content component / style variants
   - Style: use design tokens + utility classes where available, avoid inline styles
   - Name components and props to reflect design intent, not implementation detail

5. **Map to existing primitives** before creating new:
   - Reuse existing components where design matches — don't duplicate
   - Match colors, spacing, typography to existing scale

6. **Handle all states**: hover, focus, active, disabled, loading, error, empty — not just happy path

7. **Compare the render.** Capture the same frame size, data and font. Inspect alignment, line breaks, crop and interactive states. Repeat at a narrow width. Exercise keyboard focus and a second consumer of any updated primitive. Record inaccessible assets or remaining differences.

## Output

- Components created/modified with file paths
- Responsive behavior per breakpoint
- Tokens reused vs new tokens added
- Design decisions where Figma was ambiguous
- States implemented vs gaps (not designed — flagged for designer)
- Responsive proposals if mobile layout was absent in Figma
