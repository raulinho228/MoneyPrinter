# Video Quality Scoring Framework
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: how to score a concept, script or finished video from 1 to 10 on 15 criteria, combine them without letting strengths hide weaknesses, compare alternatives and pick the three most valuable fixes.
> Related: [scoring model data](../data/scoring.json) · [retention analysis](./retention-analysis.md) · [script optimisation](./script-optimization.md) · [hooks research](../research/hooks.md) · [experiments](../experiments/experiments.md)

**What a score is:** a structured judgment that makes weaknesses visible and alternatives
comparable. **What it is not:** a prediction of views. No platform publishes ranking weights
([PLT-01](../research/platform-algorithms.md)), so the weights below are our hypotheses **[H]**,
to be calibrated against real results.

## 1. The 15 criteria

`*` marks a critical criterion: a low score there caps the total.

| # | Criterion | Weight | Question to answer | Main evidence |
|---|-----------|--------|--------------------|---------------|
| 1 | First-frame appeal * | 7 | Would the target viewer stop on frame 1 as a still? | First frame registers in a fraction of a second in feeds [ATT](../research/attention.md); [HOOK-R-03](../research/hooks.md) |
| 2 | Hook strength * | 11 | Do the first 1–3 s (picture, words, text, sound) give a reason to stay? | Official opening metrics: viewed vs swiped away, skip rate ([HOOK-R-08](../research/hooks.md), [HOOK-R-10](../research/hooks.md)) |
| 3 | Clarity * | 8 | Can a first-time viewer follow without rewinding? | Coherence and signalling principles ([RET-20](../research/retention.md), [RET-21](../research/retention.md)) |
| 4 | Curiosity | 7 | Is there an open question pulling the viewer forward? | Information-gap theory ([psychology](../research/psychology.md)) |
| 5 | Audience relevance * | 9 | Is it obviously for a specific viewer, in their language? | Self-relevance captures attention ([attention](../research/attention.md)) |
| 6 | Storytelling | 6 | Is there a shape with cause and effect ("but/therefore")? | [storytelling](../research/storytelling.md) |
| 7 | Pacing | 7 | Does every second earn its place? | [RET-26](../research/retention.md), [RET-27](../research/retention.md) |
| 8 | Retention potential | 8 | Will viewers who pass the hook reach the payoff, and rewatch? | Watch time is named by every platform ([PLT-02](../research/platform-algorithms.md)) |
| 9 | Visual interest | 5 | Is there something meaningful to look at throughout? | [RET-28](../research/retention.md) |
| 10 | Audio quality | 4 | Is speech clear; do music/SFX support without masking? | [editing](../research/editing.md) |
| 11 | Emotional impact | 5 | Does the viewer feel something that shifts? | [RET-16](../research/retention.md) |
| 12 | Payoff * | 8 | Does it deliver what the hook promised, at the right moment? | [HOOK-R-01](../research/hooks.md), [RET-24](../research/retention.md) |
| 13 | Shareability | 6 | Is there a reason to send it to someone or save it? | Sends are the strongest named active signal where named ([PLT-04](../research/platform-algorithms.md)) |
| 14 | Originality (gate ≤ 3) | 5 | Is it new idea/footage/execution, not a repost or template? | All platforms penalise unoriginal content ([PLT-08](../research/platform-algorithms.md)) |
| 15 | Platform suitability | 4 | Does the version fit specs, culture, safe zones and policy? | [platform adaptation](./platform-adaptation.md) |

Score anchors for 1, 4, 7 and 10 on every criterion are in [data/scoring.json](../data/scoring.json)
(`anchors`). Score against the anchors, not against a gut feeling.

## 2. How the total is computed

1. **Weights by objective.** The default weights (above, sum 100) are multiplied by an objective
   profile and re-normalised: `balanced`, `reach`, `education`, `community`, `conversion`,
   `entertainment`. Example: `education` raises clarity ×1.4 and payoff ×1.2.
2. **Blend two means.** Overall = 0.5 × weighted arithmetic mean + 0.5 × weighted geometric mean.
   The geometric mean falls sharply when any criterion is low, so compensation is limited.
3. **Caps (anti-masking).** The total can never exceed:
   - a critical criterion's score + 2.5 (a hook of 3 caps the video at 5.5), and
   - any criterion's score + 4.0 (audio of 2 caps the video at 6.0).
4. **Gate.** Originality ≤ 3 raises a gate: fix before producing, because unoriginal content can
   lose distribution or monetisation ([PLT-08](../research/platform-algorithms.md),
   [PLT-11](../research/platform-algorithms.md)).
5. **Red flags.** Every criterion below 5 is listed, lowest first.
6. **Band.**

| Overall | Band |
|---------|------|
| ≥ 8.5 | Exceptional concept: produce and test |
| 7.5–8.5 | Strong: produce after the listed fixes |
| 6.0–7.5 | Promising: fix the flagged weaknesses first |
| 4.5–6.0 | Weak: rework the concept or hook |
| < 4.5 | Do not produce in this form |

## 3. The three most important improvements

Each criterion's improvement value = weight × (8 − score) × urgency, where urgency is 2.0 for a
critical criterion below 5, 1.5 for any criterion below 5, otherwise 1.0. The top three are
reported with the criterion's question and concrete actions from `data/scoring.json`.

## 4. Process

1. Score each criterion with a one-line reason (the "why" is mandatory: a score without a
   reason cannot be challenged).
2. Where a script exists, let the analyser estimate hook, pacing, clarity, curiosity, payoff and
   retention: `python -m shortform_intel score card.txt --script script.txt`. Estimates fill only
   criteria you left blank and are marked `(est.)`.
3. Ideally two people (or a person and an LLM) score independently; discuss any criterion where
   they differ by 3 or more.
4. Fix the top three, re-score, and stop when the band is Strong or the fixes stop moving the
   score.

## 5. Comparing alternatives

`python -m shortform_intel score a.txt b.txt c.txt` ranks versions, shows which version wins each
criterion, and calls a near-tie (within 0.5) "effectively tied: test both or combine". Combining
the winning hook of one version with the body of another is often the best outcome.

## 6. Worked example

The two example scripts in [examples/scripts](../examples/scripts/) differ only in craft:

| Criterion | Weak version (greeting, no loop) | Strong version |
|-----------|-----------------------------------|----------------|
| Hook (est.) | 1.5 | 6.0 |
| Curiosity (est.) | 2.5 | 6.0 |
| Retention (est.) | 4.2 | 8.2 |

With the remaining criteria at 6, the weak version is capped by its hook (≤ 4.0, "Do not produce
in this form") while the strong version lands in "Promising". The estimates are heuristics; a
human pass on first frame, relevance and shareability decides the final call.

## 7. Limitations and calibration

- Weights, caps and bands are **[H]**. Calibrate them: log the pre-publication score for every
  video in [experiments/results.md](../experiments/results.md) and, after 20+ videos, check whether
  scores correlate with opening and hold metrics within the same account and length band
  ([research/analytics.md](../research/analytics.md) ANL-17, ANL-21).
- Some criteria (originality, emotion, shareability) need human judgment; the analyser never
  estimates them.
- A high score is a reason to test, not a promise. Distribution also depends on timing,
  audience, competition and platform tests outside the video.
