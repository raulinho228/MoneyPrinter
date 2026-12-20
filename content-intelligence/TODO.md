# TODO
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: the live task list. Done items move to [reports/research-progress.md](reports/research-progress.md).

## Needs approval or access (cannot be done automatically)

- [ ] **Network access to official help centres** so citations can be verified directly instead of
      via search summaries: support.tiktok.com, www.tiktok.com, support.google.com,
      help.instagram.com, creators.instagram.com, transparency.meta.com, help.snapchat.com.
      This is an environment setting the owner must allow.
- [ ] **Real performance data** (exported analytics CSVs) to start the experiment loop and
      calibrate scores (EXP-08) and analyser thresholds (EXP-09).

## Next (highest priority first)

- [ ] Find official keyword/search guidance for TikTok, YouTube and Instagram captions (none found in session 1).
- [ ] Verify the unverified/reported specs in `data/platforms.json`; update statuses.
- [ ] Verify YouTube 2027 YPP thresholds and the July 2026 inauthentic-content clarification.
- [ ] Add URLs for the † citations in `research/attention.md`.
- [ ] Run the first experiments (EXP-02 hook text, EXP-03 payoff timing, EXP-13 pipeline vs default).
- [ ] Add gaming, Snapchat, music and non-English case studies.

## Later

- [ ] Optional: a "use this script verbatim" flag in MoneyPrinter's `/api/generate` so exported
      scripts don't depend on the LLM copying text (needs a separate, reviewed change to Backend).
- [ ] Optional: audio/visual analysis of rendered videos (cut detection, loudness) with FFmpeg.
- [ ] Monthly: fill `reports/monthly-review.md`; re-check platform specs and policies.

## Done (session 1, 2026-12-20)

- [x] Conventions, roadmap, decisions log
- [x] 17 research files + 7 databases (incl. 248-entry hook library)
- [x] 7 frameworks, 7 templates, experiments and reports
- [x] Toolkit: score, retention, hooks, platform, analytics, analyze, develop, export-moneyprinter, kb
- [x] 47 tests passing (incl. `kb check`); MoneyPrinter's own 30 tests still pass
- [x] MASTER_KNOWLEDGE, README, Claude skill, MoneyPrinter docs
