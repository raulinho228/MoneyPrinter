# Content Intelligence

A researched, evidence-graded knowledge base and a Python toolkit for making short-form video
(TikTok, YouTube Shorts, Instagram Reels, Facebook Reels, Snapchat Spotlight): from an idea to a
production-ready package, plus analysis of existing videos and performance data.

Start with **[MASTER_KNOWLEDGE.md](MASTER_KNOWLEDGE.md)**: the core principles, the myths, a
platform cheat sheet and a map of every file.

## Quick start

Python 3.11+, standard library only. Run from this directory:

```bash
cd content-intelligence

# Idea -> full production package (audience, angles, concepts, hooks, script skeleton, scenes,
# editing, retention plan, platform versions, titles/captions, evaluation, fixes)
python -m shortform_intel develop --idea "Why some bridges hum in the wind" \
    --category science --length 30 --out packages/bridges

# ...or let a local Ollama model draft the script (same env vars as MoneyPrinter)
python -m shortform_intel develop --idea "..." --category science --llm ollama --out packages/x

# Second-by-second retention analysis of a script or transcript
python -m shortform_intel retention examples/scripts/weak-version.txt

# Score and compare versions (15 criteria, weakness caps)
python -m shortform_intel score templates/scorecard.txt --script examples/scripts/strong-version.txt

# Hooks: search 248 structures, or draft hooks for a topic
python -m shortform_intel hooks search --category science --length 15-30s --max-risk low
python -m shortform_intel hooks draft --topic "rust on cast iron" --category tutorials

# Platform fit and adaptation plan
python -m shortform_intel platform package.json --platforms tiktok youtube-shorts

# Diagnose performance against your own baseline
python -m shortform_intel analytics examples/analytics/sample-shorts.csv

# Analyse an existing video from its transcript (e.g. whisper video.mp4 --output_format srt)
python -m shortform_intel analyze video.srt --category science --topic "bridges"

# Send a finished script to MoneyPrinter
python -m shortform_intel export-moneyprinter script.txt --subject "Bridges" --out job.json

# Knowledge-base maintenance
python -m shortform_intel kb check
python -m shortform_intel kb stats
python -m shortform_intel kb build-hooks   # after editing data/hooks/*.json
```

Tests (from the MoneyPrinter root): `uv run pytest content-intelligence/tests` or
`python3 -m pytest content-intelligence/tests`.

## Layout

| Folder | Contents |
|--------|----------|
| [research/](research/) | 17 sourced research files: psychology, attention, retention, hooks, storytelling, editing, five platforms + synthesis, analytics, niches, trends, copywriting, audience research |
| [databases/](databases/) | Hook library (248), storytelling frameworks (28), editing techniques (68), content formats (50), category playbooks (21), viral patterns (28), case studies (17) |
| [frameworks/](frameworks/) | Scoring, retention analysis, script optimisation, platform adaptation, content research, analytics diagnostics, production pipeline |
| [templates/](templates/) | Script format, scene breakdown, video analysis, content calendar, competitor analysis, production package, scorecard |
| [experiments/](experiments/) | Hypothesis backlog, results log, lessons learned |
| [reports/](reports/) | Research progress, knowledge gaps, monthly review |
| [data/](data/) | Machine-readable data the tools use (each value carries its evidence or verification status) |
| [shortform_intel/](shortform_intel/) | The toolkit |
| [examples/](examples/) | Example scripts and metrics |

## Ground rules

- Every finding carries an evidence tag ([V] verified, [S] strong, [M] moderate, [O] opinion,
  [H] hypothesis) and a dated source — see [CONVENTIONS.md](CONVENTIONS.md).
- No invented statistics. Unverified numbers are flagged; myths are recorded as myths.
- Scores and flags are structured judgments, not predictions of views.
- Hooks must be paid off. Curiosity yes, deception no.
- Respect platform terms: analyse your own videos or ones you have permission to download.

## Status

Built 2026-12-20. See [TODO.md](TODO.md), [reports/research-progress.md](reports/research-progress.md)
and [reports/knowledge-gaps.md](reports/knowledge-gaps.md). Design decisions:
[DECISIONS.md](DECISIONS.md).
