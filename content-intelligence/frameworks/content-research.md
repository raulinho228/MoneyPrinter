# Content Research Framework
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: how to find promising topics and angles, analyse successful accounts without mistaking correlation for cause, and develop series.
> Related: [niches](../research/niches.md) · [trends](../research/trends.md) · [audience research](../research/audience-research.md) · [case studies](../databases/case-studies.md) · [viral patterns](../databases/viral-patterns.md) · [competitor template](../templates/competitor-analysis.md) · [content calendar](../templates/content-calendar.md)

## 1. Topic and angle research (per video)

1. **Audience first.** Write one sentence: who is this for, what do they already know, what do
   they want? Mine their words from comments, search suggestions and forums
   ([audience research](../research/audience-research.md)).
2. **Demand.** Check search and trend tools for the topic and its phrasings (Google Trends shows
   *relative* interest, not volume; platform tools show what's rising on that platform —
   [trends](../research/trends.md)).
3. **Supply.** Search the topic on each target platform. Log the top 5–10 videos: hook, structure,
   length, what they cover, what they get wrong or leave out.
4. **Gap.** The angle is the useful, true thing the existing videos miss: a better explanation, a
   test nobody ran, a story nobody told, a mistake nobody named, a clearer visual.
5. **Fit.** Can you make it credibly (access, expertise, footage) and is it on-brand for the
   account, so a viewer who likes it has a reason to follow?
6. **Risk.** Accuracy, rights to footage and music, platform policy for the category
   ([category playbooks](../databases/category-playbooks.md)).

## 2. Idea scorecard

Score each idea 1–5; keep ideas that total ≥ 18 and have no 1s. Weights are **[H]**.

| Factor | 1 | 5 |
|--------|---|---|
| Audience desire | Nobody asked | Recurring question or pain in the audience's own words |
| Demand signal | No search or trend signal | Rising or consistently searched |
| Differentiation | Same as top results | A clear gap the top results miss |
| Payoff strength | Mild interest | Surprising, useful or emotionally strong answer |
| Visual potential | Talking about abstractions | Something visible happens on screen |
| Account fit / series potential | One-off, off-brand | Opens a repeatable series |
| Production cost (inverse) | Weeks, special access | Hours, existing resources |
| Risk (inverse) | Policy, rights or accuracy problems | Clean |

## 3. Analysing a successful account

Use [templates/competitor-analysis.md](../templates/competitor-analysis.md). Record, for the last
20–30 videos:

1. **Strongest formats** (by the account's own median, not by its single biggest hit).
2. **Most effective hooks** (classify with the [hook families](../databases/hook-library.md);
   `python -m shortform_intel analyze transcript.srt` helps).
3. **Storytelling patterns** (which [framework](../databases/storytelling-frameworks.md)).
4. **Editing style** (cut rate, captions, music, graphics).
5. **Audience** (who comments, what they ask).
6. **Recurring topics and series.**
7. **Video structures** (length, payoff timing, endings).
8. **Apparent reasons for success** — written as hypotheses, each with what would falsify it.

### Rules of inference

- **Observable ≠ causal.** "Their top 5 videos all open on a face" is an observation. "Faces make
  their videos work" is a hypothesis: their bottom 5 may open on faces too. Always compare top vs
  median vs bottom.
- **Survivorship bias.** Viral accounts are visible because they succeeded; the many accounts that
  did the same things and failed are invisible ([case studies](../databases/case-studies.md)).
- **Base rates.** If 80% of an account's videos use a pattern, 80% of its hits will too.
- **Confounders.** Follower count, posting time, trend timing, platform tests and topic all move
  views ([research/analytics.md](../research/analytics.md) ANL-20).
- **Transferability.** Separate what depends on the creator (personality, access, budget) from
  what is a technique anyone can use.

## 4. Series development

A series turns a one-off into a reason to follow: a repeatable premise, a recognisable opening,
a consistent structure and length, and a promise of the next episode only when it exists.
Test a series with 3–5 episodes before judging it; compare follows per 1K reach with the account's
median ([analytics diagnostics](./analytics-diagnostics.md) S4).

## 5. Evergreen vs timely

Plan a mix: evergreen videos keep earning through search; timely videos ride a moment and die
fast. A timely topic can be made evergreen by explaining the lasting idea behind it
([trends](../research/trends.md)).
