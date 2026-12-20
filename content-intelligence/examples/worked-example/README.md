# Worked example: "Why some bridges hum in the wind"

One idea taken through the whole pipeline ([production pipeline](../../frameworks/production-pipeline.md)).
Every file here was produced by the commands shown. Scores are our judgments with reasons, not
predictions of views. **The facts in the scripts are illustrative and have not been checked
against primary sources** (step 2 of the pipeline). For example, spiral ridges (helical fillets)
on stay cables are mainly documented against rain-and-wind vibration, so verify before publishing.

| Step | Command | Output |
|------|---------|--------|
| 1–15 workbook | `python -m shortform_intel develop --idea "Why some bridges hum in the wind" --category science --audience "curious adults who drive or walk over big bridges" --length 30 --platforms youtube-shorts tiktok instagram-reels --out examples/worked-example` | [package.md](package.md), [package.json](package.json), [script.txt](script.txt) (skeleton), [prompt-pack.md](prompt-pack.md), [scorecard.template.json](scorecard.template.json) |
| 7 script v1 | written by hand from the skeleton and prompt pack | [script-final.txt](script-final.txt) |
| 10 retention v1 | `python -m shortform_intel retention script-final.txt --platform youtube-shorts` | [retention-output.txt](retention-output.txt) |
| 13 score v1 | `python -m shortform_intel score scorecard-final.txt` | [score-output.txt](score-output.txt): **6.96, Promising**; top fixes: audience relevance, shareability, hook |
| 15 improve → v2 | rewrote the hook to put the viewer on the bridge; added a shareable ending | [script-v2.txt](script-v2.txt), [scorecard-v2.txt](scorecard-v2.txt) |
| 10 retention v2 | first v2 draft had speech at 3.8–4.5 words/s and a 4.6 s tail; re-timed and cut words | [retention-v2-output.txt](retention-v2-output.txt): no high/medium flags |
| 13 compare | `python -m shortform_intel score scorecard-final.txt scorecard-v2.txt` | [compare-output.txt](compare-output.txt): v2 **7.41** vs v1 6.96, within 0.5 → test both |
| 11 platforms | `python -m shortform_intel platform platform-package.json` | [platform-output.txt](platform-output.txt) |
| render | `python -m shortform_intel export-moneyprinter script-v2.txt --subject "..." --out moneyprinter-job.json` | [moneyprinter-job.json](moneyprinter-job.json) |

What the example shows:

- The scorer pointed at the weakest *weighted* criteria (relevance, shareability, hook), and the
  rewrite moved exactly those.
- The rewrite added words, and the analyser caught the resulting speed and tail problems before
  anything was recorded.
- The two versions are close, so the framework says test both (e.g. as Trial Reels or paired
  Shorts), and log the result in [experiments/results.md](../../experiments/results.md).
