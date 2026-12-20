# Experiments
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: testable hypotheses drawn from the research, each with the metric that would confirm or refute it. Results go in [results.md](./results.md); conclusions in [lessons-learned.md](./lessons-learned.md).
> Related: [analytics diagnostics](../frameworks/analytics-diagnostics.md) · [video scoring](../frameworks/video-scoring.md) · [knowledge gaps](../reports/knowledge-gaps.md)

## How to run an experiment

1. **One variable.** Change one thing (hook, length, ending, caption) and hold the rest.
2. **Comparable videos.** Same platform, similar length band and topic type; read metrics at the
   same age (24 h and 7 d).
3. **Enough samples.** At least 3–5 videos per arm, or a built-in test (Instagram Trial Reels).
   One video proves nothing ([ANL-19](../research/analytics.md), [ANL-21](../research/analytics.md)).
4. **Decide the metric before posting** and the size of difference that would count.
5. **Record everything** in [results.md](./results.md), including failures and nulls.

Status: `planned` → `running` → `done` (with result link) or `dropped` (with reason).

## Backlog

| ID | Hypothesis | Source in KB | Primary metric | Design | Status |
|----|-----------|--------------|----------------|--------|--------|
| EXP-01 | Platform-adapted versions beat identical uploads | [PLT-17](../research/platform-algorithms.md) | Opening metric and shares/1K per platform | Same video: identical file vs adapted versions on alternating weeks | planned |
| EXP-02 | Hook text on screen in frame 1 improves the opening vs a VO-only hook | [HOOK-R-14](../research/hooks.md), analyser rule R21 | Viewed vs swiped (YT) / 1 − skip rate (IG) | Paired videos or Trial Reels with/without hook text | planned |
| EXP-03 | Holding the payoff to ≥ 70% of runtime raises average % viewed vs revealing at 40% | [RET-25](../research/retention.md), R13 | Average % viewed, completion | Same script re-cut two ways | planned |
| EXP-04 | A loop ending raises loop index without hurting shares, vs a CTA ending | [RET-31](../research/retention.md) | Views ÷ reach; shares/1K | Alternate endings on comparable videos | planned |
| EXP-05 | Results-first openings beat suspense openings for tutorials, not for stories | [HOOK-R-28](../research/hooks.md) (contested), [STO-15](../research/storytelling.md) | Opening + hold | 2×2: category × opening type | planned |
| EXP-06 | Faster within-scene cutting (every ~2 s vs ~4 s) raises hold without lowering comprehension comments | [RET-12](../research/retention.md), [RET-27](../research/retention.md) (contested) | Hold; share of confused comments | Same script, two edits | planned |
| EXP-07 | For the same content, a 30 s cut has higher completion but lower total watch time than a 60 s cut | [RET-06](../research/retention.md) | Completion, avg watch time, follows/1K | Two cuts of one shoot | planned |
| EXP-08 | Pre-publication scores correlate with opening and hold within an account | [video scoring](../frameworks/video-scoring.md) | Spearman correlation, score vs metric ratio to median | Score every video before posting; check after 20 | planned |
| EXP-09 | Analyser flags predict where retention dips appear | [retention analysis](../frameworks/retention-analysis.md) | Share of dips within ±2 s of a flag | Compare analyser output with real curves | planned |
| EXP-10 | Series framing ("part 1 of 5") raises follows per 1K reach | [S4](../frameworks/analytics-diagnostics.md), [content research](../frameworks/content-research.md) | Follows/1K, profile-to-follow | 5 episodes framed vs 5 standalone | planned |
| EXP-11 | Searchable wording in the first spoken line + caption raises search share | [CPY-21](../research/copywriting.md), [TT-19](../research/tiktok.md) | Search traffic share at 28 d | Matched topics with/without keyword wording | planned |
| EXP-12 | Truthful negative framing raises the opening metric but lowers like rate and sentiment | [ATT-12](../research/attention.md), [CPY-02](../research/copywriting.md) | Opening; like rate; comment sentiment | Paired hooks; stop if sentiment turns hostile | planned |
| EXP-13 | Pipeline-developed scripts outperform MoneyPrinter's default prompt | [production pipeline](../frameworks/production-pipeline.md) | Opening, hold, shares/1K | Alternate default vs `develop` scripts on one test channel | planned |
| EXP-14 | Captions with one highlighted keyword beat plain captions | [EDT-31](../research/editing.md), [RET-21](../research/retention.md) | Hold | Same edit, two caption styles | planned |
| EXP-15 | A pause of 0.3–0.5 s before the reveal raises rewatch/loop index | [EDT-26](../research/editing.md) | Loop index; spikes at reveal | Two edits | planned |

## Ethics

Never test deception (fake results, bait hooks, fake urgency) — those are excluded by
[CONVENTIONS](../CONVENTIONS.md). Stop any test that produces hostile sentiment or policy warnings.
