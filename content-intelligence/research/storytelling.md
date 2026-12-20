# Storytelling for Short-Form Video
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: narrative structure (acts, beats, causality, setup and payoff, conflict, escalation), story shapes and templates (emotional arcs, Story Spine, Story Circle, Kishōtenketsu, in medias res), information control (suspense, surprise, curiosity, mystery, spoilers), endings (twist, loop), comedy structure, story formats (personal, mini-doc, educational, transformation, challenge, experiment), what stories do to memory and persuasion, and how storytelling changes with the time available. · Related: [psychology](../research/psychology.md), [retention](../research/retention.md), [hooks](../research/hooks.md), [hook library](../databases/hook-library.md), [content formats](../databases/content-formats.md), [storytelling frameworks catalogue](../databases/storytelling-frameworks.md)

---

## How to read this file

**Research note (2026-12-20).** This file was built from 26 web searches before the shared
search budget for the session ran out, and direct page fetches were blocked by the session's
network allowlist. Every citation below therefore comes from search-result summaries and is
marked "(via search summary)". Claims that could not be traced to a retrieved source are tagged
[O] or [H] and say so. Re-verify the [S]/[M] entries against full texts when fetching is possible
(see [Open questions / gaps](#open-questions--gaps)).

**The evidence problem in one paragraph.** Almost all narrative research uses written stories,
films, TV or long ads. Almost none tests 10–90 second vertical video watched in a feed. So:
the *psychology* (curiosity, suspense, narrative memory, transportation) is reasonably well
studied; the *craft* (three acts, setup/payoff, but/therefore, comedy structure) is strong
practitioner consensus; and the *short-form application* (how many beats fit in 30 seconds,
where the turn goes) is mostly our inference. Treat the short-form rules here as testable
defaults and log tests in `experiments/`.

**The five findings that matter most**

1. Link beats by causation: every beat should connect to the next with "but" or "therefore",
   never "and then" ([STO-01](#sto-01-causal-beats-but-and-therefore-not-and-then)). [O]
2. Decide how you handle information. Show the outcome first (curiosity), show the danger first
   (suspense), or hide what matters (surprise) ([STO-12](#sto-12-three-ways-to-order-information-suspense-curiosity-surprise),
   [STO-13](#sto-13-suspense-needs-the-viewer-to-know-something)). [M]/[O]
3. Narrative text is understood and remembered better than expository text in a large
   meta-analysis. This supports story-first teaching but does not prove it works in a 30-second
   clip ([STO-22](#sto-22-educational-storytelling-narrative-beats-exposition-for-memory)). [S]
4. Narrative persuasion is real but small (r ≈ .17–.19 in a meta-analysis). A story will not
   transform beliefs on its own ([STO-27](#sto-27-narrative-persuasion-is-real-but-small)). [S]
5. Runtime decides structure: under ~15 s you have a *moment* (situation + turn), at ~30 s one
   complete micro-arc, from ~60 s a full arc with a reversal
   ([STO-29](#sto-29-runtime-sets-the-beat-budget)). [H]

---

## 1. Structure fundamentals

### STO-01: Causal beats: "but" and "therefore", not "and then"
- **What:** Each story beat should either be caused by the previous beat ("therefore") or
  complicate it ("but"). Beats joined by "and then" read as a list of events, not a story.
  The rule comes from Trey Parker and Matt Stone (*South Park*) speaking to an NYU Tisch
  storytelling class, filmed for mtvU's "Stand In" (most sources date it 2011).
- **How it works:** Write the beats as one-line sentences. Put a connecting word between each
  pair. If "and then" fits, rewrite one of the beats until "but" or "therefore" fits. Parker said
  they sometimes literally write the words out to check, and Stone described going back over
  finished scripts to replace "and thens".
- **Why it works:** Causal links let the viewer predict, and so care. Each "but" creates a new
  unanswered question (an information gap, see [psychology](../research/psychology.md)); each
  "therefore" pays off part of the last question and moves forward. This mechanism is our
  inference [H]; the rule itself is craft consensus.
- **When to use:** Any narrative video. Also as an editing check on list and tutorial videos:
  "step 2" lands harder as "but that leaves a gap, so step 2…".
- **When NOT to use:** Pure mood content (ASMR, satisfying loops, scenery) where there is no
  chain of events. Don't force fake complications into a simple demo; a clean "and" list with
  escalating value ([STO-06](#sto-06-escalation)) can be enough.
- **Example:** 25 s storytime. "I left my sourdough starter with my neighbour for a week. **But**
  she thought it was soup. **Therefore** she served it to her kids. **But** they loved it. **Therefore**
  she now texts me every Sunday asking for 'more soup'." Five beats, no "and then".
- **Evidence:** [O] · **Confidence:** High (as a scripting heuristic)
- **Sources:** [South Park creators visit NYU class for lessons in storytelling](https://thewrap.com/south-park-creators-visit-nyu-class-lessons-storytelling-30806), TheWrap, 2011, accessed 2026-12-20 (via search summary); [Watch Trey Parker and Matt Stone teach NYU students about writing](https://cinemablend.com/television/Watch-Trey-Parker-Matt-Stone-Teach-NYU-Students-About-Writing-35698.html), CinemaBlend, 2011, accessed 2026-12-20 (via search summary); [South Park creators crash NYU class](https://huffingtonpost.co.uk/entry/south-park-nyu_n_954419), HuffPost UK, 2011, accessed 2026-12-20 (via search summary).

### STO-02: ABT (And–But–Therefore) and the narrative index
- **What:** Randy Olson's ABT template turns any message into a one-sentence narrative:
  context ("X **and** Y"), problem ("**but** Z"), consequence or action ("**therefore** W"). He
  presents it in *Houston, We Have a Narrative* (University of Chicago Press, 2015) and credits
  the idea partly to watching screenwriters swap "and" for "but" and "therefore". His "narrative
  index" is the count of "buts" divided by "ands" × 100.
- **How it works:** Write the ABT before the script. The "and" part is the shared starting
  point, the "but" is the tension (and usually the best hook), the "therefore" is what the video
  delivers. The index is a rough diagnostic of how much contrast a long text contains.
- **Why it works:** The structure mirrors thesis–antithesis–synthesis (Olson cites Hegel). The
  "but" creates a problem the audience wants solved. Related correlational evidence: Hillier,
  Kelly & Klinger (2016, *PLOS ONE*) scored 732 climate-science abstracts on six narrative
  criteria. Abstracts with more narrative features were cited more, and four criteria
  (sensory language, conjunctions, connectivity, appeal) correlated with citations. The study
  is correlational, and higher-impact journals published more narrative abstracts, so journal
  identity confounds it.
- **When to use:** Educational, science, business, news and commentary videos; as a logline
  test for any idea ("if I can't write the ABT, I don't have a video yet").
- **When NOT to use:** Don't compute the narrative index on a 120-word script; secondary coverage
  reports Olson saying it needs about 1,000+ words to mean anything, and a cited benchmark of
  "20 or higher" for good speeches comes only from news coverage (treat as Olson's heuristic,
  not a tested threshold). Don't stuff the word "but" into a script; the index measures a
  symptom, not the cause.
- **Example:** "Bees visit flowers all day, **and** most flowers look plain to us. **But** under
  ultraviolet light many petals show bullseye patterns. **Therefore** what looks plain to you is a
  landing strip to them." A 20 s science short with a UV-camera reveal on "but".
- **Evidence:** [O] for ABT; [M] (correlational) for narrative style and citation · **Confidence:** Medium
- **Sources:** [How the word "but" could save the world](https://www.scientificamerican.com/blog/observations/how-the-word-but-could-save-the-world/), Scientific American blog, accessed 2026-12-20 (via search summary); [More conversations with Randy Olson about the use of narratives in science](https://ian.umces.edu/blog/more-conversations-with-randy-olson-about-the-use-of-narratives-in-science/), IAN/UMCES blog, accessed 2026-12-20 (via search summary); [What Trump can teach progressives about viral communications](https://archive.thinkprogress.org/what-trump-can-teach-progressives-about-viral-communications-5d1e468446d0/), ThinkProgress (archived), 2016, accessed 2026-12-20 (via search summary); [Narrative style influences citation frequency in climate change science](https://pubmed.ncbi.nlm.nih.gov/27978538/), Hillier, Kelly & Klinger, PLOS ONE, 2016-12-15, accessed 2026-12-20 (via search summary); [What makes influential science? Telling a good story](https://smea.uw.edu/about/news/2016/12/19/what-makes-influential-science-telling-a-good-story), University of Washington SMEA, 2016-12-19, accessed 2026-12-20 (via search summary).

### STO-03: Beginning–middle–end compresses; it does not disappear
- **What:** The classic three parts (setup, confrontation, resolution) still exist in a 30 s
  video, but their proportions change. Act 1 often collapses into the hook, and Act 3 can be a
  single line, image or reaction.
- **How it works:** Act 1 = who, what they want, what is wrong (often shown, not said).
  Act 2 = attempts, complications, escalation. Act 3 = the outcome and, ideally, what it means.
  In short-form, the inciting incident usually opens the video and the context is slipped in
  after it.
- **Why it works:** Viewers need a minimal frame (who, where, what is at stake) to read events;
  without it the middle is noise. Without an end there is no release, which feels like a broken
  promise. Screenplay-style proportions (a long first act) do not survive a feed where the
  swipe is one gesture away (see [retention](../research/retention.md)). The proportion advice
  is our inference [H].
- **When to use:** Anything with a protagonist and an outcome: storytimes, challenges, builds,
  transformations, mini-docs.
- **When NOT to use:** Don't spend a quarter of a 30 s video on setup. Don't add an "Act 3
  lesson" voiceover when the image already resolves it; over-explaining kills the ending.
- **Example:** 30 s. 0–2 s: "I have 40 seconds to make this flight" (Act 1 as hook, gate number
  on screen). 2–24 s: security line, wrong terminal, sprint (Act 2). 24–30 s: door closes in
  front of me… then the agent waves me through, I'm the last one on (Act 3).
- **Evidence:** [O] for the three-part structure (Aristotle's beginning–middle–end and screenwriting
  act paradigms are standard references; no source retrieved this session); [H] for short-form
  proportions · **Confidence:** Medium
- **Sources:** General craft reference; proportions are this knowledge base's inference. See also [Story Circle sources](#sto-09-story-circle-compressed).

### STO-04: Setup and payoff (Chekhov's gun)
- **What:** If something is prominently shown or said early, it should matter later; anything
  that decides the ending should have been planted earlier. The pistol-on-the-wall wording is
  usually traced to Ilia Gurliand's memoir of an 1889 conversation with Chekhov (published 1904);
  a related "loaded rifle" line appears in Chekhov's letter of 1 November 1889 to A. S. Lazarev
  (pen name of A. S. Gruzinsky). Exact wording differs between sources.
- **How it works:** Plant (show the object, state the rule, reveal the trait) → let the viewer
  forget or half-forget → pay off (the object is used, the rule bites, the trait decides the
  outcome).
- **Why it works:** A payoff that uses earlier material feels earned rather than convenient,
  and it rewards attention. Unpaid setups feel like broken promises. In short-form, the hook is
  the biggest setup of all; CONVENTIONS requires every hook to be paid off.
- **When to use:** Twist endings, comedy callbacks, cooking and builds (show the finished result
  as the plant), personal stories ("remember the spare key? that's the point").
- **When NOT to use:** Don't plant so hard (zoom, music sting, caption) that the payoff becomes
  obvious. Deliberate red herrings in a mystery are fine only if they are resolved as red
  herrings. In a 10–15 s video there is usually room for one plant at most.
- **Example:** 40 s recipe. 0:04: the dog is visible in the background, staring at the counter
  (plant, no comment). 0:36: the plated dish is shown, the garnish is missing, cut to the dog
  chewing parsley (payoff). Caption: "Sous-chef took his cut."
- **Evidence:** [O] · **Confidence:** High
- **Sources:** [Chekhov's gun](https://en.wikipedia.com/wiki/Chekhov_gun), Wikipedia, accessed 2026-12-20 (via search summary); [Query on Chekhov](https://listserv.linguistlist.org/pipermail/seelang/2003-January/015718.html), SEELANG / LINGUIST List, 2003-01, accessed 2026-12-20 (via search summary).

### STO-05: Conflict is a want meeting an obstacle
- **What:** Conflict does not mean fighting. It is the gap between what someone wants and what
  stands in the way: another person, nature, a system, time, or themselves. Stakes are what is
  lost if they fail.
- **How it works:** State or show the want and the obstacle early, ideally in the hook. Make the
  outcome uncertain. Make the cost of failure concrete (money, time, pride, a deadline).
- **Why it works:** A desired but uncertain outcome is the condition for suspense
  ([STO-12](#sto-12-three-ways-to-order-information-suspense-curiosity-surprise)). The Story
  Circle and Story Spine both put a "need" or a disruption near the start
  ([STO-08](#sto-08-story-spine-kenn-adams), [STO-09](#sto-09-story-circle-compressed)).
- **When to use:** Challenges, experiments, personal stories, tutorials (the problem *is* the
  conflict: "your rice is always mushy").
- **When NOT to use:** Never stage fake interpersonal drama or fake stakes; that breaks the
  ethics rules in CONVENTIONS and audiences punish it once exposed. Observational and aesthetic
  content can work without conflict (see [STO-10](#sto-10-kishōtenketsu-a-turn-instead-of-a-fight)).
- **Example:** "Goal: build this wardrobe before my partner gets home in 45 minutes (timer on
  screen). Obstacle: one bag of screws is missing." Want, obstacle and stakes in the first 3 s.
- **Evidence:** [O] (craft consensus reflected in STO-08/09 sources) · **Confidence:** High
- **Sources:** See [STO-08](#sto-08-story-spine-kenn-adams), [STO-09](#sto-09-story-circle-compressed), [STO-12](#sto-12-three-ways-to-order-information-suspense-curiosity-surprise).

### STO-06: Escalation
- **What:** Each beat should raise something: stakes, difficulty, absurdity, value or emotion.
  Beats of equal size feel like repetition, even when the content differs.
- **How it works:** Rank your beats and play them in rising order. Use try–fail cycles
  (attempt 1 fails small, attempt 2 fails bigger, attempt 3 works or fails spectacularly). In
  lists, open with a strong item to earn the next swipe of attention, then rise to the best item
  last (the "strong open, stronger close" pattern; [O]).
- **Why it works:** Rising payoff sustains anticipation, and a chain of "but"s naturally
  escalates. We have no direct study of escalation in short-form; mechanism is [H].
- **When to use:** Challenges, experiments, comedy (each beat more absurd), countdown lists,
  product stress tests.
- **When NOT to use:** When the pattern becomes predictable (break it, see
  [STO-19](#sto-19-comedy-structures-toolkit)); when escalating would require exaggerating
  results (ethics).
- **Example:** Opening a stuck jar, 30 s: hot water (nothing), rubber glove (lid turns 1 mm),
  spoon tap (nothing)… grandma walks in and opens it without looking up. The last beat escalates
  by *subverting* the effort scale.
- **Evidence:** [O] / [H] · **Confidence:** Medium
- **Sources:** Craft consensus; no direct source retrieved this session.

---

## 2. Story shapes and templates

### STO-07: Emotional arcs: six basic shapes (and man-in-a-hole as the short-form default)
- **What:** Reagan, Mitchell, Kiley, Danforth & Dodds (2016, *EPJ Data Science*) ran sentiment
  analysis across a filtered set of 1,737 Project Gutenberg fiction texts and found that six core
  emotional arcs act as building blocks of more complex trajectories. The paper names them
  rags to riches (rise), riches to rags (fall), man in a hole (fall then rise), Icarus (rise then
  fall), Cinderella (rise, fall, rise) and Oedipus (fall, rise, fall). They confirmed the result
  with matrix decomposition, supervised and unsupervised learning. The idea echoes Kurt
  Vonnegut's "shapes of stories" (man in a hole, boy meets girl, Cinderella), from a master's
  thesis the University of Chicago rejected and which he later turned into a lecture.
- **How it works:** Plot "how good are things for the protagonist" at each beat. Short-form
  translation: man in a hole = things are fine → trouble (the hook) → recovery to above the
  starting point. Icarus = rising success → a fall (works for cautionary tales and comedy).
- **Why it works:** Arcs organise emotion over time so each beat has a direction. Man in a hole
  suits short-form because the "fall" is a natural hook and the "rise" is a natural payoff. This
  short-form preference is our hypothesis [H].
- **When to use:** As a planning tool: pick an arc on purpose and check each beat moves the line.
- **When NOT to use:** Don't treat the six shapes as a recipe for success. The study measured word
  sentiment in long written fiction, not video, and it cannot show that an arc *causes* popularity.
  The paper also relates arcs to download counts; we could not verify that ranking this session,
  so do not quote it.
- **Example:** 45 s, man in a hole. "Got my dream job offer (up). Two days later the company froze
  hiring (down, hook placed here: 'I lost my dream job before day one'). I emailed the CEO a
  60-second video pitch (attempt). They created a contract role (up, above start)."
- **Evidence:** [M] (single large computational study) for the six shapes; [O] for Vonnegut; [H] for the short-form default · **Confidence:** Low–Medium for short-form
- **Sources:** [The emotional arcs of stories are dominated by six basic shapes](https://link.springer.com/10.1140/epjds/s13688-016-0093-1), Reagan et al., EPJ Data Science 5(1), 2016, accessed 2026-12-20 (via search summary); [arXiv preprint 1606.07772](https://arxiv.org/abs/1606.07772v3), 2016, accessed 2026-12-20 (via search summary); [Online appendices](https://www.uvm.edu/storylab/share/papers/reagan2016b/), UVM Computational Story Lab, accessed 2026-12-20 (via search summary); [Kurt Vonnegut's master's thesis rejected by U. Chicago](https://openculture.com/2014/02/kurt-vonnegut-masters-thesis-rejected-by-u-chicago.html), Open Culture, 2014-02, accessed 2026-12-20 (via search summary); [Vonnegut shapes](https://bigthink.com/high-culture/vonnegut-shapes/), Big Think, accessed 2026-12-20 (via search summary).

### STO-08: Story Spine (Kenn Adams)
- **What:** An eight-sentence improv exercise created by playwright and improviser Kenn Adams
  (he dates it to the late 1980s in a 2026 NPR interview; other sources say the 1990s). Prompts:
  *Once upon a time… Every day… One day… Because of that… Because of that… Until finally… And
  ever since then…* It reached Pixar through improviser Rebecca Stockley, and Pixar storyboard
  artist Emma Coats included it as rule #4 in her 2011 "22 rules" tweets. Coats said those tweets
  mixed lessons from directors and others; they are not an official Pixar method.
- **How it works:** "Once upon a time / every day" = the normal world. "One day" = the disruption.
  "Because of that" ×2+ = a causal chain (the same logic as "therefore",
  [STO-01](#sto-01-causal-beats-but-and-therefore-not-and-then)). "Until finally" = climax.
  "Ever since then" = the new normal.
- **Why it works:** It forces causality and a changed end state, the two things weak stories lack.
- **When to use:** Personal stories, brand origin stories, transformation stories, fiction
  sketches; as a fast diagnostic ("which sentence is missing?").
- **When NOT to use:** Under ~20 s the "once upon a time / every day" lines are too expensive;
  start at "one day" and imply the routine visually. Don't read the prompts aloud.
- **Example:** 35 s. *Every day* I bought the same coffee. *One day* the barista wrote "you look
  tired" on the cup. *Because of that* I started sleeping 8 hours to prove her wrong. *Because of
  that* I stopped needing the coffee. *Until finally* the café asked if I'd moved away. *Ever
  since then* I visit for decaf.
- **Evidence:** [O] · **Confidence:** High (as a drafting tool)
- **Sources:** [Meet the creator of the Story Spine, an 8-sentence tool to create and analyze stories](https://www.npr.org/transcripts/nx-s1-5750619), NPR, 2026-06-23, accessed 2026-12-20 (via search summary); [same story via WFAE](https://www.wfae.org/npr-arts-life/2026-06-23/meet-the-creator-of-the-story-spine-an-8-sentence-tool-to-create-and-analyze-stories), WFAE/NPR, 2026-06-23, accessed 2026-12-20 (via search summary); [Pixar's 22 rules of storytelling](https://www.openculture.com/2013/03/pixars_22_rules_of_good_storytelling.html), Open Culture, 2013-03, accessed 2026-12-20 (via search summary).

### STO-09: Story Circle (compressed)
- **What:** Dan Harmon's eight-step simplification of Joseph Campbell's hero's journey, first
  set out on the Channel 101 wiki ("Story Structure 101: Super Basic Shit"), also called the
  story "embryo": **You** (a character in a comfort zone), **Need** (wants something), **Go** (enters
  an unfamiliar situation), **Search** (adapts), **Find** (gets what they wanted), **Take** (pays a
  price), **Return** (goes back), **Change** (having changed).
- **How it works:** The circle alternates order and chaos: the top half is the familiar world,
  the bottom half the unfamiliar. For short-form, compress to four beats: You+Need (hook) →
  Go+Search (attempt) → Find+Take (gain and cost) → Return+Change (what's different now).
- **Why it works:** It guarantees a cost and a change, which separates a story from an
  anecdote. The "Take" step (the price) is what most short storytimes skip, and it is often the
  most relatable beat [H].
- **When to use:** Personal growth stories, travel stories, "I tried X for 30 days", career
  stories, 60–180 s videos.
- **When NOT to use:** Under ~30 s; there is no room for both a gain and a cost. Comedy bits
  and pure information.
- **Example:** 60 s. You/Need: "I'm a night owl who wanted to see one sunrise." Go/Search: alarm
  at 4:30, three failed mornings. Find: day 4, the sunrise from the bridge (visual payoff). Take:
  I fell asleep at my desk at 2 pm in front of my boss. Return/Change: "Now I watch sunsets.
  Same colours, no meeting with HR."
- **Evidence:** [O] · **Confidence:** Medium
- **Sources:** [Story Structure 101: Super Basic Shit](https://channel101.fandom.com/wiki/Story_Structure_101:_Super_Basic_Shit), Channel 101 Wiki (Dan Harmon), accessed 2026-12-20 (via search summary); [Dan Harmon story circle](https://reedsy.com/blog/guide/story-structure/dan-harmon-story-circle/), Reedsy, accessed 2026-12-20 (via search summary); [Storytelling 101: The Dan Harmon story circle](https://boords.com/blog/storytelling-101-the-dan-harmon-story-circle), Boords, accessed 2026-12-20 (via search summary).

### STO-10: Kishōtenketsu: a turn instead of a fight
- **What:** A four-part structure that began in Chinese four-line poetry (qǐchéngzhuǎnhé) and
  spread to Korea and Japan: **ki** (introduction), **shō** (development), **ten** (turn, a
  twist or unexpected juxtaposition), **ketsu** (reconciliation, which makes sense of the turn).
  It is often described as "conflict-free", but that label is popular rather than well sourced:
  Wikipedia notes it lacks a citation and that works using the form can contain conflict.
- **How it works:** Establish a situation, deepen it, introduce something that seems unrelated
  or recontextualising, then show how the pieces fit. The engine is juxtaposition and
  revelation, not opposition.
- **Why it works:** The turn is an expectation violation that the ending resolves, a structure
  close to incongruity–resolution in humour ([STO-18](#sto-18-why-jokes-work-incongruityresolution-and-benign-violation)).
  This link is our inference [H].
- **When to use:** Observational comedy, wholesome content, aesthetic and slice-of-life videos,
  animal content, short fiction, "wait for it" videos without a villain.
- **When NOT to use:** Challenges and persuasion videos that run on stakes. If the turn is
  random rather than recontextualising, viewers feel cheated.
- **Example:** 20 s. Ki: an old man feeds pigeons in a park every morning. Shō: close-ups, he
  names each one. Ten: cut to a racing-pigeon trophy wall in his flat, all trophies from 1970s.
  Ketsu: he whispers to a pigeon, "your grandfather was faster."
- **Evidence:** [O] (contested on the "no conflict" claim) · **Confidence:** Medium
- **Sources:** [Kishōtenketsu](https://en.wikipedia.org/wiki/Kish%C5%8Dtenketsu), Wikipedia, accessed 2026-12-20 (via search summary); [Kishotenketsu and its potential applications to prose writing](https://textjournal.scholasticahq.com/article/146391-kishotenketsu-and-its-potential-applications-to-prose-writing/attachment/308900.pdf), TEXT journal, accessed 2026-12-20 (via search summary).

### STO-11: In medias res and the cold open
- **What:** Start in the middle of the action, at a moment of high tension, and fill in how we
  got there afterwards. The term is classical (Horace's *Ars Poetica*); TV calls it the cold open.
- **How it works:** Open on the most intense moment (or a moment just before it), freeze or
  cut away ("let me back up"), tell the build-up fast, then return to and pass the opening moment.
- **Why it works:** It is Brewer & Lichtenstein's *curiosity* structure: the viewer sees an
  event or outcome and wants the events that led to it
  ([STO-12](#sto-12-three-ways-to-order-information-suspense-curiosity-surprise)). It also
  removes slow setup from the first seconds.
- **When to use:** Storytimes, accidents and near-misses, builds, travel mishaps, mini-docs.
- **When NOT to use:** If the opening moment *is* the payoff, starting there spends the climax;
  open just before it instead. Don't open on a moment that never happens in the video
  (bait-and-switch; CONVENTIONS).
- **Example:** 0–2 s: water spraying across a kitchen, me holding a snapped tap. "Twenty minutes
  ago I said 'how hard can it be.'" 2–25 s: the YouTube tutorial, the wrong wrench, the snap.
  25–30 s: back to the spray; I find the shut-off valve. "Step one: find this first."
- **Evidence:** [O] (no source retrieved this session for the history; mechanism linked to [M] STO-12) · **Confidence:** High
- **Sources:** General literary reference; see [STO-12 sources](#sto-12-three-ways-to-order-information-suspense-curiosity-surprise).

---

## 3. Information control: suspense, curiosity, surprise, mystery

### STO-12: Three ways to order information: suspense, curiosity, surprise
- **What:** Brewer & Lichtenstein's structural-affect theory ("Stories Are to Entertain",
  University of Illinois technical report, 1982) links three discourse structures to three
  feelings. **Suspense:** an initiating event is shown and its outcome is postponed. **Curiosity:**
  a significant event is left out, but the reader knows something is missing (for example, the
  outcome is shown before the events that led to it). **Surprise:** critical information is left
  out without the reader knowing, then revealed unexpectedly.
- **How it works:** The same events can be told in different orders. Readers stopped at fixed
  points in the experiments rated suspense, surprise and curiosity differently depending on order.
- **Why it works:** Each structure creates a different kind of open question: "what will
  happen?" (suspense), "how did that happen?" (curiosity), "wait, what?" (surprise).
- **When to use:** Choose deliberately per video. Suspense: challenges, stunts, risky attempts
  ("will it hold?"). Curiosity: result-first hooks, mini-docs, in medias res. Surprise: twist
  endings, comedy, reveals.
- **When NOT to use:** Don't mix all three in a 15 s video; there is no room. Surprise depends on
  the viewer *not* expecting a twist, which loses force once an account is known for twists.
- **Example:** Same event (a cake collapses): *suspense* opens on the wobbling five-tier cake
  being carried to the table; *curiosity* opens on the collapsed cake on the floor and
  "here's how six hours went wrong"; *surprise* shows a smooth bake and delivery, then the table
  leg gives way.
- **Evidence:** [M] (contested). Some cross-cultural work supported the theory; a 2025 article
  questions its validity for curiosity, and search summaries report a film study in which no
  structure produced only suspense or only curiosity (specific paper not confirmed) · **Confidence:** Medium
- **Sources:** [Stories are to entertain: a structural-affect theory of stories](https://www.ideals.illinois.edu/items/17648/bitstreams/63415/data.pdf), Brewer & Lichtenstein, University of Illinois Center for the Study of Reading technical report, 1982-10, accessed 2026-12-20 (via search summary); [Brewer & Lichtenstein (1981) notes](https://sites.ualberta.ca/~dmiall/694Empirical/Brewer_Lichtenstein_1981.htm), University of Alberta course page, accessed 2026-12-20 (via search summary); [JCLA 48.2, Summer 2025 (Fry)](https://jcla.in/wp-content/uploads/2025/04/JCLA-48.2_Summer-2025_Leslie-T.-Fry.pdf), Journal of Comparative Literature and Aesthetics, 2025, accessed 2026-12-20 (via search summary; attribution of the curiosity critique to this article inferred from the result listing).

### STO-13: Suspense needs the viewer to know something
- **What:** Hitchcock's "bomb under the table" (from his 1962 interviews with François Truffaut,
  published as *Hitchcock/Truffaut* in 1967): if a bomb goes off without warning, the audience
  gets a brief surprise; if the audience knows the bomb is there and the characters don't, an
  ordinary conversation becomes suspenseful for as long as it lasts. Widely shared versions
  contrast seconds of surprise with minutes of suspense. David Bordwell notes Hitchcock said he
  had made the point many times before, that staging details vary between versions, and that
  the idea may not have originated with him.
- **How it works:** Give the viewer the danger, the deadline or the stakes *before* the event,
  then delay the outcome. The viewer's knowledge, not the event, creates the tension.
- **Why it works:** Suspense comes from caring about an outcome that is uncertain and in view
  ([STO-12](#sto-12-three-ways-to-order-information-suspense-curiosity-surprise)).
- **When to use:** Any video with a risky attempt: show the countdown, the weight limit, the
  one-shot rule, the "if this fails I lose $200" before the attempt.
- **When NOT to use:** When the outcome is obvious, suspense collapses into waiting. Don't stretch
  a delay with filler; in a feed, a delay with nothing new happening is a swipe.
- **Example:** 30 s. 0–3 s: "This glass shelf holds 20 kg. I'm about to put 19.5 kg of books on
  it." Kilogram counter on screen. 3–25 s: book by book, the number climbs, a faint creak at 18 kg.
  25–30 s: last book in; it holds. Tag: the cat jumps on.
- **Evidence:** [O] · **Confidence:** High
- **Sources:** [Alfred Hitchcock and François Truffaut explain surprise vs suspense](https://nofilmschool.com/alfred-hitchcock-and-francois-truffaut-explain-surprise-vs-suspense), No Film School, accessed 2026-12-20 (via search summary); [Hitchcock, Lessing, and the bomb under the table](https://davidbordwell.net/blog/2013/11/29/hitchcock-lessing-and-the-bomb-under-the-table/trackback/), David Bordwell's website on cinema, 2013-11-29, accessed 2026-12-20 (via search summary); [Suspense/surprise](https://scalar.usc.edu/works/hitchcocktruffaut/suspensesurprise), USC Scalar (Hitchcock/Truffaut project), accessed 2026-12-20 (via search summary); [Themes and plot devices in Hitchcock films](https://en.wikipedia.org/wiki/Themes_and_plot_devices_in_Hitchcock_films), Wikipedia, accessed 2026-12-20 (via search summary).

### STO-14: Curiosity gaps and the mystery box
- **What:** Loewenstein's information-gap account (Psychological Bulletin, 1994) treats curiosity
  as a feeling of deprivation caused by noticing a gap between what one knows and wants to know.
  J.J. Abrams's TED2007 talk "The Mystery Box" turns this into a storytelling stance: a sealed
  magic box he bought at Tannen's Magic in New York and never opened stands for the idea that
  the unknown can be more compelling than what is inside.
- **How it works:** Make the gap visible and specific (a covered object, an unexplained result,
  a question on screen), then withhold the answer while delivering other value. Small partial
  answers keep the gap alive without spending it. See [psychology](../research/psychology.md)
  for the curiosity research and [hooks](../research/hooks.md) for gap-based hooks.
- **Why it works:** A noticed, specific gap motivates finishing; a vague one does not. Curiosity
  is strongest when people know a little but not all (a point covered in the psychology file).
- **When to use:** Reveals, unboxings, "what's inside", mini-docs ("nobody knows why this town…"),
  quiz-style education, series episodes.
- **When NOT to use:** Never open a box you don't open: a mystery that is not resolved in the video
  (or explicitly continued in a named next part) is bait. Mystery-box storytelling is widely
  criticised in film and TV writing when boxes multiply without payoff; we found no retrieved
  source for that criticism this session, so treat it as [O]. One box per short is the safe default.
- **Example:** 30 s. A shoebox labelled "DO NOT OPEN — Dad, 1994" found in the attic (gap). Hold
  the lid while reading the label and checking the tape date (partial info). Open at 0:22: his
  unsent letter to a radio station requesting a song for my mum. Play the song at 0:27.
- **Evidence:** [M] for information-gap curiosity (review plus later experimental work; see psychology file); [O] for the mystery box · **Confidence:** High
- **Sources:** [Loewenstein 1994, The psychology of curiosity: a review and reinterpretation](https://stafforini.com/works/loewenstein-1994-psychology-curiosity-review/), Psychological Bulletin 116(1), 1994 (bibliographic page), accessed 2026-12-20 (via search summary); [Golman & Loewenstein, curiosity and information gaps](https://www.cmu.edu/dietrich/sds/docs/golman/golman_loewenstein_curiosity.pdf), Carnegie Mellon University, accessed 2026-12-20 (via search summary); [J.J. Abrams: The mystery box](https://www.ted.com/talks/j_j_abrams_the_mystery_box), TED, 2007-03, accessed 2026-12-20 (via search summary); [Filmmaker Magazine on Abrams's mystery box](https://filmmakermagazine.com/?p=3215), Filmmaker Magazine, accessed 2026-12-20 (via search summary).

### STO-15: Knowing the outcome does not always spoil a story (contested)
- **What:** Leavitt & Christenfeld (2011, *Psychological Science*) ran three experiments with
  12 short stories (ironic-twist, mystery and literary). Ironic and mystery stories were enjoyed
  *more* when readers got a spoiler paragraph before the story; literary stories showed no
  benefit, and writing the spoiler into the story itself gave no benefit. Later replication
  attempts disagree: a team at the University of Arkansas (Levine lab) found spoilers *reduced*
  enjoyment using shorter, blunter spoilers and different stories, and the lab reports that
  Johnson & Rosenbaum, working independently with longer spoilers, also found reduced enjoyment.
- **How it works:** One proposed explanation: knowing the ending makes the story easier to
  process and lets the audience notice how it is built. The Arkansas team suggested spoiler
  format matters (one blunt sentence vs a thematic paragraph).
- **Why it matters for short-form:** Result-first hooks ("I lost 40 followers in a day, here's
  why") reveal the outcome and still work in practice. The research does not settle whether
  that is because outcome knowledge is pleasant or because the *how* remains open. Our working
  rule [H]: revealing *what* happened is fine if *how* or *why* stays open.
- **When to use:** Curiosity structures, mini-docs, tutorials showing the finished result first.
- **When NOT to use:** Twist-dependent videos and comedy punchlines; never pre-reveal the punch.
- **Example:** 0–2 s: the finished mural on a garage door. "This took 9 hours and I ruined it
  twice." The outcome is known; the two failures are the open gaps.
- **Evidence:** [M] (contested) · **Confidence:** Low
- **Sources:** [Spoiler alert: stories are not spoiled by 'spoilers'](https://www.psychologicalscience.org/news/releases/spoiler-alert-stories-are-not-spoiled-byspoilers.html), Association for Psychological Science press release, 2011-08, accessed 2026-12-20 (via search summary); [Leavitt & Christenfeld, Story spoilers don't spoil stories (PDF copy)](https://csus.edu/indiv/m/merlinos/pdf/psychological%20science-2011-leavitt-1152-4.pdf), Psychological Science 22(9):1152–1154, 2011, accessed 2026-12-20 (via search summary); [Levine lab post on spoiler replication](https://wordpressua.uark.edu/whlevine/?p=122), University of Arkansas, accessed 2026-12-20 (via search summary); [Fulbright College research team explores how spoilers affect reading enjoyment](https://news.uark.edu/articles/38085/fulbright-college-research-team-explores-how-spoilers-affect-reading-enjoyment), University of Arkansas News, accessed 2026-12-20 (via search summary).

---

## 4. Endings

### STO-16: Twist and unexpected endings
- **What:** An ending that reverses or reframes what came before. The craft standard is
  "surprising but inevitable": unexpected on first watch, obvious in hindsight because it was
  planted ([STO-04](#sto-04-setup-and-payoff-chekhovs-gun)).
- **How it works:** Lead the viewer to one interpretation using true but selectively framed
  information (the surprise structure of [STO-12](#sto-12-three-ways-to-order-information-suspense-curiosity-surprise)),
  then reveal the piece that reframes it. Fair-play clues are visible on rewatch.
- **Why it works:** Expectation violation followed by resolution produces a satisfying "click"
  rather than confusion. A twist that recontextualises early shots gives a reason to rewatch;
  that rewatch effect is our hypothesis [H], not a measured result.
- **When to use:** Short fiction, comedy sketches, POV skits, "the twist is who's filming",
  wholesome reveals, before/after with a reframe.
- **When NOT to use:** Twists that rely on lying to the viewer (an event that did not happen,
  fake footage presented as real). Twists that are random rather than planted. Every video on an
  account ending in a twist (viewers start predicting it).
- **Example:** 25 s POV. A teenager sneaks in at 2 a.m., tiptoeing past creaky stairs, wincing at
  every sound (planted: two cups on the kitchen counter, a car key on a hook missing). At the top
  of the stairs: Dad, also sneaking in, shoes in hand, both freeze. "...You didn't see me."
- **Evidence:** [O] for craft; [H] for rewatch · **Confidence:** Medium
- **Sources:** Craft consensus; mechanism linked to [STO-12](#sto-12-three-ways-to-order-information-suspense-curiosity-surprise) and [STO-18](#sto-18-why-jokes-work-incongruityresolution-and-benign-violation) sources.

### STO-17: Loop endings
- **What:** The final line or image flows seamlessly into the first, so playback restarting feels
  like a continuation.
- **How it works:** Write the last sentence so it completes with the first ("…and that's exactly
  why" → "I never lend my car to my brother."), or match the last frame to the first (same
  framing, same motion direction, same sound).
- **Why it works (hypothesis):** Short-form players commonly replay by default, and a seamless
  loop can blur where the video ends, which may raise replays and average watch time. We have no
  platform statement or study confirming that loops are rewarded; treat loop gains as [H] and
  check replays in analytics (see [retention](../research/retention.md)).
- **When to use:** Very short videos (7–20 s), satisfying and process clips, comedy bits,
  sentences that can be read as a cycle.
- **When NOT to use:** When the ending must land as an ending (emotional stories, CTAs, series
  cliffhangers). Loops designed to trick viewers into rewatching something they did not enjoy are
  not worth the trust cost.
- **Example:** 12 s. Opening line: "…so that's why I'm not allowed in the kitchen anymore." Video:
  I confidently flip a pancake, it sticks to the ceiling, partner walks in, sees it, I say,
  "Okay, I can explain…" (cut to the opening line).
- **Evidence:** [H] (pattern observed on platforms; effect unverified) · **Confidence:** Low–Medium
- **Sources:** No source retrieved this session; see [retention](../research/retention.md).

---

## 5. Comedy

### STO-18: Why jokes work: incongruity–resolution and benign violation
- **What:** Two well-studied accounts. Suls's (1972) two-stage model: the punchline departs from
  what the setup led the listener to expect (incongruity), then the listener finds a reading
  that makes it fit (resolution). McGraw & Warren's benign violation theory (2010, extended in
  *JPSP* 2016): humour arises when something is appraised as a violation (a threat to norms,
  identity or wellbeing) *and* as benign, at the same time. Benignness can come from distance,
  low commitment to the violated norm, or a norm that says it's okay.
- **How it works:** Setup builds an expectation; the punch violates it; the audience resolves it
  and judges it harmless. Too little violation is boring; too much, or not benign, is offensive
  or upsetting.
- **Why it works:** Both accounts describe a fast prediction error that resolves safely.
- **When to use:** Diagnosing why a bit didn't land: no clear expectation (weak setup), no real
  violation (predictable punch), or not benign (too close to home for this audience).
- **When NOT to use:** Don't use "it's just a joke" as cover for punching down; benignness depends
  on the audience, and short-form reaches people far outside the intended one.
- **Example:** "My plant-care routine: water every Sunday, rotate toward the light, tell it I'm
  proud of it. [beat] It's plastic. I just need someone to talk to." The setup builds a
  care-routine schema; the reveal violates it; the self-deprecating tag keeps it benign.
- **Evidence:** [M] (multiple studies, ongoing debate about definitions; the 2016 paper notes
  incongruity is defined at least four different ways in the literature) · **Confidence:** Medium
- **Sources:** [Benign violations: making immoral behavior funny](https://leeds-faculty.colorado.edu/mcgrawp/pdf/mcgraw.warren.2010.pdf), McGraw & Warren, Psychological Science, 2010, accessed 2026-12-20 (via search summary); [Differentiating what is humorous from what is not](https://experts.arizona.edu/en/publications/differentiating-what-is-humorous-from-what-is-not/), Warren & McGraw, JPSP, 2016, accessed 2026-12-20 (via search summary); [Incongruity resolution](https://sk.sagepub.com/ency/edvol/embed/encyclopedia-of-humor-studies/chpt/incongruity-resolution), Encyclopedia of Humor Studies, SAGE, accessed 2026-12-20 (via search summary).

### STO-19: Comedy structures toolkit
- **What:** The working structures comedy writers use, all variations on building and breaking
  expectations:
  - **Setup → punchline:** the setup creates one reading; the punch reveals another.
  - **Misdirection:** the setup actively steers toward the wrong reading (the punch's "target"
    is hidden in plain sight).
  - **Rule of three ("same, same, different"):** two items set a pattern, the third breaks it.
    Comedy writer John Vorhaus describes it as groundwork, pattern, break. Sources disagree
    whether two items are already enough to set a pattern.
  - **Tag:** an extra punch after the main punch, using the same setup (cheap laughs, no new setup).
  - **Callback:** a later reference to an earlier joke or detail; it only works if the earlier
    beat was memorable (a setup/payoff applied to comedy).
  - **Escalation:** each beat more absurd than the last, until a topper or a deflating reversal.
- **How it works:** Every structure needs a clear expectation first. In short-form the setup must
  be extremely efficient, so shared schemas (school, office, parents, dating apps) do the work.
- **Why it works:** See [STO-18](#sto-18-why-jokes-work-incongruityresolution-and-benign-violation).
  Pattern-break works because viewers predict; the third beat must break the pattern without
  becoming a non sequitur.
- **When to use:** Skits, POVs, captions over footage, commentary, and as a texture inside
  educational videos (one joke every ~15–20 s is a common practitioner suggestion [O], not
  tested).
- **When NOT to use:** Don't telegraph the punch with music or a caption. Don't explain the joke.
  Don't use a callback to something the viewer may not have seen (series callbacks need a
  recap line).
- **Example (rule of three + tag), 15 s:** "Things I packed for a weekend trip: charger, toothbrush,
  four books I will absolutely not open." Tag (2 s later, holding a fifth book): "Five."
- **Evidence:** [O] · **Confidence:** High (craft), Low (exact timing rules)
- **Sources:** [John Vorhaus comedy writing tools](https://nofilmschool.com/john-vorhaus-comedy-writing-tools), No Film School, accessed 2026-12-20 (via search summary); [Comedy writing secrets: triple the funny](https://writersdigest.com/there-are-no-rules/comedy-writing-secrets-triples), Writer's Digest, accessed 2026-12-20 (via search summary); [Rule of three (writing)](https://www.Wikipedia.org/wiki/Rule_of_three_(writing)), Wikipedia, accessed 2026-12-20 (via search summary).

---

## 6. Story formats

### STO-20: Personal stories and confessions
- **What:** First-person stories ("storytime", confessions, "the worst day of my job") built
  around one specific incident, told to camera or as voiceover over related footage.
- **How it works:** Open on the most loaded line of the story (often the outcome or the
  stakes), give one line of context, then tell 2–4 causal beats and land on a line that changes
  how the opening sounds. Specific sensory details (names of places, exact amounts, what was
  said) carry credibility.
- **Why it works:** A single protagonist the viewer can identify with is a known driver of
  transportation ([STO-26](#sto-26-narrative-transportation-and-its-limits)). Confession adds
  self-disclosure and a vulnerability the viewer can relate to [O].
- **When to use:** Creators building a personal brand, relatable niches (work, family, money,
  dating), lessons learned, "what I wish I knew".
- **When NOT to use:** Invented "personal" stories presented as true break trust and, depending on
  claims, platform rules. Avoid stories that expose other real people without consent. Don't
  stretch a 20-second story to 90 seconds.
- **Example:** 40 s. "I got my first job by accident: I walked into the wrong interview." Context:
  waiting room, same floor, similar company names. Beats: answered questions for a role I'd never
  heard of → they asked for my portfolio → I had my sister's art school folder by mistake → they
  hired me for the design job, not the admin one. End: "My sister still asks for commission."
- **Evidence:** [O] / [H] · **Confidence:** Medium
- **Sources:** Craft consensus; see [STO-26](#sto-26-narrative-transportation-and-its-limits) for identification research.

### STO-21: Mini-documentaries
- **What:** Short documentary-style videos (typically 45–180 s, sometimes longer series) about a
  real place, person, event or object, combining narration, archive or B-roll, on-screen text
  and often maps or diagrams.
- **How it works:** Lead with the anomaly or question ("this town has no traffic lights"), give
  the context fast, then reveal in stages (the curiosity structure), saving the most surprising
  true fact for the last third, and end on the "so what" or a lingering image.
- **Why it works:** Combines curiosity gaps ([STO-14](#sto-14-curiosity-gaps-and-the-mystery-box))
  with narrative organisation of facts, which aids memory ([STO-22](#sto-22-educational-storytelling-narrative-beats-exposition-for-memory)).
- **When to use:** History, science, business, geography, true crime (careful), culture,
  "how X works" deep dives; best at 60–180 s.
- **When NOT to use:** Under ~30 s (it becomes a fact card, not a doc). Topics where you cannot
  verify facts; mini-docs carry an implicit authority claim. Dramatising real tragedies for
  engagement.
- **Example:** 90 s outline: "Why are airplane windows round?" (see the 90 s example in the
  [frameworks catalogue](../databases/storytelling-frameworks.md)).
- **Evidence:** [H] (no format-level study retrieved) · **Confidence:** Medium
- **Sources:** No direct source retrieved this session.

### STO-22: Educational storytelling: narrative beats exposition for memory
- **What:** Mar, Li, Nguyen & Ta (2021, *Psychonomic Bulletin & Review*) meta-analysed more than
  75 unique samples and over 33,000 participants and concluded that narrative texts are
  understood and remembered better than expository texts. The effect survived sensitivity checks
  (not driven by any single study) and was not moderated by the study characteristics they tested.
- **How it works:** Narrative supplies a ready-made structure (agents, goals, causes, outcomes)
  that helps people organise and retrieve information. Short-form translation patterns [H]:
  - **Case-first:** open on a person or event, then extract the principle.
  - **Question-first:** a real puzzle, then the explanation as a detective story.
  - **Worked example as story:** "Here's how Maya paid off $4,000 in a year", with the
    method embedded in her steps.
  - **Discovery story:** how someone figured the thing out (the scientist, the accident).
- **Why it works:** Causal, goal-driven structure is easier to encode than a list of facts. Note
  the meta-analysis used written texts, mostly in lab or school settings.
- **When to use:** Explainers, facts, history, science, finance, health information (with care).
- **When NOT to use:** When the viewer needs a quick reference (a shortcut list, a spec) and the
  narrative would only add seconds. When a story would distort the facts (a single anecdote
  implying a general rule). Narrative also costs time; in a 15 s fact video a one-line micro-story
  is usually the limit.
- **Example:** 45 s. "In 1928 a scientist came back from holiday to a messy lab" (case-first).
  Mould on a culture dish had killed the bacteria around it → he investigated → penicillin.
  Principle: "Half of discovery is noticing what went wrong."
- **Evidence:** [S] for narrative > expository in text; [H] for short-form transfer · **Confidence:** Medium for short-form
- **Sources:** [Memory and comprehension of narrative versus expository texts: a meta-analysis](https://pubmed.ncbi.nlm.nih.gov/33410100/), Mar, Li, Nguyen & Ta, Psychonomic Bulletin & Review 28(3):732–749, 2021, accessed 2026-12-20 (via search summary); [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8219577), accessed 2026-12-20 (via search summary; fetch blocked).

### STO-23: Transformation stories
- **What:** A visible change from state A to state B: rooms, bodies (careful), skills, gardens,
  restorations, cleaning, glow-ups, businesses. The before/after is the payoff; the process
  is the story.
- **How it works:** Show the "before" in its worst honest light and (often) a flash of the
  "after" as the hook, then the process with at least one setback, then the full reveal. The
  setback is what makes it a story rather than a timelapse.
- **Why it works:** Contrast is perceptually salient, and the "after" functions as the payoff to
  an open loop. Emotionally it follows man-in-a-hole or rags-to-riches arcs
  ([STO-07](#sto-07-emotional-arcs-six-basic-shapes-and-man-in-a-hole-as-the-short-form-default)).
  Mechanism is [H].
- **When to use:** DIY, restoration, cleaning, fitness (with honesty), learning a skill, small
  business growth.
- **When NOT to use:** Misleading before/after (different lighting, angles, filters, or results that
  are not typical presented as typical). Health and body transformations need extra care with
  claims and platform policies.
- **Example:** 60 s. 0–2 s: flash of a restored 1970s chair, then hard cut to the ripped,
  mouldy original. Strip-down, discovery of woodworm (setback), treatment, reupholstery,
  reveal with a slow push-in.
- **Evidence:** [H] · **Confidence:** Medium
- **Sources:** No direct source retrieved this session.

### STO-24: Challenge videos
- **What:** A creator attempts a defined task under a constraint: time, money, rules, physical
  limit. Structure: **stakes → attempt → obstacle → result** (with optional "so what").
- **How it works:** State the rule and the stakes in the first 3 s (suspense needs known stakes,
  [STO-13](#sto-13-suspense-needs-the-viewer-to-know-something)). Show progress markers (timer,
  budget left, attempt count). Introduce an obstacle around the middle. Deliver the result
  honestly, including failure.
- **Why it works:** Clear goal plus uncertain outcome is suspense. Progress markers let the
  viewer track the gap. Failure can be as satisfying as success if the obstacle was real [H].
- **When to use:** Entertainment, food, fitness, travel, money, skills, gaming.
- **When NOT to use:** Dangerous challenges (platform policies prohibit dangerous acts; check the
  platform files). Staged failures presented as real. Rules that change mid-video without saying so.
- **Example:** "Can I feed four people for $10 at this grocery store?" Stakes: budget counter.
  Attempt: list, aisles. Obstacle: chicken price went up, $2.40 over. Result: swap to eggs and
  beans, $9.60, family taste test.
- **Evidence:** [H] (structure is our synthesis of STO-05, STO-06, STO-13) · **Confidence:** Medium
- **Sources:** No direct source retrieved this session.

### STO-25: Experiment videos
- **What:** A question tested on camera. Structure: **question → hypothesis (or the viewer's
  guess) → test → result → so what**.
- **How it works:** Open on the question, invite a guess ("comment your guess"), show the setup
  fairly (controls, same conditions), reveal the result with a clear visual, then explain why
  and what it means for the viewer.
- **Why it works:** A guess creates personal stakes in the outcome (the viewer wants to know if
  they were right), an information gap with a guaranteed payoff [H]. Showing method builds trust.
- **When to use:** Science, cooking myths, product tests, life hacks, tech.
- **When NOT to use:** When the test is not fair or repeatable enough to support the conclusion
  you state. Single-trial results presented as definitive. Dangerous chemistry.
- **Example:** 30 s. "Does salt or sugar melt ice faster?" Guess prompt. Two identical cubes,
  same spoonful each, timelapse. Salt side pools first. "Salt. Per spoonful it breaks into more
  particles, which is one reason roads get salted, not sugared."
- **Evidence:** [H] · **Confidence:** Medium
- **Sources:** No direct source retrieved this session.

---

## 7. What stories do: transportation, persuasion, neurochemistry claims

### STO-26: Narrative transportation and its limits
- **What:** Green & Brock (2000, *JPSP* 79(5):701–721) defined transportation as absorption into
  a story, combining attention, imagery and feelings, and built a self-report scale. Higher
  transportation was associated with more story-consistent beliefs. Literary texts were more
  transporting than prose written for the experiment. The Transportation–Imagery Model (2002)
  followed. Van Laer, de Ruyter, Visconti & Wetzels (2014, *Journal of Consumer Research*)
  meta-analysed 132 effect sizes from 76 articles on the antecedents and consequences of
  consumers' narrative transportation.
- **How it works:** Absorbed viewers process less critically and imagine more vividly, so story
  events shape beliefs and attitudes.
- **Limits (important):** Search summaries report that a number of studies failed to find
  transportation mediating narrative persuasion, and that some of the 2000 paper's own
  experiments did not successfully manipulate transportation. Transportation is measured after
  the fact by self-report. The research uses stories that take minutes to read or watch; whether
  a 20–40 s clip produces meaningful transportation is untested [H].
- **When to use:** Use the ingredients the research associates with absorption: an identifiable
  character, vivid concrete imagery, a coherent plot, minimal interruptions. In short-form this
  suggests first-person POV, continuous action, ambient sound and few jump cuts *inside*
  emotional moments [H].
- **When NOT to use:** Don't treat transportation as a manipulation tool for misleading claims;
  absorbed viewers are less critical, which is an ethical responsibility.
- **Example:** 60 s POV, no voiceover: a nurse's 3 a.m. break: vending machine, a patient's
  drawing taped to the locker, a 4-second exhale, back to work. Imagery and identification, no
  argument.
- **Evidence:** [S] (contested on mediation) · **Confidence:** Medium for long-form, Low for under 30 s
- **Sources:** [Transportation theory (psychology)](https://wikipedia.com/wiki/Transportation_theory_(psychology)), Wikipedia, accessed 2026-12-20 (via search summary); [Green & Brock 2000 PDF copy](https://gwern.net/docs/www/pdfs.semanticscholar.org/39691cee32e52fbfc33f1a0316aa0d008cb699a4.pdf), JPSP, 2000, accessed 2026-12-20 (via search summary); [Green & Appel 2024 review preprint](https://mcm.uni-wuerzburg.de/fileadmin/06110300/2024/Pdfs/Green___Appel__2024__Advances_Preprint.pdf), University of Würzburg, 2024, accessed 2026-12-20 (via search summary; fetch blocked); [The extended transportation-imagery model: a meta-analysis](https://openaccess.city.ac.uk/id/eprint/6755/), van Laer et al., Journal of Consumer Research 40(5):797–817, 2014, accessed 2026-12-20 (via search summary); [IDEAS/RePEc record](https://ideas.repec.org/a/oup/jconrs/doi10.1086-673383.html), accessed 2026-12-20 (via search summary).

### STO-27: Narrative persuasion is real but small
- **What:** Braddock & Dillard (2016, *Communication Monographs* 83(4):446–467) meta-analysed
  narrative versus non-narrative/control conditions. Narrative exposure was associated with
  story-consistent beliefs (r = .17, k = 37, N = 7,376), attitudes (r = .19, k = 40, N = 7,132)
  and intentions (r = .17, k = 28, N = 5,211). The behaviour estimate rested on only five studies
  (N = 978) and its value is reported inconsistently in secondary sources, so do not quote it.
  Medium and research design did not change effect sizes; results for fiction vs non-fiction
  were mixed.
- **How it works:** Stories shift beliefs modestly, likely through transportation, identification
  and reduced counter-arguing (see STO-26 for the mediation debate).
- **Why it matters:** r ≈ .17–.19 is a small effect. A story makes a message somewhat more
  persuasive; it does not reliably change minds or behaviour alone. The finding that medium did
  not matter is mildly encouraging for video, but short-form was not in the sample.
- **When to use:** Pair a story with the claim, not instead of evidence: the story gives a reason
  to care, the evidence gives a reason to believe.
- **When NOT to use:** Don't promise clients that "storytelling" will transform conversions.
  Don't use a single emotional anecdote to imply a statistical truth.
- **Example:** 45 s for a budgeting app: one user's story of a surprise $300 bill (story), then
  one honest, sourced statistic about emergency savings (evidence), then the feature (offer).
- **Evidence:** [S] · **Confidence:** High for direction and size; Low for short-form magnitude
- **Sources:** [Meta-analytic evidence for the persuasive effect of narratives on beliefs, attitudes, intentions, and behaviors](https://www.aminer.cn/pub/5c7553fcf56def9798637551/meta-analytic-evidence-for-the-persuasive-effect-of-narratives-on-beliefs-attitudes), Braddock & Dillard, Communication Monographs, 2016, accessed 2026-12-20 (via search summary); [Can stories change us?](https://thedecisionlab.com/insights/society/can-stories-change-us), The Decision Lab, accessed 2026-12-20 (via search summary).

### STO-28: "Stories release oxytocin": do not rely on it (contested)
- **What:** Paul Zak's work (summarised in a 2015 *Cerebrum* article) reports that an emotional
  video, a father talking about his two-year-old son Ben who has terminal brain cancer, increased
  blood oxytocin, and that the change correlated with self-reported empathy; a flat control
  version did not. Secondary summaries cite a 47% oxytocin increase. These findings are widely
  repeated in marketing content as "stories make audiences trust you". The broader oxytocin
  literature has serious replication problems: Nave, Camerer & McCullough (2015, *Perspectives on
  Psychological Science*) critically reviewed oxytocin–trust research and its replication record,
  and a large preregistered replication on oxytocin and trust was published in *Nature Human
  Behaviour* in 2020 (results not retrieved this session; verify).
- **How it works (claimed):** Emotional narrative → oxytocin release → empathy and prosocial action.
- **Why caution:** The critical review targets the oxytocin–trust literature generally, not the
  Ben study specifically; we found no direct replication of the Ben study. Peripheral (blood)
  hormone measures are an indirect window on brain processes.
- **When to use:** Never as a justification in strategy documents or client pitches. Use the
  behavioural findings (STO-22, STO-26, STO-27) instead.
- **When NOT to use:** Do not write "this hook releases dopamine/oxytocin" in scripts or reports.
- **Example:** Replace "this story triggers oxytocin so viewers trust the brand" with "a single
  identifiable character tends to increase absorption (STO-26); test against the feature-first
  version."
- **Evidence:** [H] (contested) for oxytocin-from-stories claims · **Confidence:** Low
- **Sources:** [Why inspiring stories make us react: the neuroscience of narrative](https://pmc.ncbi.nlm.nih.gov/articles/PMC4445577), Zak, Cerebrum, 2015, accessed 2026-12-20 (via search summary; title as commonly cited, page not fetched); [Does oxytocin increase trust in humans? A critical review of research](https://pubmed.ncbi.nlm.nih.gov/26581735/), Nave, Camerer & McCullough, Perspectives on Psychological Science, 2015-11, accessed 2026-12-20 (via search summary); [PDF copy](https://pages.ucsd.edu/~memccullough/Papers/NaveCamererMcCullough15.pdf), accessed 2026-12-20 (via search summary); [Nature Human Behaviour replication (DOI)](https://www.doi.org/10.1038/S41562-020-0878-X), 2020, accessed 2026-12-20 (via search summary; results not retrieved).

---

## 8. How storytelling changes with the time available

Runtime is the strongest constraint on story structure in short-form. Long-form craft assumes
the audience has committed to the whole work; in a feed, commitment is renewed every few
seconds (see [retention](../research/retention.md)). The practical consequence is compression:
fewer beats, a setup that rides inside the hook, and context delivered visually.

### STO-29: Runtime sets the beat budget
- **What:** The number of story beats, the setup allowance and whether a full arc is possible all
  scale with runtime. Our working tiers:

  | Runtime | What fits | Setup allowance | Full arc? | Default structures |
  |---|---|---|---|---|
  | ≤10 s | A *moment*: situation + turn (2 beats) | ≤1.5 s, visual | No | Setup–punch, micro-kishōtenketsu, loop |
  | ~15 s | One turn with a tiny build (3 beats) | ≤2 s | Minimal | Setup–misdirect–punch, question–answer, reveal |
  | ~30 s | One complete micro-arc (4–5 beats) | ≤3 s | Yes, compressed: one obstacle | Hook–setup–escalation–payoff, ABT, challenge-lite |
  | ~45 s | Arc with an escalation step (5–6 beats) | ≤4 s | Yes | Man-in-a-hole, experiment, tutorial with promise |
  | ~60 s | Full arc with reversal and meaning (6–8 beats) | ≤5 s | Yes | Story Spine, compressed Story Circle, transformation |
  | ~90 s | Full arc + midpoint turn + second open loop (8–10 beats) | ≤6 s | Yes | Mini-doc, challenge, confession |
  | ~180 s | 2–3 sequences, each a mini-arc (12–16 beats) | ≤8–10 s | Yes, multi-sequence | Mini-doc, full Story Circle, series episode |

- **How it works:** Start from the payoff, then add only the beats needed to make it land. Each
  extra beat must earn its seconds by adding a new question, escalation or reveal. Beyond ~60 s,
  plan a re-hook (a new open question or a "but") roughly every 20–30 s; this interval is a
  practitioner-style default we have not verified [H].
- **Why it works:** Short videos cannot carry slow setup, multiple subplots or long resolutions;
  long ones cannot survive on one gap alone. This tiering is our synthesis [H] of the craft
  findings above and the retention research.
- **When to use:** At the planning stage: pick the runtime first, then the structure (see the
  [Story-length matrix](../databases/storytelling-frameworks.md#a-story-length-matrix)).
- **When NOT to use:** As a hard law. A strong 10 s video can imply a whole arc through a single
  image (a wedding dress hanging in a hospital room). Test your own baseline.
- **Example:** The same anecdote (getting locked out) at three lengths: 10 s = towel, closed door,
  neighbour opens his door holding a drum: "...hi." 30 s = adds why I'm locked out and how he
  lets me in. 90 s = adds the history of my noise complaints about him and the change: now I go
  to his gigs.
- **Evidence:** [H] · **Confidence:** Medium
- **Sources:** Synthesis of STO-01 to STO-13; no direct source.

### STO-30: Voiceover word budget
- **What:** A voiceover delivered at roughly 150–170 words per minute fits about 2.5–2.8 words per
  second: about 25–28 words in 10 s, 75–85 in 30 s, 150–170 in 60 s. Real scripts should leave
  room for pauses, visual-only beats and the punchline beat, so plan for roughly 80–90% of the
  raw figure [H].
- **How it works:** Count words per beat, not per video. A 3 s hook holds about 7–8 words. If a
  beat needs more words than its seconds allow, either cut words or move the information on screen.
- **Why it works:** Overstuffed voiceover forces fast delivery, which reduces clarity and leaves
  no room for comic timing or emotional pauses [O].
- **When to use:** Every scripted video; especially TTS pipelines like MoneyPrinter, where the
  speech rate of each voice should be measured by timing generated audio rather than assumed.
- **When NOT to use:** Deliberately fast "speed-talk" formats, and on-camera speech where natural
  pace varies widely between people.
- **Example:** A 30 s script came in at 112 words. Cutting to 72 words (removing the backstory
  sentence and two adjectives per line) left 3 seconds of silence for the reveal.
- **Evidence:** [O] for the 150–170 wpm range (commonly cited for conversational narration; no
  primary source retrieved this session; measure your own voice or TTS) · **Confidence:** Medium
- **Sources:** No primary source retrieved this session.

---

## Practical checklist

Use before scripting and again before editing. Details and timing maps are in the
[storytelling frameworks catalogue](../databases/storytelling-frameworks.md).

1. **Runtime first.** Pick the length, then the structure that fits it (STO-29). Under 15 s,
   plan a moment, not a story.
2. **Write the ABT in one sentence** (STO-02). If you can't, you don't have the video yet.
3. **Beat list with connectors.** Every gap between beats reads "but" or "therefore"; delete or
   rewrite every "and then" (STO-01).
4. **Choose the information strategy:** suspense (show the stakes first), curiosity (show the
   outcome first), or surprise (hide the key fact). One per short (STO-12, STO-13).
5. **Stakes in the first 3 s** for any attempt, challenge or experiment (STO-05, STO-24).
6. **Escalate.** Order beats from small to big; the last beat must be the biggest or a deliberate
   subversion (STO-06).
7. **Plant and pay off.** List every plant; check each pays off; check the payoff was planted
   (STO-04). Pay off the hook (CONVENTIONS).
8. **Pick an emotional arc** on purpose and check each beat moves it (STO-07).
9. **Setup budget.** Setup ≤10% of runtime as a default; context goes on screen or inside the
   hook (STO-03, STO-29).
10. **Word budget.** ≤ ~2.5 words per second of voiceover, minus room for pauses (STO-30).
11. **Ending check.** Does the last line change how the first line sounds (twist/reframe), loop
    into the first line (loop), or resolve the question cleanly? Never end on filler (STO-16,
    STO-17).
12. **Comedy check.** Clear expectation? Real violation? Benign for *this* audience? One tag
    available? (STO-18, STO-19).
13. **Honesty check.** No invented personal stories presented as true, no staged failures, no
    misleading before/afters, no unopened mystery boxes (STO-14, STO-20, STO-23, STO-24).
14. **Evidence humility.** Don't claim a story "releases oxytocin" or will "transform" belief;
    claim what the evidence supports (STO-27, STO-28).

---

## Sources

All sources were accessed 2026-12-20 through search-result summaries; none could be fetched in
full because of the session's network allowlist.

**Peer-reviewed research and academic reports**
- [The emotional arcs of stories are dominated by six basic shapes](https://link.springer.com/10.1140/epjds/s13688-016-0093-1), Reagan, Mitchell, Kiley, Danforth & Dodds, EPJ Data Science 5(1), 2016 (via search summary). Also: [arXiv 1606.07772](https://arxiv.org/abs/1606.07772v3); [online appendices](https://www.uvm.edu/storylab/share/papers/reagan2016b/).
- Green & Brock, "The role of transportation in the persuasiveness of public narratives", JPSP 79(5):701–721, 2000: [PDF copy](https://gwern.net/docs/www/pdfs.semanticscholar.org/39691cee32e52fbfc33f1a0316aa0d008cb699a4.pdf); [Wikipedia: Transportation theory (psychology)](https://wikipedia.com/wiki/Transportation_theory_(psychology)) (via search summary).
- [Green & Appel 2024 review preprint](https://mcm.uni-wuerzburg.de/fileadmin/06110300/2024/Pdfs/Green___Appel__2024__Advances_Preprint.pdf), University of Würzburg (via search summary).
- [The extended transportation-imagery model: a meta-analysis of the antecedents and consequences of consumers' narrative transportation](https://openaccess.city.ac.uk/id/eprint/6755/), van Laer, de Ruyter, Visconti & Wetzels, Journal of Consumer Research 40(5):797–817, 2014 (via search summary); [RePEc record](https://ideas.repec.org/a/oup/jconrs/doi10.1086-673383.html).
- [Meta-analytic evidence for the persuasive effect of narratives on beliefs, attitudes, intentions, and behaviors](https://www.aminer.cn/pub/5c7553fcf56def9798637551/meta-analytic-evidence-for-the-persuasive-effect-of-narratives-on-beliefs-attitudes), Braddock & Dillard, Communication Monographs 83(4):446–467, 2016 (via search summary).
- [Memory and comprehension of narrative versus expository texts: a meta-analysis](https://pubmed.ncbi.nlm.nih.gov/33410100/), Mar, Li, Nguyen & Ta, Psychonomic Bulletin & Review 28(3):732–749, 2021 (via search summary); [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8219577).
- [Narrative style influences citation frequency in climate change science](https://pubmed.ncbi.nlm.nih.gov/27978538/), Hillier, Kelly & Klinger, PLOS ONE, 2016-12-15 (via search summary).
- [Stories are to entertain: a structural-affect theory of stories](https://www.ideals.illinois.edu/items/17648/bitstreams/63415/data.pdf), Brewer & Lichtenstein, University of Illinois technical report, 1982 (via search summary); [course notes](https://sites.ualberta.ca/~dmiall/694Empirical/Brewer_Lichtenstein_1981.htm), University of Alberta.
- [JCLA 48.2 (Fry), 2025](https://jcla.in/wp-content/uploads/2025/04/JCLA-48.2_Summer-2025_Leslie-T.-Fry.pdf), Journal of Comparative Literature and Aesthetics (via search summary).
- [Loewenstein 1994, The psychology of curiosity](https://stafforini.com/works/loewenstein-1994-psychology-curiosity-review/), Psychological Bulletin 116(1):75–98 (bibliographic page, via search summary); [Golman & Loewenstein on curiosity](https://www.cmu.edu/dietrich/sds/docs/golman/golman_loewenstein_curiosity.pdf), CMU.
- [Story spoilers don't spoil stories](https://csus.edu/indiv/m/merlinos/pdf/psychological%20science-2011-leavitt-1152-4.pdf), Leavitt & Christenfeld, Psychological Science 22(9), 2011 (via search summary); [APS press release](https://www.psychologicalscience.org/news/releases/spoiler-alert-stories-are-not-spoiled-byspoilers.html).
- [Levine lab spoiler replication post](https://wordpressua.uark.edu/whlevine/?p=122), University of Arkansas; [UArk News on spoiler research](https://news.uark.edu/articles/38085/fulbright-college-research-team-explores-how-spoilers-affect-reading-enjoyment) (via search summary).
- [Benign violations: making immoral behavior funny](https://leeds-faculty.colorado.edu/mcgrawp/pdf/mcgraw.warren.2010.pdf), McGraw & Warren, Psychological Science, 2010 (via search summary).
- [Differentiating what is humorous from what is not](https://experts.arizona.edu/en/publications/differentiating-what-is-humorous-from-what-is-not/), Warren & McGraw, JPSP, 2016 (via search summary).
- [Incongruity resolution](https://sk.sagepub.com/ency/edvol/embed/encyclopedia-of-humor-studies/chpt/incongruity-resolution), Encyclopedia of Humor Studies, SAGE (via search summary).
- [Why inspiring stories make us react](https://pmc.ncbi.nlm.nih.gov/articles/PMC4445577), Zak, Cerebrum, 2015 (via search summary).
- [Does oxytocin increase trust in humans? A critical review of research](https://pubmed.ncbi.nlm.nih.gov/26581735/), Nave, Camerer & McCullough, Perspectives on Psychological Science, 2015 (via search summary); [PDF](https://pages.ucsd.edu/~memccullough/Papers/NaveCamererMcCullough15.pdf).
- [Nature Human Behaviour oxytocin–trust replication (DOI)](https://www.doi.org/10.1038/S41562-020-0878-X), 2020 (via search summary; results not retrieved).

**Craft, practitioner and reference sources**
- [South Park creators visit NYU class for lessons in storytelling](https://thewrap.com/south-park-creators-visit-nyu-class-lessons-storytelling-30806), TheWrap, 2011; [CinemaBlend](https://cinemablend.com/television/Watch-Trey-Parker-Matt-Stone-Teach-NYU-Students-About-Writing-35698.html); [HuffPost UK](https://huffingtonpost.co.uk/entry/south-park-nyu_n_954419) (via search summary).
- [How the word "but" could save the world](https://www.scientificamerican.com/blog/observations/how-the-word-but-could-save-the-world/), Scientific American blog; [IAN/UMCES conversation with Randy Olson](https://ian.umces.edu/blog/more-conversations-with-randy-olson-about-the-use-of-narratives-in-science/); [ThinkProgress (archived)](https://archive.thinkprogress.org/what-trump-can-teach-progressives-about-viral-communications-5d1e468446d0/) (via search summary).
- [What makes influential science? Telling a good story](https://smea.uw.edu/about/news/2016/12/19/what-makes-influential-science-telling-a-good-story), University of Washington, 2016 (via search summary).
- [Meet the creator of the Story Spine](https://www.npr.org/transcripts/nx-s1-5750619), NPR, 2026-06-23; [WFAE copy](https://www.wfae.org/npr-arts-life/2026-06-23/meet-the-creator-of-the-story-spine-an-8-sentence-tool-to-create-and-analyze-stories) (via search summary).
- [Pixar's 22 rules of storytelling](https://www.openculture.com/2013/03/pixars_22_rules_of_good_storytelling.html), Open Culture, 2013 (via search summary).
- [Story Structure 101: Super Basic Shit](https://channel101.fandom.com/wiki/Story_Structure_101:_Super_Basic_Shit), Channel 101 Wiki (Dan Harmon); [Reedsy](https://reedsy.com/blog/guide/story-structure/dan-harmon-story-circle/); [Boords](https://boords.com/blog/storytelling-101-the-dan-harmon-story-circle) (via search summary).
- [Kishōtenketsu](https://en.wikipedia.org/wiki/Kish%C5%8Dtenketsu), Wikipedia; [Kishotenketsu and its potential applications to prose writing](https://textjournal.scholasticahq.com/article/146391-kishotenketsu-and-its-potential-applications-to-prose-writing/attachment/308900.pdf), TEXT journal (via search summary).
- [Kurt Vonnegut's master's thesis rejected by U. Chicago](https://openculture.com/2014/02/kurt-vonnegut-masters-thesis-rejected-by-u-chicago.html), Open Culture; [Big Think](https://bigthink.com/high-culture/vonnegut-shapes/) (via search summary).
- [Chekhov's gun](https://en.wikipedia.com/wiki/Chekhov_gun), Wikipedia; [SEELANG query on Chekhov](https://listserv.linguistlist.org/pipermail/seelang/2003-January/015718.html) (via search summary).
- [Alfred Hitchcock and François Truffaut explain surprise vs suspense](https://nofilmschool.com/alfred-hitchcock-and-francois-truffaut-explain-surprise-vs-suspense), No Film School; [Bordwell, Hitchcock, Lessing and the bomb under the table](https://davidbordwell.net/blog/2013/11/29/hitchcock-lessing-and-the-bomb-under-the-table/trackback/), 2013; [USC Scalar Hitchcock/Truffaut](https://scalar.usc.edu/works/hitchcocktruffaut/suspensesurprise); [Wikipedia: Themes and plot devices in Hitchcock films](https://en.wikipedia.org/wiki/Themes_and_plot_devices_in_Hitchcock_films) (via search summary).
- [J.J. Abrams: The mystery box](https://www.ted.com/talks/j_j_abrams_the_mystery_box), TED, 2007; [Filmmaker Magazine](https://filmmakermagazine.com/?p=3215) (via search summary).
- [John Vorhaus comedy writing tools](https://nofilmschool.com/john-vorhaus-comedy-writing-tools), No Film School; [Comedy writing secrets: triple the funny](https://writersdigest.com/there-are-no-rules/comedy-writing-secrets-triples), Writer's Digest; [Rule of three (writing)](https://www.Wikipedia.org/wiki/Rule_of_three_(writing)), Wikipedia (via search summary).
- [Can stories change us?](https://thedecisionlab.com/insights/society/can-stories-change-us), The Decision Lab (via search summary).

---

## Open questions / gaps

**Session limits.** The shared web-search budget ran out after 26 searches, and WebFetch could
not resolve arxiv.org, pmc.ncbi.nlm.nih.gov or uni-wuerzburg.de (network allowlist). Everything
here should be re-verified against full texts; priority: Reagan et al. (arc–download ranking),
Mar et al. (effect sizes and moderators), Braddock & Dillard (behaviour estimate, fiction
moderator), Green & Appel 2024 (current state of transportation research).

**Not researched this session (should be):**
1. **Platform guidance on storytelling.** TikTok Creative Center / TikTok Academy, YouTube Shorts
   creator resources and Instagram/Meta creative guidance on narrative structure were not
   retrieved. Platform files may cover some of this.
2. **Short-form-specific narrative studies.** No peer-reviewed study of narrative structure and
   completion/engagement in 15–90 s vertical video was retrieved. Searches planned but not run.
3. **Advertising structure studies.** Quesenberry & Coolsen's analysis of Super Bowl ads and
   five-act dramatic structure, Escalas's work on narrative processing and self-referencing in
   ads, and Zebregs et al.'s meta-analysis of narrative vs statistical evidence
   ([PubMed record](https://pubmed.ncbi.nlm.nih.gov/24836931/), findings not retrieved) are
   known to exist but were not verified.
4. **Creator interviews** on structure (e.g. production guidelines of large challenge channels,
   storytime creators, mini-doc creators) were not retrieved; STO-20 to STO-25 rest on synthesis.
5. **Speaking rate source.** The 150–170 wpm figure needs a primary source (broadcast/speech
   rate studies) or, better, measurements of our own TTS voices.
6. **Loop endings.** No platform statement or data on whether replays from seamless loops affect
   distribution.
7. **Oxytocin replication.** Results of the 2020 Nature Human Behaviour replication and any direct
   replication of the Ben study.
8. **Spoiler research.** Find the Johnson & Rosenbaum paper and any meta-analysis of spoiler effects;
   test result-first vs result-last hooks ourselves.

**Testable hypotheses for `experiments/experiments.md`:**
- H-STO-1: Scripts whose beats all connect by "but/therefore" retain better than "and then"
  versions of the same content.
- H-STO-2: Result-first (curiosity) openings outperform chronological openings for
  transformation and storytime videos, but not for twist/comedy videos.
- H-STO-3: Stating stakes in the first 3 s of a challenge raises average watch time versus stating
  them at ~10 s.
- H-STO-4: Seamless loop endings raise replays and average percentage viewed for videos under 20 s.
- H-STO-5: A case-first opening improves comment-based recall questions in educational videos
  versus a fact-first opening.
- H-STO-6: Setup longer than ~10% of runtime predicts an early retention drop.
