---
name: Frontend API layer
category: Structure
default: off
description: Frontend apps that call an external backend - typed service layer, no raw fetch in components, stay on the existing stack
when: web frontend (React/Next/Vue/Svelte) that calls a separate backend API
---
- The frontend is a client of an external API. Do not re-implement backend logic in local API routes; a BFF only adapts, authenticates and aggregates.
- Every outbound call goes through the service layer (`services/` or equivalent) per domain. No raw fetch/axios inside components or pages.
- Every API response has a TypeScript type or schema (`models/`, zod `z.infer`). No `any`; use `unknown` plus a guard. `import type` for type-only imports.
- Service layer owns timeouts/abort, error normalization and a typed error result; routes/segments have an error boundary and a loading state that reserves layout space (avoids CLS, Core Web Vitals).
- Make caching explicit per call (no-store / revalidate interval / tag); never cache per-user data in shared caches. Fetch independent data in parallel, avoid request waterfalls.
- Keep server-only code (secrets, tokens, BFF logic) on the server side of the boundary; never import it into client components.
- Follow the existing state and styling stack (data hooks, SSR/SSG pattern, CSS approach). Adding a new state library, CSS-in-JS or UI kit needs team agreement.
- Put code in the existing folders; no new top-level directories without agreement.
- Lint and typecheck clean on touched files; no `console.log` on production paths; no dead code.
- Significant features keep a short `docs/<feature>/` with plan, checklist and manual test script.
- Performance budget: lazy-load routes and below-the-fold components, split bundles by route, serve images in modern formats with explicit width/height, set long-lived immutable caching on hashed assets, and virtualize long lists.
- Debounce search/typeahead and cancel stale requests; dedupe identical in-flight calls; disable a submit button while pending so double clicks cannot send two writes (backend still enforces idempotency).
- Degrade gracefully: if a non-critical API fails, render the page without that block instead of a full error screen; ship real-user monitoring for LCP, INP, CLS and JS error rate.
