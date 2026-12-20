# Implementation Roadmap: Short-Form Content Intelligence System

> Created 2026-12-20. Status is tracked in [TODO.md](TODO.md); the record of what was done is in
> [reports/research-progress.md](reports/research-progress.md).

## Goal

Build a system that takes a plain content idea and turns it into a production-ready short-form
video package for TikTok, YouTube Shorts, Instagram Reels, Facebook Reels and Snapchat
Spotlight. It should also analyse existing videos and performance data and improve on them.
The system has three layers:

1. **Knowledge**: researched, sourced, evidence-graded Markdown (`research/`, `databases/`).
2. **Method**: frameworks and templates that turn knowledge into decisions (`frameworks/`,
   `templates/`).
3. **Tools**: a Python toolkit (`shortform_intel/`, stdlib only) that scores concepts, analyses a
   script second by second, searches the hook library, checks platform fit, diagnoses analytics,
   analyses transcripts and runs the idea-to-package pipeline. A Claude Code skill
   (`.claude/skills/short-form-content/`) wires the whole thing into future agent sessions.

A learning loop (`experiments/`, `reports/`) keeps all three layers up to date.

## Why it lives in MoneyPrinter

MoneyPrinter already automates YouTube Shorts (topic → script → TTS → stock footage →
captions → MP4). It is the natural consumer of better concepts, hooks and scripts. The
knowledge base and toolkit are **self-contained**: no imports from `Backend/`, no new runtime
dependencies, and nothing about the existing pipeline changes. A bridge command exports a
finished package as a MoneyPrinter `/api/generate` payload.

## Phases and deliverables

| # | Phase | Deliverables | Method |
|---|-------|--------------|--------|
| 0 | Setup | Directory tree, `CONVENTIONS.md`, roadmap, TODO, decisions log | Direct |
| 1 | Research foundation | Evidence standard; every `research/` file sourced and graded | Parallel research agents with web search, then review |
| 2 | Psychology of attention | `research/psychology.md`, `research/attention.md` | Research agent A1 |
| 3 | Hooks | `research/hooks.md` (evidence), `data/hooks/*.json` (200+ structures), `databases/hook-library.md` (generated) | Agent A2 + 4 hook-writing agents + validator |
| 4 | Retention | `research/retention.md`, `frameworks/retention-analysis.md`, `shortform_intel.retention` | Agent A2 + direct build |
| 5 | Storytelling | `research/storytelling.md`, `databases/storytelling-frameworks.md` (10s–180s) | Agent A5a |
| 6 | Editing | `research/editing.md`, `databases/editing-techniques.md` | Agent A5b |
| 7 | Platforms | `research/{tiktok,youtube-shorts,instagram-reels,facebook-reels,snapchat-spotlight,platform-algorithms}.md`, `data/platforms.json`, `frameworks/platform-adaptation.md` | Agents A3, A4 + direct build |
| 8 | Niche and content research | `research/{niches,trends,audience-research,copywriting}.md`, `frameworks/content-research.md`, `templates/competitor-analysis.md` | Agent A6b + direct build |
| 9 | Content creation | `templates/{video-script,scene-breakdown,production-package}.md`, `frameworks/script-optimization.md` | Direct build |
| 10 | Content categories | `databases/category-playbooks.md`, `databases/content-formats.md` | Agent A7b |
| 11 | Analytics | `research/analytics.md`, `frameworks/analytics-diagnostics.md`, `shortform_intel.analytics` | Agent A6a + direct build |
| 12 | Continuous learning | `MASTER_KNOWLEDGE.md`, `experiments/`, `reports/`, KB checker (`shortform_intel.kb`) | Direct build |
| 13 | Scoring | `frameworks/video-scoring.md`, `data/scoring.json`, `shortform_intel.scoring` | Direct build |
| 14 | Autonomous operation | TODO, decisions log, documented approvals | Ongoing |
| 15 | Idea → package pipeline | `shortform_intel.develop` (deterministic workbook + optional Ollama), `analyze` for existing videos, skill, worked examples | Direct build |

## Tool design (Phase 4, 11, 13, 15)

| Command | What it does |
|---------|--------------|
| `score` | 15-criterion weighted score with weakness floors; compares alternatives; names the top three fixes |
| `retention` | Parses a timed or untimed script, estimates timing, builds a second-by-second map, flags slow first seconds, dead zones, density spikes, unpaid open loops, late payoff, weak ending |
| `hooks` | Searches and filters the hook library; drafts hook candidates for a topic from structures |
| `platform` | Checks a package against documented platform specs (length, aspect, caption, hashtags) and prints an adaptation plan |
| `analytics` | Turns metrics (CSV/JSON) into diagnostic hypotheses against the account's own baseline |
| `analyze` | Analyses an existing video's transcript (SRT/VTT/JSON/text): hook type, pacing, loops, payoff, CTA, plus suggested improvements |
| `develop` | Idea → full production package: audience, angles, concepts, hook comparison, script, scenes, edit notes, platform versions, titles, captions, score, improvements. Works offline as a workbook; fills in creative text with Ollama when available |
| `kb` | Checks the knowledge base: required files present, evidence tags, sources, broken links, hook-library validity |
| `export-moneyprinter` | Converts a package into a MoneyPrinter `/api/generate` payload |

## Quality gates

- Every research file: evidence tags, sources with dates, an open-questions section.
- Hook library: ≥200 entries, unique names, every field filled, controlled vocabularies.
- Tools: pytest suite passes; CLI smoke-tested on the worked examples.
- `kb` check passes with no broken links.
- No invented statistics: any number without a traceable source is removed or flagged.
