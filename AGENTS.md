# Working on the Swarmestra catalog

Read the requested task, then look up the role and available skills in [index.json](index.json). The source of truth is each ROLE.md, SKILL.md and rule body. Edit the source and regenerate the index. Keep the [English](README.md) and [Vietnamese](README.vi.md) setup instructions, links and commands aligned.

## Choose the smallest relevant path

| Task | Start here | Verify |
|---|---|---|
| Role discovery or install | [Index builder](scripts/index.py) and the affected ROLE.md | One shared implementation, installed resources, no broken skill names |
| Standalone clients | [Role exporter](scripts/export.py) and [desktop integration](tests/desktop-routing.mjs) | Confirm client discovery paths, explicit invocation, default and selected rules, complete resources and existing project protection. Test model outcomes separately |
| Plain-language app request | [Idea to app](_shared/skills/idea-to-app/SKILL.md) and [booking example](_shared/skills/idea-to-app/references/booking.md) | One role can deliver, test and explain launch gaps. Exploration respects its scope |
| Product value and first use | [Product validation](_shared/skills/idea-to-app/references/product-validation.md) | Compare with current practice, try setup without preloaded records, check the recipient's view and distinguish user feedback from a rehearsal |
| New project | [Project foundation](_shared/skills/project-foundation/SKILL.md) and [first feature](_shared/skills/project-foundation/references/first-feature.md) | Clean setup, main action and recovery |
| Code, comments and API docs | [Implementation guide](_shared/skills/codebase-design/references/implementation.md) | Examples match behavior, important constraints are explicit |
| Feature, module or route | [Modular rule](_rules/modular-design.md) and [codebase design](_shared/skills/codebase-design/SKILL.md) | Public entry, allowed dependencies, existing callers |
| Visual drift | [Component decisions](_shared/skills/codebase-design/references/components.md) and [frontend workflow](_shared/skills/frontend-design/SKILL.md) | Shared variant, local exception, keyboard and responsive behavior |
| Repeated bug | [Debugging](_shared/skills/systematic-debugging/SKILL.md) and [review](_shared/skills/ai-code-review/SKILL.md) | Failing example, owner fix, second consumer |
| Test design | [Case planning](_shared/skills/test-case-planning/SKILL.md), [project profiles](_shared/skills/test-case-planning/references/project-profiles.md) and [test strategy](_rules/test-strategy.md) | Meaningful assertions, isolation and retry history |
| Secure implementation | [Security controls](_shared/skills/secure-implementation/SKILL.md) | Access, revocation, sensitive data, build permissions |
| Access or client integrity | [Authorization](_rules/security-basics.md) and [app hardening](_shared/skills/app-hardening/SKILL.md) | Denied effects, artifact identity and recovery |
| Usage and conversion tracking | [Product telemetry](_shared/skills/product-telemetry/SKILL.md) and [capture checks](_shared/skills/product-telemetry/references/verification.md) | Confirmed outcome, consent, withdrawal, duplicate delivery and destination receipt |
| Deployment and operations | [Deployment checks](_shared/skills/production-readiness/references/deployment.md) and [operations](_shared/skills/product-telemetry/references/operations.md) | Targets, costs, alert delivery, missing signals and rehearsed recovery |
| Automated test reports | [Suite checks](_shared/skills/test-case-planning/references/automation.md) and [tracking checks](_shared/skills/product-telemetry/references/verification.md) | Compare planned cases with actual attempts, outcomes and observed events |
| Local candidate and reports | [Release evidence checker](_shared/skills/release-readiness/references/evidence.md) | Match the build, run, environment and reports. For production, use `--production` or equivalent checks for the resolved target, validity window and coverage of user journeys, delivery, security, operations and recovery |
| Release decision | [QA evidence](_shared/skills/release-readiness/SKILL.md) and [operating evidence](_shared/skills/production-readiness/SKILL.md) | Match the revision, disclose unverified critical paths |
| Post-release issue | [User support](support-responder/ROLE.md) and [incident response](incident-responder/ROLE.md) | Verify actual state before advising retry, protect private information and reproduce in isolation |
| Project instructions | [Project map](_shared/skills/context-engineering/references/project-map.md) | Resolve links and run the documented entry points |
| Skill behavior | [Scenario pairs](tests/skill-cases.jsonl) and [evaluation](scripts/eval.py) | Test selection and outcome independently |

## Edit and verify

- Keep role-specific choices in the role. Put reusable procedures in one shared skill. A skill must work when copied with its own directory alone. Link detailed resources locally. Retain license files and [attribution](SOURCES.md).
- Keep rule bodies short and state the task early. Verify selection against a relevant prompt and an unrelated control. For critical project constraints use enforceable project checks.
- Add a regression case for a real failure. Keep expected outcomes independent of implementation and preserve existing assertions. Run `python3 -I scripts/index.py`, then the checks listed in [README.md](README.md). [Desktop routing tests](tests/desktop-routing.mjs) use a separate local desktop checkout.
- Keep changes local unless the user requests a commit or publication.
