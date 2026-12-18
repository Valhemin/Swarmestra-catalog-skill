---
name: project-foundation
description: Start a new software project, app or service from scratch. Design its boundaries, build the first working flow and verify clean setup.
---
# Establish the first working feature

Use for a new product, independently built service or first implementation in a starter project. For an ordinary addition follow the surrounding feature. For a design-only request return the decisions and acceptance examples. For a disposable prototype keep the experiment isolated.

## Establish the target

A plain description of a need is enough to start. Derive the actor, current difficulty, first useful outcome and remaining requested journeys. Choose supported tools and checks from the project yourself. Ask only about consequential choices that cannot be inferred safely, using a concrete example. Keep the technical setup and verification with the agent.

Inspect the target directory, parent workspace, project instructions, existing manifests, lockfiles and automation. Respect the user's chosen platform and constraints. If the directory contains work, identify what is already there and extend the appropriate package. Preserve existing files and managed sections. Use an empty staging directory to inspect a generator's output when a collision is possible.

Start with a real actor, action, observable result and one failure that must leave state intact. Identify the source of truth, sensitive data, external effects and the supported environment. Resolve decisions that change the product or risk data loss. For reversible choices, prefer supported project defaults and record important assumptions.

## Design the first path

- Sketch the route, command or event through the owning behavior to its result. Decide which inputs cross a trust boundary, where authorization runs and which module owns state, persistence and failures. Use a single deployable unit until independent scaling, deployment or isolation has a demonstrated benefit.
- Define public inputs, outputs, units, errors and retry behavior before wiring callers. Group code by decisions that change together. Give shared primitives a narrow contract. Keep specialized state, navigation and policy inside the feature. Only create directories and abstractions with current responsibilities.
- For UI, establish the shell, navigation, semantic tokens, typography, spacing and interaction states on the first real screen. Use one accessible primitive per shared behavior. For APIs or jobs, establish validation, access, error mapping, cancellation, idempotency and bounded resource use where relevant.
- Choose a supported toolchain and dependency source. Pin the runtime and resolve dependencies reproducibly using the ecosystem's conventions. Supply safe configuration examples. Validate required settings before starting work. Keep credentials, private data and local build output out of version control.

## Plan measurement and operation

For the first important action define the durable success signal, one failure signal, an owner, a way to diagnose it and a safe recovery action. Place optional measurement behind one project adapter with a documented field allowlist and disabled default. Derive totals from authoritative records. Check a denied choice produces no optional traffic. Verify a failed exporter leaves the main journey working. For a local-only tool prefer local diagnostics. For a service decide how to detect failed work and validate the alert in a test environment. Estimate cost before provisioning any external service.

## Build and verify

Implement one complete path using the actual entry point. Exercise the agreed failure, verify its state, then the successful action and its durable outcome. In a fresh workspace check how the first user supplies any required data through supported setup. For each handoff sign in separately as the receiving user and reopen the result. Seeded records can hide missing setup or access steps. Keep controlled substitutes at external boundaries. Use the [worked example](references/first-feature.md) for a concrete design and checks.

Before the first CI run, map each critical behavior and supported platform to an independently expected case. Automate setup, isolated data, assertions, failure capture and cleanup. Check that the expected tests actually ran. Preserve initial failures and diagnose retry-only passes.

Set up the shortest project-native check command covering formatting, lint, type checks where supported, tests and a production build where applicable. Check the first important dependency boundary with native visibility, package exports or a lint rule. Prove the rule rejects a forbidden dependency using an isolated fixture. If CI is in scope, invoke the same checks with least privilege. Keep publish credentials out of ordinary checks.

Document setup, configuration names, start, test and build commands in the project README. Link a short `docs/ARCHITECTURE.md` from `AGENTS.md` when starting a Swarmestra project. Reuse an existing project map where present. Include the real entry point, module owners, allowed dependencies, sensitive operations and verification commands. Follow the host's instruction conventions.

Repeat setup from the delivered files in a clean directory with the documented prerequisites. Exclude caches, local credentials and prebuilt output. Verify startup, the main action, failure and recovery against that build. Fix hidden dependencies before adding more features. Record any unverified platform or environment. Repeat for remaining requested journeys, protecting earlier ones. Provide a verified preview or an easy way to open the delivered product. Release approval requires separate candidate evidence.
