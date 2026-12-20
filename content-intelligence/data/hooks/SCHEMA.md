# Hook library data schema

The hook library is stored as JSON in `data/hooks/part-*.json`. Each file is a JSON **array** of
hook objects. `databases/hook-library.md` is generated from these files by
`python -m shortform_intel kb build-hooks` (do not edit the Markdown by hand).

A hook entry describes an underlying **structure**, not a single line. Two entries must not share
the same template with different words. If they would, merge them and list the other as a
variation.

## Fields (all required unless marked optional)

| Field | Type | Rules |
|-------|------|-------|
| `id` | string | Family prefix + 3 digits, e.g. `CUR-001`. Unique. |
| `name` | string | 2–6 words, unique across the library, Title Case. |
| `family` | string | One of the family keys below. |
| `modalities` | list[str] | Subset of: `visual`, `spoken`, `text`, `audio`, `movement`. |
| `structure` | string | The reusable template with `[SLOTS]` in capitals, e.g. `"I [DID UNUSUAL THING] for [TIME]. Here's what [UNEXPECTED RESULT]."` |
| `explanation` | string | 2–4 sentences: how it works and why it stops the scroll (name the mechanism). |
| `mechanisms` | list[str] | 1–4 from the mechanism vocabulary below. |
| `example` | string | One original, concrete example line (spoken and/or on-screen text). No real creators' scripts. |
| `first_frame` | string | What the viewer sees in frame 1 for that example. |
| `categories` | list[str] | 2–8 from the category vocabulary below. |
| `strengths` | list[str] | 2–4 items. |
| `weaknesses` | list[str] | 2–4 items. |
| `common_mistakes` | list[str] | 2–4 items. |
| `variations` | list[str] | 2–4 items, each a short variant structure or twist. |
| `payoff_requirement` | string | What the video must deliver to honour the hook (and by when). |
| `ethics_risk` | string | `low`, `medium` or `high` — risk of misleading viewers if misused. |
| `ethics_note` | string | Optional. Required when `ethics_risk` is `medium` or `high`. |
| `evidence` | string | Evidence tag letter: `V`, `S`, `M`, `O` or `H` (see CONVENTIONS.md). Most hook structures are `O` (practitioner opinion); use `M`/`S` only if research directly supports the structure. |
| `evidence_note` | string | Optional. Which research mechanism supports it, e.g. "Information-gap theory (Loewenstein 1994) — see research/psychology.md". |
| `best_lengths` | list[str] | 1–5 of: `under-15s`, `15-30s`, `30-60s`, `60-90s`, `90-180s`. |

## Families

| Key | Prefix | Covers |
|-----|--------|--------|
| `curiosity` | CUR | Information gaps, incomplete information, "the reason is…", unexplained specifics |
| `mystery` | MYS | Suspense, delayed reveals, unexplained events, investigations, "what happens next" |
| `contrarian` | CON | Myth-busting, truthful but surprising claims, "stop doing X", correcting common beliefs |
| `question` | QUE | Questions to the viewer: quiz, self-assessment, rhetorical, hypothetical, "would you…" |
| `results` | RES | Results-first, proof, before/after, transformation, outcome-led openings |
| `demonstration` | DEM | Showing a process, a trick, a product, a visual action in progress, satisfying motion |
| `story` | STY | Narrative openings: in medias res, personal stories, characters, confessions, dialogue |
| `educational` | EDU | Value promises, lists, how-to, frameworks, mistakes, "things nobody tells you" |
| `emotional` | EMO | Relatability, identity, POV, nostalgia, empathy, awe, frustration, wholesome moments |
| `humor` | HUM | Comedy openings: absurd premise, misdirection, exaggeration, deadpan, parody structure |
| `challenge` | CHL | Stakes, challenges, experiments, tests, bets, constraints, time limits |
| `audio` | AUD | Sound-led hooks: a sound effect, music drop, voice timbre, ASMR, silence, a recognisable audio cue |
| `visual` | VIS | First-frame composition, on-screen text design, scale, motion and camera moves, colour, faces |
| `social` | SOC | Community, participation, replies to comments, series, callbacks, direct address to a group |
| `authority` | AUT | Credibility, insider access, expertise, news and timeliness, data and receipts |

## Vocabularies

**Mechanisms:** information-gap, novelty, expectation-violation, pattern-interrupt, self-relevance,
social-proof, loss-aversion, identity, emotional-arousal, humor, anticipation, conflict, authority,
visual-salience, motion-salience, audio-salience, concreteness, specificity, contrast, stakes,
narrative-transportation, utility.

**Categories:** entertainment, comedy, gaming, education, storytelling, facts-trivia, history,
technology, science, sports, business, product-demo, reviews, documentary, challenges,
experiments, tutorials, motivation, news, commentary, fiction.
