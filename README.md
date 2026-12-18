# Swarmestra Catalog

**English** · [Tiếng Việt](README.vi.md)

Swarmestra Catalog is a collection of guides for AI assistants in Swarmestra. Choose a role and describe the result you want. The assistant uses the guides to plan the work, check the result and explain which decisions need your input.

## Start with an idea

Open your project folder in Swarmestra. For a new project, choose an empty folder. Select [Fullstack Developer](fullstack-developer/ROLE.md) and describe what your customers should be able to do.

> I run a hair salon. I’d like customers to book an appointment on their phones and get confirmation right away. Please build and test the app, then show me how to try it.

The [idea-to-app guide](_shared/skills/idea-to-app/SKILL.md) covers how to choose the technology, build each feature and run the tests. The assistant handles those details. If you also accept bookings by phone, it may ask where staff record those appointments.

That answer determines how the app keeps two people from booking the same time. In the [salon example](_shared/skills/idea-to-app/references/booking.md), the assistant tests what happens when two customers pick the same slot, a connection drops after a booking goes through, or someone tries to view another customer’s appointment.

If you’re still exploring, you can say “I’d like to talk through the idea before we write any code.”

**Will this save the salon time?** The assistant can start with an empty calendar, set up opening hours and check that a booking appears for both the customer and the staff. To check for time savings, the salon can compare the minutes staff spend handling bookings per 100 confirmed appointments before and after launch. [Evaluating the product](_shared/skills/idea-to-app/references/product-validation.md)

## Understand usage and prepare for launch

**Where do customers drop out?** The assistant can compare how many customers start a booking, choose a time and see a confirmation with how many appointments the salon actually records. It uses test data to catch missing or duplicate events and check that tracking stops when a customer opts out. Optional analytics require your approval and must respect each customer’s choices. [Product analytics](_shared/skills/product-telemetry/SKILL.md) · [Tracking tests](_shared/skills/product-telemetry/references/verification.md)

**What if a customer gets a confirmation but the appointment never appears on the salon’s calendar?** The assistant checks whether the system can detect the problem, who receives the alert and how staff can confirm that the appointment is back on the calendar. [Monitoring and incident response](_shared/skills/product-telemetry/references/operations.md)

