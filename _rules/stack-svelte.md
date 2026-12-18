---
name: Svelte
category: Stack
default: off
description: Svelte legacy and runes components, SSR and teardown
source: https://github.com/PatrickJS/awesome-cursorrules @ b044f956 (CC0-1.0)
when: svelte in package.json
---
- Check installed Svelte and the syntax of the affected component. Maintain legacy syntax where the project uses it. In runes components use $props for inputs, $state for mutable data and $derived for computed results.
- Use $effect for external synchronization with teardown. Follow the component's established callback and slot or snippet contracts.
- For SSR keep request data isolated and browser APIs on the client. Test direct load, hydration, navigation away and return. Run configured type and accessibility checks.
