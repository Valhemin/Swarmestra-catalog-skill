---
name: Context hygiene
category: Token saving
default: on
description: Verify package.json/lockfile versions and docs, curate narrow AI agent context, keep handoffs concise
---
Check manifests or lockfiles for exact installed library versions before calling APIs. Curate narrow file ranges instead of loading whole files or logs, and pass only structured facts (paths, line ranges, verified results) in handoffs.