**Can we open the app to customers?** The assistant reviews the build you plan to release and the environment where it will run. The review covers critical user journeys, delivery, security, operations and recovery. The assistant explains what it verified and how any gaps could affect customers. For instance, if the tests used a simulated text service, the team still needs to verify that real messages arrive. Deployment requires your approval. [Deployment requirements](_shared/skills/production-readiness/references/deployment.md) · [Pre-release checks](_shared/skills/release-readiness/references/evidence.md#production-assessment)

## Find a guide by task

| Task | Guides |
|---|---|
| Start a project or explore an existing codebase | [Build the first feature](_shared/skills/project-foundation/SKILL.md) · [Map the project](_shared/skills/context-engineering/references/project-map.md) |
| Keep code easy to maintain | [Module boundaries](_shared/skills/codebase-design/SKILL.md) · [Shared UI components](_shared/skills/codebase-design/references/components.md) · [Code and comment conventions](_shared/skills/codebase-design/references/implementation.md) |
| Find the cause of a bug and verify the fix | [Debugging](_shared/skills/systematic-debugging/SKILL.md) · [Code review](_shared/skills/ai-code-review/SKILL.md) |
| Protect the app and its data | [Access control and data handling](_shared/skills/secure-implementation/SKILL.md) · [Build integrity and update verification](_shared/skills/app-hardening/SKILL.md) |
| Automate testing | [Coverage by project type](_shared/skills/test-case-planning/references/project-profiles.md) · [Test design](_shared/skills/test-case-planning/SKILL.md) · [Compare test reports with the plan](_shared/skills/test-case-planning/references/automation.md) |
| Decide whether to release | [Review test results](_shared/skills/release-readiness/SKILL.md) · [Check operational readiness](_shared/skills/production-readiness/SKILL.md) · [Match reports to the build](_shared/skills/release-readiness/references/evidence.md) |
| Run the app and support users | [Staged rollout and recovery](_shared/skills/production-readiness/references/rollout.md) · [Handle support requests](support-responder/ROLE.md) |
| Evaluate an AI assistant | [AI Engineer](ai-engineer/ROLE.md) · [Compare two versions](_shared/skills/agent-evals/SKILL.md) · [Grade an individual result](_shared/skills/output-eval/SKILL.md) |

## How Swarmestra uses the catalog

A **role** defines the assistant’s responsibilities and which skills it gets. A **skill** explains how to complete a specific task. A **rule** sets a requirement for how the assistant works.

When you select a role, Swarmestra reads `ROLE.md` and copies the full directory of each role-specific skill and each skill listed in `shared-skills`. For example, [Architecture Reviewer](architect-reviewer/ROLE.md) has its own [domain modeling skill](architect-reviewer/skills/domain-modeling/SKILL.md) and shares [context engineering](_shared/skills/context-engineering/SKILL.md) with other roles. Which skills the assistant uses depends on the request, the model and the client settings.

To look up a role, search `roles[]` in [index.json](index.json) by `name`, `domain` or `description`. Each role’s `id` matches its directory name. The optional `model-tier` suggests a level of capability (`light`, `standard` or `deep`). The client controls model selection. Its `skills` array lists the available skill IDs. In version 1 of the index format, the top-level `skills[id]` contains the skill description. For IDs in `shared`, open `_shared/skills/<id>/SKILL.md`. Role-specific skills live in `<role>/skills/<id>/SKILL.md`.

The desktop app syncs the catalog from the repository’s default branch. You can also install third-party packs listed in [marketplace.json](marketplace.json) separately.

### How rules apply

Each [rule](_rules) takes its ID from the filename without the `.md` extension. Swarmestra checks workspace settings first, then global settings, then the catalog defaults.

- Use `default: on` for broadly applicable rules, such as [verifying results before finishing](_rules/verify-before-done.md).
- A rule with `default: off` needs a `when` field describing when it applies. The app can enable some rules automatically, such as the [React rule](_rules/stack-react.md) when it detects the `react` dependency. Automatic detection for a new ID requires support in the app.

For each request, the router selects relevant rules from the enabled set using their names, opening text, routing metadata and information about the project. To apply a rule to every request, enable it and pin it in the workspace.

## Use a role in another coding assistant

The [export tool](scripts/export.py) prepares a new project folder for one role. For example, to start the salon app with Codex and React, run this command from the catalog root with Python 3.9 or later.

```sh
python3 -I scripts/export.py codex fullstack-developer ../salon-codex --rule stack-react
```

Open the new `salon-codex` folder in Codex and start a fresh session. Check that the project instructions mention Fullstack Developer and that `idea-to-app` appears in the available skills. You can then use the salon request above.

For a different client, replace `codex` with the value in the second column and choose a new folder outside the catalog. For an existing project, export to a separate folder, review the instructions and merge the relevant files, including hidden directories and licenses.

| Client | Argument | Project instructions | Skill directory |
|---|---|---|---|
| Codex | `codex` | `AGENTS.md` | `.agents/skills` |
| Claude Code | `claude` | `CLAUDE.md` | `.claude/skills` |
| Gemini CLI | `gemini` | `GEMINI.md` | `.gemini/skills` |
| GitHub Copilot | `copilot` | `.github/copilot-instructions.md` | `.github/skills` |
| Cursor | `cursor` | `AGENTS.md` | `.cursor/skills` |
| OpenCode | `opencode` | `AGENTS.md` | `.opencode/skills` |
| Antigravity | `antigravity` | `GEMINI.md` | `.agents/skills` |

The export includes the role instructions, all rules enabled by default and the role’s skills with their supporting files. Repeat `--rule` to add specific rules or omit it to use the defaults. The selection is fixed at export time. Swarmestra’s desktop app selects rules for each request and syncs catalog updates. Your coding assistant manages accounts, model access and permissions.

For Gemini CLI, Copilot and Antigravity, the exporter puts skills that require an explicit request in `.swarmestra/manual/`. Ask the assistant to read the path in the project instructions when you want to use one.

## Contribute to the catalog

Read the [contributor and agent instructions](AGENTS.md) before making changes. Edit the source files and regenerate the index. When adapting material, keep its license and update the [source credits](SOURCES.md).

| Content | What to include |
|---|---|
| Role | Use a unique display name and a lowercase, hyphen-separated ID. In `<id>/ROLE.md`, include `name`, `description`, `domain` and the role instructions. List `shared-skills` as comma-separated IDs on one line. |
| Skill | Choose an ID unique across the catalog. Use up to 64 characters, with lowercase ASCII letters, digits and hyphens between words. Set `name` to the directory name. Write a one-line `description` explaining the task and when to use the skill. |
| Rule | Include `name`, `category`, `description` and `default`. Add `when` if the rule is off by default. |

Start each routing field at the beginning of a line in the frontmatter between the two `---` markers. Quote values that contain a colon followed by a space. In `SKILL.md`, describe the inputs, steps, failure cases and how to verify the result. Use relative links to files in the skill’s own `references/` directory. Avoid symlinks.

### Check your changes

Update the [test cases](tests/skill-cases.jsonl) alongside the skill. Run these commands from the repository root with Python 3.9 or later and Node.js 22.

```sh
python3 -I scripts/index.py
python3 -I scripts/check.py
python3 -I tests/test_catalog.py
node _shared/skills/anti-slop/slopcheck.mjs --self-test
node _shared/skills/anti-slop/ref.mjs --self-test
```

The first command regenerates `index.json`. The others check catalog consistency, resources, test cases and bundled tools. To find out whether the existing index is stale, start with the second command.

### Test the desktop integration

The [integration test](tests/desktop-routing.mjs) requires Node.js 24 and a local checkout of the desktop app with its dependencies installed. Replace `/path/to/desktop` with the path to that checkout.

```sh
node tests/desktop-routing.mjs /path/to/desktop
```

The test uses a simulated Electron host and compares installed files in `.agents/skills` and `.claude/skills` in a temporary workspace. It checks the instructions prepared for each client, role switching and skill availability. English and Vietnamese examples cover rule selection, unrelated tasks and workspace overrides. Use the live evaluation below to check how a model responds.

To test local changes, the integration test starts with a fresh cache and points `SWARMESTRA_CATALOG` at your catalog checkout. When you run the app from source, an existing synced cache takes precedence over that path.

### Evaluate an assistant with a live model

Each line in the test cases pairs two requests. The assistant should use the skill for `prompt` and handle the similar request in `near_miss` without invoking it.

1. Prepare sample data, such as an empty calendar and a mock API that drops the response after saving. Run each request in a fresh session with the same settings.
2. Inspect the execution trace to see which skills the assistant loaded. For `improve-codebase-architecture`, explicitly request the skill in the positive case.
3. Compare the resulting files or the observed state with `expected`. Keep the expected answer out of the assistant’s context. Grade the `near_miss` result against its own request.
4. When comparing two revisions, use the same model, permissions and input data. Record blocked runs, false activations and missed activations.

The `improve-codebase-architecture` skill uses `disable-model-invocation: true` for Claude Code, Cursor and OpenCode and `policy.allow_implicit_invocation: false` in `agents/openai.yaml` for Codex. Validators that support only standard Agent Skills fields may flag the extra frontmatter field.

### Check graded results

Save one run per line in `runs.jsonl` in a dedicated test directory. Copy the case’s `skill` and `role` values. Set `prompt` to the exact text sent to the assistant, including text from `near_miss`. Use one `model` and one `revision` per file.

| Field | What to record |
|---|---|
| `trial` | Run number from 1 to N for each request |
| `loaded` | Array of skill IDs loaded according to the trace. This can be `[]` |
| `grade` | The reviewer’s or grader’s verdict of `pass`, `fail` or `blocked` |
| `evidence` | Relative path to a distinct file for each trial under the results directory. Redact sensitive data and explain any blocked run |

To check three trials per request for `agent-evals`, run this command from the repository root. Replace `runs.jsonl` with the path to your results file.

```sh
python3 -I scripts/eval.py runs.jsonl --skill agent-evals --trials 3
```

Omit `--skill agent-evals` to check the whole catalog. The command returns a nonzero exit code for missing or blocked trials, incorrect skill selection or failed grades. Each trial needs its own evidence file. The checker rejects repeated references to the same file, including hard links. Review the contents against the actual execution trace. A single trial can have both a selection error and a failed grade.
