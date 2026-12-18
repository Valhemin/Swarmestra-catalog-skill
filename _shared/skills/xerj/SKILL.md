---
name: xerj
description: Find definitions and callers in a local indexed repository using XERJ. Verify results against the checkout and fall back to local search.
---
<!-- xerj-init-version: 6 -->

Check for an existing project index and the installed CLI or MCP server. If absent, use local symbol search or rg. Keep queries local.

- `xerj def "<symbol>"` — where is this defined? Returns file:line + signature in one call.
- `xerj search "<plain words>"` — ranked passages, definitions first; cite the printed file:line.
- `xerj autoindex <folder> --prefix <name>` — index a repo first (once; re-index is incremental).
- Pass the same `--prefix <name>` to `xerj search` / `xerj def`; without it they search the default `ax` prefix.
- MCP: the `xerj_search`, `xerj_def`, `xerj_code_search`, `xerj_hybrid_search` tools accept queries and return exact definitions and passages.

Confirm the result against the working file and revision. If the index is stale, use local search. Persisting notes, indexing private content and sending feedback require the appropriate authorization.
