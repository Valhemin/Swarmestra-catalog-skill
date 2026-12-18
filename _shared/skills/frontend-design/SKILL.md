---
name: frontend-design
description: Implement a responsive web interface from a brief using the product’s components, typography, tokens and visual direction.
license: Complete terms in LICENSE.txt
---
# Build a coherent interface

Identify the audience, main task, target route, data and approved assets. Inspect a neighboring screen and the design system before selecting a layout. Resolve constraints that change user behavior or brand direction.

## Existing product

- Find the current shell, primitives, states, typography, spacing scale, semantic colors, icons and responsive conventions. Map each intended element to what already exists. Check how the nearest working screen handles loading, navigation, errors and keyboard use.
- Compose existing controls and meaningful variants. Keep a specialized composition with its feature. Share a component when its consumers agree on behavior, accessibility and reasons to change. Reuse tokens at the source. Check a second consumer before changing global styles, default props or a shared interaction.
- Keep a single owner for each value. Use the project router, data client and cache. Guard asynchronous results after navigation, search changes or account switches. Keep policy decisions out of presentational controls. Render distinct loading, empty, failed and successful states. Preserve input and focus across recovery.

## New visual direction

Start with the content and the decision users need to make. Choose a clear hierarchy, grid, type scale and restrained palette with accessible foreground pairs. Define repeated design decisions once in the project's token layer. A product page can lead with a characteristic image or demo. A working tool should make its main interaction immediately available.

Use assets that support the actual task. Name actions by their effect and keep terms consistent from control to confirmation. Prefer useful labels and real information over decorative text. Use motion to clarify state changes and honor reduced-motion preferences.

## Verify the actual screen

Run the interface at a narrow and wide width with representative content, including long localized strings. Follow the primary journey with keyboard and pointer. Check visible focus, labels, contrast, zoom, supported themes, direct links, back navigation and retry. For search, exercise zero results and out-of-order responses. Compare the final render with the approved reference using matching data and dimensions. Identify inaccessible assets or states that could not be exercised.
