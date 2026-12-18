---
name: Backend scope discipline
category: Workflow
default: off
description: Follow local conventions and preserve supported contracts when a backend change crosses layers
when: shared team backend repo where unrequested refactors cost review time
---
- Locate the existing handler, service, persistence boundary and public contract for the requested behavior. Use the current project pattern for new work.
- Keep related changes together. Preserve legacy callers, stored data and unrelated edits. If a shared interface must change, include the compatibility path and tests.
- Resolve conflicts against current user intent and the project's applicable requirements. Surface material ambiguity with a concrete example.
- Review the diff for incidental formatting, renames and behavior changes outside the task. Recheck the affected entry points.
