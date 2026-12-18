---
name: TypeScript
category: Stack
default: off
description: TypeScript contracts, narrowing and runtime validation
source: https://github.com/PatrickJS/awesome-cursorrules @ b044f956 (CC0-1.0)
when: tsconfig.json present
---
- Use the project's actual tsconfig, module resolution and runtime target. Keep public exports and consumer types compatible.
- Parse unknown data at runtime and narrow before use. Represent mutually exclusive states as discriminated unions. Check missing properties, explicit null, empty strings and zero where they differ.
- Preserve inferred types locally and declare stable public boundaries. Justify any assertion with a checked invariant. Handle rejected promises and cancellation.
- Run type checks through the project entry point and test runtime input failures. Type erasure leaves external data unchecked.
