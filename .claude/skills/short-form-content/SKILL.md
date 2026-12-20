---
name: short-form-content
description: Research-backed short-form video development for TikTok, YouTube Shorts, Instagram Reels, Facebook Reels and Snapchat Spotlight. Use when asked to come up with video ideas, write or improve hooks or scripts, plan scenes and edits, adapt a video for platforms, write titles/captions, score or compare concepts, analyse an existing short video or transcript, diagnose short-form analytics, or improve the scripts MoneyPrinter generates. Uses the content-intelligence knowledge base and the shortform_intel toolkit in this repo.
---

# Short-form content intelligence

The knowledge base lives in `content-intelligence/`. Read `content-intelligence/MASTER_KNOWLEDGE.md`
first: the core principles with evidence tags, the myths not to repeat, the platform cheat sheet and a
map of every file. Run tools from `content-intelligence/` with `python3 -m shortform_intel <command>`.

## Developing a video from an idea

1. Run `python3 -m shortform_intel develop --idea "<idea>" --category <category> --audience "<who>" --length <s> --out packages/<slug>`.
   Categories: entertainment, comedy, gaming, education, storytelling, facts-trivia, history,
   technology, science, sports, business, product-demo, reviews, documentary, challenges,
   experiments, tutorials, motivation, news, commentary, fiction.
2. Read the generated `package.md`. Decide the audience, angle, concept and payoff (steps 1–4).
3. Write the hook from the drafted structures (step 5): fill the `[SLOTS]` with real specifics, write
   two or three of your own, and keep the frame 1 / spoken line / on-screen text in agreement.
   More structures: `python3 -m shortform_intel hooks search --category <c> --length 15-30s`.
4. Write the script in the format in `templates/video-script.md` (one line per shot, `VO:`/`TEXT:`/
   `VISUAL:`, `{open:main}` on the hook and `{payoff:main}` on the answer), using the beat word budgets.
   Follow `frameworks/script-optimization.md`: but/therefore links, write for the ear, no greetings,
   no AI-sounding phrases.
5. Run `python3 -m shortform_intel retention script.txt --platform <p>` and fix every high and medium
   flag.
6. Score with all 15 criteria (`templates/scorecard.txt`, reasons required), then
   `python3 -m shortform_intel score card.txt --script script.txt`. Fix the top three improvements and
   re-score until the band is "Strong" with no critical criterion below 5.
7. Adapt per platform (`frameworks/platform-adaptation.md`, `python3 -m shortform_intel platform`),
   write titles/captions, and deliver the package with alternative hooks and an alternative ending.

## Other jobs

- **Analyse an existing video:** `python3 -m shortform_intel analyze <transcript.srt|.json|.txt> --category <c> --topic "<t>"`,
  then complete `templates/video-analysis.md`. Treat "why it worked" as hypotheses.
- **Diagnose analytics:** `python3 -m shortform_intel analytics <metrics.csv>`; read
  `frameworks/analytics-diagnostics.md`; propose one-variable tests in `experiments/experiments.md`.
- **MoneyPrinter:** `python3 -m shortform_intel export-moneyprinter script.txt --subject "<s>" --out job.json`
  produces an `/api/generate` payload that narrates the script verbatim. MoneyPrinter's default
  stock-footage + AI-voice output is high risk under YouTube's inauthentic-content and Meta's
  unoriginal-content rules: add genuine original value per video.

## Rules

- Never invent statistics, studies, quotes or platform rules. Use the evidence tags; say when
  something is a hypothesis or unverified. Facts in scripts need sources; mark unknowns `[VERIFY]`.
- A hook must be paid off. Curiosity yes, deception no.
- A score or flag is a judgment, not a prediction of views.
- When you learn something new and sourced, add it to the right `content-intelligence/research/`
  file in the format in `CONVENTIONS.md`, update `MASTER_KNOWLEDGE.md` if it changes a principle,
  and run `python3 -m shortform_intel kb check`.
