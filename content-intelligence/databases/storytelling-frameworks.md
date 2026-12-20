# Storytelling Frameworks Catalogue
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: practical story structures for 10–180 s short-form video. (a) A story-length matrix with one original beat-by-beat example per length; (b) 28 frameworks with origin, evidence tag, beats, timing maps, best categories, limits, example outlines and common mistakes. · Related: [storytelling research](../research/storytelling.md), [retention](../research/retention.md), [hooks](../research/hooks.md), [psychology](../research/psychology.md), [hook library](../databases/hook-library.md), [content formats](../databases/content-formats.md)

---

## How to use this catalogue

1. **Pick the runtime first** and read its row in the [story-length matrix](#a-story-length-matrix).
   Runtime decides how many beats you can afford ([STO-29](../research/storytelling.md#sto-29-runtime-sets-the-beat-budget)).
2. **Pick the goal** (make them laugh, teach, sell, tell a story, reveal, build a series) and use the
   [framework chooser](#framework-chooser) to shortlist 2–3 frameworks.
3. **Fill the beats**, apply the timing map for your length, then run the
   [practical checklist](../research/storytelling.md#practical-checklist) in the research file.
4. **Write the beat connectors.** Every gap should read "but" or "therefore"
   ([STO-01](../research/storytelling.md#sto-01-causal-beats-but-and-therefore-not-and-then)).

**Evidence note.** Each framework's *origin* carries an evidence tag. **Every timing map in this file
is [H]**: they are our allocations, derived from the craft findings in
[storytelling.md](../research/storytelling.md), not measured. Calibrate them against your own
retention curves and log tests in `experiments/experiments.md`. Examples are original
illustrations; where an example states a real-world fact, it is a widely documented one, but check
it before publishing.

**Sources added in this file** (beyond the research file): TikTok's own ad creative guidance,
which recommends narrative structures such as "a-ha moments, problem-solutions, or a customer
journey" and naming a pain point in the first 3–6 seconds [V] (dated 2023); YouTube's change to
Shorts view counting [V] (dated 2025-03); creator Jenny Hoyos's described structure [O];
Quesenberry & Coolsen's ad study [M]; and copywriting sources for PAS and BAB [O].

---

## (a) Story-length matrix

**Speaking rate (updated 2026-12-20).** The 150–170 words-per-minute planning range (about 2.5–2.8
words per second) stays **[O]**: it is our planning choice for clear narration. It now has citable
anchors, which put it at the *slow-to-middle* end of natural speech:

| Source | Speech type | Rate | Evidence |
|---|---|---|---|
| ACX (Audible's audiobook platform) help centre | Audiobook narration | "about 9,300 words per finished hour" ≈ **155 wpm** | [V] for ACX's own estimate (a runtime estimate, not a standard) |
| Yuan, Liberman & Cieri (2006, Interspeech), Switchboard corpus | US telephone conversation, both speakers' words ÷ total time | ≈ **196 wpm** overall (slides: 193); conversations ranged ≈111–291 wpm | [M] corpus study |
| Language Log (2005) analysis of the Fisher corpus | US telephone conversation, per speaker side | mean **172.7 wpm**, SD 27.2 | [M] (blog analysis of a research corpus) |
| Cross-language radio-bulletin study (not identified in the search summary — trace before citing) | Radio news bulletins | 168 wpm (English, BBC) to 210 wpm (Spanish, RNE) | [M] unconfirmed |
| Wang Li (2021, Francis Academic Press) | British English re-measurement | 198 wpm, 265 syllables/min | [M] single study, lesser-known venue |

Tauroza & Allison (1990, *Applied Linguistics* 11(1):90–105) measured British English in four
situations — conversations, academic lectures, interviews and radio monologues — but their
per-situation figures were again **not confirmed** this session, so none are quoted here. Yuan et
al. also report that very short segments (one to seven words) are spoken much faster, while
segments of about 8–30 words hold a steady rate — relevant to punchy one-line hooks.

**What this means for the matrix:** 150–170 wpm suits clear voiceover and most TTS; energetic
talking-head delivery often runs closer to conversational rates (~175–195 wpm), which fits roughly
10–20% more words than the "raw" column [H]. Delivery varies widely between people and TTS voices.
**Measure your own:** time a 100-word read, or divide word count by audio seconds for the TTS
output of a pipeline like MoneyPrinter. The "practical target" column assumes ~85% of the raw
figure to leave room for pauses, visual-only beats and punchline timing [H].

| Length | Beats that fit | Setup budget | Full arc possible? | What to cut first | VO words (raw, 150–170 wpm) | Practical VO target [H] | Best-fit frameworks |
|---|---|---|---|---|---|---|---|
| **10 s** | 2 (situation + turn), at most 3 micro-beats | ≤1.5 s, visual only | No: a *moment*, not a story | Backstory, character intro, explanation, CTA, any second idea | 25–28 | 20–24 (or text only) | Setup–punch, rule of three, micro-kishōtenketsu, loop |
| **15 s** | 3 (setup, build, turn/payoff) | ≤2 s | Minimal: one turn | Secondary characters, a second obstacle, verbal context that a visual can carry | 37–42 | 31–36 | Setup–misdirect–punch, ABT, myth–truth–proof, reveal |
| **30 s** | 4–5 | ≤3 s | Yes, compressed: one obstacle, one reversal | Subplots, second example, long resolution, "lesson" voiceover | 75–85 | 64–72 | Hook–setup–escalation–payoff, ABT, PAS, challenge-lite, in medias res |
| **45 s** | 5–6 | ≤4 s | Yes, with one escalation step | More than two try–fail cycles; recap lines | 112–127 | 95–108 | Man in a hole, experiment, tutorial with a promise, versus |
| **60 s** | 6–8 | ≤5 s | Yes: escalation, reversal, resolution, meaning | Tangents; more than one lesson; second open loop that won't pay off | 150–170 | 128–145 | Story Spine, compressed Story Circle, transformation, challenge |
| **90 s** | 8–10 | ≤6 s (still front-loaded) | Yes, plus a midpoint turn and a second open loop | Repetition; any beat without a new question, escalation or reveal | 225–255 | 190–215 | Mini-doc, confession, challenge, mystery box |
| **180 s** | 12–16, in 2–3 sequences | ≤8–10 s | Yes, multi-sequence (each sequence a mini-arc) | Context dumps; flat middles; re-hooks spaced more than ~30 s apart [H] | 450–510 | 380–430 | Mini-doc, full Story Circle, transformation, series episode |

### 10 s example: "Only wakes for meetings" (micro-kishōtenketsu, text only)

| Time | Beat | Visual | Text / VO |
|---|---|---|---|
| 0.0–1.5 | Ki (situation, hook) | Cat asleep across a laptop keyboard | Text: "My most relaxed coworker" |
| 1.5–5.0 | Shō (development) | Three fast cuts: kettle boiling, doorbell, vacuum passing inches away; cat does not move | Sound only |
| 5.0–8.5 | Ten (turn) | Video-call ringtone; cat's head snaps up and stares into the webcam | Sound only |
| 8.5–10.0 | Ketsu (resolution) | Call connects; cat yawns on camera | Text: "Only wakes up for meetings." |

Words: ~10 on-screen, 0 VO. Shows that a 10 s video can carry an arc *implied* by sound and image.

### 15 s example: "Hidden vegetables" (setup–misdirect–punch)

| Time | Beat | Visual | Text / VO |
|---|---|---|---|
| 0–2 | Setup | Toddler in high chair, parent holding broccoli like contraband | Text: "Parenting hack: hidden vegetables" |
| 2–9 | Misdirect (it's working) | Broccoli chopped tiny, folded into a pancake, syrup, neat plating; toddler takes a bite and smiles | VO: "Broccoli, chopped tiny, folded into a pancake. Syrup. Presentation matters." |
| 9–12 | Punch | Toddler calmly pulls out every piece of broccoli and hands it to the parent, keeps eating the pancake | No VO (silence is the timing) |
| 12–15 | Tag | Parent eats the broccoli, shrugs | VO: "Well. Someone in this house is eating vegetables." |

Words: ~18 VO + 4 text.

### 30 s example: "Locked out in a towel" (in medias res + but/therefore chain)

| Time | Beat | Visual | VO |
|---|---|---|---|
| 0–3 | Hook (the loaded moment) | Me in a towel in a hallway, staring at a closed door | "Locked out. In a towel. Guess who was home." Text: "the neighbour I reported for noise" |
| 3–8 | Setup | Quick reconstruction: trash bag, door swinging shut, keys and phone on the counter inside | "I'd taken the trash out. The door clicked shut. Keys, phone: inside." |
| 8–15 | But | One lit doorway down the hall, drum sounds through the door | "Only one light on in the building. 4B. The drummer I'd reported twice." |
| 15–23 | Therefore | He opens the door holding drumsticks, listens, steps out onto his balcony and climbs across | "He opened the door holding drumsticks. Listened. Then climbed from his balcony onto mine." |
| 23–28 | Payoff | My door opens from the inside; he hands me a flyer | "Unlocked my door from the inside and handed me a flyer. His gig. Friday." |
| 28–30 | Tag | Me in a crowd at a small venue, wincing and smiling | "I went. Still loud." |

Words: ~66 (target 64–72).

### 45 s example: "Fold a fitted sheet flat in four moves" (tutorial with a promise)

| Time | Beat | Visual | VO |
|---|---|---|---|
| 0–3 | Promise | Finished flat square of a fitted sheet, dropped on a shelf | "A fitted sheet, folded flat, in four moves." |
| 3–7 | Pain | Crumpled sheet ball stuffed in a cupboard | "If yours lives as a ball in the cupboard, same." |
| 7–15 | Move 1 | Sheet inside out, hands in two corners of a short side, one tucked into the other | "One: inside out, hands in two corners on the short side. Tuck one corner into the other." |
| 15–23 | Move 2 | Same with the other two corners, then both pairs together | "Two: same with the other two corners. Now tuck those into the first pair." |
| 23–31 | Move 3 | Laid flat on a bed, elastic edges folded in to a rectangle | "Three: lay it flat. Fold the elastic edges in so you get a rectangle." |
| 31–39 | Move 4 | Folded in thirds lengthwise, then halves | "Four: fold in thirds lengthwise, then in half, then half again." |
| 39–45 | Proof | Split screen: ball vs square, same shelf, same framing | "Ball versus square. It takes a minute once you've done it twice." |

Words: ~88 (under the 95–108 target, which leaves time for the hands to be seen).

### 60 s example: "Dinner with only a hotel kettle" (challenge: stakes–attempt–obstacle–result)

| Time | Beat | Visual | VO |
|---|---|---|---|
| 0–3 | Stakes | Hotel desk, a kettle, a grocery bag | "Hotel room. No kitchen. One kettle. Can I make a real dinner?" |
| 3–8 | Rules | Items laid out; 30:00 timer appears in corner | "Rules: only what's in this bag, no microwave, thirty minutes." |
| 8–20 | Attempt (early win) | Couscous in a mug, boiling water, plate on top, fork-fluffing | "Couscous first: boiling water over it, a plate on top, five minutes. Fluffy. Easy win." |
| 20–32 | Obstacle (but) | Fork hits icy peas; close-up of frost | "But the frozen peas. Water from a kettle isn't hot for long, and they're still icy in the middle." |
| 32–44 | Adaptation (therefore) | Pour, wait, drain into the sink, refill: three rounds, timer still running | "So: pour, wait two minutes, drain, refill. Three rounds. Finally, actual peas." |
| 44–54 | Result | Plated bowl: couscous, peas, feta, lemon, tomatoes; timer stops at 27:40; first bite | "Couscous, peas, feta, lemon, cherry tomatoes. Twenty-seven minutes, forty seconds." |
| 54–60 | So what + tag | Chewing, nodding | "Six out of ten. Would make again. Would buy a bigger mug." |

Words: ~100 (room left for the taste reaction).

### 90 s example: "Why airliner windows have rounded corners" (mini-doc with staged reveal)

| Time | Beat | Visual | VO |
|---|---|---|---|
| 0–5 | Hook (anomaly) | A square house window next to a rounded aircraft window | "Every airliner window has rounded corners. That shape was paid for, painfully, in 1954." |
| 5–15 | Context | Animated fuselage inflating slightly at altitude, relaxing on landing; a counter ticking up flights | "Jet airliners fly high, so the cabin is pressurised. Every flight the fuselage swells a little, then relaxes when you land. Thousands of times." |
| 15–30 | Open loop 1 | Archive-style stills (licensed or recreated) of the de Havilland Comet; headline-style text: two accidents, 1954 | "In the early 1950s the world's first jet airliner, the de Havilland Comet, was the future of travel. Then, in 1954, two Comets broke apart in flight within a few months." |
| 30–50 | Investigation (midpoint turn) | Diagram of a fuselage in a water tank, pressure cycles counting up | "Investigators put an entire Comet fuselage in a water tank and pressurised it again and again, flight after simulated flight. Eventually, it split open." |
| 50–65 | Reveal (the mechanism) | Stress-line animation crowding at a sharp corner, a hairline crack growing | "The cracks had grown from the corners of cut-outs in the skin. A sharp corner concentrates stress. Repeat the load enough times and a tiny crack grows: metal fatigue." |
| 65–80 | So what | Same animation with a rounded corner, stress lines spreading evenly; modern cabin window | "A rounded corner spreads that stress out. Windows, doors and hatches got curves, and designers started testing for fatigue over an aircraft's whole life." |
| 80–90 | Callback ending | Slow push-in on a passenger's window at sunset | "So that curve next to your seat isn't styling. It's a lesson, built into the wall." |

Words: ~166 (under the 190–215 target, leaving space for the diagrams). Facts are widely documented
history of the Comet investigation; verify details and use licensed imagery before publishing.

### 180 s example: "Restoring my dad's bike for his 60th" (transformation + personal, three sequences)

| Time | Beat | Visual | VO (summary and sample lines) |
|---|---|---|---|
| 0–5 | Hook (goal + deadline) | Old photo of dad on a red bike; cut to a rusty $20 frame | "My dad turns 60 in 12 days. I'm turning this into that." |
| 5–15 | Stakes (why it matters) | Dad's hands in the old photo; me at the thrift store | He sold his bike when I was a kid to pay for my first school trip. (~25 words) |
| 15–35 | Sequence 1: strip-down | Fast montage: wheels off, chain fused with rust, "Day 2" text | Plan: bare frame by day 3. (~45 words) |
| 35–50 | Sequence 1 but | Seat post won't move, me hanging off it | "But the seat post had rusted into the frame." |
| 50–60 | Sequence 1 therefore + re-hook | Penetrating oil, overnight timelapse, it frees; then a close-up of a hairline crack | "Therefore: oil, overnight, patience. It came out. Then I found the crack." (re-hook ~60 s) |
| 60–85 | Sequence 2: the cost | Welder friend repairs the rear dropout; receipt on screen | It cost $80 and two of my twelve days. (~55 words) |
| 85–105 | Sequence 2 but | Fresh paint drying: it's the wrong red next to the photo | "I'd matched the red from a photo taken in 1983. Wrong red." |
| 105–115 | Sequence 2 therefore + re-hook | Sanding, second coat, closer match; then a calendar: "Day 11", empty parcel tracker | Second coat. "Day 11. The parts never arrived." (re-hook ~110 s) |
| 115–140 | Sequence 3: the turn | Local bike shop; older mechanic recognises the model, brings parts from the back | He'd owned the same model and kept the parts. (~60 words) |
| 140–150 | Sequence 3 push | Night assembly, headlamp, brakes adjusted, 2 a.m. clock | Final assembly at 2 a.m. (~20 words) |
| 150–170 | Reveal | Sheet over the bike in the garden; dad lifts it; his real reaction; he rides around the block | Minimal VO; let the reaction play. |
| 170–180 | Coda (callback) | Split screen: 1983 photo vs today, same pose | "He says the brakes feel better than the originals. I didn't tell him they *are* the originals." |

Words: ~380–420 across the full script. Three sequences, each with its own but/therefore, and re-hooks
at about 60 s and 110 s.

---

## (b) Frameworks

### Index

| ID | Framework | Min. sensible length [H] | Primary mechanisms | Origin evidence |
|---|---|---|---|---|
| STF-01 | Hook–Setup–Escalation–Payoff | 20 s | information-gap, anticipation, stakes | [O]/[H] |
| STF-02 | Problem–Agitate–Solve | 15 s | self-relevance, utility, loss-aversion | [O]; TikTok guidance [V] |
| STF-03 | Before–After–Bridge | 15 s | contrast, utility | [O] |
| STF-04 | And–But–Therefore (ABT) | 10 s | expectation-violation, information-gap | [O]; [M] correlational |
| STF-05 | Story Spine | 25 s | narrative-transportation, conflict | [O] |
| STF-06 | Story Circle (compressed) | 45 s | narrative-transportation, identity | [O] |
| STF-07 | Kishōtenketsu | 10 s | expectation-violation, novelty | [O] (contested) |
| STF-08 | In medias res | 20 s | information-gap, motion-salience | [O]; [M] mechanism |
| STF-09 | Mystery box | 20 s | information-gap, anticipation | [O]; [M] curiosity |
| STF-10 | Countdown / list with escalating value | 25 s | anticipation, utility | [O] |
| STF-11 | Myth–Truth–Proof | 15 s | expectation-violation, authority | [O]/[H] |
| STF-12 | Challenge | 25 s | stakes, anticipation, conflict | [H] |
| STF-13 | Experiment | 25 s | information-gap, self-relevance | [H] |
| STF-14 | Transformation | 20 s | contrast, visual-salience | [H] |
| STF-15 | Mini-doc | 60 s | information-gap, novelty, authority | [H] |
| STF-16 | Personal confession | 25 s | identity, emotional-arousal, specificity | [O]/[H] |
| STF-17 | Reaction / reveal | 15 s | anticipation, emotional-arousal | [O]/[H] |
| STF-18 | Comedy setup–misdirect–punch (+ tag) | 8 s | humor, expectation-violation | [M] theory; [O] craft |
| STF-19 | Rule of three | 8 s | humor, pattern-interrupt | [O] |
| STF-20 | Loop structure | 7 s | pattern-interrupt, novelty | [H]; YouTube counting [V] |
| STF-21 | Versus / comparison | 25 s | contrast, utility | [O]/[H] |
| STF-22 | Day-in-the-life with a turn | 25 s | identity, expectation-violation | [H] |
| STF-23 | Tutorial with a promise | 20 s | utility, concreteness | [O]; TikTok guidance [V] |
| STF-24 | News explainer (what–why–next) | 25 s | self-relevance, specificity | [O] |
| STF-25 | Cliffhanger series episode | 30 s | information-gap, anticipation | [O]/[H] |
| STF-26 | Twist ending | 12 s | expectation-violation, surprise | [O] |
| STF-27 | Man in a hole (emotional arc) | 25 s | emotional-arousal, conflict | [M] arcs; [O] Vonnegut |
| STF-28 | But–Therefore chain (causal ladder) | 12 s | conflict, information-gap | [O] |

---

### STF-01 · Hook–Setup–Escalation–Payoff
- **Origin / evidence:** Practitioner synthesis: three-act structure compressed for the feed plus
  escalation ([STO-03](../research/storytelling.md#sto-03-beginningmiddleend-compresses-it-does-not-disappear),
  [STO-06](../research/storytelling.md#sto-06-escalation)). Creator Jenny Hoyos describes a close
  relative: hook, foreshadowing, pacing break, problem, solution, and says she writes the hook and
  the last line first (per secondary summaries of her Creator Science interview) [O]. The four-part
  label is our synthesis [H].
- **Beats:** 1. Hook: the promise or disturbance. 2. Setup: who, what they want, the stakes (minimum
  viable context). 3. Escalation: 2–4 rising beats joined by but/therefore. 4. Payoff: answer the
  hook; optional tag.
- **Timing map:** 30 s: Hook 0–3 · Setup 3–6 · Esc 1 6–12 · Esc 2 12–18 · Esc 3 18–24 · Payoff 24–30.
  60 s: Hook 0–3 · Setup 3–8 · Esc 1 8–18 · Esc 2 18–30 · Esc 3 30–42 · Esc 4 42–52 · Payoff 52–60.
- **Best categories:** entertainment, challenges, experiments, product-demo, storytelling.
- **When NOT to use:** Single facts with nothing to escalate; when escalation would require
  exaggerating results.
- **Example outline:** "Can one sheet of paper hold a can of beans?" Hook: the can crushes a flat
  sheet bridged across two cups. Setup: rules (one A4 sheet, 10 cm gap). Esc 1: folded in half,
  holds a phone, not the can. Esc 2: rolled tube, wobbles. Esc 3: accordion fold, holds the can.
  Payoff: "Folds add stiffness. That's why cardboard is corrugated." Tag: second can.
- **Common mistakes:** Setup longer than the hook promised; escalation beats of equal size; payoff
  smaller than the hook; explaining the payoff instead of showing it.

### STF-02 · Problem–Agitate–Solve (PAS)
- **Origin / evidence:** Direct-response copywriting. Most closely associated with Dan Kennedy (*The
  Ultimate Sales Letter*); sources disagree whether he invented or popularised it [O]. TikTok's own ad
  guidance recommends starting with a relatable problem or moment, introducing the product as the
  solution and ending on a clear benefit, and one TikTok creative-tips guide says to highlight a pain
  point in the first 3–6 seconds [V] (dated 2022–2023; these are TikTok's recommendations, not
  evidence that the structure works).
- **Beats:** 1. Problem, named in the viewer's own words. 2. Agitate: show the cost, concretely and
  honestly. 3. Solve: the fix, demonstrated. 4. Proof or CTA (optional).
- **Timing map:** 15 s: Problem 0–3 · Agitate 3–7 · Solve 7–13 · CTA 13–15.
  30 s: Problem 0–3 · Agitate 3–9 · Solve 9–24 · Proof/CTA 24–30.
- **Best categories:** product-demo, tutorials, business, reviews, technology.
- **When NOT to use:** When the problem isn't real for this audience; health or money topics where
  "agitate" slides into fear-mongering; when "solve" is only "buy this".
- **Example outline:** Problem: "Storage full. Again." (pop-up appears mid-recording). Agitate: the
  missed moment, the deleting-photos-in-a-panic montage. Solve: open the storage settings, sort
  message attachments by size, delete three huge videos you'd forgotten; enable automatic deletion
  of old voice messages. Proof: storage bar before vs after.
- **Common mistakes:** Agitating for half the video; a solution that is never shown working; fake
  urgency; agitation the product doesn't actually solve.

### STF-03 · Before–After–Bridge (BAB)
- **Origin / evidence:** Copywriting formula (Before: the current pain; After: the ideal outcome;
  Bridge: how to get there). We could not trace an originator [O]. In video it is often reordered as
  After–Before–Bridge so the "after" serves as the hook [H].
- **Beats:** 1. Before: the current state, honestly shown. 2. After: the desired state, shown in the
  same conditions. 3. Bridge: the steps or product that get you there.
- **Timing map:** 15 s: Before 0–4 · After 4–8 · Bridge 8–15.
  45 s: After (hook) 0–3 · Before 3–9 · Bridge 9–40 · After again / CTA 40–45.
- **Best categories:** tutorials, product-demo, motivation, business, education.
- **When NOT to use:** When the "after" is not typical or reproducible; when the bridge is too complex
  for the runtime (use a series instead).
- **Example outline:** After: a clean desk, one cable visible. Before: the cable nest behind the
  monitor. Bridge: a tray screwed under the desk for the power strip, adhesive clips along the edge,
  velcro ties; each step's result shown.
- **Common mistakes:** A "before" staged worse than reality; different lighting or angle between before
  and after; a bridge that skips the hard step.

### STF-04 · And–But–Therefore (ABT)
- **Origin / evidence:** Randy Olson, *Houston, We Have a Narrative* (2015), inspired by screenwriters'
  but/therefore editing [O]. Related correlational evidence: more narrative abstracts drew more citations
  in climate science (Hillier et al. 2016) [M] ([STO-02](../research/storytelling.md#sto-02-abt-andbuttherefore-and-the-narrative-index)).
- **Beats:** 1. And: shared context (one or two facts). 2. But: the tension, problem or surprise.
  3. Therefore: the consequence, the action, or what it means. Hook variant: open on the "but".
- **Timing map:** 15 s: And 0–4 · But 4–9 · Therefore 9–15.
  30 s: And 0–6 · But 6–14 · Therefore 14–30 (the explanation lives in "therefore").
- **Best categories:** education, science, news, business, commentary, technology.
- **When NOT to use:** As cover for a false dichotomy; pure comedy (use STF-18); when there is no real
  tension in the topic.
- **Example outline:** "Octopuses have three hearts **and** blue blood. **But** one of those hearts
  stops beating when they swim. **Therefore** they'd usually rather crawl: swimming wears them out."
  Visual: an octopus jetting, then crawling across rocks.
- **Common mistakes:** An "and" that runs long; a "but" that isn't surprising; a "therefore" that just
  restates the "but".

### STF-05 · Story Spine
- **Origin / evidence:** Improv exercise by Kenn Adams (late 1980s by his account), popularised by
  Pixar's Emma Coats as rule #4 of her 2011 tweets [O] ([STO-08](../research/storytelling.md#sto-08-story-spine-kenn-adams)).
- **Beats:** Once upon a time + Every day (normal world) → One day (disruption) → Because of that
  (×2 or more) → Until finally (climax) → And ever since then (new normal).
- **Timing map:** 30 s: Normal 0–4 · One day 4–8 · Because 8–14 · Because 14–20 · Until finally 20–26 ·
  Ever since 26–30.
  60 s: Normal 0–5 · One day 5–12 · Because 12–22 · Because 22–32 · Because 32–42 · Until finally 42–52 ·
  Ever since 52–60.
- **Best categories:** storytelling, business (origin stories), motivation, fiction, history.
- **When NOT to use:** Under ~20 s (start at "one day" instead); when nothing has changed by the end.
- **Example outline:** Every day a small bakery sold 20 loaves. One day a power cut killed the oven.
  Because of that, they baked in the pizzeria's wood oven next door. Because of that, the crust was
  better than ever. Because of that, they started using the wood oven every Friday. Until finally,
  there was a Friday queue down the street. Ever since then, "the power-cut loaf" is on the menu.
- **Common mistakes:** A slow "every day" opening; "because of that" beats that are really "and then";
  reading the prompts aloud.

### STF-06 · Story Circle (compressed)
- **Origin / evidence:** Dan Harmon's eight-step simplification of the hero's journey (Channel 101 wiki)
  [O] ([STO-09](../research/storytelling.md#sto-09-story-circle-compressed)).
- **Beats (compressed to 4):** You + Need (comfort zone, want) → Go + Search (unfamiliar situation,
  adapting) → Find + Take (getting it, paying the price) → Return + Change (back, but different).
  Use all 8 from ~90 s.
- **Timing map:** 60 s: You/Need 0–8 · Go/Search 8–28 · Find/Take 28–48 · Return/Change 48–60.
  90 s: You 0–5 · Need 5–10 · Go 10–20 · Search 20–40 · Find 40–55 · Take 55–68 · Return 68–80 ·
  Change 80–90.
- **Best categories:** storytelling, motivation, documentary, entertainment.
- **When NOT to use:** Under ~45 s; comedy bits; pure information.
- **Example outline:** You/Need: a shy accountant wants to try stand-up once. Go/Search: signs up for
  an open mic, writes 40 jokes, cuts to 5, rehearses to the dog. Find/Take: gets one huge laugh, and
  forgets the other four jokes completely. Return/Change: back at the office, she volunteers to present
  the quarterly numbers. "Turns out the scary part is the same."
- **Common mistakes:** Skipping "Take" (the cost is what makes it relatable); telling the change instead
  of showing it; a 40-second "You" section.

### STF-07 · Kishōtenketsu
- **Origin / evidence:** Four-part structure from Chinese four-line poetry, adopted in Korea and Japan.
  The popular "no-conflict" description is contested [O] ([STO-10](../research/storytelling.md#sto-10-kishōtenketsu-a-turn-instead-of-a-fight)).
- **Beats:** Ki (introduce) → Shō (develop) → Ten (turn: an unexpected element or juxtaposition) →
  Ketsu (reconcile: show how it fits).
- **Timing map:** 10 s: Ki 0–2 · Shō 2–5 · Ten 5–8 · Ketsu 8–10.
  30 s: Ki 0–6 · Shō 6–15 · Ten 15–23 · Ketsu 23–30.
- **Best categories:** comedy, entertainment, storytelling, fiction.
- **When NOT to use:** Persuasion and challenge videos that run on stakes; when the turn is random rather
  than recontextualising.
- **Example outline:** Ki: a grandmother knits every morning by the window. Shō: the pile grows: twelve
  tiny scarves, too small for anyone. Ten: first snowfall; at dusk she's outside tying scarves onto the
  neighbourhood kids' snowmen. Ketsu: next morning the kids find their snowmen dressed and wave up at
  her window.
- **Common mistakes:** A turn too early (nothing to turn against); a ketsu that over-explains; no clear
  "ki" so the turn has no baseline.

### STF-08 · In medias res
- **Origin / evidence:** Classical term for starting mid-action; TV's cold open [O]. Mechanism matches
  Brewer & Lichtenstein's curiosity structure [M] ([STO-11](../research/storytelling.md#sto-11-in-medias-res-and-the-cold-open),
  [STO-12](../research/storytelling.md#sto-12-three-ways-to-order-information-suspense-curiosity-surprise)).
- **Beats:** 1. Peak moment (cold open). 2. Rewind marker ("three hours earlier"). 3. Fast build-up.
  4. Return to the peak. 5. Resolution beyond it.
- **Timing map:** 30 s: Peak 0–3 · Rewind 3–4 · Build 4–20 · Return 20–24 · Resolve 24–30.
  60 s: Peak 0–4 · Rewind 4–5 · Build 5–40 · Return 40–48 · Resolve 48–60.
- **Best categories:** storytelling, entertainment, challenges, documentary.
- **When NOT to use:** When the peak *is* the payoff (open just before it instead); never open on a
  moment that doesn't happen in the video.
- **Example outline:** Peak: me on a ladder holding a half-detached ceiling fan, arms shaking. Rewind:
  "Two hours ago: 'I'll just swap the light.'" Build: the wrong screws, the missing bracket, the
  "how hard can it be" call to my sister. Return: the ladder moment. Resolve: my sister arrives,
  holds the fan, reads the manual aloud.
- **Common mistakes:** A rewind that takes too long; a confusing timeline (use explicit "earlier" text);
  spending the best moment in the first second.

### STF-09 · Mystery box
- **Origin / evidence:** J.J. Abrams, "The Mystery Box", TED2007 [O]; information-gap curiosity
  (Loewenstein 1994) [M] ([STO-14](../research/storytelling.md#sto-14-curiosity-gaps-and-the-mystery-box)).
- **Beats:** 1. The box: a specific, visible unknown. 2. Clues: partial information (1–3). 3. Stakes:
  why it matters. 4. Opening: the reveal. 5. Meaning: what it tells us.
- **Timing map:** 30 s: Box 0–3 · Clue 1 3–9 · Clue 2 9–15 · Stakes 15–20 · Reveal 20–26 · Meaning 26–30.
  60 s: Box 0–4 · Clue 1 4–14 · Clue 2 14–26 · Clue 3 26–38 · Stakes 38–44 · Reveal 44–54 · Meaning 54–60.
- **Best categories:** entertainment, documentary, history, facts-trivia, storytelling.
- **When NOT to use:** When the reveal is weak and you'd have to oversell it; never leave a box unopened
  without an explicit, delivered "part 2".
- **Example outline:** Box: a locked metal tin found inside a wall during a renovation. Clue 1: it
  rattles; it's heavy for its size. Clue 2: a date scratched on the lid, 1962. Stakes: the house's
  first owner's grandson still lives on the street. Reveal: a stack of letters and a pocket watch.
  Meaning: we walk it over to the grandson (with his consent to film).
- **Common mistakes:** Overpromising ("you won't believe…") a modest reveal; too many boxes at once;
  a reveal cut away from or blurred.

### STF-10 · Countdown / list with escalating value
- **Origin / evidence:** Common list format; ordering by rising value applies escalation
  ([STO-06](../research/storytelling.md#sto-06-escalation)) [O].
- **Beats:** 1. Promise (the number and the payoff). 2. Items in rising value; open with a strong one,
  close with the best. 3. Close (the best item's consequence, or a bonus).
- **Timing map:** 30 s (3 items): Promise 0–3 · #3 3–10 · #2 10–18 · #1 18–27 · Close 27–30.
  60 s (5 items): Promise 0–4 · #5 4–13 · #4 13–22 · #3 22–31 · #2 31–41 · #1 41–55 · Close 55–60.
- **Best categories:** facts-trivia, technology, reviews, tutorials, education, history.
- **When NOT to use:** When the items are unconnected and equal in value; padding to reach a round
  number; when the viewer needs the best item immediately (put it first and say so).
- **Example outline:** "Three free things your phone's camera app already does." #3: a level grid for
  straight horizons. #2: tap-and-hold to lock focus and exposure. #1: text recognition: point at a
  Wi-Fi password and copy it. Close: "You've had these the whole time."
- **Common mistakes:** A weak first item (people leave before #1); #1 that isn't actually the best;
  identical rhythm for every item; no connective phrase between items ("but the next one saves more time").

### STF-11 · Myth–Truth–Proof
- **Origin / evidence:** Common explainer pattern; expectation violation followed by evidence [O]. Our
  caution [H]: keep the *truth* more memorable than the myth (state the myth briefly, put the truth on
  screen in bold). We did not retrieve the misinformation-correction research this session; see gaps.
- **Beats:** 1. Myth, stated as a belief ("you've probably heard…"). 2. Truth: the correction.
  3. Proof: demonstration, data or a named source. 4. Takeaway.
- **Timing map:** 15 s: Myth 0–3 · Truth 3–7 · Proof 7–13 · Takeaway 13–15.
  45 s: Myth 0–5 · Truth 5–12 · Proof 12–38 · Takeaway 38–45.
- **Best categories:** science, education, facts-trivia, technology.
- **When NOT to use:** Strawman myths nobody believes; topics where the "truth" is still contested
  (use a "what we know / don't know" format); when you can't show proof.
- **Example outline:** Myth: "You lose most of your heat through your head." Truth: heat loss tracks
  how much skin is exposed; the head isn't special. Proof: thermal-camera comparison, coat-no-hat vs
  hat-no-coat. Takeaway: "Wear the hat if your head's the only bit out."
- **Common mistakes:** A myth more vivid than the truth; proof that is just "trust me"; skipping the
  source on screen.

### STF-12 · Challenge (stakes–attempt–obstacle–result)
- **Origin / evidence:** Our synthesis [H] of conflict, escalation and suspense findings
  ([STO-24](../research/storytelling.md#sto-24-challenge-videos), [STO-13](../research/storytelling.md#sto-13-suspense-needs-the-viewer-to-know-something)).
- **Beats:** 1. Stakes and rules (with a progress marker). 2. Attempt. 3. Obstacle (but). 4. Adaptation
  (therefore). 5. Result, honestly shown. 6. So what / tag.
- **Timing map:** 30 s: Stakes 0–4 · Attempt 4–12 · Obstacle 12–18 · Adapt 18–24 · Result 24–30.
  60 s: Stakes 0–5 · Attempt 5–20 · Obstacle 20–32 · Adapt 32–46 · Result 46–56 · Tag 56–60.
- **Best categories:** challenges, entertainment, sports, gaming.
- **When NOT to use:** Dangerous challenges (platform policies prohibit dangerous acts; see the platform
  research files); staged failures presented as real; rules that change silently.
- **Example outline:** "Solve a Rubik's cube before my pasta water boils." Stakes: pot on the hob, cube
  scrambled, split screen. Attempt: first layer fast. Obstacle: a misplaced edge undoes the second layer.
  Adapt: switch to the slower method I actually know. Result: the pot boils over with one layer left.
  Tag: I finish it while eating.
- **Common mistakes:** Unclear stakes; no progress marker (timer, budget, count); cutting away from the
  result; a result that isn't uncertain.

### STF-13 · Experiment (question–hypothesis–test–result–so what)
- **Origin / evidence:** Our synthesis [H] mirroring the scientific method
  ([STO-25](../research/storytelling.md#sto-25-experiment-videos)).
- **Beats:** 1. Question. 2. Hypothesis or the viewer's guess ("comment your guess"). 3. Test, with the
  setup shown fairly. 4. Result, clearly visible. 5. So what: why, and what it means for the viewer.
- **Timing map:** 30 s: Question 0–3 · Guess 3–6 · Test 6–20 · Result 20–25 · So what 25–30.
  60 s: Question 0–4 · Guess 4–9 · Setup/controls 9–20 · Test 20–40 · Result 40–48 · So what 48–60.
- **Best categories:** experiments, science, technology, product-demo, education.
- **When NOT to use:** An unfair or single-trial test presented as definitive; dangerous chemistry or
  electricity; a result you can't show clearly on a phone screen.
- **Example outline:** "Which melts an ice cube faster: a metal tray or a wooden board?" Guess: most
  people pick wood ("metal feels colder"). Test: identical cubes, same room, timelapse with a clock.
  Result: the metal tray wins easily. So what: metal moves heat into the ice faster, which is exactly
  why it *feels* cold to your hand.
- **Common mistakes:** Uneven conditions; no visible clock; skipping the "why"; overclaiming from one run.

### STF-14 · Transformation
- **Origin / evidence:** Our synthesis [H] ([STO-23](../research/storytelling.md#sto-23-transformation-stories));
  emotionally a rags-to-riches or man-in-a-hole arc ([STO-07](../research/storytelling.md#sto-07-emotional-arcs-six-basic-shapes-and-man-in-a-hole-as-the-short-form-default)).
- **Beats:** 1. After flash (≤2 s, partial). 2. Before, honestly shown. 3. Process. 4. Setback.
  5. Fix. 6. Full reveal in matching framing. 7. Reaction or meaning.
- **Timing map:** 30 s: After flash 0–2 · Before 2–6 · Process 6–18 · Setback 18–22 · Reveal 22–28 ·
  Reaction 28–30.
  60 s: After flash 0–2 · Before 2–8 · Process 8–30 · Setback 30–38 · Fix 38–46 · Reveal 46–56 · Meaning 56–60.
- **Best categories:** tutorials, entertainment, motivation, product-demo.
- **When NOT to use:** Misleading before/afters (different light, angle, filter); body or health
  transformations without careful, policy-compliant claims; results that aren't typical presented as typical.
- **Example outline:** A rusted cast-iron pan from a car-boot sale. After flash: a fried egg sliding
  across a glossy black pan. Before: flaking rust. Process: scrub, vinegar soak. Setback: the soak left
  it worse, grey and patchy. Fix: wash, dry on the hob, thin oil layers baked on. Reveal: the egg slide.
- **Common mistakes:** Showing the full after at the start (nothing left to want); no setback; reveal
  shot from a different angle than the before.

### STF-15 · Mini-doc
- **Origin / evidence:** Our synthesis [H] ([STO-21](../research/storytelling.md#sto-21-mini-documentaries)),
  built on curiosity structure [M] and narrative memory [S] ([STO-22](../research/storytelling.md#sto-22-educational-storytelling-narrative-beats-exposition-for-memory)).
- **Beats:** 1. Anomaly or question. 2. Context (only what's needed). 3. Stage-1 reveal / complication.
  4. Stage-2 reveal (the most surprising true fact). 5. So what. 6. Closing image or callback.
- **Timing map:** 60 s: Anomaly 0–4 · Context 4–14 · Stage 1 14–28 · Stage 2 28–44 · So what 44–54 ·
  Close 54–60.
  180 s: Anomaly 0–6 · Context 6–25 · Stage 1 25–70 · Stage 2 70–125 · So what 125–160 · Close 160–180,
  with a re-hook (new question or "but") roughly every 30 s [H].
- **Best categories:** documentary, history, science, business, technology.
- **When NOT to use:** Under ~30 s (it becomes a fact card); topics you can't verify; dramatising real
  tragedies for engagement.
- **Example outline:** See the 90 s matrix example. Alternative: "A scheduled flight that lasts about
  two minutes." Context: two Orkney islands, a short hop by small plane. Stage 1: why a plane, not a
  boat (tides, weather, school runs). Stage 2: the people who rely on it (teachers, doctors). So what:
  what "remote" means. Close: wheels down before the safety briefing would have finished.
- **Common mistakes:** A context dump up front; one long reveal instead of stages; ending on a fact
  instead of a meaning; unsourced claims.

### STF-16 · Personal confession
- **Origin / evidence:** Storytime craft [O] with our short-form allocation [H]
  ([STO-20](../research/storytelling.md#sto-20-personal-stories-and-confessions)).
- **Beats:** 1. The confession line (the loaded admission). 2. One line of context. 3. What happened
  (2–3 causal beats). 4. What it cost. 5. Reframe, lesson or wry tag.
- **Timing map:** 30 s: Confession 0–3 · Context 3–7 · Events 7–20 · Cost 20–26 · Reframe 26–30.
  60 s: Confession 0–4 · Context 4–10 · Events 10–36 · Cost 36–48 · Reframe 48–60.
- **Best categories:** storytelling, commentary, motivation, entertainment.
- **When NOT to use:** Invented stories presented as true; stories that expose identifiable people
  without consent; trauma shared for engagement without care for yourself or others.
- **Example outline:** "I said I could drive a manual car to get my first job." Context: delivery job,
  age 19. Events: stalled six times leaving the car park; a customer watched me reverse up their
  driveway in first gear; the manager rode along on day two. Cost: a week of unpaid lessons from my
  manager on Sunday mornings. Reframe: "He taught me to drive. I taught him to text with emojis.
  Fair trade."
- **Common mistakes:** Burying the confession; a preachy lesson; a story that doesn't deliver what the
  first line promised.

### STF-17 · Reaction / reveal
- **Origin / evidence:** Common format [O]; anticipation and suspense mechanics
  ([STO-13](../research/storytelling.md#sto-13-suspense-needs-the-viewer-to-know-something)) [O]/[H].
- **Beats:** 1. Set-up: what is about to be revealed and why it matters to the person reacting.
  2. Anticipation: delay that adds information. 3. Reveal. 4. Genuine reaction. 5. Aftermath or context.
- **Timing map:** 15 s: Set-up 0–3 · Anticipation 3–8 · Reveal 8–10 · Reaction 10–14 · Aftermath 14–15.
  45 s: Set-up 0–5 · Anticipation 5–20 · Reveal 20–24 · Reaction 24–38 · Aftermath 38–45.
- **Best categories:** entertainment, storytelling, reviews, product-demo.
- **When NOT to use:** Fake or coached reactions presented as real; reacting to other people's videos
  without adding something of your own (check each platform's originality rules in the platform files).
- **Example outline:** Set-up: my grandad played in a band in 1971; I put their one recording online.
  Anticipation: I tell him I have news about "that old tape", he guesses it got lost. Reveal: a stranger's
  comment from someone who saw them play in 1972. Reaction: he reads it twice, silent. Aftermath: he
  types a reply with one finger.
- **Common mistakes:** Revealing too early; the reactor out of frame or backlit; anticipation that
  repeats instead of adding information.

### STF-18 · Comedy setup–misdirect–punch (+ tag)
- **Origin / evidence:** Incongruity–resolution and benign violation theories [M]; comedy writing craft
  [O] ([STO-18](../research/storytelling.md#sto-18-why-jokes-work-incongruityresolution-and-benign-violation),
  [STO-19](../research/storytelling.md#sto-19-comedy-structures-toolkit)).
- **Beats:** 1. Setup: establish an expectation. 2. Misdirect: reinforce the wrong reading. 3. Punch:
  reveal the other reading. 4. Tag: a second punch off the same setup. 5. Button (optional): a final
  look or line, or a loop back.
- **Timing map:** 10 s: Setup 0–3 · Misdirect 3–6 · Punch 6–8 · Tag 8–10.
  20 s: Setup 0–6 · Misdirect 6–12 · Punch 12–15 · Tag 15–18 · Button 18–20.
- **Best categories:** comedy, entertainment, commentary.
- **When NOT to use:** Punching down; jokes whose "benign" reading depends on an in-group the wider
  feed doesn't share; telegraphed punches.
- **Example outline:** Setup: "My partner says I never listen when she talks about plans." Misdirect:
  earnest face, "so this year I've logged everything she's told me in a spreadsheet" (opens laptop, proud).
  Punch: the spreadsheet is one cell: "something on Tuesday?" Tag: "It's colour-coded."
- **Common mistakes:** Music or captions that give the punch away; a pause too long before the punch;
  a tag that just repeats the punch.

### STF-19 · Rule of three
- **Origin / evidence:** Comedy and rhetoric craft: two items set a pattern, the third breaks it; John
  Vorhaus describes it as groundwork, pattern, break [O]. A Stanford GSB publication on the related
  "repetition-break" plot structure appeared in our searches but was not read; see gaps.
- **Beats:** 1. Item one (pattern). 2. Item two (confirm). 3. Item three (break). 4. Tag (optional).
  Also works as a macro-structure: three sequences, the third different in kind.
- **Timing map:** 10 s: Item 1 0–3 · Item 2 3–6 · Item 3 6–9 · Tag 9–10.
  15 s: Item 1 0–4 · Item 2 4–8 · Item 3 8–12 · Tag 12–15.
- **Best categories:** comedy, entertainment, education, motivation.
- **When NOT to use:** When the third item is a non sequitur rather than a twist on the pattern; when
  your items are long (the pattern needs rhythm).
- **Example outline:** "How to tell the season in my flat. Spring: the cat sheds. Summer: the cat sheds.
  Winter: the cat sheds, but only on the black coat, and only on the way out the door." Tag: lint
  roller in the shoe rack.
- **Common mistakes:** A predictable break; items of uneven length; breaking on the second item.

### STF-20 · Loop structure
- **Origin / evidence:** Short-form practice [H]. Platform fact: since 31 March 2025, YouTube counts a
  Shorts view each time a Short starts to play *or replay*, with no minimum watch time; the earlier metric
  was kept as "engaged views", which YouTube Partner Program eligibility and revenue use [V] (dated
  2025-03). A YouTube post dated 2026-08-19 describes a further change to view counting across YouTube
  from 2026-08-24; we only saw a search snippet, so verify it in the platform files. Whether loops
  improve *distribution* is not stated by any platform we found [H]; third-party guides (Later, vidIQ)
  recommend designing for the loop [O].
- **Beats:** 1. Mid-sentence or mid-motion open. 2. Body. 3. Ending that leads straight into the opening
  (sentence completion, matched frame, matched sound).
- **Timing map:** 10 s: Open 0–1 · Body 1–8 · Bridge 8–10.
  20 s: Open 0–2 · Body 2–17 · Bridge 17–20.
- **Best categories:** comedy, entertainment, tutorials (process clips), product-demo.
- **When NOT to use:** When the ending must land as an ending (emotional stories, CTAs, series
  cliffhangers); as a trick to inflate replays of something viewers didn't enjoy.
- **Example outline:** Open: "…which is why I now own forty-seven teaspoons." Body: I lose a teaspoon,
  buy a pack, lose those, buy more; the drawer overflows. Bridge: I open the dishwasher, it's full of
  teaspoons, I look at camera: "Anyway, I didn't check the dishwasher…" → loops to the opening line.
- **Common mistakes:** An audible seam (audio cut, music that doesn't loop); visual jump at the seam;
  sacrificing the payoff to make the loop work.

### STF-21 · Versus / comparison
- **Origin / evidence:** Common review format; contrast as an attention mechanism [O]/[H].
- **Beats:** 1. Matchup + the criteria. 2. Round 1. 3. Round 2. 4. Round 3 (the decider). 5. Verdict,
  including who should pick which.
- **Timing map:** 30 s: Matchup 0–3 · R1 3–10 · R2 10–17 · R3 17–25 · Verdict 25–30.
  60 s: Matchup 0–5 · R1 5–18 · R2 18–31 · R3 31–46 · Verdict 46–60.
- **Best categories:** reviews, technology, product-demo, sports, education.
- **When NOT to use:** Rigged comparisons; undisclosed sponsorship (disclose per platform rules); when
  one option is obviously better (no tension).
- **Example outline:** "$3 vs $30 kitchen knife." R1: tomato slice (both fine, surprise). R2: onion dice
  (cheap one crushes). R3: three months of daily use, then the tomato again (cheap one tears it). Verdict:
  "Occasional cook: the $3 one plus a $10 sharpener. Daily cook: the $30 one."
- **Common mistakes:** No stated criteria; rounds in random order rather than rising importance; a
  wishy-washy verdict.

### STF-22 · Day-in-the-life with a turn
- **Origin / evidence:** Our synthesis [H]: a routine format given story shape by a turn.
- **Beats:** 1. Hook hinting at the turn. 2. Routine (fast montage). 3. A detail that plants the turn.
  4. The turn (something breaks or reframes the routine). 5. Consequence. 6. New normal / reflection.
- **Timing map:** 30 s: Hook 0–3 · Routine 3–12 · Turn 12–18 · Consequence 18–25 · New normal 25–30.
  60 s: Hook 0–4 · Routine 4–20 · Plant 20–24 · Turn 24–34 · Consequence 34–50 · Reflection 50–60.
- **Best categories:** storytelling, entertainment, business, motivation.
- **When NOT to use:** When nothing happens (a pure vlog relies on personality and aesthetics instead);
  staged events presented as real.
- **Example outline:** Hook: "4 a.m., and someone has left a note on my bakery door." Routine: dough,
  ovens, first trays. Plant: one loaf always set aside by the till. Turn: the note: "Thank you for the
  bread you leave out. I start my shift at the hospital at 5." Consequence: I write back; a second note
  next day. New normal: "Now there are two loaves by the till."
- **Common mistakes:** A routine section that runs too long; a turn too small to justify the build;
  no hook pointing to the turn.

### STF-23 · Tutorial with a promise
- **Origin / evidence:** Common tutorial practice [O]; matches TikTok's recommended problem–solution flow
  [V] (dated 2023).
- **Beats:** 1. Promise: show the result plus the cost (time, effort). 2. Why it matters (one line of
  pain). 3. Steps (3–5), each with a visible result. 4. Proof: the result again, same framing. 5. Bonus
  tip or CTA.
- **Timing map:** 30 s: Promise 0–3 · Why 3–5 · Steps 5–24 · Proof 24–28 · Bonus 28–30.
  60 s: Promise 0–3 · Why 3–7 · Steps 7–48 · Proof 48–55 · Bonus 55–60.
- **Best categories:** tutorials, education, technology, product-demo.
- **When NOT to use:** When the promise can't be delivered in the runtime (split into parts); when the
  steps can't be seen on a phone screen.
- **Example outline:** Promise: tray of crunchy roast potatoes, "30 minutes, three tricks." Why: "Soggy
  roast potatoes are a choice." Steps: parboil 8 minutes; shake in the pan to rough up the edges; into
  oil that's already hot. Proof: the crunch on a fork, same tray. Bonus: "Salt after, not before."
- **Common mistakes:** Skipping the step people usually get wrong; steps with no visible result; a
  promise bigger than the delivery.

### STF-24 · News explainer (what–why it matters–what's next)
- **Origin / evidence:** Broadcast and digital news explainer practice [O]; ABT logic
  ([STO-02](../research/storytelling.md#sto-02-abt-andbuttherefore-and-the-narrative-index)).
- **Beats:** 1. What happened (one specific, dated sentence). 2. Why it matters to the viewer. 3. One key
  piece of context. 4. What's next / what to watch. 5. Source on screen.
- **Timing map:** 30 s: What 0–6 · Why 6–15 · Context 15–23 · Next 23–30 (source on screen throughout).
  60 s: What 0–8 · Why 8–22 · Context 22–40 · Next 40–54 · Source/close 54–60.
- **Best categories:** news, commentary, business, technology.
- **When NOT to use:** Unconfirmed breaking news; speculation presented as fact; outrage framing.
- **Example outline (fictional placeholder):** What: "Our city council voted last night to close Main
  Street to cars on weekends from June." Why: shop deliveries, bus routes, parking. Context: a three-month
  trial last summer, with the council's own footfall numbers (cite them). Next: a review vote in
  September; how to comment.
- **Common mistakes:** Burying the news under context; no date; opinion presented as fact; no source.

### STF-25 · Cliffhanger series episode
- **Origin / evidence:** Serial fiction and TV practice [O]; our short-form allocation [H].
- **Beats:** 1. Recap (≤3 s, "Part 4:"). 2. This episode's goal. 3. Development. 4. Episode payoff (this
  part must deliver something). 5. New complication. 6. A specific cliffhanger question.
- **Timing map:** 30 s: Recap 0–3 · Goal 3–7 · Development + payoff 7–20 · Complication 20–26 ·
  Cliffhanger 26–30.
  60 s: Recap 0–4 · Goal 4–10 · Development 10–32 · Payoff 32–42 · Complication 42–52 · Cliffhanger 52–60.
- **Best categories:** storytelling, fiction, challenges, documentary, entertainment.
- **When NOT to use:** If you can't publish the next part soon; episodes that are all setup and no
  payoff (each must stand alone well enough to satisfy).
- **Example outline:** "Building a treehouse with zero experience, Part 4: the floor." Goal: floor in by
  sunset. Development: joists, a level that won't settle. Payoff: I stand on it; it holds. Complication:
  the neighbour leans over the fence with an envelope. Cliffhanger: "It's from the council. Part 5
  tomorrow."
- **Common mistakes:** A long recap; a vague cliffhanger ("big news coming"); no payoff in this episode;
  parts hard to find (pin or playlist them).

### STF-26 · Twist ending
- **Origin / evidence:** Craft standard "surprising but inevitable" [O]; surprise structure
  ([STO-12](../research/storytelling.md#sto-12-three-ways-to-order-information-suspense-curiosity-surprise),
  [STO-16](../research/storytelling.md#sto-16-twist-and-unexpected-endings)).
- **Beats:** 1. Frame: establish a reading. 2. Plant: a fair, low-salience clue. 3. Reinforce: lead the
  viewer further down the wrong reading. 4. Twist: the fact that reframes everything. 5. Button: final
  line or reaction.
- **Timing map:** 15 s: Frame 0–3 · Plant 3–6 · Reinforce 6–11 · Twist 11–14 · Button 14–15.
  30 s: Frame 0–5 · Plant 5–10 · Reinforce 10–22 · Twist 22–27 · Button 27–30.
- **Best categories:** fiction, comedy, entertainment, storytelling.
- **When NOT to use:** Twists that depend on lying to the viewer; every video on one account (viewers
  learn to predict them).
- **Example outline:** Frame: "POV: the most dedicated person in the office." He's first in, last out,
  waters the plants. Plant: his lanyard says VISITOR (on screen, not mentioned). Reinforce: colleagues
  wave, he fixes the printer. Twist: HR asks his name; he doesn't work here, he's been coming for the
  free coffee for three months. Button: the manager hands him a real lanyard. "Might as well."
- **Common mistakes:** An unfair twist (no plant); a twist revealed too early; a plant so obvious the
  twist is guessed.

### STF-27 · Man in a hole (emotional arc)
- **Origin / evidence:** One of six core arcs found by Reagan et al. (2016) [M]; Vonnegut's "shapes of
  stories" [O] ([STO-07](../research/storytelling.md#sto-07-emotional-arcs-six-basic-shapes-and-man-in-a-hole-as-the-short-form-default)).
  Using it as the short-form default is our hypothesis [H].
- **Beats:** 1. OK state (often implied). 2. The fall (usually the hook). 3. Struggle. 4. The climb.
  5. Ending higher than the start.
- **Timing map:** 30 s: OK 0–2 · Fall 2–6 · Struggle 6–18 · Climb 18–26 · Higher 26–30.
  60 s: OK 0–3 · Fall 3–8 · Struggle 8–30 · Climb 30–50 · Higher 50–60.
- **Best categories:** storytelling, motivation, business, sports.
- **When NOT to use:** Cautionary tales (use Icarus: rise then fall); comedy of failure where the hole is
  the joke; when the climb was pure luck (it reads as unearned).
- **Example outline:** OK: our band's first tour. Fall: the van dies outside a small-town garage, gig
  three hours away. Struggle: calls, no rental vans, the venue can't move the date. Climb: the mechanic
  asks us to play in his garage while he works; neighbours come. Higher: he books us for his daughter's
  wedding, which pays more than the gig.
- **Common mistakes:** A fall too small to care about; a climb with no effort from the protagonist; an
  ending no better than the start.

### STF-28 · But–Therefore chain (causal ladder)
- **Origin / evidence:** Trey Parker and Matt Stone's "but/therefore" rule [O]; Jenny Hoyos also
  recommends "but" and "so" to keep conflict and resolution running (per secondary summaries) [O]
  ([STO-01](../research/storytelling.md#sto-01-causal-beats-but-and-therefore-not-and-then)).
- **Beats:** Premise → But → Therefore → But → Therefore → … → Final turn or resolution.
- **Timing map:** 15 s: Premise 0–3 · But 3–6 · Therefore 6–9 · But 9–12 · Resolution 12–15.
  45 s: Premise 0–5 · But 5–12 · Therefore 12–19 · But 19–26 · Therefore 26–33 · But 33–40 · Resolution 40–45.
- **Best categories:** storytelling, comedy, entertainment, fiction.
- **When NOT to use:** When the complications are trivial or invented to pad; a chain with no ending.
- **Example outline:** "I offered to dog-sit for one night. But the dog wouldn't eat. Therefore I cooked
  him chicken. But now he only eats my chicken. Therefore his owner asked me to keep cooking it. But I'm
  vegetarian. Therefore I now cook chicken every day for a dog that isn't mine."
- **Common mistakes:** "Therefore" beats that don't follow; "but" beats of the same size (escalate them);
  stopping on a "but" with no resolution.

---

## Framework chooser

| Goal | First choice | Alternatives | Avoid |
|---|---|---|---|
| Make them laugh (≤20 s) | STF-18 setup–misdirect–punch | STF-19, STF-07, STF-20 | STF-06, STF-15 |
| Tell a personal story (30–90 s) | STF-28 but–therefore chain | STF-16, STF-27, STF-05, STF-08 | STF-10 |
| Teach a skill | STF-23 tutorial with a promise | STF-03, STF-02, STF-10 | STF-26 |
| Explain a fact or idea | STF-04 ABT | STF-11, STF-13, STF-15 | STF-20 for emotional content |
| Sell or demo a product (honestly) | STF-02 PAS | STF-03, STF-21, STF-23 | STF-09 (overpromise risk) |
| Build suspense | STF-12 challenge | STF-17, STF-09 | STF-10 |
| Reveal or surprise | STF-26 twist ending | STF-09, STF-17, STF-07 | STF-24 |
| Build a series | STF-25 cliffhanger episode | STF-12, STF-14, STF-15 | STF-20 |
| Report news | STF-24 what–why–next | STF-04 | STF-09, STF-26 |
| Long (90–180 s) deep dive | STF-15 mini-doc | STF-06, STF-14, STF-12 | STF-18 alone |

**Nesting [H].** Frameworks combine: a challenge (STF-12) whose middle is a but–therefore chain
(STF-28) and ends on a loop (STF-20); a mini-doc (STF-15) whose stages are each a mystery box (STF-09).
Pick one *outer* framework for the whole video and use others inside beats.

**Related ad evidence.** Quesenberry & Coolsen (2014, *Journal of Marketing Theory and Practice*)
content-analysed 108 Super Bowl commercials over two years. Ads following a more complete five-act
dramatic form (Freytag's pyramid) got higher consumer ratings, and the number of acts was positively
associated with favourability [M]. The study is correlational and covers 30–60 s TV spots, not feeds,
but it supports giving even short pieces a complete arc where runtime allows.

---

## Sources

All sources were accessed 2026-12-20 through search-result summaries (direct fetching was blocked by
the session's network allowlist). Research sources behind the STO findings are listed in full in
[storytelling.md](../research/storytelling.md#sources); those used directly here are repeated below.

**Platform (official)**
- [TikTok CreativeCodes (May 2023)](https://ads.tiktok.com/business/library/TikTok_CreativeCodes_May2023.pdf), TikTok for Business, 2023-05 (via search summary).
- [Creative tips: fashion & apparel](https://ads.tiktok.com/business/creativecenter/quicktok/online/creative-tips-fashion-apparel/pc/en), TikTok Creative Center (via search summary).
- [Creative tips: food & beverage](https://ads.tiktok.com/business/creativecenter/quicktok/online/creative-tips-for-food-and-Beverage/pc/en), TikTok Creative Center (via search summary).
- [What is ad creative? guide](https://ads.tiktok.com/business/en/guides/what-is-ad-creative-guide?redirected=1), TikTok for Business, undated (via search summary).
- [Storytelling Formats One Pager (SMB)](https://www.tiktok.com/business/library/Storytelling_Formats_One_Pager_SMB.pdf), TikTok for Business (via search summary).
- [How engagement metrics are counted](https://support.google.com/youtube/answer/2991785), YouTube Help (via search summary); [YouTube is changing how Shorts views are counted](https://techcrunch.com/2025/03/26/youtube-is-changing-how-youtube-shorts-views-are-counted), TechCrunch, 2025-03-26 (via search summary).
- [Engaged views on YouTube explained](https://blog.youtube/inside-youtube/engaged-views-youtube-explained/), Inside YouTube blog, dated 2026-08-19 per snippet (via search summary; not verified).
- [Five tips to master Shorts](https://blog.youtube/creator-and-artist-stories/five-tips-to-master-shorts/), YouTube Official Blog (via search summary).
- [YouTube Shorts deep dive (Todd Sherman and Jenny Hoyos)](https://blog.youtube/creator-and-artist-stories/youtube-shorts-deep-dive/), YouTube Official Blog (via search summary).

**Creator interviews and practitioner sources**
- [Jenny Hoyos episode](https://podcast.creatorscience.com/jenny-hoyos/), Creator Science podcast (via search summary).
- [How Jenny Hoyos gets 10M views per YouTube Short](https://vidiq.com/blog/post/how-jenny-hoyos-gets-10m-views-per-youtube-short), vidIQ (vendor blog) (via search summary).
- [YouTube Shorts guide (looping advice)](https://later.com/blog/youtube-shorts), Later (vendor blog) (via search summary); [How to double your YouTube watch time by looping Shorts](https://vidiq.com/pt/blog/post/double-youtube-watch-time-looping-shorts), vidIQ (vendor blog) (via search summary).
- [Problem-agitate-solve](https://copyblogger.com/problem-agitate-solve/), Copyblogger (via search summary); [How to use the PAS framework](https://www.crazyegg.com/blog/pas-framework/), Crazy Egg (via search summary).
- [Copywriting formulas (incl. Before–After–Bridge)](https://thrivethemes.com/copywriting-formulas/), Thrive Themes (via search summary).
- [South Park creators visit NYU class](https://thewrap.com/south-park-creators-visit-nyu-class-lessons-storytelling-30806), TheWrap, 2011 (via search summary).
- [Meet the creator of the Story Spine](https://www.npr.org/transcripts/nx-s1-5750619), NPR, 2026-06-23 (via search summary).
- [Story Structure 101: Super Basic Shit](https://channel101.fandom.com/wiki/Story_Structure_101:_Super_Basic_Shit), Channel 101 Wiki (via search summary).
- [Kishōtenketsu](https://en.wikipedia.org/wiki/Kish%C5%8Dtenketsu), Wikipedia (via search summary).
- [J.J. Abrams: The mystery box](https://www.ted.com/talks/j_j_abrams_the_mystery_box), TED, 2007 (via search summary).
- [John Vorhaus comedy writing tools](https://nofilmschool.com/john-vorhaus-comedy-writing-tools), No Film School (via search summary).
- [How the word "but" could save the world](https://www.scientificamerican.com/blog/observations/how-the-word-but-could-save-the-world/), Scientific American blog (via search summary).

**Research**
- [What makes a Super Bowl ad super? Five-act dramatic form affects consumer Super Bowl advertising ratings](https://mosaic.messiah.edu/bus_ed/31), Quesenberry & Coolsen, Journal of Marketing Theory and Practice 22(4), 2014 (via search summary); [JHU Hub coverage](https://hub.jhu.edu/2014/01/31/super-bowl-ads/), 2014-01-31; [ScienceDaily](https://www.sciencedaily.com/releases/2014/01/140131130628.htm), 2014-01 (via search summary).
- [The emotional arcs of stories are dominated by six basic shapes](https://link.springer.com/10.1140/epjds/s13688-016-0093-1), Reagan et al., EPJ Data Science, 2016 (via search summary).
- [Narrative style influences citation frequency in climate change science](https://pubmed.ncbi.nlm.nih.gov/27978538/), Hillier, Kelly & Klinger, PLOS ONE, 2016 (via search summary).
- [Stories are to entertain](https://www.ideals.illinois.edu/items/17648/bitstreams/63415/data.pdf), Brewer & Lichtenstein, University of Illinois, 1982 (via search summary).
- [Loewenstein 1994, The psychology of curiosity](https://stafforini.com/works/loewenstein-1994-psychology-curiosity-review/), Psychological Bulletin (bibliographic page, via search summary).
- [Benign violations: making immoral behavior funny](https://leeds-faculty.colorado.edu/mcgrawp/pdf/mcgraw.warren.2010.pdf), McGraw & Warren, Psychological Science, 2010 (via search summary).
- [Memory and comprehension of narrative versus expository texts](https://pubmed.ncbi.nlm.nih.gov/33410100/), Mar et al., Psychonomic Bulletin & Review, 2021 (via search summary).
- Tauroza & Allison, "Speech rates in British English", Applied Linguistics 11(1):90–105, 1990, listed in [this phonetics chapter](https://www.coli.uni-saarland.de/~trouvain/Phonus8/02_chapter2.pdf), Saarland University (via search summary; wpm figures not confirmed); [bibliographic catalogue entry](https://benjamins.com/online/ebop/publications/32883) (via search summary; one catalogue in the results mis-lists year and author order); the four speech situations come from a search summary of a later UK speech-rate paper whose URL could not be matched (candidates returned: [Cardiff ORCA PDF](https://orca.cardiff.ac.uk/124747/1/Gambi.%20Corps%20speech%20rate.pdf), [White Rose eprint](https://eprints.whiterose.ac.uk/172033/1/Plugea_SpeechCom_finalsub.pdf)); [Speech tempo](https://Www.wikipedia.org/wiki/Speech_tempo), Wikipedia (via search summary).
- [Towards an integrated understanding of speaking rate in conversation](https://www.ldc.upenn.edu/sites/default/files/interspeech2006-towards-integrated-understanding.pdf), Yuan, Liberman & Cieri, Interspeech 2006, Linguistic Data Consortium (via search summary); [slides](https://www.ldc.upenn.edu/sites/default/files/interspeech2006-towards-integrated-understanding-slides.pdf); [ISCA Archive record](https://www.isca-archive.org/interspeech_2006/yuan06_interspeech.html).
- [Language Log post, 2005-11-11](https://languagelog.ldc.upenn.edu/~myl/languagelog/archives/002637.html), Language Log (via search summary; matched to the 2005 Fisher-corpus analysis by date, confirm; blog analysis of a research corpus).
- [How long will my narrated audiobook be?](https://help.acx.com/s/article/how-long-will-my-narrated-audiobook-be), ACX Help Center (official; via search summary).
- [Francis Academic Press paper on British English speaking speed](https://francis-press.com/papers/4225), Wang Li, 2021 (via search summary; title not visible).
- [Repetition-break plot structure makes effective television](https://www.gsb.stanford.edu/index%2ephp/faculty-research/publications/repetition-break-plot-structure-makes-effective-television), Stanford GSB (listed in search results; content not retrieved).

---

## Open questions / gaps

1. **All timing maps are [H].** None has been validated against retention curves. Priority experiments:
   setup budget (≤10% of runtime vs ~20%), payoff placement (final 15% vs midpoint plus a tag), and
   re-hook spacing in 90–180 s videos (~20 s vs ~40 s). Use `shortform_intel` retention analysis once
   performance data exists.
2. **Speaking rate.** The 150–170 wpm range is [O], now anchored by ACX (≈155 wpm narration) and
   conversational corpus studies (≈173–196 wpm) — updated 2026-12-20. Still open: Tauroza & Allison's
   per-situation figures (read the paper's results table); the identity of the radio-bulletin study;
   no study of speaking rates in short-form videos specifically (one listing for a YouTube speech-rate
   dataset at cc.oulu.fi was seen but not examined); and the TTS voices MoneyPrinter uses must still be
   measured (words ÷ audio seconds) so the word budgets match real output.
3. **Platform guidance is dated and partial.** TikTok's structure recommendations come from 2022–2023
   playbooks; check the current Creative Center. No official Instagram, Facebook or Snapchat guidance on
   narrative structure was retrieved. YouTube's 2026-08 view-counting post needs verification.
4. **Loops.** YouTube counts replays in views (2025-03), but whether loops affect recommendations on any
   platform is unknown. Test STF-20 against matched non-loop endings and compare engaged views as well
   as raw views.
5. **Creator sources are secondary.** Jenny Hoyos's structure comes from summaries of an interview, not
   the transcript. Fetch the Creator Science transcript and add more creators (storytime, mini-doc,
   challenge channels) to move frameworks from [O]/[H] towards documented practice.
6. **Myth correction.** STF-11 needs the misinformation-correction literature (whether repeating a myth
   strengthens it, and the best order for myth vs fact) before it is used for health or science topics.
7. **Repetition-break structure.** Read the Stanford GSB repetition-break work; it may give STF-19 (rule
   of three) research backing beyond craft opinion.
8. **Five-act ads to short-form.** Test whether Quesenberry & Coolsen's "more complete arc, higher
   ratings" result holds for 30–60 s organic shorts (completion rate, shares) and not only for rated TV ads.
9. **PAS and BAB origins.** PAS is linked to Dan Kennedy (popularised rather than invented); BAB's origin
   is untraced. Neither has published effectiveness data we could find.
