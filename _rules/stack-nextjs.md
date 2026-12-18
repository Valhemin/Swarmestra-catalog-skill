---
name: Next.js
category: Stack
default: off
description: Match router, server boundaries, cache behavior and installed version
source: https://github.com/PatrickJS/awesome-cursorrules @ b044f956 (CC0-1.0)
when: next in package.json
---
- Identify the installed version and whether the affected route uses App Router or Pages Router. Follow the route's conventions.
- In the App Router keep data access and server secrets on the server. Put the client boundary around browser APIs and interactive controls. Pass serializable, authorized data across it.
- Check authorization at each server action or handler. Validate input there, even when the form already validates. Scope caching to the intended audience and test invalidation after writes.
- Use the project's image, navigation and streaming primitives. Test direct load, client navigation, failure recovery and production build. Verify freshness across two sessions where results are personalized.
