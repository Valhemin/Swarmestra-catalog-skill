---
name: Keep the codebase healthy
category: Quality
default: on
description: Reuse before adding, tests with every change, no dead code
---
Match nearby style and structure; reuse existing helpers instead of a second version. Add or update a test for every behaviour you change; remove code you made unused; leave no debug output or commented-out code. If a file changes very often or has no tests, say so and add a test first. Never call it production-ready while any check fails or was not run.
