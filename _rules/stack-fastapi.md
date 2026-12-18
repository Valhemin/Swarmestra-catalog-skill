---
name: FastAPI
category: Stack
default: off
description: FastAPI response models, request dependencies and async boundaries
source: https://github.com/PatrickJS/awesome-cursorrules @ b044f956 (CC0-1.0)
when: fastapi in Python deps
---
- Match FastAPI and Pydantic versions and existing request, response and error models. Verify optional and omitted values, validation errors and OpenAPI compatibility.
- Await nonblocking clients in async handlers. Use the framework's sync path or a bounded worker for blocking libraries. A synchronous helper called directly inside an async handler still blocks.
- Scope dependencies to request lifetime, verify resource access, close sessions on exceptions and keep internal fields out of responses. Initialize shared clients through the existing lifespan mechanism.
- Test success, invalid input, missing permission, dependency failure and response serialization through the application. Restore overrides after each test.
