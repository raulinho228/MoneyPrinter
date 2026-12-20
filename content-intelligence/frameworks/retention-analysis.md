# Retention Analysis Framework (second by second)
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: how to analyse a script, rough cut or transcript second by second before publishing, and how to read the real retention curve afterwards.
> Related: [retention research](../research/retention.md) · [hooks research](../research/hooks.md) · [rules data](../data/retention_rules.json) · [script optimisation](./script-optimization.md) · [analytics diagnostics](./analytics-diagnostics.md)

Retention is decided in windows. Each window has its own job, its own failure modes and its own
checks. The analyser (`python -m shortform_intel retention <script>`) automates the checks that
can be read from text and timing; the rest need eyes on the cut.

## 1. The windows

| Window | Job | Fails when | Checks (tool = automated) | Evidence |
|--------|-----|-----------|---------------------------|----------|
| **Frame 1 (0 s)** | Be worth stopping for as a still | Logo, black, blur, generic shot | Is the subject readable at thumbnail size? Is the result, a face or motion visible? | [HOOK-R-03](../research/hooks.md), [HOOK-R-12](../research/hooks.md) [M] |
| **0–1 s** | Start the promise | Greeting, silence, fade-in | Tool R01 (nothing until > 0.5 s), R02 (greeting/meta-talk) | [HOOK-R-04](../research/hooks.md) [V]/[O] |
| **1–3 s** | Make the promise specific and relevant | Vague topic, hook only in audio, text hidden by UI | Tool R03 (few hook signals), R04 (topic not named by 3 s), R21 (hook only in VO), R05 (early CTA); all channels agree ([HOOK-R-17](../research/hooks.md)) | [HOOK-R-08](../research/hooks.md), [HOOK-R-10](../research/hooks.md) [V] |
| **3–10 s** | Prove the video will deliver | Long setup, context dump | Tool R19 (setup > 30%), R08 (long sentences), R09 (density spike) | [RET-26](../research/retention.md) [O] |
| **Middle (25–85%)** | Keep a question open; escalate | Flat list, answered too early, nothing new to see | Tool R12 (no open question for 8 s+), R06 (no visual change past 4–6 s), R07 (speech too fast/slow), R16 (filler), R17 (repetition) | [RET-11](../research/retention.md)–[RET-14](../research/retention.md) [M]; [RET-25](../research/retention.md) |
| **Before the payoff** | Build anticipation | Payoff given away earlier | Tool R13 (payoff before 60% with a long tail); a pause before the reveal (G02) | [RET-24](../research/retention.md), [RET-25](../research/retention.md) |
| **Payoff** | Deliver more than promised, clearly | Weak or missing answer; unpaid loops | Tool R15 (no payoff found), R11 (loop never paid off) | [HOOK-R-01](../research/hooks.md), [HOOK-R-31](../research/hooks.md) |
| **Tail** | End fast; invite a rewatch | Long outro, "like and subscribe" | Tool R14 (> 3 s or > 12% after payoff), G01 (ending echoes opening → loop) | [RET-31](../research/retention.md) [O] |
| **Whole video** | Fit the platform | Too long for the idea or the platform | Tool R18 (over platform limit); length strategy table [RET-32](../research/retention.md) | [PLT-13](../research/platform-algorithms.md) |

## 2. Writing a script the analyser can read

Use the [script format](../templates/video-script.md): one line per shot, a timestamp if known,
`VISUAL:` / `TEXT:` / `VO:` / `SFX:` / `CUT` segments, and loop markers:

```text
[0:00] VISUAL: cable trembling at dusk | TEXT: This bridge hums | VO: This bridge hums every windy night. {open:why}
[0:23] VISUAL: spiral ridge on a cable | TEXT: The fix: a spiral | VO: The fix is a spiral ridge. {payoff:why}
```

Without timestamps the analyser estimates timing at 2.6 words per second (set `--wps` for your
voice or TTS). Without markers it detects questions and teasers as loops and answer phrases as
payoffs, and says so in its flags.

## 3. Reading the output

- **Risk by second:** a character per second, blank (low) to `#` (high). Risk combines time since
  the last visual change, no open question, very fast speech and being past the payoff. Weights
  are in [data/retention_rules.json](../data/retention_rules.json) (`risk_weights`).
- **Loops row:** how many questions are open each second. A row of `·` in the middle is a curiosity
  desert.
- **Flags:** sorted high → low, each with a fix and the evidence tag of the idea behind it.
- **Score estimates:** suggestions for hook, pacing, clarity, curiosity, payoff and retention that
  feed the [scorecard](./video-scoring.md).

## 4. Fixing, in order

1. Fix every **high** flag (slow start, greeting, unpaid loop, over-length).
2. Fix **medium** flags in the first 3 seconds, then the middle.
3. Read the script aloud with a timer; re-run the analyser.
4. Cut a rough edit, transcribe it (`whisper rough.mp4 --output_format srt`), and run the analyser
   on the transcript: real timing beats estimated timing.

## 5. After publishing: the real curve

Read the platform's retention graph with [research/analytics.md](../research/analytics.md)
(ANL-11 to ANL-14) and [RET-08](../research/retention.md):

| Curve shape | Usual meaning (hypothesis) | Compare with the pre-publish flags |
|-------------|----------------------------|-----------------------------------|
| Cliff in 0–3 s | Opening failed for this audience | R01–R05, R21; first frame |
| Steady slope | Normal attrition; check slope vs your median | — |
| Sharp dip mid-video | A confusing, slow or skippable section | R06, R07, R09, R12 at that time |
| Spike | Rewatch or share of a moment (interesting or unclear) | Is it the payoff? Move it earlier in the next hook |
| Drop right after payoff | Viewers got what they came for | R13, R14 |
| > 100% at end | Loops/replays | G01; not proof of quality ([RET-10](../research/retention.md)) |

Log each mismatch between prediction and curve in
[experiments/results.md](../experiments/results.md): that is how the thresholds improve.

## 6. Limits

The analyser reads words, timing and your visual notes. It cannot see whether a shot is
beautiful, whether a joke lands or whether the audience cares. Its thresholds are judgment
calls **[H]** with research behind the ideas, not behind the numbers. Use it to find places to
look, then look.
