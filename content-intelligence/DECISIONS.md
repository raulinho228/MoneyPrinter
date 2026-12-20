# Decisions Log
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: implementation decisions made autonomously during the build, with reasons, so they can be revisited.

| # | Date | Decision | Reason | Revisit when |
|---|------|----------|--------|--------------|
| D1 | 2026-12-20 | Build inside the MoneyPrinter repo under `content-intelligence/` | MoneyPrinter already automates Shorts and is the natural consumer; the workspace root is not a git repo, so work outside a repo would be lost | If the system grows into its own product |
| D2 | 2026-12-20 | Toolkit is standard-library Python only; no imports from `Backend/` | Runs anywhere without MoneyPrinter's heavy dependencies; no change to the existing pipeline | If a dependency would add real capability (e.g. YAML, audio analysis) |
| D3 | 2026-12-20 | Five evidence tags (V/S/M/O/H) plus confidence, contested/superseded/unverified flags | The brief requires separating facts, strong evidence, opinion and hypotheses | — |
| D4 | 2026-12-20 | Research done by parallel agents with web search, then reviewed | Volume of research; the brief asked for parallel research | — |
| D5 | 2026-12-20 | Hook library stored as JSON (`data/hooks/part-*.json`), Markdown generated | Tools need structured data; a validator enforces schema, uniqueness and vocabularies | — |
| D6 | 2026-12-20 | Scoring blends arithmetic and geometric means and caps the total by weak criteria | The brief: a high score in one category must not hide a serious weakness | After EXP-08 calibration |
| D7 | 2026-12-20 | Scoring weights, analyser thresholds and framework timings are tagged [H] and live in `data/` | They are judgment calls; data files make them easy to tune with results | After 20+ measured videos |
| D8 | 2026-12-20 | Platform specs carry verified/reported/unverified status; the checker uses conservative planning values and only FAILs on verified limits | Official pages could not be fetched; sources disagree | When official pages are verified |
| D9 | 2026-12-20 | `develop` is deterministic offline (skeleton with `[WRITE]` slots) with optional Ollama drafting and a prompt pack for any LLM | Works without an LLM; reuses MoneyPrinter's Ollama config; best quality comes from a strong LLM or a human writer | — |
| D10 | 2026-12-20 | MoneyPrinter bridge is an export of a `/api/generate` payload, not a pipeline change | Keeps the existing API and behaviour unchanged (AGENTS.md: minimal diffs) | If MoneyPrinter gains a "use this script verbatim" option |
| D11 | 2026-12-20 | A Claude Code skill (`.claude/skills/short-form-content/`) points agents at this knowledge base | Makes the system apply automatically in future sessions | — |
| D12 | 2026-12-20 | Limit concurrent research agents to 2–3 and commit after each | Parallel agents exhausted the usage limit twice | — |
