# Research Progress Report
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: what has been researched and built, when, and what changed. Newest session first.
> Related: [TODO](../TODO.md) · [knowledge gaps](./knowledge-gaps.md) · [ROADMAP](../ROADMAP.md) · [MASTER_KNOWLEDGE](../MASTER_KNOWLEDGE.md)

## Session 2 · 2026-12-20/21 — finishing the research

| Area | What was added |
|------|----------------|
| Platform specs and policies | Re-check of YouTube (title, description, hashtags, 2027 YPP, July 2026 inauthentic content), Instagram (upload length, 5-hashtag cap, search indexing IGR-30, political content IGR-31), Snapchat (length, monetisation SNP-15, originality SNP-16), Facebook (monetisation FBR-18), TikTok (upload/caption limits, AI labels, Creator Rewards, US JV, posting-frequency claim TT-32, Commercial Music Library TT-33); `data/platforms.json` statuses updated |
| MoneyPrinter inputs | Pexels licence limits and the unofficial TikTok TTS endpoint risk (F-41; docs) |
| Psychology / attention | PSY-36–45 (commenting, parasocial, regulation incl. EU DSA finding against TikTok and March 2026 US verdicts, spot-checked against the Commission release and NPR); 22 of 32 citation URLs |
| Search, trends, niches, audience, editing | CPY-25, TRD-21–23, NIC-22, AUD-18, EDT-20/28 re-checks, sourced speaking-rate table |
| Case studies / policies / audiences | CS-18–21 (gaming, Snapchat, music, India regional-language), game/sports/Meta-music policy notes, PLT-21 (non-US audiences) |
| Integration | MASTER_KNOWLEDGE principles 8a–8c, 26a–26b and new myths; knowledge-gaps rewritten |

Official verification (2026-12-21): after the owner allowed five help-centre hosts, YouTube Help, Snapchat Support and Meta's Transparency Center pages were opened directly (YTS-32, SNP-17/18, FBR-19, IGR-32); TikTok and Instagram help text was confirmed via domain-restricted search (TT-34, IGR-33). Three corrections: YouTube ignores hashtags above 60 (not 15); Snapchat Spotlight earns from 30 s (not > 1 min); Snap's current ranking page replaces the 2020 description.

Method: three research agents with a 25-search cap each plus direct verification; official help
centres are still blocked by the network settings, so citations remain "(via search summary)".
The usage limit stopped one agent at its last step; its saved work was reviewed and completed.

## Session 1 · 2026-12-20

### Completed

| Phase | Deliverable | State |
|-------|-------------|-------|
| 1 | Evidence standard ([CONVENTIONS](../CONVENTIONS.md)); research method (web search, parallel agents, review) | Done |
| 2 | [psychology](../research/psychology.md) (35 findings), [attention](../research/attention.md) (29) | Done |
| 3 | [hooks](../research/hooks.md) (31 + evidence table), [hook library](../databases/hook-library.md) (248 structures, 15 families, validated) | Done |
| 4 | [retention](../research/retention.md) (34), [retention analysis](../frameworks/retention-analysis.md), `retention` analyser (22 rules) | Done |
| 5 | [storytelling](../research/storytelling.md) (30), [storytelling frameworks](../databases/storytelling-frameworks.md) (28 + length matrix) | Done |
| 6 | [editing](../research/editing.md) (35), [editing techniques](../databases/editing-techniques.md) (68) | Done |
| 7 | [tiktok](../research/tiktok.md) (31), [youtube-shorts](../research/youtube-shorts.md) (31), [instagram-reels](../research/instagram-reels.md) (29), [facebook-reels](../research/facebook-reels.md) (17), [snapchat-spotlight](../research/snapchat-spotlight.md) (14), [platform synthesis](../research/platform-algorithms.md) (20), [platform adaptation](../frameworks/platform-adaptation.md), `platform` checker | Done |
| 8 | [niches](../research/niches.md) (21), [trends](../research/trends.md) (20), [audience research](../research/audience-research.md) (17), [copywriting](../research/copywriting.md) (24), [content research](../frameworks/content-research.md), [competitor template](../templates/competitor-analysis.md) | Done |
| 9 | Templates (script, scenes, package, scorecard), [script optimisation](../frameworks/script-optimization.md) | Done |
| 10 | [category playbooks](../databases/category-playbooks.md) (21), [content formats](../databases/content-formats.md) (50) | Done |
| 11 | [analytics](../research/analytics.md) (33), [analytics diagnostics](../frameworks/analytics-diagnostics.md), `analytics` tool (S1–S11) | Done |
| 12 | [MASTER_KNOWLEDGE](../MASTER_KNOWLEDGE.md), experiments, reports, `kb` checker | Done |
| 13 | [video scoring](../frameworks/video-scoring.md), `score` tool (blend + caps + gates) | Done |
| 14 | TODO, decisions log, documented approvals | Done |
| 15 | `develop` pipeline (15 steps, offline + Ollama + prompt pack), `analyze`, `export-moneyprinter`, Claude skill | Done |
| — | [case studies](../databases/case-studies.md) (17), [viral patterns](../databases/viral-patterns.md) (28) | Done |
| — | Test suite: 47 pytest tests (incl. `kb check`), all passing; MoneyPrinter's own 30 tests unaffected (run under Python 3.11: pinned pillow 9.5.0 does not build on 3.13) | Done |

### Corrections made during review

- [hooks.md](../research/hooks.md): Woltman Elpers 2003 found information value *increased*
  stopping; Lang's findings restated (within-scene edits raised arousal and memory, unrelated
  cuts cost capacity).
- Category playbook IDs renamed `NIC-xx` → `CAT-xx` (clash with niche research prefix).
- Retention rule evidence notes aligned with RET/HOOK-R/EDT findings.

### Method notes

- Research was done by parallel research agents with web search; full pages of official help
  centres and most journals could not be fetched from this session, so most citations are marked
  "(via search summary)". The search budget ran out partway through several files; those files
  record what was not covered in their "Open questions / gaps" section.
- No statistic was invented; untraceable popular numbers are flagged (unverified stat) or recorded
  as myths ([MASTER_KNOWLEDGE](../MASTER_KNOWLEDGE.md#myths-and-contested-claims-do-not-repeat-as-fact)).

### Next session priorities

See [TODO.md](../TODO.md) and [knowledge-gaps.md](./knowledge-gaps.md).
