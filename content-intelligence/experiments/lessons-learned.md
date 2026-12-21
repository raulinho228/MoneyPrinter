# Lessons Learned
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: conclusions that changed how we work, each linked to its evidence. Performance lessons come only from [results.md](./results.md).
> Related: [experiments](./experiments.md) · [research progress](../reports/research-progress.md) · [MASTER_KNOWLEDGE](../MASTER_KNOWLEDGE.md)

## Format

`YYYY-MM-DD · Lesson · Evidence (experiment ID or source) · What changed (file, rule, threshold)`

## Performance lessons

None yet: no videos have been measured with this system.

## Process lessons (building the knowledge base, 2026-12-20)

- **2026-12-20 · Official help pages often can't be fetched from automated sessions.** Most
  platform citations were read from search-result summaries. · Research agents' reports ·
  Every such citation is marked "(via search summary)"; verification is the top item in
  [knowledge-gaps](../reports/knowledge-gaps.md).
- **2026-12-20 · Popular statistics often trace back to advertiser research.** The front-loading
  numbers (TikTok "90% of recall in 6 s", Facebook 0.25 s, Google ABCD "+30%") are
  platform-commissioned ad-recall or modelled studies. · [HOOK-R-05](../research/hooks.md),
  [HOOK-R-07](../research/hooks.md) · Tagged [M] and not used as organic-retention facts.
- **2026-12-20 · Several classic psychology effects behind creator advice don't replicate
  reliably** (Zeigarnik, incidental arousal and sharing, oxytocin and stories). ·
  [PSY-21](../research/psychology.md), [PSY-24](../research/psychology.md),
  [STO-28](../research/storytelling.md) · Open loops are justified by curiosity research instead.
- **2026-12-20 · Platform specs disagree across sources** (TikTok caption length, upload length,
  Snapchat length). · [data/platforms.json](../data/platforms.json) · Every spec carries a
  verified/reported/unverified status and the checker uses conservative planning values.
- **2026-12-21 · Third-party "spec" guides were wrong on key numbers.** Official pages showed YouTube
  ignores hashtags above 60 (guides: 15) and Snapchat Spotlight earns from 30 s (2024 newsroom: > 1 min). ·
  [YTS-32](../research/youtube-shorts.md), [SNP-18](../research/snapchat-spotlight.md) · Specs used by tools
  now carry `checked` dates; re-verify on official pages before relying on a number.
- **2026-12-20 · Parallel research agents exhausted the usage limit twice.** · Session log ·
  Run at most two or three research agents at a time and commit after each.
