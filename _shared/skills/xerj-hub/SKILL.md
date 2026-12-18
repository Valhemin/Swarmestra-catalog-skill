---
name: xerj-hub
description: Look up an exact passage in a public repository or standard through an available XERJ hub. Keep private workspace queries local.
---
<!-- xerj-init-version: 6 -->

# Public corpus lookup

Use the hub only for public identifiers and allowed network access. For private questions search the local checkout. Verify the CLI or MCP capability first. Fall back to the primary public source when unavailable. Check revision, date and exact passage before citing any result.

## Ask the hub

```sh
xerj "<question>"
```

One line. No corpus name, no clone, no index. XERJ picks the corpus (your project's dependencies
first), fetches its signed, pre-indexed pack on first use, and answers. Retrieval is lexical, not
semantic: use the words and identifiers the source uses. The bare form needs a space in the
question; for a single word write `xerj ask "<word>"`.

## Exact questions

```sh
xerj ask --def <SYMBOL>
```

Use `--def` for a value, a signature or a default. It prints the definition (`file:line`, the
declaration, and a `value:` line for a constant or macro) and no passages. Add `--corpus <slug>` when
more than one corpus defines the name.

## MCP tools

`xerj mcp` serves three hub tools:
- `xerj_hub_ask` `{question, corpus?, mode?, max_tokens?}`: asks the hub corpus.
- `xerj_hub_def` `{slug, symbol, k?}`: `xerj ask --corpus <slug> --def <SYMBOL>`.
- `xerj_hub_find` `{question, k?}`: which corpora could answer, best first.
