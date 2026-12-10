---
name: Search before reading
category: Efficiency
default: on
description: Use rg to find symbols before opening files; ast-grep for structure
---
Never open a file to find something: search, then read only the matching range (`rg -n -A 20 "function target"`, then Read with offset+limit).
Ladder: `rg` (text/regex, respects .gitignore) > `sg` ast-grep (structural; check `command -v sg`, else rg; install: `npm i -g @ast-grep/cli` or `brew install ast-grep`) > Read.
- Definition: `rg -n "export.*\bX\b"`; callers: `rg -n "\bX\(" -t ts`; importers: `rg -l "from '.*module'"`; exact word: `rg -w`; context: `-A/-B`; custom type: `--type-add 'mts:*.mts' -t mts`.
- Structural, whitespace-agnostic: `sg -p 'X($$$)' --lang ts`, `sg -p 'useEffect(() => { $$$ }, [$$$])' --lang tsx`; list files: add `--json | jq -r '.file' | sort -u`.
Do not: Read a 500-line file for a 3-line function; rerun rg with other flags after zero hits (the symbol is absent: check spelling or broaden); use `grep` or `find` for code symbols.
