# Script Optimisation Framework
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: nine editing passes that turn a first draft into a tight short-form script, plus rules for writing that does not sound generic or AI-written.
> Related: [copywriting](../research/copywriting.md) · [storytelling](../research/storytelling.md) · [storytelling frameworks](../databases/storytelling-frameworks.md) · [retention analysis](./retention-analysis.md) · [hook library](../databases/hook-library.md) · [scoring](./video-scoring.md)

Write the payoff first, then the hook that promises exactly it, then the middle. Then edit in
passes: each pass looks for one kind of problem, which is faster and more reliable than
re-reading for "anything wrong".

## The nine passes

| Pass | Question | What to do | Evidence |
|------|----------|-----------|----------|
| 1. Promise | Can you state the hook's promise and the payoff in one line each, and do they match? | If not, rewrite the hook to promise exactly what the payoff delivers. | [HOOK-R-01](../research/hooks.md), [HOOK-R-02](../research/hooks.md) |
| 2. Cut | Which lines could go without the viewer noticing? | Delete greetings, "in this video", context the viewer doesn't need, repeated points, filler words. Aim to cut 20–30% of the first draft [O]. | Coherence: [RET-20](../research/retention.md) [S] |
| 3. Causality | Is every beat linked by "but" or "therefore"? | Rewrite "and then" links; reorder beats so each one raises a new question or stakes. | [storytelling](../research/storytelling.md) STO-01 [O] |
| 4. Ear | Does it sound like a person talking? | Read aloud with a timer. Short sentences (under ~20 words), active verbs, plain words, contractions. One idea per sentence. | [RET-23](../research/retention.md) (conversational style) |
| 5. Picture | Does every line have something to look at that shows it? | Add a VISUAL for each line; replace abstract lines with demonstrations; put key words or numbers on screen (not full transcripts over busy shots). | [RET-21](../research/retention.md), [RET-22](../research/retention.md), [RET-28](../research/retention.md) |
| 6. Loops | Is there always an open question between the hook and the payoff? | Add a micro-hook at each section turn ("but that's not the strange part"); hold the main answer until the payoff. Pay off every loop. | [RET-25](../research/retention.md); [psychology](../research/psychology.md) PSY-21 |
| 7. Payoff | Is the payoff the peak, clear and visual? | Make it the most surprising or useful moment; show it; pause a beat before it. | [RET-24](../research/retention.md) |
| 8. Ending | Does the video end within a second or two of the payoff? | Cut the outro; fold any CTA into the last line; try a loop back to frame 1. | [RET-31](../research/retention.md) |
| 9. De-AI and truth | Would a viewer believe a person wrote this, and is every fact sourced? | Apply the rules below; mark unsourced facts `[VERIFY]` and resolve or cut them. | [copywriting](../research/copywriting.md) |

Run `python -m shortform_intel retention script.txt` after passes 2, 6 and 8.

## Writing that doesn't sound generic

Avoid **[O]** (practitioner consensus on what reads as template or AI writing):

| Avoid | Write instead |
|-------|---------------|
| "In today's fast-paced world…", "Have you ever wondered…" | Start with the specific thing: "This bridge hums every windy night." |
| "Delve", "unlock", "game-changer", "revolutionary", "seamless", "elevate" | The plain verb: "look at", "use", "changes", "new", "smooth", "improve" |
| "It's not just X, it's Y" as a reflex | Say Y, with the detail that makes it true |
| Lists of three adjectives | One precise adjective, or a fact |
| Generic examples ("a business", "a person") | A named object, place, number or time |
| Hedging ("kind of", "sort of", "I think maybe") | State it, or say exactly how sure you are |
| Moral at the end ("And that's why we should all…") | End on the payoff or the image |
| Rhetorical questions with obvious answers | Questions the viewer can't answer yet |

## Word budgets

At a planning rate of 150–170 wpm with room for pauses, budget about 2.2 spoken words per
second of runtime [O] ([story-length matrix](../databases/storytelling-frameworks.md)):

| Length | Words (practical) |
|--------|-------------------|
| 15 s | 31–36 |
| 30 s | 64–72 |
| 45 s | 95–108 |
| 60 s | 128–145 |
| 90 s | 190–215 |

Measure your own voice or your TTS voice and adjust (`--wps` in the analyser).

## Before / after

The [weak](../examples/scripts/weak-version.txt) and [strong](../examples/scripts/strong-version.txt)
example scripts tell the same facts. The strong version: opens on the claim (pass 1), cut the
greeting and context (pass 2), links beats with "but" (pass 3), uses short spoken sentences
(pass 4), gives every line a shot (pass 5), holds two loops to a single payoff (pass 6), pauses
before the reveal (pass 7) and ends with a callback (pass 8). The analyser's high flags drop from
one to zero and its retention estimate rises from 4.2 to 8.2.
