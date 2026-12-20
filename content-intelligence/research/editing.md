# Video Editing for Short-Form Video
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: visual editing, platform safe zones and UI overlays, audio, text and captions, and the line between a professional edit and an over-edit, for 9:16 short-form video (TikTok, YouTube Shorts, Instagram Reels, Facebook Reels, Snapchat Spotlight). · Related: [retention](./retention.md), [attention](./attention.md), [storytelling](./storytelling.md), [editing techniques catalogue](../databases/editing-techniques.md), [content formats](../databases/content-formats.md)

**Research note for this file (2026-12-20).** About 40 web searches were run. Page fetching was
blocked in this session (platform help hosts would not resolve), so **every citation below is
"via search summary"**: the claim was read in a search result summary of the page, not on the
page itself. Numbers that matter for production (safe-zone pixels, reading speeds, loudness
targets) should be checked against the live page before they are treated as fixed. Where a
number comes only from a third party, the entry says so.

**Update (2026-12-20, follow-up pass).** EDT-20 (YouTube Shorts / Snapchat Spotlight safe zones)
and EDT-28 (platform loudness) were re-checked against official sources. Still no official
organic safe-zone numbers and no official LUFS targets; newly recorded official facts are
YouTube's Stable volume playback levelling, Meta's 2023 loudness-metadata statement, Snap's
Spotlight format rules and the Shorts editor's overlap indicator.

## Key takeaways

1. **Cut for feeling and meaning first, smoothness second.** Murch's ordering (emotion > story >
   rhythm > eye-trace > screen geometry) is the best-known craft rule; it is opinion, but it
   matches how attention research explains which cuts viewers notice (EDT-01, EDT-03).
2. **Related cuts are cheap; unrelated cuts are expensive.** Edits within one scene (a punch-in,
   a new angle of the same moment) raised arousal and memory in TV studies; strings of unrelated
   scene changes overloaded viewers at about ten per 30 seconds (EDT-04, EDT-05). This matters
   for stock-footage pipelines like MoneyPrinter that join unrelated clips.
3. **Every element that does not carry the message costs comprehension.** Seductive details and
   background music lowered learning in meta-analyses and experiments (EDT-17, EDT-23). For
   entertainment the cost is less clear, but the risk is the same.
4. **Safe zones are mostly third-party.** Only Meta (ads) and TikTok (ads, as downloadable files)
   have platform-originated safe zones, and the numbers people quote disagree. Use the
   cross-platform "core box" in EDT-21 for anything that must be seen.
5. **Loudness targets for short-form platforms are not officially documented.** The −14 LUFS
   figure is a measured YouTube reference, not a published spec; TikTok and Instagram have no
   published target and third-party claims contradict each other (EDT-27, EDT-28). YouTube
   (Stable volume, on by default) and Meta (xHE-AAC loudness metadata) officially say they level
   playback, without publishing numbers (re-checked 2026-12-20).
6. **Captions help many viewers, but they turn viewing into reading.** Keep them short,
   segmented by phrase, high contrast, inside the safe box and within broadcast reading-speed
   limits (EDT-29 to EDT-34).

---

## 1. How cuts work in the viewer's mind

### EDT-01: Murch's "rule of six" — protect emotion and story before rhythm and continuity
- **What:** Walter Murch (*In the Blink of an Eye*) ranks six criteria for a good cut and gives
  them rough weights: emotion 51%, story 23%, rhythm 10%, eye-trace 7%, the two-dimensional plane
  of the screen 5%, three-dimensional space of the action 4%. His ideal cut satisfies all six at
  once.
- **How it works:** When a cut cannot satisfy every criterion, give up the lower ones first:
  never trade emotion for story, story for rhythm, and so on down the list. At 51%, emotion
  outweighs the other five combined.
- **Why it works:** Viewers tolerate small spatial or continuity errors if the feeling and the
  narrative thread are intact; a technically clean cut that lands on the wrong feeling breaks
  engagement. The weights are a teaching device, not a measurement.
- **When to use:** Every take choice and every cut point. Especially when choosing between a
  "clean" take and a more alive one, or when deciding whether to keep a reaction that slightly
  breaks continuity.
- **When NOT to use:** Do not read the percentages as data. In fast, information-dense online
  video, eye-trace (can the viewer find the thing on screen instantly?) may matter more than the
  rule suggests; one critic argues exactly this for fast-paced videos. Tutorials and screen
  demos often rank clarity (story) and eye-trace above emotion.
- **Example:** A baking short has two takes of the reveal. Take 3 is slightly off-centre but
  catches the creator's real gasp as the cake slides out cleanly; take 5 is perfectly framed and
  flat. Use take 3 and fix the framing with a small reframe rather than losing the reaction.
- **Evidence:** [O] (canonical editing book; no empirical test of the weights) · **Confidence:**
  Medium (developed for feature film; principle transfers, weights do not)
