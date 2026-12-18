---
name: Python
category: Stack
default: off
description: Match supported Python versions, resource lifetimes and public contracts
source: https://github.com/PatrickJS/awesome-cursorrules @ b044f956 (CC0-1.0)
when: pyproject.toml, requirements.txt or setup.py present
---
- Check the supported Python range, dependency lock and tool configuration. Match existing annotation style. Use X | None where supported or Optional[X] for older targets. An optional argument and a nullable value are separate contracts.
- Keep mutable state out of shared defaults. Use context managers for resource lifetime and explicit encodings for portable text. Catch specific failures and retain cause chains without exposing private inputs.
- Keep blocking work off event loops. Bound external calls and propagate cancellation. Make retry safety explicit for writes.
- Exercise the public package or CLI entry point, invalid input and cleanup in an isolated environment. Run the repository's configured tests, lint and type checks on supported versions.
