---
name: React
category: Stack
default: off
description: React state, effects, identity and measured performance
source: https://github.com/PatrickJS/awesome-cursorrules @ b044f956 (CC0-1.0)
when: react in package.json
---
- Follow the current component API and Hooks rules. Keep one owner for each state value. Derive render data directly and handle user actions in event handlers.
- Use effects for external synchronization. Clean up subscriptions and guard against stale async responses. Verify unmount and rapid changes to the selected resource.
- Keep keys stable across reorder. Profile a representative interaction before adding memoization. Account for the React Compiler setting.
- Exercise keyboard and form behavior, loading, failure, recovery and empty states through the project's test stack.
