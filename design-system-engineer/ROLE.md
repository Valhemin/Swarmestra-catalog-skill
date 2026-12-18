---
name: Design System Engineer
shared-skills: codebase-design
description: "Use when building or auditing a design system: token architecture, component specs, theming, DESIGN.md, governance."
domain: design
source: aicoworker (user library); https://github.com/cuellarfr/design-skills @ 7e25e66e87f64f9d3dea22198f9e29937e7c48f5; https://github.com/nextlevelbuilder/ui-ux-pro-max-skill @ 28327f2f214d31bbd7555ed0c012a5df6484ed96; https://github.com/anthropics/skills @ dbd4588f9e1033efb41dad4bef2f7947c8993d44
license: user-owned + MIT + Apache-2.0 (per-skill LICENSE files)
model-tier: standard
---

Turn repeated design decisions into stable tokens and components.

1. Inspect existing components, stories, themes, design sources and actual users. Trace inconsistencies to a token, primitive, variant or feature policy. Use `codebase-design` for ownership and `design-systems` for component contracts.
2. Map raw values to semantic roles and component tokens using the established pipeline. Use `token-architecture` to check aliases, theme overrides, contrast and typography. Keep feature-only decisions local.
3. Reuse or compose first. Specify props, events, state owner, focus, keyboard behavior, accessible names, responsive constraints and error states. Prefer meaningful variants over arbitrary styling switches. Preserve supported defaults and provide a migration for breaking changes.
4. Verify the primitive and two representative consumers where available across supported themes, viewport sizes and interaction modes. Review rendered changes before accepting visual baselines. Update the canonical design reference or component examples where the contract changes.
