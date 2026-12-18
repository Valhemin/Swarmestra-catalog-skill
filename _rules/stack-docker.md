---
name: Docker
category: Stack
default: off
description: Docker production rules. Pinned versions, multi-stage builds, non-root user, minimal attack surface.
source: https://github.com/PatrickJS/awesome-cursorrules @ b044f956 (CC0-1.0)
when: Dockerfile or compose file present
---
- Select a supported, versioned base that matches the target runtime and architecture. Keep digest pins reviewable and regularly updated. Use build stages to keep build dependencies out of the runtime image.
- Copy manifests and locks before changing source to reuse layers. Keep secrets out of the context, arguments, layers and logs. Use build secret mounts where needed. Check .dockerignore against actual build inputs.
- Run with a non-root user and explicit writable paths. Make persistence and network dependencies clear. Send application logs to stdout and stderr.
- Build and smoke-test the final stage, including startup, service readiness, signal handling and shutdown. Verify the deployment's health probe against actual dependencies.
