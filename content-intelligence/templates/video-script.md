# Video Script Template
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: the script format every tool reads (`retention`, `score --script`, `export-moneyprinter`) and a blank template.
> Related: [script optimisation](../frameworks/script-optimization.md) · [retention analysis](../frameworks/retention-analysis.md) · [scene breakdown](./scene-breakdown.md)

## Format

- Header lines (`TITLE:`, `TOPIC:`, `PLATFORM:`, `CATEGORY:`, `AUDIENCE:`) then a `---` line.
- `## section` lines name the beat (`hook`, `setup`, `escalation`, `payoff`...). Sections named
  `intro`, `setup`, `context`, `background` or `preamble` count as setup time.
- One line per shot. Optional timestamp first: `[0:03]`, `[0:03-0:06]`, `0:03`, `[3s]`.
- Segments separated by `|`: `VO:` spoken words (untagged text is VO), `TEXT:` on-screen text,
  `VISUAL:` the shot, `SFX:`, `MUSIC:`, `CUT` (a hard cut), `NOTE:` (ignored by the analyser).
- Loop markers: `{open:id}` where a question opens, `{payoff:id}` where it is answered
  (`{close:id}` closes without counting as a payoff).
- `(pause 0.5)` inserts a silent beat.

## Blank template

```text
TITLE: <working title>
TOPIC: <topic keywords>
PLATFORM: tiktok
CATEGORY: education
AUDIENCE: <one sentence>
---
## hook
[0:00] VISUAL: <frame 1: the most striking image> | TEXT: <hook, ≤ 6 words> | VO: <hook line, ≤ 12 words> {open:main}
## setup
[0:03] CUT | VISUAL: <...> | VO: <only the context needed for the stakes>
## escalation
[0:06] CUT | VISUAL: <...> | TEXT: <key word> | VO: <but ...>
[0:10] CUT | VISUAL: <...> | VO: <therefore ... / micro-hook: "but that's not the strange part">
## payoff
(pause 0.5)
[0:20] VISUAL: <the answer, shown> | TEXT: <the answer in ≤ 5 words> | VO: <the answer> {payoff:main}
## button
[0:26] CUT | VISUAL: <callback to frame 1> | VO: <one closing line that echoes the opening>
```

Check it: `python -m shortform_intel retention my-script.txt --platform tiktok`.
