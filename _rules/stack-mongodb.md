---
name: MongoDB / Mongoose
category: Stack
default: off
description: Query performance, joins, indexes, pagination and atomic writes for MongoDB backends
when: mongoose or mongodb driver in deps
---
- For Mongoose, choose lean reads only when callers can use plain objects without document methods, getters or virtuals. Check response shape before changing hydration. Use projections and bounded batches or aggregation to control repeated lookups.
- Build indexes for measured access patterns. Compare equality, sort and range ordering on realistic data using execution stats. Inspect scanned versus returned counts, in-memory sorts and write cost. Cap array growth and response size.
- Use pooled clients, operation deadlines, stable ordering with a unique tie-breaker and bounded cursors. Keep existing pagination contracts.
- Protect a single document with an atomic update whose filter includes the expected state. Check matched counts under contention. A bulk write can partially succeed. Use a transaction when a cross-document invariant requires atomicity. Choose durability for the workload and reconcile uncertain writes before retrying.
- Test duplicate delivery, stale version conflicts and interrupted batches on isolated data.
