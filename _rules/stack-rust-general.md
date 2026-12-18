---
name: Rust
category: Stack
default: off
description: Rust ownership, errors, cancellation and workspace compatibility
source: https://github.com/PatrickJS/awesome-cursorrules @ b044f956 (CC0-1.0)
when: Cargo.toml present
---
- Follow the workspace toolchain, MSRV, target and feature flags. Keep ownership and lifetime contracts explicit at public boundaries. Prefer borrowing when ownership transfer adds no value.
- Propagate recoverable failures through Result with useful context. Explain intentional panics and document safety invariants where unsafe code is necessary.
- Keep blocking work and synchronous lock guards out of await points. Check cancellation and partial writes before retrying. Use bounded channels and make shutdown observable.
- Test public behavior, invalid input and feature combinations supported by the project. Run its formatting, clippy and test commands. Check downstream crates when public types change.