- **Sources:** [Walter Murch's Rule of Six](https://www.studiobinder.com/blog/walter-murch-rule-of-six/),
  StudioBinder, n.d., accessed 2026-12-20 (via search summary);
  [Murch's Rule of Six](https://wikis.utexas.edu/display/rtf318/Murch%27s+Rule+of+Six), University
  of Texas RTF course wiki, n.d., accessed 2026-12-20 (via search summary);
  [Editing, eye-trace and the mind: is the Rule of Six incorrect?](https://nofilmschool.com/2018/08/editing-eye-trace-mind-rule-six-incorrect),
  No Film School, 2018-08, accessed 2026-12-20 (via search summary).

### EDT-02: Cut at thought boundaries ("cutting on the blink")
- **What:** Murch argues that a cut works like a blink: people tend to blink when a thought
  completes, and a cut placed at the end of an idea feels natural, while a cut in the middle of
  one feels jarring. Tim Smith's doctoral work makes a related scientific claim: editing exploits
  natural moments when attention is withdrawn (blinks, saccades, shifts of interest) to hide cuts.
- **How it works:** Place the cut where the speaker or action completes a unit of meaning: the
  end of a phrase, the breath after a punchline, the moment a gesture lands.
- **Why it works:** At a thought boundary the viewer is already disengaging from the current
  shot, so the change of image does not interrupt processing.
- **When to use:** Talking-head jump cuts (cut on breaths and phrase ends, not mid-word); cutting
  from a speaker to B-roll; cutting reactions.
- **When NOT to use:** Deliberate shock cuts and comedic "smash cuts" are meant to interrupt; for
  those, cutting mid-thought is the point.
- **Example:** In a 30-second explainer, instead of trimming each pause to zero frames, end each
  clip on the last syllable of a phrase and start the next on the first word of the new idea,
  leaving 2–4 frames of breath. (Frame counts are an [O] default.)
- **Evidence:** [O] for the blink rule; [M] for the attention-withdrawal account (thesis and
  theory, see EDT-03) · **Confidence:** Medium
- **Sources:** [Cutting on the blink: editing tips from Walter Murch](https://www.premiumbeat.com/blog/cutting-on-the-blink-editing-tips-from-walter-murch),
  PremiumBeat, n.d., accessed 2026-12-20 (via search listing; content not summarised);
  [Smith, T. J. (2005) PhD thesis, An attentional theory of continuity editing](https://era.ed.ac.uk/items/c87b95f9-4f49-4ce1-8989-5c8e36f35358/full),
  University of Edinburgh, 2005, accessed 2026-12-20 (via search summary).

### EDT-03: The Attentional Theory of Cinematic Continuity (AToCC)
- **What:** Tim J. Smith (2012) argues that continuity-editing rules work because they align
  with natural attention cues (off-screen sound, gaze direction, motion, pointing) that steer the
  viewer's attention across the cut, so the discontinuity is not noticed.
- **How it works:** Before the cut, a cue sends attention toward a location or object; after the
  cut, the new shot presents something at that place or the expected object. The theory accounts
  for match-on-action, matched exits and entrances, shot/reverse-shot, the 180° rule and
  point-of-view editing.
- **Why it works:** Attention is limited; viewers mostly process what they attend to. If
  attention is carried across the cut to the expected target, the change in the rest of the image
  goes largely unnoticed.
- **When to use:** Any time you want an edit to feel seamless: give the eye a target. A
  presenter's glance or point toward screen-left should be followed by a shot whose subject
  is where they looked; a moving object should continue in the same direction after the cut.
  On a phone, where the image is small and viewers search less, putting the next shot's key
  element where the eye already is (eye-trace) is cheap and effective.
- **When NOT to use:** When the goal is a deliberate jolt (pattern interrupt, smash cut), break the
  cue chain on purpose. Do not rely on it for cuts between unrelated scenes; cues cannot create
  meaning that is not there.
- **Example:** A gadget short: the creator looks down and to the left at their hands; cut to a
  close-up of the hands with the device in the lower-left third of the frame, where the viewer's
  gaze is already heading.
- **Evidence:** [M] (theory paper drawing on eye-tracking studies; published with six
  commentaries and a reply) · **Confidence:** Medium (built on cinema viewing; cue logic applies
  to phones, scale and context differ)
- **Sources:** [Smith, T. J. (2012) The Attentional Theory of Cinematic Continuity, *Projections* 6(1), 1–27](https://ualresearchonline.arts.ac.uk/id/eprint/21187/),
  Berghahn / UAL Research Online, 2012, accessed 2026-12-20 (via search summary);
  [BIROn record of the same article](https://eprints.bbk.ac.uk/6679/), Birkbeck, 2012, accessed
  2026-12-20 (via search summary);
  [Smith, T. J. (2012) Extending AToCC: A reply, *Projections* 6(1), 71–78](https://ualresearchonline.arts.ac.uk/id/eprint/21186/),
  2012, accessed 2026-12-20 (via search summary).

### EDT-04: Cuts trigger orienting responses; related edits raise arousal and memory
- **What:** In Annie Lang's research on television, cuts produce the physiological and behavioural
  signs of an orienting response (an automatic "what's that?" shift of attention). Lang, Zhou,
  Schwartz, Bolls and Potter (2000) found that as the rate of edits rose, physiological arousal,
  self-reported arousal and memory rose too, and argued that edits can increase attention to and
  encoding of content without significantly increasing cognitive load. A later paper summarising
  this work says edits that change point of view within the same scene generally increase recall
  and comprehension.
- **How it works:** A cut is a structural feature that the brain treats as a possible change in
  the environment, so it involuntarily allocates processing resources (Limited Capacity Model of
  Motivated Mediated Message Processing, LC4MP). If the new shot continues the same scene, those
  extra resources go to encoding the content.
- **Why it works:** Orienting is automatic; it does not depend on interest. That is why visual
  change is a reliable way to re-capture drifting attention.
- **When to use:** Talking-head and demo shorts: alternate shot sizes or angles of the same moment
  (punch-ins, a second camera) to add orienting events without changing the subject.
- **When NOT to use:** Do not assume "more cuts = better". The finding concerns edits that keep
  the scene related; unrelated scene changes have a different cost (EDT-05). The studies used TV
  messages and adult lab viewers from the 1990s–2000s, not a phone feed.
- **Example:** A 40-second finance tip shot on one camera: every 3–6 seconds, alternate between
  the wide framing and a 120% punch-in on the line that carries the point. ([O] for the
  interval.)
- **Evidence:** [S] for "cuts elicit orienting responses" (several studies from one research
  programme, consistent with LC4MP); [M] for "edit rate raises memory" (one 2000 study; full text
  not read) · **Confidence:** Medium
- **Sources:** [Lang, A., Zhou, S., Schwartz, N., Bolls, P. D., & Potter, R. F. (2000) The effects of edits on arousal, attention, and memory for television messages, *Journal of Broadcasting & Electronic Media* 44(1), 94–109](https://scholars.cityu.edu.hk/en/publications/the-effects-of-edits-on-arousal-attention-and-memory-for-televisi/),
  City University of Hong Kong scholars record, 2000, accessed 2026-12-20 (via search summary);
  [Niederdeppe, J. et al. (2005), PDF reading that cites Lang et al.](https://www.uky.edu/~ngrant/CJT780/readings/Day%2010/Niederdeppe2005.pdf),
  University of Kentucky course reading, 2005, accessed 2026-12-20 (via search summary);
  [LC4MP](https://www.wikipedia.org/wiki/LC4MP), Wikipedia, n.d., accessed 2026-12-20 (via search
  summary; tertiary source).

### EDT-05: Unrelated cuts are expensive — an overload threshold
- **What:** A paper citing Lang et al. (1999) reports that cognitive overload was not apparent
  until viewers saw ten or more scene changes (unrelated cuts) in a 30-second televised message.
  LC4MP summaries add that rapid unrelated cuts tend not to make it into memory.
- **How it works:** Each unrelated cut forces the viewer to build a new scene model (who, where,
  what). Related cuts reuse the existing model. Past a certain rate, the viewer cannot finish
  one model before the next arrives.
- **Why it works:** Limited processing capacity: orienting brings in resources, but encoding a
  brand-new scene needs more than the orienting response supplies.
- **When to use:** As a ceiling check for montage-style shorts and stock-footage videos. Count
  *scene changes*, not cuts: five cuts inside one kitchen are one scene.
- **When NOT to use:** Do not treat "ten per 30 seconds" as a precise rule for phones in 2026; it
  is one TV-era study known only through a secondary citation, measured on memory, not watch time.
  Fast montages that are meant to be felt rather than remembered (hype edits, trend montages) may
  deliberately exceed it.
- **Example:** A MoneyPrinter-style 30-second short that downloads one unrelated stock clip per
  sentence (city, laptop, beach, chart, handshake...) can easily pass 10 unrelated scene changes.
  Fix: let one visual thread carry two or three sentences, use repeated motifs, or keep a single
  subject on screen and vary framing instead.
- **Evidence:** [M] (single study reported through a secondary citation) · **Confidence:** Low–Medium
- **Sources:** [Niederdeppe, J. et al. (2005)](https://www.uky.edu/~ngrant/CJT780/readings/Day%2010/Niederdeppe2005.pdf),
  University of Kentucky course reading, 2005, accessed 2026-12-20 (via search summary; it cites
  Lang et al., 1999, *Journal of Broadcasting & Electronic Media*);
  [LC4MP](https://www.wikipedia.org/wiki/LC4MP), Wikipedia, n.d., accessed 2026-12-20 (via search
  summary; tertiary source).

### EDT-06: Shot-length rhythm — correlated runs rather than a metronome
- **What:** Cutting, DeLong and Nothelfer (2010) parsed 150 Hollywood films (1935–2005) into shots
  and found that shot lengths became more correlated with their neighbours over the decades, with
  power spectra approaching 1/f, the same pattern seen in fluctuations of human attention
  (reaction times). A later analysis of the same sample replicated this, and an extension to 295
  films (1915–2015) found convergence on 1/f in some dimensions but not others.
- **How it works:** Long shots cluster with long shots and short with short, producing "runs" of
  pace: a burst of quick cuts, then a stretch of slower ones, at several time scales.
- **Why it works (hypothesis):** The authors suggest film rhythm has evolved toward the natural
  rhythm of attention; a pattern that matches attention may be easier to follow than a uniform
  pace. This is correlational; no causal test.
- **When to use:** Plan pace in sections: a fast hook cluster, a slower explanation run, a fast
  build, a held payoff. Avoid cutting every N seconds by formula.
- **When NOT to use:** Do not cite this as proof that any particular cut rate improves retention.
  A 20-second short has too few shots for a meaningful spectrum; the application here is a
  hypothesis.
- **Example:** A 45-second "three facts" short: facts 1 and 2 are cut quickly (1–2 s shots), fact 3
  slows to one 5-second held shot for the surprising number, then a quick two-shot outro.
- **Evidence:** [M] for the film-history pattern (large sample, replicated by the same group);
  [H] for the short-form application · **Confidence:** Low
- **Sources:** [Cutting, J. E., DeLong, J. E., & Nothelfer, C. E. (2010) Attention and the evolution of Hollywood film, *Psychological Science* 21, 440–447](https://www.psychologicalscience.org/journals/psychological-science/0956797610361679/),
  Association for Psychological Science, 2010, accessed 2026-12-20 (via search summary);
  [Pattern in movies mimics that found in our brain](https://news.cornell.edu/node/271563), Cornell
  Chronicle, 2010, accessed 2026-12-20 (via search summary);
  [2018 article in *Cognitive Research: Principles and Implications*](https://rd.springer.com/content/pdf/10.1186/s41235-018-0091-x.pdf),
  Springer, 2018, accessed 2026-12-20 (via search summary; notes press misreadings of the 2010 paper).

### EDT-07: The Kuleshov effect — context shots change how a face is read (contested)
- **What:** The claim, from Lev Kuleshov's lost 1920s experiment, that the same neutral face is
  read as hungry, sad or desirous depending on the shot placed next to it.
- **How it works:** Viewers infer a link between consecutive shots and use the context shot to
  interpret an ambiguous expression.
- **Why it works / evidence state:** Prince and Hensley (1992) failed to replicate it (most
  viewers saw a neutral face), but that was a single-trial between-subjects design prone to low
  power. Mobbs et al. (2006, fMRI, within-subject) found contextual modulation. Barratt et al.
  (2016, *Perception* 45(8), 36 participants, 24 sequences) concluded that "some sort of Kuleshov
  effect does in fact exist". Effect size and robustness remain debated.
- **When to use:** Reaction shots after a reveal; cutting B-roll before or after a face to colour
  how a line is read; storytelling shorts where a look must carry meaning without words.
- **When NOT to use:** Never juxtapose a real person's face with unrelated footage to imply a
  reaction they did not have (deceptive; see CONVENTIONS ethics rule). Do not rely on it to rescue
  an unclear performance; context nudges interpretation, it does not replace it.
- **Example:** Cut from a shot of a parking ticket on a windscreen to the creator's neutral
  stare, then to them slowly closing their eyes — the sequence reads as resignation without a
  line of dialogue.
- **Evidence:** [M] (contested) · **Confidence:** Medium
- **Sources:** [Barratt, D. et al. (2016) Does the Kuleshov effect really exist? Revisiting a classic film experiment on facial expressions and emotional contexts](https://pubmed.ncbi.nlm.nih.gov/27056181/),
  *Perception* / PubMed, 2016, accessed 2026-12-20 (via search summary);
  [Kuleshov effect](https://en.wikipedia.org/wiki/Kuleshov_effect), Wikipedia, n.d., accessed
  2026-12-20 (via search summary; tertiary, used for the design notes on Prince & Hensley and
  Mobbs et al.);
  [2017 *Frontiers in Psychology* article on the Kuleshov effect](https://www.frontiersin.org/articles/10.3389/fpsyg.2017.01684/full),
  Frontiers, 2017, accessed 2026-12-20 (via search listing; content not summarised).

---

## 2. Visual editing techniques for 9:16

### EDT-08: Jump cuts that remove dead air
- **What:** Cutting pauses, filler words and false starts out of one continuous talking-head
  take, so the head visibly "jumps" between positions.
- **How it works:** Raises information per second and adds a small visual change at each cut.
  In Lang's terms these are related edits (same scene, same subject), the cheap kind (EDT-04).
- **Why it works:** Dead air in the first seconds gives the viewer nothing to process; removing
  it keeps the information rate up. The visible jump also acts as a small orienting event.
  No controlled short-form study of jump cuts was found; the retention benefit is a hypothesis.
- **When to use:** Educational, commentary and opinion talking heads; most hooks.
- **When NOT to use:** Emotional or vulnerable storytelling where pauses carry meaning; comedy
  that needs a timed beat before the punchline; calm/ASMR formats; interviews where
  removing pauses changes what someone appears to mean (ethics).
- **Example:** A 60-second take of "three mistakes new runners make" becomes 38 seconds after
  removing ums, restarts and 0.5-second pauses, with breaths kept at phrase ends (EDT-02).
- **Evidence:** [O] (near-universal practitioner practice); [H] for any retention effect ·
  **Confidence:** Medium
- **Sources:** No source specific to jump cuts was retrieved this session; mechanism from
  [Lang et al. (2000)](https://scholars.cityu.edu.hk/en/publications/the-effects-of-edits-on-arousal-attention-and-memory-for-televisi/)
  (via search summary). See Open questions.

### EDT-09: Punch-ins (scale changes) to hide jump cuts and mark emphasis
- **What:** Alternating shot size on consecutive cuts (for example 100% then a digital crop to
  about 115–130%), or punching in on the key line.
- **How it works:** A change in shot size reads as a new point of view of the same scene, so the
  head-position jump looks motivated instead of like an error; the tighter frame signals "this
  bit matters".
- **Why it works:** Related edit with an orienting response (EDT-04) plus masking of
  discontinuity (EDT-03).
- **When to use:** Single-camera talking heads; emphasising a number, a claim or a punchline;
  reaction moments.
- **When NOT to use:** Every cut (the alternation becomes a predictable tic); low-resolution
  sources, where a large digital crop visibly softens the image; when the punch-in crops
  important gestures or on-screen objects out of frame.
- **Example:** Record in 4K (2160×3840) and deliver in 1080×1920, so a 2× punch-in still has full
  1080p detail. ([O] workflow default.)
- **Evidence:** [O] craft; [H] for retention effect · **Confidence:** Medium
- **Sources:** Mechanism: [Niederdeppe et al. (2005) citing Lang et al. (2000) on point-of-view edits within a scene](https://www.uky.edu/~ngrant/CJT780/readings/Day%2010/Niederdeppe2005.pdf),
  2005, accessed 2026-12-20 (via search summary). No craft source retrieved this session.

### EDT-10: Match cuts and cutting on action
- **What:** A *match on action* cuts during a movement so the movement continues across the cut;
  a *graphic match* joins two shots through a shared shape, colour, position or motion.
- **How it works:** Motion and shape continuity hold attention at the same screen location across
  the cut, so the change of shot is barely noticed (AToCC, EDT-03), while the content change
  (new place, new outfit, finished result) is delivered instantly.
- **Why it works:** Motion is one of the strongest attention cues; when it continues, the viewer's
  eye stays put and only the meaning changes.
- **When to use:** Transformations and before/after reveals; outfit, location or time changes;
  "process → result" cuts; loops that join the last frame to the first.
- **When NOT to use:** When the match is so clever it becomes the content and the message is lost;
  when the two shots are not framed alike (a near-match looks like a mistake).
- **Example:** A room makeover: the creator swipes a hand across the lens in the messy room; cut at
  mid-swipe to the hand completing the swipe in the finished room, same lens height and framing.
- **Evidence:** [M] for the attentional mechanism (AToCC); [O] for craft use · **Confidence:** Medium–High
- **Sources:** [Smith (2012) AToCC](https://ualresearchonline.arts.ac.uk/id/eprint/21187/),
  accessed 2026-12-20 (via search summary).

### EDT-11: J-cuts and L-cuts — let sound lead or trail the picture
- **What:** In a J-cut, the audio of the next shot starts before its picture; in an L-cut, the
  audio of the current shot continues over the next picture.
- **How it works:** Sound arrives first (J) and pulls attention toward the coming shot, or sound
  continues (L) and carries the thread across a picture change.
- **Why it works:** AToCC lists off-screen sound among the attention cues that guide viewers across
  cuts; continuous audio also stops each picture cut from feeling like a restart.
- **When to use:** Voiceover leading into B-roll; cutting from a speaker to a demonstration;
  softening a scene change; letting a reaction be heard before it is seen.
- **When NOT to use:** The first second of a hook, where a hard, synchronous audio-visual hit
  usually lands harder; lip-sync shots where an offset would make the mouth visibly mismatch.
- **Example:** The sizzle of a pan starts under the last half-second of the creator saying
  "and then you add the garlic", before the cut to the pan close-up.
- **Evidence:** [O] craft; [M] for the mechanism · **Confidence:** Medium
- **Sources:** [Smith (2012) AToCC](https://ualresearchonline.arts.ac.uk/id/eprint/21187/2/6679.pdf),
  preprint, accessed 2026-12-20 (via search summary).

### EDT-12: Transitions — default to the straight cut; a transition must carry meaning
- **What:** Preset transitions (spins, glitches, page curls, zoom blurs) versus straight cuts and
  *motivated* transitions (a whip pan that is a real camera move, an object wiping the lens,
  a dissolve to show time passing).
- **How it works:** A transition occupies screen time and adds motion. If the motion carries no
  information, it is extraneous material in the sense of the coherence principle (EDT-17).
- **Why it works:** A straight cut is the fastest way from one piece of content to the next. A
  motivated transition doubles as a match cut (EDT-10). Dissolves carry a learned meaning
  ("time has passed"), which is useful only when that meaning is intended.
- **When to use:** Straight cuts by default. Motivated transitions for changes of place or time,
  trend formats that are built on a transition, and loops.
- **When NOT to use:** Between every clip; inside fast information delivery; when a 0.5-second
  transition eats a noticeable share of a 15–20 second short; when the same preset repeats.
- **Example:** A travel short uses straight cuts inside each location and a single whip-pan
  transition between cities, timed to a music downbeat.
- **Evidence:** [O] (craft consensus); [H] that preset transitions lower retention (untested) ·
  **Confidence:** Medium
- **Sources:** Coherence principle: [Mayer, *Multimedia Learning*, Coherence principle chapter](https://www.cambridge.org/core/books/multimedia-learning/coherence-principle/4E80B70CB76E2166B76E5653EBDE7D3E),
  Cambridge University Press, accessed 2026-12-20 (via search summary).

### EDT-13: Speed changes, ramps and slow motion — and what slow motion does to judgement
- **What:** Slowing a moment (slow motion), ramping speed (fast → slow → fast around an impact),
  or compressing a process (speed-up, time-lapse).
- **How it works:** Slow motion gives the viewer more time on a moment and signals importance;
  speed-ups compress boring stretches.
- **Why it works:** Caruso, Burns and Converse (2016, *PNAS*) found that slow-motion replay made
  viewers judge an action as more intentional, because it gives a false impression that the actor
  had more time to premeditate. In a mock-jury study, slow-motion viewers were more willing to
  convict; telling viewers the real elapsed time reduced but did not remove the bias.
- **When to use:** Emphasis on a payoff (the catch, the pour, the splash); highlighting
  craftsmanship; speed-ups for processes (cleaning, building, cooking) so the viewer sees the
  whole arc.
- **When NOT to use:** In commentary on real incidents, fights, accidents or sports fouls involving
  real people, slow motion can make actions look deliberate. Use real speed, or label the slow
  motion and show real speed too. Avoid speeding up speech so much that it sounds unnatural or
  becomes hard to follow.
- **Example:** A pottery short: 8× speed-up while the bowl is thrown, ramp down to 0.5× for the
  moment the wire cuts it off the wheel, back to real speed for the creator's reaction.
- **Evidence:** [M] for the intent-perception finding (one well-powered PNAS paper with several
  studies); [O] for craft use · **Confidence:** Medium
- **Sources:** [Slow motion increased perceived intent](https://www.batten.virginia.edu/slow-motion-increased-perceived-intent),
  University of Virginia Batten School, 2016, accessed 2026-12-20 (via search summary);
  [Viewing video in slow motion makes action appear more intentional, new study finds](https://www.chicagobooth.edu/media-relations-and-communications/press-releases/viewing-video-slow-motion-makes-action-appear-more-intentional-new-study-finds),
  Chicago Booth press release, 2016, accessed 2026-12-20 (via search summary);
  [ScienceDaily release](https://sciencedaily.com/releases/2016/08/160804172359.htm), 2016-08,
  accessed 2026-12-20 (via search summary).

### EDT-14: Framing, composition and camera angle for 9:16
- **What:** Compose for a tall, small screen with UI on top of it: subject's eyes in the upper
  part of the frame but below the top UI band, essential content in the central band, close shot
  sizes, nothing important in the bottom ~35% or along the right-hand action column.
- **How it works:** Smith and Mital (2013) found that viewers' first saccades in a new scene head
  toward the screen centre, high-motion areas and people; free viewing of moving scenes produces
  strong attentional synchrony (many viewers look at the same place). On a phone, the centre is
  also the part the UI covers least.
- **Why it works:** Putting the subject where eyes go by default means no search time after a
  cut, which matters when shots last one to three seconds.
- **When to use:** Every shot. Shoot close (head-and-shoulders or tighter) for talking heads;
  fill the frame with the object in demos; use vertical-friendly compositions (stacked elements,
  top-to-bottom movement).
- **When NOT to use:** Horizontal footage letterboxed in a 9:16 frame (tiny subject, wasted space)
  except when the horizontal source is the point (e.g. a reaction to a clip, framed with the
  reactor above it). Do not centre everything rigidly: a subject placed slightly left also keeps
  clear of the right-hand buttons.
- **Camera angle:** Eye-level reads as conversation; low and high angles carry conventional
  connotations (power, vulnerability) that are craft lore with mixed or unretrieved evidence.
  A second angle of the same moment is a cheap related cut (EDT-04).
- **Example:** Phone on a tripod at eye height, creator framed from mid-chest, eyes around
  30–35% from the top of the frame, hands and props entering in the middle band. ([O] numbers.)
- **Evidence:** [M] for centre/people/motion gaze bias (eye-tracking studies; not on phones);
  [O] for 9:16 composition rules · **Confidence:** Medium
- **Sources:** [Smith, T. J. & Mital, P. K. (2013) Attentional synchrony and the influence of viewing task on gaze behavior in static and dynamic scenes, *Journal of Vision* 13(8)](https://ualresearchonline.arts.ac.uk/id/eprint/21177/),
  UAL Research Online, 2013, accessed 2026-12-20 (via search summary). Safe zones: EDT-18 to EDT-21.

### EDT-15: B-roll placement — show the thing at the moment it is said
- **What:** Insert shots (B-roll, screenshots, product shots) that illustrate the words being
  spoken, placed on the keyword rather than after it, and relevant rather than decorative.
- **How it works:** Mayer's multimedia principles hold that people learn better from words plus
  pictures than words alone, and when corresponding words and pictures are presented at the same
  time (temporal contiguity). Decorative "vibe" footage that does not match the words is
  extraneous (EDT-17) and, if it changes scene, an unrelated cut (EDT-05).
- **Why it works:** Seeing and hearing the same thing at once lets the viewer build one mental
  model instead of holding the words in memory until the picture arrives.
- **When to use:** Every time narration names something concrete: an object, place, number,
  screen, person, result.
- **When NOT to use:** When the speaker's face carries the emotion or credibility of the line
  (stay on the face); when B-roll is generic stock that contradicts or only loosely matches the
  words; when B-roll covers a caption or the UI-safe area is too small to show both.
- **Example:** "Most people store bread in the fridge — that's what makes it stale" — cut to the
  fridge on "fridge", to a hard slice on "stale", back to the face for the fix.
- **Evidence:** [S] in instructional contexts (Mayer's principles rest on many experiments; the
  temporal-contiguity detail is from the principles summary, not re-read this session);
  [H] for entertainment shorts · **Confidence:** Medium
- **Sources:** [Mayer, R. E., Research-based principles for designing multimedia instruction](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf),
  hosted by University of New Hampshire, n.d., accessed 2026-12-20 (via search summary).
- **MoneyPrinter note:** the pipeline searches one set of stock terms per script; matching each
  clip to the sentence it plays under (and cutting on the keyword) is the cheapest quality gain.
  See [retention](./retention.md).

### EDT-16: Motion graphics, screen recordings and signalling
- **What:** Arrows, circles, highlights, zooms, labels and progress markers that point the viewer
  at the essential part of the frame; zoomed and cropped screen recordings.
- **How it works:** Mayer's signalling principle: people learn better when cues highlight the
  organisation of the essential material. Schneider et al. (2018) meta-analysed signalling (one
  summary reports 103 studies, about 12,000 participants, moderate gains for retention and smaller
  gains for transfer, larger for complex or fast-paced material such as animation and video;
  figures from a secondary summary). A 2020 meta-analysis notes mixed findings and moderators.
- **Why it works:** A cue removes search time; on a phone, unguided viewers may never find a
  small detail in a busy screen recording.
- **When to use:** Tutorials, software demos, data and charts, "spot the difference" content,
  any frame with more than one candidate focus.
- **When NOT to use:** Decorative motion graphics that point at nothing; cues on every element
  (if everything is highlighted, nothing is); full-width desktop screen recordings shrunk to
  phone width (unreadable text). Crop to the active region instead.
- **Example:** A spreadsheet tip: crop the recording to the 6 cells that matter, scale until the
  text is caption-sized, add one highlight box on the formula bar as it is typed, and remove the
  box when the result appears.
- **Evidence:** [S] for signalling in learning (meta-analysis) · **Confidence:** Medium–High for
  educational shorts, Medium otherwise
- **Sources:** [A meta-analysis of signaling principle in multimedia learning environments](https://link.springer.com/article/10.1007/s10339-020-01002-5),
  *Cognitive Processing*, Springer, 2020, accessed 2026-12-20 (via search summary);
  [Signalling](https://inspire.acu.edu.au/articles/signalling), Australian Catholic University
  Inspire, n.d., accessed 2026-12-20 (via search summary; source of the Schneider et al. 2018
  figures);
  [Cambridge Handbook of Multimedia Learning: Principles for reducing extraneous processing](https://cambridge.org/core/books/cambridge-handbook-of-multimedia-learning/principles-for-reducing-extraneous-processing-in-multimedia-learning/F29A19FCD34C542806F736E0661C05F5),
  Cambridge University Press, accessed 2026-12-20 (via search summary).

### EDT-17: Visual effects and seductive details — when effects reduce comprehension
- **What:** Mayer's coherence principle: people learn better when extraneous words, pictures,
  sounds and music are excluded. "Seductive details" are interesting but irrelevant additions.
- **How it works:** Extraneous material competes for limited working memory and can draw
  attention away from the main message or prime the wrong frame for organising it.
- **Why it works / evidence:** Sundararajan and Adesope (2020) meta-analysed 58 studies with more
  than 7,500 students: learners given seductive details scored lower. Limits: most sessions
  lasted 6–12 minutes, outcomes were cognitive only, and possible emotional benefits were not
  examined. A meta-analysis of Mayer's research corpus lists removing seductive detail among the
  largest effects (record dated 2026-11; verify publication status).
- **When to use (the principle):** Strip effects that do not carry meaning: random shakes,
  glitches, emoji rain, sound-effect spam, zooms with no target. Especially in educational,
  tutorial and news shorts.
- **When NOT to use (the principle):** Entertainment and trend content where the effect *is* the
  content, or where arousal and fun are the goal; there is no short-form test showing that
  effects lower watch time. Record as (contested) for engagement.
- **Example:** A "how compound interest works" short drops the screen-shake on every number and
  the confetti burst after each line, and instead animates the one curve that explains the idea.
- **Evidence:** [S] for learning outcomes (meta-analyses); [H] for retention and engagement
  (contested) · **Confidence:** Medium
- **Sources:** [Seductive details inhibit learning](https://news.wsu.edu/press-release/2020/03/19/seductive-details-inhibit-learning),
  Washington State University News, 2020-03-19, accessed 2026-12-20 (via search summary; reports
  Sundararajan & Adesope 2020, *Educational Psychology Review*);
  [ScienceDaily release](https://sciencedaily.com/releases/2020/03/200319103223.htm), 2020-03,
  accessed 2026-12-20 (via search summary);
  [Meta-analysis of Mayer's multimedia research corpus](https://par.nsf.gov/biblio/10637927), NSF
  Public Access Repository, dated 2026-11, accessed 2026-12-20 (via search summary);
  [Mayer, Coherence principle chapter](https://www.cambridge.org/core/books/multimedia-learning/coherence-principle/4E80B70CB76E2166B76E5653EBDE7D3E),
  Cambridge University Press, accessed 2026-12-20 (via search summary).

---

## 3. Platform safe zones and UI overlays

Only two platforms were found to publish their own safe-zone guidance, and both only for ads.
Everything else is third-party templates, which disagree. Platform-specific detail belongs in
[tiktok](./tiktok.md), [youtube-shorts](./youtube-shorts.md), [instagram-reels](./instagram-reels.md),
[facebook-reels](./facebook-reels.md) and [snapchat-spotlight](./snapchat-spotlight.md).

### EDT-18: TikTok — official safe-zone files exist for ads; organic numbers are third-party
- **What:** TikTok's ads help centre (TopView specifications) says safe-zone specs are provided as
  a downloadable zip and differ between the first-3-second stage and the feed stage, and between
  left-to-right and right-to-left languages. One guide says the official files have separate
  versions for In-Feed, In-Feed with anchor, TopView and interactive add-ons, and that longer
  captions shrink the safe zone.
- **How it works:** The overlaid UI (account name, caption, sound label, like/comment/share column,
  progress bar, ad CTA or anchor) covers the bottom and right of the frame; how much depends on
  caption length, ad format and language direction.
- **Why it matters:** Anything under the UI is effectively invisible, and text under the caption
  overlay becomes unreadable clutter.
- **Third-party numbers (1080×1920), not official, and they disagree:** one widely shared guide
  gives 240 px top, 660 px bottom, 120 px each side, with the right margin widening to 300 px from
  840 px down (the action column); ads with an anchor and four-line caption reserve 252 px top and
  1014 px bottom. Other templates give values from 108 px to 252 px top and 320 px to 1014 px
  bottom.
- **When to use:** Use the official zip for paid ads; use the conservative core box (EDT-21) for
  organic content.
- **When NOT to use:** Do not treat any single pixel template as "the TikTok safe zone"; it
  changes with caption length and format.
- **Example:** A list video puts its numbered items in the left two-thirds of the frame, between
  roughly 15% and 60% of the height, so neither the action column nor a long caption covers them.
- **Evidence:** [V] that official ad safe-zone files exist and vary by stage/language (dated
  2026-12); [O] for all pixel values (third-party, contested) · **Confidence:** Medium
- **Sources:** [TopView ad specifications](https://ads.tiktok.com/help/article/tiktok-reservation-topview?lang=en),
  TikTok Business Help Center, n.d., accessed 2026-12-20 (via search summary; page fetch blocked);
  [TikTok ad sizes and specs for 2026 (with measured safe zones)](https://www.manypixels.co/blog/social-media-design/tiktok-ad-specs),
  ManyPixels, 2026, accessed 2026-12-20 (via search summary; third-party);
  [TikTok ad specs and safe zone: the ultimate guide](https://emplifi.io/resources/blog/tiktok-ad-specs),
  Emplifi, n.d., accessed 2026-12-20 (via search summary; third-party);
  [TikTok safe zones](https://zeely.ai/blog/tiktok-safe-zones/), Zeely, n.d., accessed 2026-12-20
  (via search summary; third-party).

### EDT-19: Instagram and Facebook Reels — 14% top, 35% bottom, 6% sides (ads), attributed to Meta
- **What:** Many guides attribute to Meta's Ads Guide a Reels-ad safe zone that keeps about 14% of
  the height clear at the top, 35% at the bottom and 6% on each side (about 270 px, 670 px and 65 px
  on 1080×1920). One guide says Meta's Business Help Centre states the rule in words without
  printing the percentages, that the figures came from the Ads Guide as read in October 2026, and
  that those pages have since moved. Another reports a bottom 40% recommendation when disclaimers
  are used; some list the bottom as 20–35%.
- **How it works:** Reels UI places the account name, caption, audio label and CTA at the bottom and
  the action buttons on the right; Stories ads use a smaller bottom margin.
- **When to use:** Meta Reels ads: apply 14/35/6 as a working rule and check in Ads Manager preview.
  Organic Reels: no official figure; the same margins are a sensible default.
- **When NOT to use:** Do not apply Stories margins to Reels; do not assume organic and ad UI are
  identical.
- **Example:** A Reels ad keeps the product, price and offer text between 270 px and 1250 px from the
  top, and nothing important within 65 px of the side edges.
- **Evidence:** [O] (third-party sources citing Meta; official page not reached; contested on the
  bottom margin) (dated 2026-10) · **Confidence:** Medium
- **Sources:** [Meta Ads safe zones: a guide to the 2026 unified creative updates](https://billo.app/blog/meta-ads-safe-zones),
  Billo, 2026, accessed 2026-12-20 (via search summary; third-party);
  [Meta safe zones](https://blog.adnabu.com/meta-ads/meta-safe-zones/), AdNabu, n.d., accessed
  2026-12-20 (via search summary; third-party);
  [Safe zone templates for TikTok, YouTube Shorts, and Instagram and Facebook Reels](https://strikesocial.com/blog/maximize-ad-visibility-and-cut-through-the-noise-with-safe-zone-guides),
  Strike Social, n.d., accessed 2026-12-20 (via search summary; third-party).

### EDT-20: YouTube Shorts and Snapchat Spotlight — no official organic safe zone found
- **What:** No Google/YouTube help page defining an organic Shorts safe zone was found. Google
  publishes a "Universal Video Ad Safe Zones" PDF for ad overlays (area free of ad overlays, CTA,
  buttons and other UI). Third-party Shorts templates disagree: one gives an 840 × 960 px area
  starting 288 px from the top and 48 px from the left of 1080×1920; others describe a centred 4:5
  area or a 900 × 1400 "universal" zone. For Snapchat Spotlight, third-party sources say the
  creator name sits at the top and action buttons at the right and bottom; an ads guide suggests
  keeping the top and bottom 150 px clear, and another says Snapchat does not publish one numeric
  safe zone for all ad types.
- **How it works:** Shorts overlays the channel name, title, subscribe button and sound label at the
  bottom and the action column on the right; Spotlight overlays the creator name at the top and
  actions at the right/bottom.
- **Update (re-checked 2026-12-20): still no official numeric organic safe zone for either
  platform.** What *is* official:
  - **YouTube:** the Help page "Enhance your Shorts" covers adding text and stickers in the Shorts
    editor; a search summary of it says the editor shows indicator icons when an overlay is placed
    where viewer UI such as the like button may appear. That is an in-app warning, not a published
    pixel spec. Google's universal safe-zone PDF remains ads-only.
  - **Snapchat Spotlight:** Snap's creator site (Spotlight 101, How to Submit) says Spotlight
    videos must be vertical, have sound and fill the full frame (no letterboxing), and can be up to
    60 seconds; still images, horizontal, blurry and text-only Snaps do not appear; videos
    watermarked by other apps are filtered out; submissions are reviewed by moderators. No caption
    or text placement guidance was found there.
  - **Snap ads (not organic):** Snap's own spec page was not returned. Third-party ad guides report
    150 px top and 330 px bottom clear for Single Image/Video ads, about 450 px bottom for Collection
    ads, 175/269 px for Story ad tiles, and a Safe Zone toggle in Ads Manager; one guide says it
    checked these against Snap's ad specifications on 2026-10-03. A vendor guide suggests keeping
    Spotlight captions out of the top 20% and bottom 25%. All of these sit inside the EDT-21 core
    box (288 px top, 672 px bottom), so the core box stays the conservative choice.
- **When to use:** Use the cross-platform core box (EDT-21); preview on a real phone. In the
  YouTube Shorts editor, treat the overlap icon as a warning to move text. For Spotlight, export
  full-frame vertical with sound and without another app's watermark.
- **When NOT to use:** Do not quote any of these numbers as YouTube or Snapchat specs.
- **Example:** A Shorts explainer keeps its on-screen equation between 300 px and 1240 px from the
  top and at least 200 px from the right edge.
- **Evidence:** [O] (third-party templates only; Google ad PDF is official but for ads); [V]
  (dated 2026-12) for Snap's Spotlight format rules and the existence of YouTube's editor overlap
  indicator · **Confidence:** Low–Medium
- **Sources:** [Universal video ad safe zones (YouTube)](https://services.google.com/fh/files/misc/universalsafezones-youtube.pdf),
  Google, n.d., accessed 2026-12-20 (via search summary; fetch blocked);
  [YouTube Shorts safe zone](https://www.revid.ai/youtube-shorts-safe-zone), Revid, n.d., accessed
  2026-12-20 (via search summary; third-party);
  [YouTube Shorts safe zones](https://www.kapwing.com/video-editor/youtube-shorts/safe-zone),
  Kapwing, n.d., accessed 2026-12-20 (via search summary; third-party);
  [Snapchat Spotlight sizes](https://moda.app/resources/sizes/snapchat-spotlight), Moda, n.d.,
  accessed 2026-12-20 (via search summary; third-party);
  [Snapchat ad specifications](https://strikesocial.com/blog/snapchat-ad-specifications), Strike
  Social, n.d., accessed 2026-12-20 (via search summary; third-party);
  [Enhance your Shorts](https://support.google.com/youtube/answer/16215842), YouTube Help, n.d.,
  accessed 2026-12-20 (via search summary);
  [Spotlight 101](https://creators.snap.com/learn-shine-in-the-spotlight-spotlight-101) and
  [How to submit to Spotlight](https://creators.snap.com/learn-shine-in-the-spotlight-how-to-submit-to-spotlight),
  Snap creators site (official), n.d., accessed 2026-12-20 (via search summary);
  [Snapchat resources](https://admiral.media/resources/snapchat/?format=markdown), Admiral Media,
  n.d., accessed 2026-12-20 (via search summary; third-party, says checked against Snap specs
  2026-10-03); [Snapchat ad specs](https://dribbble.com/resources/guides/snapchat-ad-specs),
  Dribbble, n.d., accessed 2026-12-20 (via search summary; third-party);
  [Snapchat Spotlight caption best practices](https://www.opus.pro/blog/snapchat-spotlight-caption),
  Opus (vendor), 2026, accessed 2026-12-20 (via search summary).

### EDT-21: A cross-platform "core box" for anything that must be seen
- **What:** Taking the most restrictive edge from each template above gives a conservative area on
  a 1080×1920 frame: **top 288 px (15%), bottom 672 px (35%), left 120 px (11%), right 192 px
  (18%) above y = 840 and 300 px (28%) below y = 840.** That is a box from x 120–888, y 288–1248
  (768 × 960 px) with the lower-right corner (x > 780, y > 840) cut out.
- **How it works:** Edges: top from the third-party Shorts template (288), bottom from Meta's 35%
  and the Shorts template (672), left from TikTok (120), right from the Shorts template (192) and
  TikTok's action column below 840 (300).
- **Why it works:** A single master can then be posted to all five platforms without essential
  content falling under UI.
- **When to use:** Hook text, captions, faces' eyes, product, numbers, CTA text.
- **When NOT to use:** Backgrounds and atmosphere can fill the full frame. TikTok ads with anchors
  or long captions need more bottom room (keep essentials above about y = 900).
- **Example:** Captions sit as a two-line block between y ≈ 1000 and 1240, within x 120–780.
- **Evidence:** [H] (derived from [O] third-party templates) · **Confidence:** Medium
- **Sources:** Derived from EDT-18 to EDT-20.

---

## 4. Audio

### EDT-22: Voice quality changes how credible the content seems
- **What:** Newman and Schwarz (2018, *Science Communication* 40(2), 246–257) played identical
  conference talks and radio interviews in high or low audio quality. Listeners judged the research
  and the researcher less favourably when audio quality was low, in both experiments.
- **How it works:** Processing fluency: when something is harder to process, people trust it less
  and attribute the difficulty to the content or the speaker.
- **Why it matters:** In short-form, the voice is often the main carrier of information. Echo,
  hiss, clipping and distant mics make the creator seem less credible even if the words are right.
- **When to use:** Always: record close to the mic, in a soft-furnished room, with consistent
  distance; remove hum and broadband noise lightly; high-pass rumble; compress so quiet words
  stay audible on phone speakers; check intelligibility on a phone at low volume.
- **When NOT to use:** Do not over-process (heavy noise reduction makes voices watery and
  robotic, which is its own fluency cost). Deliberately raw audio can suit "unpolished, authentic"
  formats as long as speech stays clear.
- **Example:** The same 30-second tip recorded on a laptop mic across the room vs a phone held
  30 cm away in a carpeted room: the second needs no processing beyond a high-pass and light
  compression.
- **Evidence:** [M] (two experiments in one paper; context is science talks) · **Confidence:**
  Medium
- **Sources:** [Good sound, good research: how audio quality influences perceptions of the research and researcher](https://openresearch-repository.anu.edu.au/items/67350c38-062b-4837-84c9-81419829d59d),
  ANU Open Research, 2018, accessed 2026-12-20 (via search summary);
  [Audio quality influences whether you believe what you hear](https://dornsife.usc.edu/news/stories/norbert-schwarz-research-links-sound-quality-belief/),
  USC Dornsife, n.d., accessed 2026-12-20 (via search summary).

### EDT-23: Music and sound under speech — coherence, ducking and balance
- **What:** Moreno and Mayer (2000, "A coherence effect in multimedia learning", *Journal of
  Educational Psychology* 92, 117–125) added background music, sounds, both or neither to a
  narrated lesson. Groups with music generally did worse; music plus sounds did worse than neither
  on retention and transfer; sounds alone hurt only in experiment 2. The authors favoured
  coherence theory (auditory additions overload auditory working memory) over arousal theory.
- **How it works:** Speech and music compete for the same auditory channel. Ducking (lowering the
  music automatically or manually while someone speaks) and EQ separation reduce the competition.
- **Why it matters:** Viewers can't rewind a feed easily; a missed word is a lost idea.
- **When to use:** Duck music under every spoken line; prefer instrumental beds under speech; let
  music rise only in gaps and at the payoff; carve a little space for the voice in the music's
  midrange.
- **When NOT to use:** Do not remove music from formats where it is the content (trend audio,
  dance, montage, lip-sync) or where emotion matters more than recall. The coherence finding is
  from instructional lessons; for entertainment it is (contested).
- **Example:** Voice sits clearly on top; under speech the bed is barely noticed, and in the
  1.5-second pause before the reveal it swells, then drops back as the speaker resumes.
- **Evidence:** [M] (one paper, two experiments, part of a replicated principle in learning
  contexts) · **Confidence:** Medium for informational shorts, Low for entertainment
- **Sources:** [Moreno, R. & Mayer, R. E. (2000) A coherence effect in multimedia learning (PDF)](https://tecfa.unige.ch/tecfa/teaching/methodo/Moreno_Mayer00.pdf),
  hosted by University of Geneva TECFA, 2000, accessed 2026-12-20 (via search summary);
  [Mayer, Coherence principle chapter](https://www.cambridge.org/core/books/multimedia-learning/coherence-principle/4E80B70CB76E2166B76E5653EBDE7D3E),
  Cambridge University Press, accessed 2026-12-20 (via search summary).

### EDT-24: Music tempo drives arousal; mode drives mood
- **What:** Husain, Thompson and Schellenberg (2002, *Music Perception* 20(2), 151–171) edited one
  Mozart sonata into four versions varying tempo and mode. Tempo changes affected arousal but not
  mood; mode changes (major/minor) affected mood but not arousal.
- **How it works:** Faster music raises arousal (energy, alertness); major mode leans positive and
  minor leans negative in Western listeners. The two can be set independently.
- **Why it matters:** Music choice is a lever for the emotion of the edit (Murch's top criterion,
  EDT-01): set energy with tempo and colour with mode.
- **When to use:** Fast and major for upbeat reveals and hype; slow and minor for reflective or
  sad stories; fast and minor for tension and suspense; slow and major for calm and warmth.
- **When NOT to use:** Do not mismatch music and content for "energy" (a fast happy track under a
  sad story reads as tone-deaf). Mode effects are culturally learned and the study used one
  classical piece with Western listeners; a later study found that liked music helped more than
  disliked music regardless of tempo, so taste matters too.
- **Example:** A "my first year running a café" story uses a slow minor piano bed for the hard
  months, then a key change to major and a faster tempo when the turnaround starts.
- **Evidence:** [M] (single experiment, widely cited, consistent with later work) · **Confidence:**
  Medium
- **Sources:** [Husain, G., Thompson, W. F., & Schellenberg, E. G. (2002) Effects of musical tempo and mode on arousal, mood, and spatial abilities (PDF)](https://sites.utm.utoronto.ca/sites/sites.utm.utoronto.ca.glenn_website/files/download/Husain.pdf),
  University of Toronto Mississauga, 2002, accessed 2026-12-20 (via search summary);
  [Bond University record](https://research.bond.edu.au/en/publications/effects-of-musical-tempo-and-mode-on-arousal-mood-and-spatial-abi/),
  accessed 2026-12-20 (via search summary);
  [2012 *Current Psychology* follow-up](https://link.springer.com/doi/10.1007/s12144-012-9141-6),
  Springer, 2012, accessed 2026-12-20 (via search summary).

### EDT-25: Sound effects and synchronisation — a synced sound makes a visual event pop
- **What:** Van der Burg, Olivers, Bronkhorst and Theeuwes (2008) found that a short tone
  synchronised with a target's colour change dramatically sped up visual search ("pip and pop"),
  even though the tone carried no information about where the target was. Later work describes
  the effect as largely automatic and dependent on the sound and visual change being both
  synchronised and transient. AToCC lists sound as one of the cues that steer attention across cuts.
- **How it works:** A transient sound that coincides with a visual change binds with it and makes
  the visual change more salient.
- **Why it matters:** A whoosh, click or hit exactly on a text pop-in, a cut or a reveal helps the
  viewer's eye catch it, which matters on a busy phone screen.
- **When to use:** On the frame of a text pop-in, a key cut, a reveal, a counter ticking, a
  highlight appearing.
- **When NOT to use:** Out of sync (a sound a few frames off loses the binding and reads as
  sloppy); on every event (constant SFX become noise and violate coherence, EDT-17); under key
  spoken words.
- **Example:** Each of three list items appears with a soft click on its first frame; the final
  surprising number lands with a low hit and a half-second of reduced music.
- **Evidence:** [M] (lab visual-search finding, replicated by follow-ups; application to video is
  [H]) · **Confidence:** Medium
- **Sources:** [Pip-and-pop follow-up and review literature](https://pmc.ncbi.nlm.nih.gov/articles/PMC3393717),
  PubMed Central, accessed 2026-12-20 (via search summary; describes Van der Burg et al. 2008,
  *Journal of Experimental Psychology: Human Perception and Performance* 34, 1053–1065);
  [Smith (2012) AToCC](https://ualresearchonline.arts.ac.uk/id/eprint/21187/), accessed 2026-12-20
  (via search summary).

### EDT-26: Silence and audio transitions as pattern interrupts
- **What:** Dropping music to silence (or to room tone) before a key line or reveal; abrupt audio
  stops; risers into a payoff; audio crossfades between sections.
- **How it works:** LC4MP treats structural changes in a message, including audio changes, as
  orienting cues; a sudden change in the sound bed is a change the brain checks. Silence also
  removes competition for the next words (EDT-23).
- **Why it works:** Contrast: after continuous sound, absence is noticeable.
- **When to use:** One to three times per video at the moments that matter most: before the twist,
  the number, the punchline.
- **When NOT to use:** Too often (the device stops working); in the first second (silence can read
  as a broken video before the viewer has a reason to stay); full digital silence on platforms
  where viewers may think audio failed — room tone is safer.
- **Example:** Music plays under the setup; at "and the result was...", the bed cuts to room tone
  for about half a second before the answer.
- **Evidence:** [O] craft; [H] for the orienting mechanism applied to silence (not tested directly) ·
  **Confidence:** Low–Medium
- **Sources:** [LC4MP](https://www.wikipedia.org/wiki/LC4MP), Wikipedia, n.d., accessed 2026-12-20
  (via search summary; tertiary). No source on silence in short-form retrieved.

### EDT-27: Loudness standards — what is actually documented
- **What:** Broadcast and streaming loudness is measured in LUFS (ITU-R BS.1770). Documented
  recommendations:
  - **EBU R 128 (broadcast):** programme loudness normalised to −23.0 LUFS; true peak must not
    exceed −1 dBTP in production; Loudness Range should be measured but the EBU notes it is not a
    useful measure for short-form content. A supplement (R 128 s2) covers streaming.
  - **AES TD1008 (internet streaming and on-demand distribution, now published as AES77-2023
    per an AES listing):** a vendor guide reports −18 LUFS for speech and −16 LUFS for music, both
    with a −1 dBTP true-peak ceiling. The older AES TD1004 (2015) recommended a range of −20 to
    −16 LUFS. These are recommendations for distributors, not platform behaviour.
- **How it works:** A platform that normalises measures each upload's integrated loudness and turns
  it down (and possibly up) toward its reference.
- **When to use:** Measure every final mix with an integrated-LUFS and true-peak meter; keep true
  peak at or below −1 dBTP to survive lossy re-encoding.
- **When NOT to use:** Do not master shorts to −23 LUFS (broadcast target); on platforms that only
  turn loud videos down, a quiet master stays quiet (EDT-28).
- **Evidence:** [V] for EBU R 128 values (official EBU document); [O] for AES values (read via
  vendor and trade summaries) · **Confidence:** High (EBU), Medium (AES figures)
- **Sources:** [EBU R 128 (2014)](https://tech.ebu.ch/docs/r/r128-2014.pdf), European Broadcasting
  Union, 2014, accessed 2026-12-20 (via search summary);
  [EBU loudness](https://tech.ebu.ch/loudness), EBU, n.d., accessed 2026-12-20 (via search summary);
  [EBU R 128 s2 (streaming)](https://knowledgehub.ebu.ch/files/live/sites/tech/files/shared/r/r128s2v2_0.pdf),
  EBU, accessed 2026-12-20 (via search summary);
  [AES TD1008 explained](https://productionadvice.co.uk/td1008/), Production Advice, n.d., accessed
  2026-12-20 (via search summary);
  [LUFS targets per platform 2026](https://www.forasoft.com/learn/audio-for-video/articles-audio/lufs-targets-per-platform-2026),
  Fora Soft, 2026, accessed 2026-12-20 (via search summary; vendor);
  [AES makes streaming loudness recommendations](https://www.mixonline.com/sfp/aes-makes-streaming-loudness-recommendations),
  Mix, n.d., accessed 2026-12-20 (via search listing).

### EDT-28: Platform loudness normalisation — mostly undocumented
- **What:**
  - **YouTube:** no official page stating a LUFS target was found. YouTube's "Stats for nerds"
    overlay shows "Content loudness": a positive value means the video is louder than YouTube's
    reference and is turned down by that amount; a negative value means it is quieter and is *not*
    turned up. The −14 LUFS reference is widely cited and was reported in 2019 by a metering
    vendor as a change of reference; it is measured, not published.
  - **TikTok and Instagram/Facebook Reels:** no published loudness spec found. Third-party guides
    contradict each other: some say TikTok and Reels normalise to about −14 LUFS; others say TikTok
    in-feed playback is not normalised and that Reels is.
  - **Snapchat:** nothing found.
- **Update (re-checked 2026-12-20): still no official LUFS target for TikTok, Instagram/Facebook
  Reels, YouTube Shorts or Snapchat.** What *is* officially documented:
  - **YouTube — "Stable volume" (official Help):** a viewer-side playback feature, on by default,
    that continuously adjusts volume to reduce the difference between quiet and loud parts. It is
    not available for every video, does not affect music (it is off for YouTube Music and official
    music videos), and switches off when "voice boost" is on. Viewers can toggle it in player
    settings. A related Help page on video and audio enhancements says channel-level enhancement
    settings are managed in YouTube Studio on a computer and do not affect ads or already-uploaded
    videos. No loudness number is given. This is separate from the static turn-down shown as
    "Content loudness" in Stats for nerds (above).
  - **Meta (official engineering blog, 2023-04-11):** Meta said uploads arrive at every loudness
    from near-silence to full scale and that listeners found some clips too loud or too quiet; it
    adopted the xHE-AAC codec, whose loudness metadata lets playback manage levels. 2023 trade
    coverage reported this as more consistent volume between Reels and Stories. No LUFS target is
    published.
  - **TikTok:** no official statement found. Third-party figures conflict (−14, −16, or −10 to −12
    LUFS; one guide says TikTok "adopted −14 in 2018" with no source) — treat all as unverified.
- **How it works:** Where normalisation exists, it equalises perceived loudness between videos, so
  pushing a mix louder than the reference gains nothing on that platform and costs dynamics.
  Dynamic levelling such as YouTube's Stable volume goes further: it can also shrink the gap
  between quiet and loud moments *inside* a video for viewers who have it on [H, from the Help
  description].
- **When to use:** A final mix around −14 LUFS integrated, true peak ≤ −1 dBTP, is a defensible
  single master: it is at or near the measured YouTube reference (so not turned up or down much)
  and loud enough on platforms that may not normalise.
- **When NOT to use:** Do not claim −14 LUFS is an official spec for any of these platforms; test
  by uploading the same clip at several loudness levels and measuring playback (see Open questions).
  Do not rely on a whisper-quiet passage or a very loud hit for effect on YouTube: Stable volume may
  level it for many viewers — make contrast with silence, timing and content rather than level
  alone (EDT-26).
- **Evidence:** [M] for YouTube static normalisation (third-party measurement via YouTube's own
  readout); [V] (dated 2026-12) for the existence and behaviour of YouTube Stable volume; [V]
  (dated 2023-04) for Meta's loudness-metadata playback statement; [O] (contested) for every LUFS
  figure attributed to TikTok and Reels · **Confidence:** Medium (YouTube), Low (others)
- **Sources:** [Are you confused about exactly what YouTube's playback volume normalization is doing?](https://productionadvice.co.uk/stats-for-nerds/),
  Production Advice, n.d., accessed 2026-12-20 (via search summary);
  [YouTube changes loudness reference to −14 LUFS](https://www.meterplugs.com/blog/2019/09/18/youtube-changes-loudness-reference-to-14-lufs.html),
  MeterPlugs, 2019-09-18, accessed 2026-12-20 (via search summary; vendor measurement);
  [TikTok and Reels loudness: the −14 LUFS target explained](https://mixingandmastering.ai/blog/lufs-for-tiktok-and-reels),
  mixingandmastering.ai, n.d., accessed 2026-12-20 (via search summary; vendor; claims normalisation);
  [Loudness for Shorts](https://mrvocal.com/posts/loudness-for-shorts), Mr. Vocal, n.d., accessed
  2026-12-20 (via search summary; vendor);
  [Social media audio loudness](https://www.criticallisteninglab.com/en/learn/loudness/social-media),
  Critical Listening Lab, n.d., accessed 2026-12-20 (via search summary);
  [Control video volume on your device](https://support.google.com/youtube/answer/14106294),
  YouTube Help, n.d., accessed 2026-12-20 (via search summary);
  [Video & audio quality enhancements](https://support.google.com/youtube/answer/16619284),
  YouTube Help, n.d., accessed 2026-12-20 (via search summary);
  [YouTube is testing a new Stable Volume feature](https://techcrunch.com/2023/07/17/youtube-is-testing-a-new-stable-volume-feature-across-its-mobile-apps/),
  TechCrunch, 2023-07-17, accessed 2026-12-20 (via search summary);
  [High quality audio: xHE-AAC codec at Meta](https://engineering.fb.com/2023/04/11/video-engineering/high-quality-audio-xhe-aac-codec-meta/),
  Engineering at Meta (official), 2023-04-11, accessed 2026-12-20 (via search summary);
  [Meta updates audio encoding for Reels and Stories](https://www.socialmediatoday.com/news/meta-updates-audio-encoding-for-reels-and-stories-to-provide-more-volume-co/647414),
  Social Media Today, 2023, accessed 2026-12-20 (via search summary);
  [Meta adds consistent volume controls between Reels and Stories](https://www.hypebot.com/meta-adds-consistent-volume-controls-between-reels-and-stories/),
  Hypebot, 2023-05, accessed 2026-12-20 (via search summary);
  [Audio normalization: LUFS targets by platform](https://openclip.app/learn/audio-normalization),
  OpenClip (vendor; example of conflicting TikTok figures), n.d., accessed 2026-12-20 (via search
  summary).

---

## 5. Text and captions

### EDT-29: Caption reading speed — broadcast limits
- **What:**
  - **Netflix (official Timed Text Style Guide):** a subtitle event lasts at least 5/6 of a second
    and at most 7 seconds; reading-speed limits are set per language. Other-language guides set
    adult limits of about 17 characters per second (cps) and children's of 13 cps (e.g.
    Portuguese: 200 wpm / 17 cps adult, 160 wpm / 13 cps children). For English, a third-party
    blog reports 20 cps adult and 17 cps children; the official English page was reached only for
    its introduction (which says to favour text reduction, deletion and condensing when editing
    for reading speed), so the English figure is not verified here.
  - **BBC:** secondary summaries report 160–180 words per minute (0.33–0.375 seconds per word) and
    a minimum display of about 0.3 s per word; one source says the 160–180 wpm range may originate
    with Ofcom.
- **How it works:** Viewers must read the text and still look at the picture. At 160–180 wpm,
  with English words averaging roughly 5–6 characters including the space, BBC pacing is about
  15–17 cps — slower than the reported Netflix English adult limit of 20 cps. ([H] conversion.)
- **Why it matters:** Verbatim captions of a fast short-form narrator can exceed these limits;
  when that happens, viewers either miss the picture or the words.
- **When to use:** Check each caption: characters ÷ seconds on screen ≤ 17 cps as a conservative
  default, ≤ 20 cps hard ceiling for adult English; never shorter than 5/6 s per phrase-caption.
- **When NOT to use:** Word-by-word captions synced to speech follow speech rate by design; apply
  the limits to the *phrase* the viewer must read, not each word. Children's content: use the lower
  limits.
- **Example:** "Most people get this completely wrong" (38 characters) needs at least about 2.2 s
  on screen at 17 cps. If the speaker says it in 1.4 s, hold the caption longer or shorten it to
  "Most people get this wrong".
- **Evidence:** [V] for Netflix duration rules and non-English limits (official guide, via search
  summary); [O] for the English 20 cps figure (third-party) and BBC figures (secondary summaries) ·
  **Confidence:** Medium
- **Sources:** [Timed Text Style Guide: General Requirements](https://backlothelp.netflix.com/hc/en-us/articles/215758617),
  Netflix Partner Help Center, n.d., accessed 2026-12-20 (via search summary);
  [Portuguese Timed Text Style Guide](https://backlothelp.netflix.com/hc/en-us/articles/216787938-Portuguese-Timed-Text-Style-Guide),
  Netflix, n.d., accessed 2026-12-20 (via search summary);
  [Subtitle reading speed characters per second statistics 2026](https://voxbooster.com/blog/subtitle-reading-speed-characters-per-second-statistics-2026),
  Voxbooster, 2026, accessed 2026-12-20 (via search summary; third-party; source of English
  20/17 cps);
  [BBC subtitling guidelines summary](https://clevercast.com/bbc-subtitling-guidelines),
  Clevercast, n.d., accessed 2026-12-20 (via search summary; secondary);
  [Subtitle reading speed: CPS, WPM and the limits that matter](https://subtitle-toolset.pages.dev/guides/subtitle-reading-speed/),
  n.d., accessed 2026-12-20 (via search summary; secondary).

### EDT-30: Line length, number of lines and where to break
- **What:** Netflix limits most Latin-alphabet languages to 42 characters per line. BBC guidance is
  reported as using a share of screen width (no segment wider than 68% of a 16:9 frame) rather
  than a fixed character count, with two lines as the normal maximum. Eye-tracking research by
  Gerber-Morón and Szarkowska found viewers prefer syntactically segmented line breaks (breaking at
  phrase boundaries) and process linguistic units differently depending on where breaks fall.
- **How it works:** In 9:16, the usable caption width inside the safe area is about 480–660 px of
  a 1080 px frame (EDT-21), so at phone-legible sizes (EDT-32) a line holds roughly 12–20
  characters, not 42. ([H] calculation.)
- **Why it matters:** Short lines force more caption changes, which means more reading events.
  Breaking at phrase boundaries makes each caption a unit of meaning.
- **When to use:** One or two lines; break after a complete phrase ("If your bread goes stale / in
  two days,") not inside one ("If your bread goes / stale in two days,"); never leave a single short
  word alone on a line.
- **When NOT to use:** Do not shrink the font to fit 42 characters on a phone line; cut words
  instead.
- **Evidence:** [V] for the Netflix 42-character rule (official, via search summary); [O] for BBC
  width (secondary); [M] for segmentation preference (eye-tracking studies) · **Confidence:** Medium
- **Sources:** [What is the maximum number of characters per line allowed in Timed Text assets](https://backlothelp.netflix.com/hc/en-us/articles/215274938-What-is-the-maximum-number-of-characters-per-line-allowed-in-Timed-Text-assets),
  Netflix Partner Help Center, n.d., accessed 2026-12-20 (via search summary);
  [BBC subtitling guidelines summary](https://clevercast.com/bbc-subtitling-guidelines), Clevercast,
  n.d., accessed 2026-12-20 (via search summary);
  [Gerber-Morón & Szarkowska, *Journal of Eye Movement Research* 11(3), 2018](https://ddd.uab.cat/pub/artpub/2018/238546/joueyemov_a2018v11n3p2.pdf),
  UAB repository, 2018, accessed 2026-12-20 (via search summary);
  [Szarkowska et al., *Two or three lines*](https://discovery.ucl.ac.uk/10054421/3/Szarkowska_Two%20or%20three%20lines_a%20mixed-methods%20study%20on%20subtitle%20processing%20and%20preferences_plain_FINAL.pdf),
  UCL Discovery, accessed 2026-12-20 (via search listing).

### EDT-31: Word-by-word dynamic captions and keyword highlighting
- **What:** Captions that appear one word or a few words at a time in sync with speech, often with
  the current word or a keyword coloured, enlarged or animated.
- **How it works:** Synced word reveal ties the text to the voice moment by moment; highlighting is
  a form of signalling (EDT-16) that points to the most important word.
- **Evidence state:** No study testing animated word-by-word captions or kinetic-typography
  captions was found. Szarkowska and colleagues note that social-media subtitles are often
  automatic and shown word by word or in phrases. A conference paper reported (via search summary;
  paper not identified) that deaf and hard-of-hearing viewers preferred 6- and 12-word lines over
  single-word lines because they need to split attention between captions and video. Mayer's
  redundancy principle (on-screen text that duplicates narration can hurt learning) has exceptions
  for short text that highlights key words; a 2023 meta-analysis found mixed redundancy effects.
- **When to use:** Short phrase chunks (about 2–5 words) with the active word highlighted;
  keyword highlighting on one or two words per sentence (numbers, the "surprise" word, the
  action).
- **When NOT to use:** Single words flashing alone for accessibility-critical content; highlights on
  every word; bouncing or scaling animations that make text harder to read; colours that fail
  contrast (EDT-32).
- **Example:** "Store bread in the **freezer**, not the fridge" shown as two chunks ("Store bread in
  the freezer," / "not the fridge"), with "freezer" in yellow as it is spoken.
- **Evidence:** [O] for the style (practitioner norm); [H] for any retention effect; [M] for the
  DHH preference for longer chunks · **Confidence:** Low–Medium
- **Sources:** [Szarkowska et al., subtitle speed in L1 and L2 viewers](https://ueaeprints.uea.ac.uk/id/eprint/100082/1/6_Szarkowska_et_al.pdf),
  UEA repository, accessed 2026-12-20 (via search summary);
  [Mayer's 12 principles of multimedia instruction](https://medicine.nus.edu.sg/medixperience/scholarly-article/mayers-12-principles-of-multimedia-instruction/),
  NUS Medicine, n.d., accessed 2026-12-20 (via search summary);
  [2023 *Frontiers in Psychology* meta-analysis on redundancy](https://frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2023.1148035/pdf),
  Frontiers, 2023, accessed 2026-12-20 (via search summary).

### EDT-32: Contrast and legibility — use WCAG as the floor
- **What:** WCAG 2.2 Success Criterion 1.4.3 (Level AA) requires a contrast ratio of at least 4.5:1
  for text, or 3:1 for large text (at least 18 pt, or 14 pt bold; the US Access Board gives 18 pt
  as 24 px). Computed ratios are not rounded (4.47:1 fails). The 4.5:1 level accounts for moderately
  low acuity, colour deficiency and the contrast-sensitivity loss that comes with age.
- **How it works:** Captions sit over moving video with changing brightness, so the contrast that
  matters is between the text and whatever is behind it at the worst moment. Outlines, drop shadows
  and semi-opaque boxes keep the local background controlled.
- **Why it matters:** Phones are watched outdoors, in glare, at low brightness and by older
  viewers; WCAG is a standard built for exactly these limits.
- **When to use:** White or yellow text with a dark outline or shadow, or text on a dark box
  (60–80% opacity, [O]); test the worst frame, not the average.
- **When NOT to use:** Coloured text on busy footage without an outline; thin fonts; pastel
  highlight colours. Do not rely on colour alone to mark meaning (keyword highlight should also be
  bold or larger).
- **Example:** Yellow keyword (#FFD400) on a black 70% box comfortably exceeds 4.5:1; the same
  yellow straight over a bright sky does not. (Check with a contrast tool; the example ratio is not
  computed here.)
- **Evidence:** [V] (W3C standard; directly checkable) · **Confidence:** High for the threshold,
  Medium for its direct transfer to video
- **Sources:** [Understanding SC 1.4.3 Contrast (Minimum) (Level AA), WCAG 2.2](https://www.w3.org/wai/wcag22/understanding/contrast-minimum.html),
  W3C, n.d., accessed 2026-12-20 (via search summary);
  [Contrast baseline](https://ictbaseline.access-board.gov/web-baselines/08Contrast/), US Access
  Board, n.d., accessed 2026-12-20 (via search summary);
  [WebAIM: Contrast and color accessibility](https://webaim.org/articles/contrast/), WebAIM, n.d.,
  accessed 2026-12-20 (via search listing).

### EDT-33: Text hierarchy and font choice on phones
- **What:** On-screen text in short-form has roles: hook or title text (largest, few words),
  captions (medium, continuous), labels and callouts (small, attached to objects), and CTA or
  source text (smallest, still legible).
- **How it works:** Size, weight, colour and position tell the viewer what to read first. When
  captions are added, viewing becomes mostly reading (an eye-movement study of captioned TV found
  exactly this), so every extra text element competes with the picture and with the captions.
- **Why it matters:** A short has seconds per screen; the viewer can read only one block at a time.
- **When to use:** At most two text levels on screen at once; bold sans-serif fonts with open
  shapes and clear differences between similar letters for captions; hook text of 3–7 words ([O]).
  Make caption size at least about 66 px on a 1080-px-wide canvas: on a phone viewport about 390
  CSS px wide, that renders near 24 CSS px, the WCAG "large text" size ([H] calculation,
  assumes the video fills the viewport width).
- **When NOT to use:** Script, condensed, ultra-thin or all-caps decorative fonts for running
  captions; more than two fonts; text that changes style every scene without meaning.
- **Example:** Hook "I quit sugar for 30 days" in 100 px heavy weight at the top of the core box for
  the first 2 seconds; captions in 68 px bold in the lower-middle; a 44 px label "day 12" attached
  to the calendar shot.
- **Evidence:** [O] for hierarchy and font rules; [M] for "captions make viewing a reading
  process" (one eye-movement study); [H] for the size calculation · **Confidence:** Medium
- **Sources:** [Eye movement patterns of captioned television viewers](https://muse.jhu.edu/article/383852),
  *American Annals of the Deaf*, Project MUSE, accessed 2026-12-20 (via search summary);
  [Understanding SC 1.4.3, WCAG 2.2](https://www.w3.org/wai/wcag22/understanding/contrast-minimum.html),
  W3C, accessed 2026-12-20 (via search summary).

### EDT-34: Captions, accessibility and sound-off viewing — what the numbers really are
- **What:** Captions serve deaf and hard-of-hearing viewers, non-native speakers, noisy and quiet
  settings, and people watching with sound off. The often-quoted statistics, traced:
  - **"85% of Facebook video is watched without sound"** (Digiday, May 2016): publisher-reported,
    not Facebook data. LittleThings and Mic reported about 85%; PopSugar 50–80%; agency MEC
    85–90% for its clients' branded video. Facebook-era, autoplay-silent feed. **Do not apply to
    TikTok/Shorts/Reels in 2026.** (dated 2016-05)
  - **Facebook (Feb 2016):** internal tests found captioned video ads increased view time by 12%
    on average; Facebook cited a study that 41% of videos were basically meaningless without
    sound. (dated 2016-02; platform-reported, method not disclosed)
  - **Verizon Media and Publicis Media (April 2019):** online survey of 5,616 US adults aged 18–54:
    69% watched video with sound off in public places, 25% even in private; about half said captions
    matter because they usually watch with sound off; 37% said captions encouraged them to turn
    sound on. (self-report; original report not reached)
  - **Gernsbacher (2015):** a review arguing that more than 100 studies show captions improve
    comprehension of, attention to and memory for video; critics note much of that evidence comes
    from foreign-language viewers, specific learner groups or self-report.
  - **BBC R&D:** subtitle users are not only people with hearing difficulties; some watch with sound
    off and others use subtitles to support comprehension.
- **How it works:** Captions provide a second channel for the words; when sound is off they are the
  only channel. When sound is on, verbatim captions can add redundancy load for some content
  (EDT-31).
- **When to use:** Burn in or attach captions on every speech-led short; make the hook readable
  with sound off.
- **When NOT to use:** Do not justify captions with the 85% figure. Do not make the video depend on
  text alone where the platform is sound-on by default; build for both.
- **Example:** A cooking short that works muted (captions plus clear visual steps) and with sound
  (voice, sizzle, music) — both viewers get the full idea.
- **Evidence:** [M] for Verizon/Publicis (disclosed sample, self-report) and Facebook 12% (platform
  internal test, dated); 85% figure: (unverified stat) as a general claim — it is publisher-reported
  for 2016 Facebook only; [S]/(contested) for "captions benefit everyone" · **Confidence:** Medium
  that captions help; Low for any specific sound-off percentage on today's platforms
- **Sources:** [85 percent of Facebook video is watched without sound](https://digiday.com/media/silent-world-facebook-video/),
  Digiday, 2016-05, accessed 2026-12-20 (via search summary);
  [Facebook adds automated captions for video ads](https://www.socialmediatoday.com/news/facebook-adds-automated-captions-for-video-ads-offers-tips-to-improve-vide/452401),
  Social Media Today, 2016-02, accessed 2026-12-20 (via search summary);
  [Capta la atención con nuevas funcionalidades para anuncios de video](https://about.fb.com/es/news/2016/02/capta-la-atencion-con-nuevas-funcionalidades-para-anuncios-de-video/),
  Meta Newsroom (Spanish), 2016-02, accessed 2026-12-20 (via search listing);
  [80% of video caption users aren't hearing impaired, finds Verizon](https://www.streamingmedia.com/Articles/News/Online-Video-News/80-of-Video-Caption-Users-Arent-Hearing-Impaired-Finds-Verizon-131860.aspx),
  Streaming Media, 2019, accessed 2026-12-20 (via search summary);
  [Verizon Media and Publicis Media find viewers want captions](https://www.3playmedia.com/blog/verizon-media-and-publicis-media-find-viewers-want-captions/),
  3Play Media, 2019, accessed 2026-12-20 (via search summary; vendor);
  [Gernsbacher, M. A. (2015) Video captions benefit everyone (PDF)](https://successforkidswithhearingloss.com/wp-content/uploads/2020/04/Video-Captions-Benefit-Everyone_2015.pdf),
  *Policy Insights from the Behavioral and Brain Sciences* 2(1), 195–202, accessed 2026-12-20 (via
  search summary);
  ["Video captions benefit everyone": an investigation](https://www.learningandthebrain.com/blog/video-captions-benefit-everyone-an-investigation/),
  Learning and the Brain, n.d., accessed 2026-12-20 (via search summary; critique);
  [Understanding the diverse needs of subtitle users](https://www.ibc.org/understanding-the-diverse-needs-of-subtitle-users-in-a-rapidly-evolving-media-landscape/1045.article),
  IBC (BBC R&D work), n.d., accessed 2026-12-20 (via search summary).

---

## 6. Professional vs over-edited

### EDT-35: The over-edit — when effects, cuts and text stop serving the viewer
- **What:** An over-edited short stacks techniques (constant zooms, SFX on every word, three text
  layers, transitions between every clip, colour flashes) until they compete with the message.
  A professional edit uses each device for a reason and leaves the rest of the time to content.
- **How it works:** Each device costs attention. Related cuts and synced cues can *buy* attention
  (EDT-04, EDT-25), but extraneous effects, unrelated scene changes and redundant text *spend* it
  (EDT-05, EDT-17, EDT-23, EDT-31). The over-edit happens when spending exceeds buying.
- **Why it matters / what editors say:** Murch's ordering puts emotion and story above every
  technical criterion (EDT-01); critics of the rule argue eye-trace matters more in fast online
  video, which still means "make the important thing instantly findable", not "add more motion".
  The learning research is consistent that irrelevant additions lower comprehension; no study was
  found showing they raise short-form watch time.
- **When to use (as a test):** For every effect, ask: does it (a) carry information, (b) direct the
  eye to what matters, (c) mark structure, or (d) deliver an intended emotion? If none, cut it.
- **When NOT to use (the test too strictly):** Hype, gaming, meme and trend formats use dense
  effects as genre signals; audiences expect them. Even there, keep the key information readable
  and the voice audible.
- **Example:** An over-edited 30-second product review has 22 zooms, 40 sound effects and captions
  in three colours. A professional cut keeps 6 punch-ins (on claims), 5 SFX (on the verdict and
  the three scores), one caption style with one highlight colour, and the product in the core box
  throughout.
- **Evidence:** [O] (craft consensus) supported by [S] learning research; (contested) for
  entertainment · **Confidence:** Medium
- **Sources:** [No Film School: is the Rule of Six incorrect?](https://nofilmschool.com/2018/08/editing-eye-trace-mind-rule-six-incorrect),
  2018-08, accessed 2026-12-20 (via search summary);
  [Seductive details inhibit learning](https://news.wsu.edu/press-release/2020/03/19/seductive-details-inhibit-learning),
  WSU, 2020-03-19, accessed 2026-12-20 (via search summary). No interviews with professional
  short-form editors were retrieved this session (gap).

---

## Practical checklist

Run before export. Links point to the finding that justifies each check.

**Cuts and pace**
- [ ] First frame has content (no black, no logo sting, no "hey guys"); dead air removed (EDT-08).
- [ ] Cuts land on phrase or thought ends unless a shock cut is intended (EDT-02).
- [ ] Count *scene changes*: fewer than about 10 unrelated scenes per 30 s, unless a montage is the
      point (EDT-05).
- [ ] Emphasis uses related cuts (punch-ins, second angle) rather than new unrelated footage (EDT-04, EDT-09).
- [ ] Pace varies in runs; no metronome cutting (EDT-06).
- [ ] Each cut gives the eye a target: next subject where gaze/motion already points (EDT-03, EDT-10).
- [ ] Transitions are straight cuts unless motivated (EDT-12).
- [ ] Slow motion is not used to make real people's actions look deliberate (EDT-13).

**Frame**
- [ ] All essential content inside the core box x 120–888, y 288–1248, avoiding x > 780 below y 840 (EDT-21).
- [ ] YouTube Shorts editor: no overlap indicator showing on any text; Spotlight export is
      full-frame vertical, with sound, no letterbox, no other app's watermark (EDT-20).
- [ ] Subject close; eyes in upper-middle; nothing key in bottom 35% or right column (EDT-14).
- [ ] B-roll lands on the spoken keyword and matches the words (EDT-15).
- [ ] Screen recordings cropped to the active region; text readable at phone size (EDT-16).
- [ ] Every effect passes the four-reason test (EDT-35).

**Audio**
- [ ] Voice clean and close; no clipping, echo or hiss; checked on a phone speaker (EDT-22).
- [ ] Music ducked under speech; no lyrics fighting the voice (EDT-23).
- [ ] Music tempo and mode match the intended emotion (EDT-24).
- [ ] SFX are frame-synced to visual events, and sparse (EDT-25).
- [ ] At most a few silence/drop moments, placed before key lines (EDT-26).
- [ ] Final mix about −14 LUFS integrated, true peak ≤ −1 dBTP (EDT-27, EDT-28).
- [ ] Key moments do not depend on level contrast alone (very quiet vs very loud); YouTube's Stable
      volume may even it out for many viewers (EDT-28).

**Text**
- [ ] Every caption ≤ 17 cps (≤ 20 cps hard ceiling, adults) and ≥ 5/6 s per phrase (EDT-29).
- [ ] One or two lines, broken at phrase boundaries, about 12–20 characters per line (EDT-30).
- [ ] Highlight at most one or two keywords per sentence; highlight is not colour-only (EDT-31, EDT-32).
- [ ] Contrast ≥ 4.5:1 on the worst frame (outline, shadow or box) (EDT-32).
- [ ] Caption font ≥ about 66 px on 1080 width; at most two text levels on screen (EDT-33).
- [ ] The video makes sense muted and with sound (EDT-34).

---

## Sources

All accessed 2026-12-20. All read via search-result summaries (page fetching was blocked);
"listing" means only the title and URL were seen.

**Editing theory and film cognition**
- [Walter Murch's Rule of Six](https://www.studiobinder.com/blog/walter-murch-rule-of-six/) — StudioBinder, n.d. (practitioner blog).
- [Murch's Rule of Six](https://wikis.utexas.edu/display/rtf318/Murch%27s+Rule+of+Six) — University of Texas RTF course wiki, n.d.
- [6 'rules' for good cutting according to Walter Murch](https://nofilmschool.com/2016/11/6-rules-good-cutting-according-oscar-winning-editor-walter-murch) — No Film School, 2016-11 (listing).
- [Editing, eye-trace and the mind: is the Rule of Six incorrect?](https://nofilmschool.com/2018/08/editing-eye-trace-mind-rule-six-incorrect) — No Film School, 2018-08.
- [Cutting on the blink: editing tips from Walter Murch](https://www.premiumbeat.com/blog/cutting-on-the-blink-editing-tips-from-walter-murch) — PremiumBeat, n.d. (listing).
- [Smith (2012) The Attentional Theory of Cinematic Continuity, *Projections* 6(1)](https://ualresearchonline.arts.ac.uk/id/eprint/21187/) — paper; [preprint PDF](https://ualresearchonline.arts.ac.uk/id/eprint/21187/2/6679.pdf); [BIROn record](https://eprints.bbk.ac.uk/6679/).
- [Smith (2012) Extending AToCC: a reply](https://ualresearchonline.arts.ac.uk/id/eprint/21186/) — paper.
- [Smith (2005) PhD thesis](https://era.ed.ac.uk/items/c87b95f9-4f49-4ce1-8989-5c8e36f35358/full) — University of Edinburgh.
- [Smith & Mital (2013) Attentional synchrony..., *Journal of Vision* 13(8)](https://ualresearchonline.arts.ac.uk/id/eprint/21177/) — paper.
- [Cutting, DeLong & Nothelfer (2010) Attention and the evolution of Hollywood film](https://www.psychologicalscience.org/journals/psychological-science/0956797610361679/) — *Psychological Science*.
- [Pattern in movies mimics that found in our brain](https://news.cornell.edu/node/271563) — Cornell Chronicle, 2010.
- [2018 article, *Cognitive Research: Principles and Implications*](https://rd.springer.com/content/pdf/10.1186/s41235-018-0091-x.pdf) — Springer.
- [Barratt et al. (2016) Does the Kuleshov effect really exist?](https://pubmed.ncbi.nlm.nih.gov/27056181/) — *Perception*.
- [Kuleshov effect](https://en.wikipedia.org/wiki/Kuleshov_effect) — Wikipedia (tertiary).
- [2017 *Frontiers in Psychology* Kuleshov study](https://www.frontiersin.org/articles/10.3389/fpsyg.2017.01684/full) — (listing).
- [Lang et al. (2000) The effects of edits on arousal, attention, and memory for television messages](https://scholars.cityu.edu.hk/en/publications/the-effects-of-edits-on-arousal-attention-and-memory-for-televisi/) — *J. Broadcasting & Electronic Media* 44(1).
- [Niederdeppe et al. (2005)](https://www.uky.edu/~ngrant/CJT780/readings/Day%2010/Niederdeppe2005.pdf) — paper citing Lang et al. 1999/2000.
- [LC4MP](https://www.wikipedia.org/wiki/LC4MP) — Wikipedia (tertiary).
- [Slow motion increased perceived intent](https://www.batten.virginia.edu/slow-motion-increased-perceived-intent) — UVA Batten, 2016; [Chicago Booth press release](https://www.chicagobooth.edu/media-relations-and-communications/press-releases/viewing-video-slow-motion-makes-action-appear-more-intentional-new-study-finds), 2016; [ScienceDaily](https://sciencedaily.com/releases/2016/08/160804172359.htm), 2016-08.

**Multimedia learning**
- [Mayer, Coherence principle (*Multimedia Learning*)](https://www.cambridge.org/core/books/multimedia-learning/coherence-principle/4E80B70CB76E2166B76E5653EBDE7D3E) — Cambridge University Press.
- [Mayer, Research-based principles for designing multimedia instruction](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf) — UNH-hosted PDF.
- [Cambridge Handbook of Multimedia Learning: principles for reducing extraneous processing](https://cambridge.org/core/books/cambridge-handbook-of-multimedia-learning/principles-for-reducing-extraneous-processing-in-multimedia-learning/F29A19FCD34C542806F736E0661C05F5).
- [Seductive details inhibit learning](https://news.wsu.edu/press-release/2020/03/19/seductive-details-inhibit-learning) — WSU News, 2020-03-19; [ScienceDaily](https://sciencedaily.com/releases/2020/03/200319103223.htm), 2020-03.
- [Meta-analysis of Mayer's research corpus](https://par.nsf.gov/biblio/10637927) — NSF PAR, dated 2026-11.
- [Moreno & Mayer (2000) A coherence effect in multimedia learning](https://tecfa.unige.ch/tecfa/teaching/methodo/Moreno_Mayer00.pdf) — *J. Educational Psychology* 92.
- [A meta-analysis of signaling principle in multimedia learning environments](https://link.springer.com/article/10.1007/s10339-020-01002-5) — *Cognitive Processing*, 2020.
- [Signalling](https://inspire.acu.edu.au/articles/signalling) — ACU Inspire (secondary summary of Schneider et al. 2018).
- [Mayer's 12 principles of multimedia instruction](https://medicine.nus.edu.sg/medixperience/scholarly-article/mayers-12-principles-of-multimedia-instruction/) — NUS Medicine.
- [2023 *Frontiers in Psychology* redundancy meta-analysis](https://frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2023.1148035/pdf).

**Platform safe zones and specs**
- [TikTok TopView ad specifications](https://ads.tiktok.com/help/article/tiktok-reservation-topview?lang=en) — TikTok Business Help Center (official).
- [ManyPixels TikTok ad specs](https://www.manypixels.co/blog/social-media-design/tiktok-ad-specs), [Emplifi TikTok ad specs](https://emplifi.io/resources/blog/tiktok-ad-specs), [Zeely TikTok safe zones](https://zeely.ai/blog/tiktok-safe-zones/) — third-party.
- [Billo Meta ads safe zones](https://billo.app/blog/meta-ads-safe-zones), [AdNabu Meta safe zones](https://blog.adnabu.com/meta-ads/meta-safe-zones/), [Strike Social safe-zone templates](https://strikesocial.com/blog/maximize-ad-visibility-and-cut-through-the-noise-with-safe-zone-guides) — third-party.
- [Google Universal video ad safe zones](https://services.google.com/fh/files/misc/universalsafezones-youtube.pdf) — Google (official, ads).
- [Revid Shorts safe zone](https://www.revid.ai/youtube-shorts-safe-zone), [Kapwing Shorts safe zones](https://www.kapwing.com/video-editor/youtube-shorts/safe-zone) — third-party.
- [Moda Snapchat Spotlight sizes](https://moda.app/resources/sizes/snapchat-spotlight), [Strike Social Snapchat ad specs](https://strikesocial.com/blog/snapchat-ad-specifications) — third-party.
- [YouTube Help: Enhance your Shorts](https://support.google.com/youtube/answer/16215842) — YouTube Help (official; editor text/stickers).
- [Snap: Spotlight 101](https://creators.snap.com/learn-shine-in-the-spotlight-spotlight-101), [Snap: How to submit to Spotlight](https://creators.snap.com/learn-shine-in-the-spotlight-how-to-submit-to-spotlight) — Snap creators site (official).
- [Admiral Media Snapchat resources](https://admiral.media/resources/snapchat/?format=markdown), [Dribbble Snapchat ad specs](https://dribbble.com/resources/guides/snapchat-ad-specs), [Opus Spotlight caption best practices](https://www.opus.pro/blog/snapchat-spotlight-caption) — third-party.
- [YouTube recommended upload encoding settings](https://support.google.com/youtube/answer/1722171) — YouTube Help (official; used in the techniques catalogue).

**Audio and loudness**
- [Newman & Schwarz (2018) Good sound, good research](https://openresearch-repository.anu.edu.au/items/67350c38-062b-4837-84c9-81419829d59d) — *Science Communication* 40(2); [USC Dornsife story](https://dornsife.usc.edu/news/stories/norbert-schwarz-research-links-sound-quality-belief/).
- [Husain, Thompson & Schellenberg (2002)](https://sites.utm.utoronto.ca/sites/sites.utm.utoronto.ca.glenn_website/files/download/Husain.pdf) — *Music Perception* 20(2); [Bond University record](https://research.bond.edu.au/en/publications/effects-of-musical-tempo-and-mode-on-arousal-mood-and-spatial-abi/); [2012 *Current Psychology* follow-up](https://link.springer.com/doi/10.1007/s12144-012-9141-6).
- [Pip-and-pop literature (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3393717) — describes Van der Burg et al. 2008.
- [EBU R 128 (2014)](https://tech.ebu.ch/docs/r/r128-2014.pdf), [EBU loudness](https://tech.ebu.ch/loudness), [EBU R 128 s2](https://knowledgehub.ebu.ch/files/live/sites/tech/files/shared/r/r128s2v2_0.pdf) — EBU (official).
- [AES TD1008 explained](https://productionadvice.co.uk/td1008/) — Production Advice; [Fora Soft LUFS targets 2026](https://www.forasoft.com/learn/audio-for-video/articles-audio/lufs-targets-per-platform-2026) — vendor; [Mix: AES streaming recommendations](https://www.mixonline.com/sfp/aes-makes-streaming-loudness-recommendations) — (listing).
- [Production Advice: Stats for nerds](https://productionadvice.co.uk/stats-for-nerds/); [MeterPlugs: YouTube changes loudness reference to −14 LUFS](https://www.meterplugs.com/blog/2019/09/18/youtube-changes-loudness-reference-to-14-lufs.html), 2019-09-18.
- [mixingandmastering.ai TikTok/Reels loudness](https://mixingandmastering.ai/blog/lufs-for-tiktok-and-reels), [Mr. Vocal loudness for Shorts](https://mrvocal.com/posts/loudness-for-shorts), [Critical Listening Lab social media loudness](https://www.criticallisteninglab.com/en/learn/loudness/social-media), [OpenClip LUFS targets](https://openclip.app/learn/audio-normalization) — third-party, contradictory.
- [YouTube Help: Control video volume on your device](https://support.google.com/youtube/answer/14106294), [YouTube Help: Video & audio quality enhancements](https://support.google.com/youtube/answer/16619284) — official (Stable volume); [TechCrunch on the Stable Volume test](https://techcrunch.com/2023/07/17/youtube-is-testing-a-new-stable-volume-feature-across-its-mobile-apps/), 2023-07-17.
- [Engineering at Meta: xHE-AAC codec](https://engineering.fb.com/2023/04/11/video-engineering/high-quality-audio-xhe-aac-codec-meta/) — official, 2023-04-11; [Social Media Today](https://www.socialmediatoday.com/news/meta-updates-audio-encoding-for-reels-and-stories-to-provide-more-volume-co/647414), [Hypebot](https://www.hypebot.com/meta-adds-consistent-volume-controls-between-reels-and-stories/) — 2023 coverage.

**Captions and text**
- [Netflix TTSG General Requirements](https://backlothelp.netflix.com/hc/en-us/articles/215758617), [Netflix max characters per line](https://backlothelp.netflix.com/hc/en-us/articles/215274938-What-is-the-maximum-number-of-characters-per-line-allowed-in-Timed-Text-assets), [Netflix Portuguese TTSG](https://backlothelp.netflix.com/hc/en-us/articles/216787938-Portuguese-Timed-Text-Style-Guide) — Netflix (official).
- [Voxbooster subtitle reading speed 2026](https://voxbooster.com/blog/subtitle-reading-speed-characters-per-second-statistics-2026) — third-party.
- [Clevercast BBC subtitling guidelines](https://clevercast.com/bbc-subtitling-guidelines), [Subtitle reading speed guide](https://subtitle-toolset.pages.dev/guides/subtitle-reading-speed/) — secondary.
- [Gerber-Morón & Szarkowska (2018), *JEMR*](https://ddd.uab.cat/pub/artpub/2018/238546/joueyemov_a2018v11n3p2.pdf); [Szarkowska et al. (UEA)](https://ueaeprints.uea.ac.uk/id/eprint/100082/1/6_Szarkowska_et_al.pdf); [Szarkowska et al., *Two or three lines* (UCL)](https://discovery.ucl.ac.uk/10054421/3/Szarkowska_Two%20or%20three%20lines_a%20mixed-methods%20study%20on%20subtitle%20processing%20and%20preferences_plain_FINAL.pdf) (listing).
- [Eye movement patterns of captioned television viewers](https://muse.jhu.edu/article/383852) — *American Annals of the Deaf*.
- [WCAG 2.2 Understanding SC 1.4.3](https://www.w3.org/wai/wcag22/understanding/contrast-minimum.html) — W3C (official); [US Access Board contrast baseline](https://ictbaseline.access-board.gov/web-baselines/08Contrast/); [WebAIM contrast](https://webaim.org/articles/contrast/) (listing).
- [Digiday: 85 percent of Facebook video is watched without sound](https://digiday.com/media/silent-world-facebook-video/) — 2016-05.
- [Social Media Today: Facebook adds automated captions](https://www.socialmediatoday.com/news/facebook-adds-automated-captions-for-video-ads-offers-tips-to-improve-vide/452401) — 2016-02; [Meta Newsroom (Spanish)](https://about.fb.com/es/news/2016/02/capta-la-atencion-con-nuevas-funcionalidades-para-anuncios-de-video/) — 2016-02 (listing).
- [Streaming Media: Verizon caption survey](https://www.streamingmedia.com/Articles/News/Online-Video-News/80-of-Video-Caption-Users-Arent-Hearing-Impaired-Finds-Verizon-131860.aspx) — 2019; [3Play Media summary](https://www.3playmedia.com/blog/verizon-media-and-publicis-media-find-viewers-want-captions/) — vendor.
- [Gernsbacher (2015) Video captions benefit everyone](https://successforkidswithhearingloss.com/wp-content/uploads/2020/04/Video-Captions-Benefit-Everyone_2015.pdf); [Learning and the Brain critique](https://www.learningandthebrain.com/blog/video-captions-benefit-everyone-an-investigation/).
- [IBC: diverse needs of subtitle users](https://www.ibc.org/understanding-the-diverse-needs-of-subtitle-users-in-a-rapidly-evolving-media-landscape/1045.article).

## Open questions / gaps

1. **Official safe zones.** TikTok's safe-zone zip, Meta's Ads Guide/Business Help Centre page and
   any YouTube or Snapchat organic guidance could not be opened (fetching blocked). Download and
   record the official numbers in the platform files; until then EDT-18 to EDT-21 rest on
   third-party templates. **Re-checked 2026-12-20:** no official organic safe zone found for
   YouTube Shorts or Snapchat Spotlight (only the Shorts editor's overlap indicator and Snap's
   Spotlight format rules); Snap's own ad safe-zone page was not returned by search.
2. **Netflix English reading speed.** The 20 cps (adult) / 17 cps (children) English figures come
   from a third-party blog; confirm on the English (USA) TTSG page. Also confirm the BBC guideline
   values on the BBC's own subtitle guidelines site rather than secondary summaries.
3. **Platform loudness.** No official loudness target for TikTok, Reels, Facebook, Shorts or
   Spotlight was found. Proposed experiment: upload the same 20 s clip mastered at −20, −14 and −9
   LUFS to each platform, capture playback, and measure. Log in `experiments/`. **Re-checked
   2026-12-20:** still no official target; YouTube's Stable volume (viewer-side levelling) and
   Meta's 2023 xHE-AAC loudness-metadata statement are the only official statements. Open: how
   strongly Stable volume compresses speech-led Shorts (measure a test clip with it on and off),
   and whether Meta's metadata approach normalises Reels to a fixed reference.
4. **No short-form studies** were found on jump cuts, punch-ins, cut rate, transitions, word-by-word
   captions, keyword highlighting or SFX density and their effect on retention. All such claims
   here are [O] or [H]. These are the highest-value A/B tests for this file.
5. **Unrelated-cut overload threshold** (Lang et al. 1999) is known only through a secondary
   citation; read the original and check whether later work replicated it with mobile video.
6. **Kinetic/animated captions:** no study found. The DHH preference for longer lines was seen only
   in a search summary of an unidentified conference paper.
7. **Professional short-form editors:** no interviews were retrieved this session; add documented
   interviews or talks (with dates) to strengthen EDT-35.
8. **Sound-off viewing on today's platforms:** all traceable sound-off figures are from 2016–2019
   and Facebook-era feeds. TikTok and Shorts are commonly described as sound-on, but no platform
   statistic was retrieved this session.
9. **AES77-2023** status and exact values, and the current EBU R 128 version, should be confirmed
   on the AES and EBU sites.
10. **Font legibility on phones:** no empirical study of minimum caption size on phones was
    found; the 66 px figure is a WCAG-based calculation ([H]).
