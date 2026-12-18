---
name: Modular design and shared components
category: Structure
default: on
description: Keep UI, routes and business rules consistent across callers
---
When changing code structure (cấu trúc code), a router or shared UI (nút dùng chung), trace the existing owner, public entry and callers. For a component, API route, refactor or bug fix, reuse tokens and compose existing parts. Share behavior that changes together. Keep feature policy out of generic UI and routers. Prevent cycles and cross-module private imports. Test the affected path and a second consumer for shared changes.
