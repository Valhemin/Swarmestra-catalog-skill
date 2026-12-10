---
name: agent-tool-design
description: Make LLM agents fast, correct and safe in production - logic in tools not prompts, filtered outputs, short skills, minimal toolsets, credential isolation, trust tiers, eval cases before changes.
---

# Production agent and tool design

Each LLM round trip costs seconds and dominates turn latency. Every principle below removes rounds, removes things the model must write itself, or moves guardrails into code.

## Tools and skills
1. **Logic in code, not in the prompt.** Tools own auth, endpoints, payloads and parsing; skills only map "user wants X → use tool Y". The model never writes curl/scripts for business actions.
2. **One business intent = one tool, pre-filtered output.** Return only needed fields; merge steps (accept a name instead of an id, return details when the search finds exactly one).
3. **Writes = preview → confirm → apply, enforced by the tool.** Missing confirmation → the tool refuses; do not rely on the model remembering.
4. **Short skills split by area** (≤ 4 KB each; rare details in `references/`). Keep skill names stable.
5. **Minimal toolset per channel.** Enable only what the channel needs; the base prompt shrinks a lot.
6. **Agent-specific API when the existing one fits badly** (too many fields, pagination loops, model has to compute).
a. **Descriptions are prompts (Anthropic, "Writing tools for agents").** Namespace names by service/resource (`orders_search`), state purpose, inputs and units unambiguously, and give an example. Small description edits often beat big code changes in evals.
b. **Return meaningful context.** Human-readable names over raw uuids; offer a `response_format` (`concise`/`detailed`); paginate/filter/truncate by default with a hint on how to narrow (tokens are the budget).
c. **Errors teach.** Return an actionable message (what was wrong, a valid example), not a stack trace or bare code.

## Identity and safety
7. The model never sees credentials: user tokens travel per turn in headers, not in prompt, memory, logs or env. External service tokens live only in services with code.
8. External users get no terminal/file/code tools. LLM-judged "smart approval" is not a security layer.
9. One profile per trust level shared by many users; per-user state lives in sessions and the product DB; shared memory off.
10. Guardrails live in the tool server (allowlists, PII field declarations, blocked admin paths, audit logs).

| Trust tier | Invariants |
|---|---|
| External, authenticated | server-held identity per turn; own data only; no terminal; writes confirmed |
| External, anonymous | public data only; no writes; rate limit per user and IP |
| Internal business | role-scoped data; big actions (refunds) need human approval |
| Internal system/ops | user allowlist; dangerous commands need approval; isolated from external channels |

## Measure, then change
- Build the eval cases first, then tools/skills. Replay real questions, same model, interleaved A/B, on the real user path.
- Every new tool/skill ships cases for: normal answerable question; ambiguous/abbreviated input; multi-turn reference; write confirmed and write cancelled; no permission / expired login; tool error or empty result (must not invent); injected instructions inside data.
- Gates: priority cases correct 3/3 runs, no previously passing case regresses; p90 latency, tokens and LLM rounds not worse than production; all tier invariants hold.
- Faster is not more correct: grade correctness, not only latency.
- Config changes are verified by script (new key works, wrong key and old key rejected), not assumed.
