# Production Pipeline: Idea → Professionally Developed Short
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: the 15-step process that turns a plain idea into a production-ready short-form package, which steps the tools automate, and where judgment is required.
> Related: [MASTER_KNOWLEDGE](../MASTER_KNOWLEDGE.md) · [production package template](../templates/production-package.md) · [scoring](./video-scoring.md) · [retention analysis](./retention-analysis.md) · [platform adaptation](./platform-adaptation.md)

```text
idea ─▶ 1 audience ─▶ 2 research ─▶ 3 angle ─▶ 4 concepts ─▶ 5 hooks ─▶ 6 structure ─▶ 7 script
     ─▶ 8 scenes ─▶ 9 editing ─▶ 10 retention ─▶ 11 platforms ─▶ 12 titles/captions
     ─▶ 13 evaluate ─▶ 14 weaknesses ─▶ 15 improve ─▶ (loop to 7 until Strong) ─▶ produce ─▶ measure
```

Run it: `python -m shortform_intel develop --idea "..." --category science --length 30 --out pkg/`

| # | Step | Tool does | You (or an LLM) decide | Gate before moving on | Knowledge |
|---|------|-----------|------------------------|----------------------|-----------|
| 1 | Understand the audience | Prompts the five audience questions | Who exactly, what they know, what they want | One-sentence audience statement | [audience research](../research/audience-research.md) |
| 2 | Research the subject | Research checklist incl. category risks | Facts with primary sources | Every claim sourced or cut | [content research](./content-research.md) |
| 3 | Strongest angle | Ranks 6 angles by category/objective fit [H] | The angle with a real gap | Angle passes the idea scorecard | [content research](./content-research.md) |
| 4 | Concepts | 3 concepts: angle × format × framework | Pick one; define its payoff | Payoff written before the hook | [content formats](../databases/content-formats.md) |
| 5 | Hooks | 12 drafts from ≥ 5 families, fitted to category and length | Fill slots; write 3 own versions; keep 2 to test | Promise = payoff; all channels agree | [hook library](../databases/hook-library.md), [hooks](../research/hooks.md) |
| 6 | Structure | Chooses a framework; beat timing and word budgets | Adjust beats to the story | Each beat has one job | [storytelling frameworks](../databases/storytelling-frameworks.md) |
| 7 | Script | Timed skeleton in analyser format, or an Ollama draft | Write every `[WRITE]` slot | No `[WRITE]` or `[VERIFY]` left | [script optimisation](./script-optimization.md) |
| 8 | Scene breakdown | Table per beat: VO, text, visual, camera, edit, audio | Shot choices | Every line has a visual | [templates/scene-breakdown.md](../templates/scene-breakdown.md) |
| 9 | Editing | Category-based cut spacing, captions, audio notes | Style | — | [editing techniques](../databases/editing-techniques.md) |
| 10 | Retention | Micro-hook positions, payoff time; analyser flags on a written script | Fix flags | No high flags | [retention analysis](./retention-analysis.md) |
| 11 | Platforms | Spec checks + adaptation notes per platform | Per-platform wording and features | No FAIL | [platform adaptation](./platform-adaptation.md) |
| 12 | Titles/captions | Formulas, keywords, hashtag rules, CTA | Final copy | Copy doesn't over-promise | [copywriting](../research/copywriting.md) |
| 13 | Evaluate | Heuristic estimates for 6 criteria | Score all 15 with reasons | — | [video scoring](./video-scoring.md) |
| 14 | Weaknesses | Red flags + retention flags | Confirm | — | |
| 15 | Improve | Top fixes | Apply; re-score | Strong (≥ 7.5), no critical < 5 | |

## Three ways to run step 7

1. **By hand:** fill the skeleton in `pkg/script.txt`, then
   `python -m shortform_intel retention pkg/script.txt`.
2. **Any LLM (recommended for quality):** paste `pkg/prompt-pack.md` into Claude or another
   model. The prompt carries the brief, angle, framework beats with word budgets, hook structures
   and the writing rules. Paste the result back into `script.txt` and run the analyser.
3. **Local Ollama:** `--llm ollama [--model llama3.1:8b]` drafts the script, runs the analyser,
   and does one revision pass against the high/medium flags. Small local models need a careful
   human edit.

## From package to video

- **MoneyPrinter:** `python -m shortform_intel export-moneyprinter pkg/script.txt --subject "..." --out job.json`,
  then POST it to `/api/generate`. MoneyPrinter narrates the voiceover verbatim but chooses its own
  stock footage and captions, so visuals, on-screen text and edit notes do not carry over. See
  [docs/content-intelligence.md](../../docs/content-intelligence.md).
- **Editors / other renderers:** hand over `package.md` (scene table and edit notes) and the script.

## After publishing

Measure at fixed ages, diagnose with [analytics diagnostics](./analytics-diagnostics.md), and log
results in [experiments](../experiments/experiments.md). The pipeline's defaults (weights,
thresholds, framework timings) are hypotheses that real results should overrule.
