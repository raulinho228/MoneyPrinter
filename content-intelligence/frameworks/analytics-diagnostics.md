# Analytics Diagnostics Framework
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: turning performance data into hypotheses, checks and experiments, using the account's own baseline.
> Related: [analytics research](../research/analytics.md) · [diagnostic rules data](../data/diagnostics.json) · [retention analysis](./retention-analysis.md) · [experiments](../experiments/experiments.md)

## 1. Principles

- **Rates beat counts.** Compute per-reach (or per-view) rates; raw views mostly measure how far
  distribution went ([ANL-16](../research/analytics.md)).
- **Your median is the benchmark.** Compare each video with the median of your recent comparable
  videos, not with industry averages (no platform publishes official benchmarks —
  [ANL-17](../research/analytics.md)).
- **Views are skewed.** Use medians and percentiles; expect regression to the mean after a hit
  ([ANL-18](../research/analytics.md), [ANL-19](../research/analytics.md)).
- **Read at fixed ages** (e.g. 24 h, 7 d, 28 d) so videos are comparable
  ([ANL-25](../research/analytics.md)); don't delete "failures" quickly — distribution can resurge
  ([ANL-26](../research/analytics.md)).
- **Every diagnosis is a hypothesis** until a test confirms it ([ANL-27](../research/analytics.md)).

## 2. The symptom table

The rules below run in `python -m shortform_intel analytics metrics.csv`. Full table with
causes, checks and changes: [research/analytics.md](../research/analytics.md) (ANL-27).

| ID | Symptom | Rule (vs account median) |
|----|---------|---------------------------|
| S1 | Low initial retention | opening metric < 0.85× |
| S2 | Good opening, poor watch time | opening ≥ 0.95× and hold < 0.8× |
| S3 | Good watch time, low sharing | hold ≥ 1.0× and shares/1K < 0.67× |
| S4 | High views, low follower conversion | views ≥ 1.5× and follows/1K < 0.67× |
| S5 | Good engagement, low reach | engagement/1K ≥ 1.2× and reach < 0.67× |
| S6 | Reach dies after initial burst | day-7/day-1 views ratio < 0.67× |
| S7 | Strong in search, weak in feed | search share ≥ 1.5× and opening < 0.9× |
| S8 | High comments (check sentiment) | comments/1K ≥ 1.5× |
| S9 | High rewatch, low completion | loop index ≥ 1.3× and completion < 0.8× |
| S10 | Good completion, low views | completion ≥ 1.2× and views < 0.67× |
| S11 | Views up, rates down | views ≥ 1.5× and ≥ 2 rates < 0.8× |

Thresholds are working hypotheses **[H]** in [data/diagnostics.json](../data/diagnostics.json).

## 3. Input

A CSV (or JSON) with one row per video. Column names are flexible (e.g. "Viewed vs swiped",
"Plays", "Duration" are recognised). Most useful columns: `platform, length_s, views, reach,
avg_watch_s or avg_pct, completion_pct, opening_pct, likes, comments, shares, saves, follows,
profile_visits, search_pct, views_day1, views_day7`. `opening_pct` is YouTube "viewed (vs swiped
away)", Instagram 100 − skip rate, or 3-second retention elsewhere. See
[examples/analytics/sample-shorts.csv](../examples/analytics/sample-shorts.csv).

## 4. The loop

1. **Export** metrics at a fixed age.
2. **Diagnose**: run the tool; read each matched symptom's causes and checks.
3. **Check** the specific evidence (retention graph, traffic sources, comments) to pick one cause.
4. **Hypothesise** one change, write it in [experiments/experiments.md](../experiments/experiments.md)
   with the metric that would confirm it.
5. **Test** on the next 3–5 comparable videos (or Trial Reels), changing one thing.
6. **Record** the result in [experiments/results.md](../experiments/results.md) and the lesson in
   [experiments/lessons-learned.md](../experiments/lessons-learned.md); update the knowledge base
   if the lesson generalises.

## 5. Warnings the tool gives

- Fewer than 8 videos in a platform baseline: medians are unstable.
- Reach under 1,000: per-1K rates are noisy.
- Counting changes (YouTube Shorts views from 31 Mar 2025; Meta unified Views) break comparisons
  across the change date: start a new baseline.
