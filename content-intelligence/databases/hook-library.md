# Hook Library
> Part of the Content Intelligence knowledge base · Generated from `data/hooks/*.json` by
> `python -m shortform_intel kb build-hooks`. Do not edit by hand: edit the JSON and rebuild.
> Related: [hook research](../research/hooks.md) · [psychology](../research/psychology.md) · [attention](../research/attention.md) · [scoring](../frameworks/video-scoring.md)

**248 hook structures in 15 families.** Each entry is an underlying *structure* (a reusable template with `[SLOTS]`), not a stock line. Write original hooks by filling the slots with your own specifics, then check the payoff requirement: a hook the video does not pay off is a broken promise, and it costs retention and trust.

Evidence tags follow [CONVENTIONS.md](../CONVENTIONS.md): most structures are **[O]** (practitioner opinion) built on mechanisms with research behind them (see `evidence_note`). No hook structure has been proven to cause views; test them (see [experiments](../experiments/experiments.md)).

## How to use this library

1. Filter by category, modality, mechanism or length: `python -m shortform_intel hooks search --category science --length 15-30s`.
2. Draft 10 or more candidates from different families: `python -m shortform_intel hooks draft --topic "..." --category ...`.
3. Score candidates with the hook criteria in [video-scoring](../frameworks/video-scoring.md) and keep the best two for testing.
4. Make sure frame 1, the first spoken line and the on-screen text all say the same thing.

## Families

| Family | Prefix | Covers | Count |
|--------|--------|--------|-------|
| [curiosity](#curiosity) | CUR | Information gaps, incomplete information, unexplained specifics | 20 |
| [mystery](#mystery) | MYS | Suspense, delayed reveals, unexplained events, investigations | 15 |
| [contrarian](#contrarian) | CON | Myth-busting, truthful but surprising claims, correcting beliefs | 18 |
| [question](#question) | QUE | Questions to the viewer: quiz, self-assessment, hypothetical | 15 |
| [results](#results) | RES | Results-first, proof, before/after, transformation | 18 |
| [demonstration](#demonstration) | DEM | Showing a process, trick, product or satisfying action | 18 |
| [story](#story) | STY | Narrative openings: in medias res, personal stories, characters | 20 |
| [educational](#educational) | EDU | Value promises, lists, how-to, frameworks, mistakes | 20 |
| [emotional](#emotional) | EMO | Relatability, identity, POV, nostalgia, empathy, awe | 18 |
| [humor](#humor) | HUM | Comedy openings: absurd premise, misdirection, exaggeration | 15 |
| [challenge](#challenge) | CHL | Stakes, challenges, experiments, tests, constraints | 15 |
| [audio](#audio) | AUD | Sound-led hooks: SFX, music drop, voice, ASMR, silence | 14 |
| [visual](#visual) | VIS | First-frame composition, on-screen text, scale, motion, faces | 16 |
| [social](#social) | SOC | Community, participation, replies, series, callbacks | 13 |
| [authority](#authority) | AUT | Credibility, insider access, expertise, news, receipts | 13 |

## curiosity

_Information gaps, incomplete information, unexplained specifics_

### CUR-001 · The Withheld Reason

**Structure:** `[SURPRISING BUT TRUE FACT]. The reason [HINT THAT POINTS AT THE DOMAIN OF THE CAUSE WITHOUT GIVING IT].`

States a checkable, surprising fact and signals that a specific cause exists without naming it. The viewer notices a gap between what they know and what they want to know (Loewenstein's information gap), which is sharpest when the fact feels almost explainable. The hint (a year, a material, a person) narrows the gap so the answer feels reachable within seconds.

- **Example:** Every passenger-plane window has rounded corners. The reason was learned the hard way in 1954.
- **First frame:** Close-up from a passenger seat of an oval aircraft window, the curved corner of the frame filling the left third, clouds outside, on-screen text 'rounded on purpose'.
- **Modalities:** spoken, text, visual · **Mechanisms:** information-gap, expectation-violation, specificity · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** education, facts-trivia, science, history, technology
- **Strengths:** Works for any topic with a documented cause, and the answer usually fits in one sentence, so pacing stays tight; Fact, spoken line and on-screen text can all sit on one object in frame 1; The hint can be tuned: a date or a material narrows the gap, a vague hint widens it
- **Weaknesses:** If the fact is widely known (why the sky is blue), the gap never opens for most viewers; A dull cause ('it was cheaper') deflates the payoff and feels like bait; Only one gap: once the reason is given, the video needs a second hook to hold past the reveal
- **Common mistakes:** A hint so vague ('for a crazy reason') that no specific question forms; Spending 15 seconds on background before the reason, so viewers leave before the answer; Giving a folk explanation as the reason without checking engineering, historical or official sources
- **Variations:** Question form: 'Why does [FAMILIAR THING] [BEHAVE THIS WAY]?' (same gap, asked directly); Group behaviour: '[PROFESSIONALS] always [ODD PRACTICE]. Here's why.' (e.g. pilot and co-pilot eating different meals); Origin: 'The reason [EVERYDAY THING] looks like this goes back to [ERA OR PLACE].'; Word origin: '[COMMON WORD] used to mean something very different.'
- **Payoff requirement:** State the real reason clearly by about second 10-15 of a 30-second video (by second 6 in an under-15s cut), then add one consequence or extra detail so the reveal is not the end of the value.
- **Ethics risk:** medium (The reason must be the documented cause. If historians or engineers disagree, say so; never present a popular but unverified explanation as settled.)
- **Evidence:** [M] Information-gap theory (Loewenstein 1994); in trivia studies, curiosity about an answer predicted willingness to spend time or tokens to see it and better memory for it (Kang et al. 2009). Lab text studies, not short-form feeds.

### CUR-002 · Context-Free Datum

**Structure:** `[BARE NUMBER, WORD OR DATE ON SCREEN]. That's [PARTIAL CONTEXT] - and it explains [OUTCOME THE VIEWER CARES ABOUT].`

Opens on a single datum stripped of its meaning: a precise measurement, a one-word answer, a date. The viewer tries to fit it into a pattern and cannot, which creates a gap; the partial context then tells them the datum matters before saying how. Precise figures also read as more confident than round ones.

- **Example:** 212 grams. That's how much water my 'perfect' sourdough lost in the oven - and it's why the crust kept cracking.
- **First frame:** A kitchen scale display reading '212 g' in sharp focus, a cracked sourdough loaf blurred behind it, the number repeated in large on-screen text.
- **Modalities:** text, visual, spoken · **Mechanisms:** information-gap, specificity, concreteness · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** education, science, facts-trivia, tutorials, sports, business
- **Strengths:** Reads in under a second: one number or word fits a first frame and works with the sound off; A measured, odd-looking figure signals that the creator actually measured or researched something; Easy to make the datum the visual anchor (scale, scoreboard, receipt, odometer)
- **Weaknesses:** A datum with no emotional referent (a part number) creates no gap; Sceptical viewers assume a bare number is invented unless the source or measurement is shown; The datum alone gives no topic cue, so the wrong audience may stop and the right one may not
- **Common mistakes:** Using a statistic with no traceable source: precision makes a fake number more misleading, not less; Explaining the meaning in the same sentence, which closes the gap before it opens; Choosing a round figure that looks made up when a real measured figure is available
- **Variations:** One-word answer: '[WORD]. That's the answer to a question you've never thought to ask.' (e.g. 'Bananas.' for a sailors' superstition); Date stamp: '[DATE]. The day [FAMILIAR THING] almost didn't happen.'; Running counter: a number ticking up on screen while the speaker withholds what it counts
- **Payoff requirement:** Say what the datum measures within 3-5 seconds and why it matters by mid-video; if it is a statistic, show or name its source on screen.
- **Ethics risk:** medium (Numbers must be measured or sourced. Never invent or round a figure to make it more dramatic, and label personal measurements as personal rather than as general facts.)
- **Evidence:** [O] Information-gap theory (Loewenstein 1994); precise numbers are read as a sign of the speaker's confidence (Jerez-Fernandez, Angulo & Oppenheimer 2014). Neither was tested on video hooks.

### CUR-003 · Forgotten Object Function

**Structure:** `This [UNFAMILIAR OR OBSOLETE OBJECT] was in every [PLACE OR ERA]. It isn't [THE OBVIOUS WRONG GUESS].`

Shows a physical object most viewers cannot identify and says it used to be common. Viewers generate guesses at once; ruling out the obvious guess leaves a gap that only the real function can close. The novelty of the object holds visual attention while the gap forms.

- **Example:** This wooden egg on a handle sat in sewing boxes for more than a century. It isn't a toy, and it isn't for the kitchen.
- **First frame:** An open tin sewing box under a desk lamp, a hand turning a smooth wooden egg on a short handle so the grain catches the light.
- **Modalities:** visual, spoken, text · **Mechanisms:** novelty, information-gap, concreteness, visual-salience · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** history, education, facts-trivia, documentary, product-demo
- **Strengths:** The object itself is the first frame, so no text is needed to stop the scroll; Invites guesses in the comments without asking a question; Antique shops, grandparents' drawers and trade toolboxes supply endless real objects
- **Weaknesses:** Viewers who recognise the object lose the gap in frame 1, and they tend to say so in comments; A dull function ('it measured things') disappoints after the build-up; Needs a clean, well-lit shot of a real object, not a stock photo
- **Common mistakes:** Showing the object in use in the first frame, which gives the answer away; Repeating a function or history from a sale listing or forum without checking it; Turning it into an endless 'guess what it is' and never showing the object working
- **Variations:** Specialist tool: 'Every [PROFESSION] owns one of these, and nobody else knows what it does.'; Silent version: hold the object for two seconds with no voice, then 'Nope, not a [GUESS].'; Pair: 'One of these is a kitchen tool. The other went on a ship.'
- **Payoff requirement:** Show the object doing its job on the real material (sock stretched over the darning egg) by second 10-15, then give one line on why it disappeared from homes.
- **Ethics risk:** low
- **Evidence:** [O] Novelty as a driver of curiosity (Berlyne 1960); the format itself is untested.

### CUR-004 · Partial View Tease

**Structure:** `[CROPPED, BLURRED OR COVERED VIEW OF THE SUBJECT] + 'This is only [THE VISIBLE PART]. [HINT THAT THE HIDDEN PART CHANGES THE MEANING].'`

Deliberately shows only part of the picture: an extreme crop, a blur, a hand over a label. The visual system wants to complete partial shapes, and the visible fragment narrows the gap to one missing piece. The viewer stays for the uncovered frame.

- **Example:** This is only the handle. What's attached to it hasn't been used in my family since 1931.
- **First frame:** Tight shot of two hands gripping a worn wooden handle with a brass collar, everything else in darkness, on-screen text 'only the handle'.
- **Modalities:** visual, text, movement · **Mechanisms:** information-gap, visual-salience, anticipation · **Best lengths:** under-15s, 15-30s
- **Categories:** entertainment, history, product-demo, documentary, technology
- **Strengths:** Visual and wordless, so it survives muted autoplay; Gives the editor a built-in payoff shot (the pull-back or the uncover); Scales from tools and food to animals, machines and buildings
- **Weaknesses:** The full view has to be bigger or stranger than the fragment, which limits subjects; Blurs and black bars can look like clickbait or censorship; A fragment that is too abstract reads as noise, so no question forms
- **Common mistakes:** Cropping so tight the fragment is unreadable; Saving the reveal for the last second of a 45-second video: a visual gap rarely carries that long; Blurring something mundane (a brand name) and implying a scandal
- **Variations:** Pull-back: start on a macro detail and zoom out in one continuous move; Redaction: a black bar over one word on a document or label, removed later; Hand cover: a hand over a price tag or nameplate that slides away
- **Payoff requirement:** Uncover the full view within 3-8 seconds (or after one setup beat) and make the uncovered image the most striking frame of the video.
- **Ethics risk:** medium (Never blur or redact something to imply hidden wrongdoing that is not there. The uncovered image must be the real, unedited subject.)
- **Evidence:** [O] Perceptual completion (Gestalt closure) is well established in vision science; its effect as a hook has not been tested.

### CUR-005 · One of a Kind Tease

**Structure:** `There's exactly one [PLACE, OBJECT OR PERSON] where [HINT OF THE UNIQUE PROPERTY]. [WHICH ONE AND WHY WITHHELD].`

Claims uniqueness and withholds which one or why. 'Exactly one' implies a specific, checkable answer rather than a vague claim, and uniqueness is a strong novelty cue, so the viewer stays to learn the identity and the reason.

- **Example:** There's one spot in the Pacific so remote that the nearest people are often the astronauts passing overhead.
- **First frame:** A globe turning slowly to an empty stretch of blue Pacific, one red pin with no label, on-screen text 'nearest humans: in orbit'.
- **Modalities:** spoken, text, visual · **Mechanisms:** novelty, information-gap, specificity · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** facts-trivia, science, education, history, documentary
- **Strengths:** Uniqueness is grasped in under two seconds; Geography, records and surviving objects supply true examples; A map or globe gives a simple, readable first frame
- **Weaknesses:** Superlative claims attract fact-checkers, and one counterexample in the comments undermines the video; Many viral 'only place on Earth' claims are false or out of date; Can sound like a recycled trivia list if the example is famous
- **Common mistakes:** Repeating a viral 'only one' claim without checking it is still true; Dropping the qualifier ('often', 'on land', 'still working') that makes the claim true; Naming the place in the first line, which closes the gap
- **Variations:** 'Only [NUMBER] people have ever [DONE THING].'; 'This is the last working [OBJECT] of its kind.'; '[COUNTRY] is the only country where [RULE OR FACT].'
- **Payoff requirement:** Name the place or thing and explain the unique property within 10-15 seconds, with a map, record or source on screen.
- **Ethics risk:** medium (Uniqueness claims must be verified and current. Keep the qualifiers that make them true, and update or delete the video if the record changes.)
- **Evidence:** [O] Novelty as a driver of curiosity (Berlyne 1960); not tested as a hook format.

### CUR-006 · Hidden Connection

**Structure:** `[UNRELATED THING A] and [UNRELATED THING B] [SHARE ONE ORIGIN, CAUSE OR STORY] - [HINT AT THE LINK].`

Pairs two things that seem to have nothing in common and asserts a link. The viewer tries to build the bridge and fails, and that incongruity is a gap only the connecting story can close. The payoff feels like a schema clicking into place.

- **Example:** Velcro, a walk in the Swiss Alps and a very scruffy dog are all part of the same story.
- **First frame:** Split screen: on the left a strip of hook-and-loop fastener being torn apart, on the right a shaggy dog covered in burrs on a mountain path, on-screen text 'same story'.
- **Modalities:** visual, spoken, text · **Mechanisms:** information-gap, expectation-violation, novelty · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** history, science, technology, facts-trivia, storytelling, education
- **Strengths:** The split-screen first frame is visually distinctive; The more distant the two things, the stronger the pull; Teaches two topics at once and travels well as a series
- **Weaknesses:** Needs a real, documented link; forced links feel like trivia filler; Three-item versions overload the first second; Many famous connection stories are embellished company legends
- **Common mistakes:** Pairing things so obviously related that there is no gap (bread and wheat); Taking 30 seconds to reach the link; Telling a company's origin legend as fact without saying it is the company's account
- **Variations:** Question form: 'What do [A] and [B] have in common?'; Same person: 'The same person gave us [A] and [B].'; Chain: A led to B led to C, with the middle link revealed last
- **Payoff requirement:** Explain the link clearly by mid-video and return to both items in the final shot so the loop visibly closes.
- **Ethics risk:** low
- **Evidence:** [O]

### CUR-007 · Overlooked Everyday Detail

**Structure:** `You've [USED OR SEEN] [FAMILIAR OBJECT] [MANY TIMES] and never noticed [SPECIFIC SMALL DETAIL]. It isn't [WRONG GUESS].`

Points at a small feature on something the viewer handles every day. The object is self-relevant (it is in their home), and realising they never noticed it makes the gap feel personal. Viewers often go and check their own object, which extends engagement.

- **Example:** You've opened a hundred padlocks and never noticed the tiny hole on the bottom. It isn't for a key.
- **First frame:** Extreme close-up of the underside of a brass padlock, a fingertip pointing at a pinhole, on-screen text 'not a keyhole'.
- **Modalities:** visual, spoken, text · **Mechanisms:** self-relevance, information-gap, concreteness · **Best lengths:** under-15s, 15-30s
- **Categories:** education, facts-trivia, science, technology, tutorials
- **Strengths:** Familiar objects are recognised instantly across ages and countries; Prompts viewers to check their own object, then comment or share; The payoff is short and visual
- **Weaknesses:** The best-known examples (pen-cap holes, jeans rivets) are saturated; The detail must be visible on a phone screen, so a macro shot is needed; Some explanations circulating online are invented
- **Common mistakes:** Using a 'reason' that comes from a meme rather than a manufacturer or engineering source; Not showing the detail large enough to see; Over-hyping a modest purpose as 'mind-blowing'
- **Variations:** Symbol: 'That symbol on your [LABEL, TYRE OR PACKAGING] tells you [HINT].'; Public space: 'Look at the [DETAIL] on any [BRIDGE, STAIRCASE OR PAVEMENT].'; Software: a menu item or icon everyone scrolls past
- **Payoff requirement:** State the purpose within 5-10 seconds and show it working (water draining from the hole, the symbol decoded).
- **Ethics risk:** low
- **Evidence:** [O] Self-relevant material gets more attention and is remembered better (self-reference effect; Symons & Johnson 1997 meta-analysis). The format itself is untested.

### CUR-008 · Interrupted Reveal

**Structure:** `[START OF THE REVEALING SENTENCE] - [DELIBERATE CUT OR INTERRUPTION]. [BRIDGE TO WHAT MUST BE SEEN FIRST].`

The speaker starts giving the answer and is cut off mid-sentence by an edit, an interruption or by stopping themselves. An unfinished sentence is a sharp gap because the listener has already predicted the next words; the bridge line gives a reason to wait.

- **Example:** The one camera setting I change before every night shot is - no, look at this photo first. You'll spot it yourself.
- **First frame:** A speaker mid-sentence holding a camera on a city rooftop at dusk, then a hard jump cut to a dark street photo, on-screen text 'is -'.
- **Modalities:** spoken, text · **Mechanisms:** information-gap, pattern-interrupt, anticipation · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** tutorials, education, technology, entertainment, comedy
- **Strengths:** A cut-off sentence is hard to ignore; Can be played for comedy (a pet, a sibling or a power cut interrupts); Fits any topic where the answer is short
- **Weaknesses:** Feels manipulative if the material before the answer is padding; Works once per video; repeated interruptions annoy; Viewers who have seen the trick often read it as time-wasting
- **Common mistakes:** Filling the delay with filler instead of something that leads to the answer; Never completing the sentence out loud, so viewers are unsure what the answer was; Using it for an answer that turns out to be ordinary
- **Variations:** Text version: on-screen text types out and stops mid-word; Comic interruption by another person or a pet, then the speaker resumes; Self-catch: 'Actually, I'll show you instead.'
- **Payoff requirement:** Complete the exact sentence within 10-15 seconds, reusing the same words so the loop visibly closes.
- **Ethics risk:** medium (Interrupt only to show something that builds toward the answer. Don't pad the gap, and always finish the sentence.)
- **Evidence:** [O] Information-gap theory (Loewenstein 1994); mid-sentence cuts have not been tested directly.

### CUR-009 · Unnamed Phenomenon

**Structure:** `There's a name for [EXPERIENCE THE VIEWER HAS HAD]. [WHAT KNOWING IT CHANGES OR WHO STUDIED IT].`

Describes a familiar but unlabelled experience and withholds its name. Recognition ('that happens to me') makes it self-relevant, and knowing a label exists without knowing it is a small, crisp gap. A label is satisfying because it makes a vague experience discussable.

- **Example:** There's a name for forgetting why you walked into a room, and psychologists have tested whether the doorway itself causes it.
- **First frame:** A person standing in a doorway holding an empty mug, looking around the kitchen blankly, on-screen text 'this has a name'.
- **Modalities:** spoken, text, visual · **Mechanisms:** self-relevance, information-gap, identity · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** education, science, facts-trivia, commentary
- **Strengths:** Highly relatable; viewers send it to people who 'always do this'; The payoff (a term) is short and memorable; Works for psychology, language, sport and gaming slang
- **Weaknesses:** Pop-psychology labels are often misused or are not real terms; If the term is famous (deja vu), there is no gap; The experience must be common in the target audience
- **Common mistakes:** Inventing a term or citing a 'syndrome' with no credible source; Overstating what the research found about the phenomenon; Putting the term in the on-screen text of frame 1
- **Variations:** Language: 'There's a word in [LANGUAGE] for [EXPERIENCE], and English doesn't have one.'; Trade slang: '[TRADE] workers have a word for [SITUATION].'; Sport or gaming: 'There's a name for that move.'
- **Payoff requirement:** Say the term by second 5-10, then explain what is actually known about it at its real strength, with the source in the caption.
- **Ethics risk:** medium (Only use terms that exist in a credible source, and describe research at its true strength (one study is one study).)
- **Evidence:** [O] Self-reference effect (Symons & Johnson 1997 meta-analysis) and information-gap theory (Loewenstein 1994); the format is untested.

### CUR-010 · Unnamed Single Lever

**Structure:** `One [SMALL UNNAMED CHANGE] - [ITS COST IN TIME OR MONEY] - is why [SPECIFIC IMPROVED OUTCOME].`

Announces that a single small change caused a concrete improvement and withholds what the change is. Low cost plus a concrete outcome makes the hidden lever feel valuable and easy to adopt, so the viewer stays to get it. Stating the cost narrows the gap.

- **Example:** One extra step - 90 seconds, no new ingredients - is why my rice never clumps anymore.
- **First frame:** A spoon lifting separate, glossy grains of rice from a steaming pot, on-screen text 'one 90-second step'.
- **Modalities:** spoken, text, visual · **Mechanisms:** information-gap, utility, specificity · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** tutorials, education, sports, technology, business
- **Strengths:** The promise of low effort and a visible result is compelling; The payoff object (the change) is easy to deliver early; Fits almost every how-to niche
- **Weaknesses:** Overused; many viewers expect an obvious tip; Outcomes slide easily into exaggeration; Single-cause claims oversimplify results that have several causes
- **Common mistakes:** Inflating the outcome ('changed my life'); Presenting a well-known tip as a secret; The 'one change' turns out to be three
- **Variations:** Subtraction: 'I stopped doing one thing and [OUTCOME].'; Wording: 'Changing one word in my [EMAIL OR PITCH] changed [MEASURED RESULT].'; Setting: 'One setting buried in [MENU] fixed [PROBLEM].'
- **Payoff requirement:** Name and show the change within 5 seconds of the hook, and show the evidence of the outcome by the end.
- **Ethics risk:** medium (The outcome must be real and typical, not your single best result, and a well-known tip should not be called a secret.)
- **Evidence:** [O]

### CUR-011 · Small Cause, Big Effect

**Structure:** `This [SMALL OR MUNDANE THING] is the reason [LARGE, SURPRISING OUTCOME]. [CAUSAL CHAIN WITHHELD].`

Shows a small cause and names a disproportionately large effect, withholding the chain between them. The mismatch in scale violates expectations, and the viewer stays to see how A could possibly lead to B.

- **Example:** This tiny unit label is the reason a NASA spacecraft was lost at Mars in 1999.
- **First frame:** Close-up of a printed spec sheet with the unit 'lbf s' circled in red, a small render of a spacecraft approaching a red planet in the corner, on-screen text 'lost because of this'.
- **Modalities:** spoken, visual, text · **Mechanisms:** expectation-violation, information-gap, contrast · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** history, science, technology, business, education, documentary
- **Strengths:** A scale mismatch is one of the clearest gap generators; Suits history, engineering, sport and business stories; The small object makes a concrete first frame
- **Weaknesses:** Real causal chains often have several causes, so single-cause framing can oversimplify; Needs careful research of the chain; Can slide into 'butterfly effect' cliché
- **Common mistakes:** Claiming sole causation when the official record lists several factors; Choosing a chain with so many steps the payoff runs past a minute; Opening on context instead of on the small object
- **Variations:** Personal project: 'This [MUNDANE ITEM] turned into [WILD END RESULT].'; Reverse order: show the huge outcome first, then 'it started with this'; Cost version: 'A [CHEAP PART] cost [BIG CONSEQUENCE].'
- **Payoff requirement:** Walk the chain in 2-4 clear steps and reach the big outcome by about second 30 of a 45-second video, naming other contributing causes where they exist.
- **Ethics risk:** medium (Many failures and successes had several causes; say so when the 'one small thing' is one factor among many. Treat accidents with real victims with care.)
- **Evidence:** [O]

### CUR-012 · The Untold Second Half

**Structure:** `Everyone knows [FAMOUS PART OF THE STORY]. Fewer people know [HINT AT THE LESSER-KNOWN PART].`

Anchors on a story the viewer already knows, then signals an adjacent part they don't. Prior knowledge puts the viewer in the 'know a little' zone where curiosity tends to peak, and the familiar anchor means the first line needs no setup.

- **Example:** Everyone knows the Titanic hit an iceberg. Fewer people know another ship was close enough to see its distress rockets.
- **First frame:** Illustration of the Titanic listing at night, a second ship's lights circled on the dark horizon, on-screen text 'who was watching?'.
- **Modalities:** spoken, text, visual · **Mechanisms:** information-gap, novelty, narrative-transportation · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** history, storytelling, documentary, facts-trivia, education, sports
- **Strengths:** Borrowed familiarity: no setup is needed; Works for famous films, games, sports moments and inventions; Lends itself to a series ('the other half of...')
- **Weaknesses:** 'Almost nobody knows' is often false, and knowledgeable viewers say so; Lesser-known parts are sometimes lesser-known because they are dull; Famous topics are crowded with similar videos
- **Common mistakes:** Claiming 'nobody knows' about something widely covered; Retelling the famous part at length before the new part; Choosing a 'hidden' detail that historians dispute
- **Variations:** Aftermath: 'What happened to [PERSON] after [FAMOUS MOMENT]?'; Prequel: 'The story of [FAMOUS THING] starts [NUMBER] years earlier.'; Word origin: '[COMMON WORD] used to mean [HINT].'
- **Payoff requirement:** Deliver the lesser-known part within the first 10 seconds and spend the rest of the video on it, not on the famous part.
- **Ethics risk:** medium (Check that the 'untold' part is documented, not a rumour, and avoid sensationalising tragedies with real victims.)
- **Evidence:** [O] Curiosity follows an inverted U with prior confidence in trivia studies (Kang et al. 2009), which fits anchoring on partial knowledge; the format itself is untested.

### CUR-013 · The Price Mismatch

**Structure:** `This [ORDINARY-LOOKING ITEM] costs [SURPRISING PRICE OR PRICE COMPARISON]. [HINT AT WHY].`

Puts an ordinary-looking object next to a price that doesn't fit it. Value incongruity is readable at a glance and money adds stakes; the viewer stays for the justification, which is usually labour, rarity or a hidden quality.

- **Example:** This little jar of red threads costs more per gram than silver, and you can grow it in a pot on a balcony.
- **First frame:** A small glass jar of saffron threads on a kitchen scale beside a silver coin, handwritten price tags on masking tape, on-screen text 'more per gram than silver'.
- **Modalities:** visual, text, spoken · **Mechanisms:** expectation-violation, information-gap, contrast, specificity · **Best lengths:** 15-30s, 30-60s
- **Categories:** business, education, facts-trivia, reviews, product-demo, science
- **Strengths:** Money creates instant stakes; A comparison anchor (silver, a car, a month's rent) translates odd prices; Works for food, craft, collectibles, tech and sports gear
- **Weaknesses:** Prices change, so the claim can go stale; Regional price differences start arguments; Can read as an advert or as showing off
- **Common mistakes:** Quoting one extreme listing as 'the price'; Not dating the price; Ignoring the cheaper versions that viewers will point out
- **Variations:** Reverse: 'This [IMPRESSIVE-LOOKING ITEM] costs [TINY PRICE].'; Same product, two prices: 'Identical [ITEM], [NUMBER] times the price.'; Per-unit flip: price per gram, per hour of use, per wear
- **Payoff requirement:** Explain what drives the price (labour, rarity, process) by mid-video, with the source and date of the price on screen.
- **Ethics risk:** medium (Use typical, dated, sourced prices; don't cherry-pick extreme listings, and disclose any affiliate or sponsor link.)
- **Evidence:** [O]

### CUR-014 · The Apparent Paradox

**Structure:** `[TRUE STATEMENT A]. [TRUE STATEMENT B THAT SEEMS TO CONTRADICT A]. Both are true.`

Presents two facts that seem incompatible. Berlyne called this conceptual conflict: the incongruity arouses curiosity until it is resolved. The resolution usually hinges on a hidden definition or frame of reference, which teaches a real concept.

- **Example:** Everest is the highest mountain on Earth. But the summit farthest from Earth's centre belongs to a different mountain, more than 2,500 metres shorter.
- **First frame:** Two mountain silhouettes side by side, one labelled '8,849 m', the other '?', with arrows drawn from a globe's centre to each peak, on-screen text 'both true'.
- **Modalities:** spoken, text · **Mechanisms:** expectation-violation, information-gap, contrast · **Best lengths:** 15-30s, 30-60s
- **Categories:** science, education, facts-trivia, history
- **Strengths:** A strong intellectual hook for science and logic audiences; The resolution teaches a transferable idea (reference frames, definitions); Comment debates before the reveal
- **Weaknesses:** Hard to state both facts briefly; Wordplay 'paradoxes' feel cheap; Needs precise wording to stay true
- **Common mistakes:** Using a contested claim as one of the 'true' statements; Resolving it with jargon instead of a picture; Dropping the qualifier that keeps a statement true
- **Variations:** '[THING] is both [A] and [B].'; Visual paradox: show the object and narrate both facts over it; Personal paradox: 'I [DID MORE] and got [LESS].' resolved by one mechanism
- **Payoff requirement:** Resolve the contradiction (name the hidden definition or reference frame) by about 60% of runtime, with a diagram if possible.
- **Ethics risk:** low
- **Evidence:** [O] Conceptual conflict and incongruity as drivers of curiosity (Berlyne 1960); untested on short-form.

### CUR-015 · Solved Everyday Annoyance

**Structure:** `I finally found out why [COMMON ANNOYANCE THE VIEWER HAS]. It isn't [THE USUAL SUSPECT].`

Names a frustration the viewer already has and has wondered about, and announces the answer. The gap already exists in the viewer's head, so the hook activates curiosity rather than creating it; ruling out the obvious culprit makes the true cause feel new.

- **Example:** I finally figured out why my homemade pizza is always pale underneath, and it isn't the dough.
- **First frame:** A hand lifting a slice of homemade pizza to show a pale, floppy underside, on-screen text 'finally solved'.
- **Modalities:** spoken, visual, text · **Mechanisms:** self-relevance, information-gap, utility · **Best lengths:** 15-30s, 30-60s
- **Categories:** tutorials, education, science, technology
- **Strengths:** Targets exactly the viewers who have the problem; High save and share potential; Clear payoff: the cause plus the fix
- **Weaknesses:** Narrow: viewers without the annoyance scroll on; The fix has to work in most viewers' setups, not just yours; Overlaps with generic tips content
- **Common mistakes:** Choosing an annoyance few people have; Ruling out a 'usual suspect' that is actually a major cause; Showing the fix without the before
- **Variations:** Device: 'I finally found out why my [DEVICE] keeps [ANNOYING BEHAVIOUR].'; Second person: 'The reason your [THING] always [PROBLEM] isn't [GUESS].'; Family argument: 'My whole family argued about why [X]. Here's who was right.'
- **Payoff requirement:** Name the cause within 5-10 seconds, demonstrate the fix and show the fixed result before the end.
- **Ethics risk:** low
- **Evidence:** [O]

### CUR-016 · Not What It Looks Like

**Structure:** `This is not [THE OBVIOUS IDENTITY OF WHAT IS ON SCREEN]. [PAUSE]. [REAL IDENTITY WITHHELD UNTIL THE CLOSER SHOT].`

Shows a clear image and denies its obvious identity. The clash between what the eye reports and what the voice says forces a second look (expectation violation), and the viewer stays for the real identity.

- **Example:** This is not snow. Look closer.
- **First frame:** Wide shot at sunrise of a field and fence line covered in a white, shimmering blanket, on-screen text 'not snow'.
- **Modalities:** visual, text, spoken · **Mechanisms:** expectation-violation, visual-salience, information-gap · **Best lengths:** under-15s, 15-30s
- **Categories:** science, documentary, facts-trivia, education, entertainment
- **Strengths:** Forces a second look in the first seconds; Nature, food art, miniatures and illusions supply material; Works muted
- **Weaknesses:** Needs a genuinely deceptive real image; Saturated in 'is it cake' style trends; Edited or AI images destroy trust if discovered
- **Common mistakes:** Using an image that is obviously not the thing; Using AI-generated or doctored footage without disclosure; Holding a simple reveal for too long
- **Variations:** Scale denial: 'This is not a mountain range.' (a macro shot of salt crystals); Food: 'None of this is [FOOD].'; Sound: 'That's not a bird.'
- **Payoff requirement:** Reveal the real identity within 3-6 seconds with a closer shot, a touch or a cut that proves it (here: macro of spider silk strands after a flood).
- **Ethics risk:** medium (Footage must be real or clearly labelled as edited or AI-made, and the denial must be literally true.)
- **Evidence:** [O] Surprise and incongruity as drivers of curiosity (Berlyne 1960); untested as a hook format.

### CUR-017 · Reaction Without Stimulus

**Structure:** `[SUBJECT'S STRONG REACTION ON CAMERA] + '[CONTEXT THAT MAKES THE REACTION UNEXPECTED].' [WHAT CAUSED IT IS OFF SCREEN].`

Opens on a face reacting strongly to something the viewer cannot see. Faces and emotional expressions draw attention, and a reaction without a visible cause leaves a gap about the stimulus. It inverts suspense: the subject knows and the viewer doesn't.

- **Example:** My grandad has refused every vegan dish for 71 years. This is his face at bite two.
- **First frame:** Close-up of an elderly man mid-chew, eyebrows shooting up, fork still raised; the plate is out of frame. On-screen text 'bite two'.
- **Modalities:** visual, spoken, text · **Mechanisms:** information-gap, emotional-arousal, visual-salience · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** entertainment, comedy, reviews, storytelling, product-demo
- **Strengths:** Faces and emotion are reliable scroll-stoppers; Builds a natural 'see it for yourself' payoff; The reaction frame doubles as the cover image
- **Weaknesses:** Staged reactions are easy to spot and damage trust; Needs a real, strong reaction caught on camera; The stimulus must justify the reaction or the payoff feels cheap
- **Common mistakes:** Faking or exaggerating the reaction; Showing the stimulus first and the reaction second, which removes the gap; Filming and posting people without their consent
- **Variations:** Animal reaction: a pet's double-take at something off screen; Crowd reaction: an audience gasp with the stage withheld; Expert reaction: a chef's or mechanic's face on seeing someone's work
- **Payoff requirement:** Show the stimulus within 3-8 seconds, then replay the reaction so viewers see cause and effect together.
- **Ethics risk:** high (Reaction formats invite staging. Reactions must be genuine and the subject must consent; never present acted reactions as real or exaggerate them in the edit.)
- **Evidence:** [O] Faces and emotional expressions attract attention preferentially in vision research; the hook format is untested.

### CUR-018 · The Unnamed Subject

**Structure:** `[SURPRISING ATTRIBUTE OF A PERSON, PLACE OR THING] - and you've [USED OR SEEN] [THEIR WORK]. [IDENTITY WITHHELD].`

Describes a subject through surprising attributes and withholds who or what it is. Viewers start guessing, and the link to their own life ('you've used it') adds self-relevance. The name is the payoff, so the gap is clear and short.

- **Example:** A dentist helped invent one of the sweetest treats at every fair. You've probably eaten it off a stick.
- **First frame:** A sepia portrait of a man in an 1890s suit with his face cropped out, a vintage dentist's chair beside him, on-screen text 'a dentist invented this'.
- **Modalities:** spoken, text, visual · **Mechanisms:** information-gap, self-relevance, expectation-violation · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** history, facts-trivia, education, storytelling, business
- **Strengths:** A guessing game without asking a question; Pairs well with archival images; Irony (a dentist and candy floss) adds humour
- **Weaknesses:** Famous subjects are guessed instantly; Obscure subjects give no 'aha' unless the thing they made is famous; Attribution needs care: co-inventors are often left out
- **Common mistakes:** A frame-1 clue that names the thing; Giving sole credit when it was shared; Dragging the clues out past the point of interest
- **Variations:** Place: 'This town [REMARKABLE FACT]. You've almost certainly [CONNECTION].'; Company or product origin told without the brand name until the end; Clue ladder: three clues of increasing obviousness
- **Payoff requirement:** Name the subject by second 8-15 and add one fact that makes the reveal satisfying (the irony or the contrast).
- **Ethics risk:** low
- **Evidence:** [O]

### CUR-019 · The Hidden Rule

**Structure:** `There's a rule in [PLACE, ACTIVITY OR COMMUNITY] that [OUTSIDERS DON'T KNOW] - and breaking it [HINT AT THE CONSEQUENCE].`

Claims an unseen rule governs a familiar activity and hints at the cost of breaking it. Rules imply insider knowledge and social stakes, so the viewer wants the rule out of curiosity and to avoid embarrassment (loss aversion).

- **Example:** Tournament chess has a rule about which hand you use, and breaking it can get you penalised.
- **First frame:** Over-the-shoulder shot at a tournament board: one hand moving a knight while the other hovers over the chess clock, on-screen text 'which hand?'.
- **Modalities:** spoken, text, visual · **Mechanisms:** information-gap, loss-aversion, identity · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** sports, gaming, education, facts-trivia, tutorials
- **Strengths:** Appeals to beginners (avoid the mistake) and experts (prove they know it); Every niche has rules and etiquette: kitchens, gyms, sports, travel; The payoff is crisp and checkable
- **Weaknesses:** Regional or outdated rules start disputes; If the rule is obvious, there's no payoff; Etiquette 'rules' are often opinions dressed as facts
- **Common mistakes:** Presenting a personal etiquette preference as an official rule; Exaggerating the penalty; Not naming the rulebook or authority
- **Variations:** Unwritten etiquette: 'There's an unwritten rule in [PLACE] about [HINT].'; Travel: 'In [COUNTRY], [ACTION] means something you'd never guess.'; Game rule: 'There's a rule in [GAME] most players have never read.'
- **Payoff requirement:** State the rule and its source (rulebook article, official guidance) within 10 seconds, then show it in practice.
- **Ethics risk:** low
- **Evidence:** [O]

### CUR-020 · Identical Pair, Different Outcome

**Structure:** `[TWO ITEMS THAT LOOK IDENTICAL]. Same [CONTROLLED INPUTS]. One [GOOD OUTCOME], one [BAD OUTCOME]. The difference [HINT AT WHERE OR WHEN].`

Puts two near-identical things side by side with opposite outcomes. The contrast draws the eye, and naming the controlled inputs ('same flour, same oven') leaves one hidden variable as the only gap. Viewers scan the frame for the difference.

- **Example:** Same flour, same oven, same recipe. One loaf rose, one didn't. The difference happened before the oven was even on.
- **First frame:** Two loaves side by side on a wooden board, one tall and domed, one flat and dense, an identical bag of flour behind each, on-screen text 'same recipe'.
- **Modalities:** visual, spoken, text · **Mechanisms:** contrast, information-gap, concreteness · **Best lengths:** 15-30s, 30-60s
- **Categories:** tutorials, science, experiments, education, sports, technology
- **Strengths:** Visual contrast reads instantly, even muted; Teaches one variable cleanly; Viewers guess the variable in the comments
- **Weaknesses:** Requires actually making both versions; If the difference is visible, there is no gap; Close to before-and-after content, so it needs the 'same inputs' line to stand apart
- **Common mistakes:** Changing more than one variable and crediting the result to one; Deliberately ruining the 'bad' version; Giving away the variable in the caption
- **Variations:** Two people, same workout, different results: the variable is technique; Two identical-looking products, very different lifespans; Two screenshots, one setting changed
- **Payoff requirement:** Name the single difference by mid-video, show it happening side by side, and end on both results again.
- **Ethics risk:** medium (Change only the variable you claim, and don't sabotage the 'bad' version to make the difference look bigger.)
- **Evidence:** [O]

## mystery

_Suspense, delayed reveals, unexplained events, investigations_

### MYS-001 · Unexplained Event Report

**Structure:** `In [YEAR], in [PLACE], [STRANGE EVENT]. [WHAT MAKES IT HARD TO EXPLAIN].`

Reports a real, dated event that resists an easy explanation. A specific date and place signal that it really happened, and the unexplained element opens a suspenseful gap; viewers stay for the evidence and the competing explanations.

- **Example:** In July 1518, people in Strasbourg started dancing in the streets, and some reportedly kept going for days.
- **First frame:** A woodcut-style illustration of figures dancing in a cobbled square, the camera slowly pushing in, on-screen text 'Strasbourg, 1518'.
- **Modalities:** spoken, visual, text · **Mechanisms:** information-gap, novelty, concreteness, narrative-transportation · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** history, documentary, storytelling, facts-trivia, science, education
- **Strengths:** Real events carry built-in credibility and stakes; History, science and nature give a deep supply of cases; Suits multi-part series
- **Weaknesses:** Many 'unexplained' events have good explanations, so the framing can mislead; Needs careful sourcing; secondary retellings drift; Long, complex cases compress badly into 30 seconds
- **Common mistakes:** Calling something unexplained when historians or scientists have a leading explanation; Ending with only 'nobody knows' and no evidence; Using AI images or reconstructions presented as historical records
- **Variations:** Open case: '[NUMBER] years later, [CASE] is still open. Here's what is actually known.'; Natural recurring event: 'Every [SEASON], [PLACE] [STRANGE EVENT].'; Recent: an odd news event plus what investigators have found so far
- **Payoff requirement:** By the last third, set out the leading explanations with their evidence and say plainly what is known, what is debated and what is unknown.
- **Ethics risk:** medium (Don't present solved or well-explained events as unexplained, label reconstructions and AI imagery, and treat real victims and their families with dignity.)
- **Evidence:** [O] Structural-affect theory of stories (Brewer & Lichtenstein 1982) links withheld outcomes and causes to suspense and curiosity; not tested on short-form.

### MYS-002 · Found Object Origin Hunt

**Structure:** `I found [SPECIFIC OBJECT] in [UNEXPECTED PLACE]. [THE CLUE THAT MAKES IT STRANGE]. So I tracked down [WHERE IT CAME FROM OR WHOSE IT WAS].`

A physical object with an unknown history becomes a case. The object is concrete and on screen, and an oddly specific clue (a date, a name, a number) narrows the question and promises the investigation will reach somewhere definite.

- **Example:** Behind the skirting board of my 1930s flat I found a tin with 14 keys and a 1952 tram ticket. It took me a month to find out whose it was.
- **First frame:** A dusty biscuit tin open on bare floorboards, a tangle of old keys and a yellowed tram ticket on top, lit by a phone torch, on-screen text 'found in my wall'.
- **Modalities:** visual, spoken, text · **Mechanisms:** information-gap, concreteness, narrative-transportation, novelty · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** documentary, history, storytelling, entertainment
- **Strengths:** Authentic finds are shareable and invite viewers to help; Each investigation step is a natural mid-video beat; Works as a series that viewers follow
- **Weaknesses:** Real finds are rare, which tempts staging; The answer is often mundane; Archive research can take weeks
- **Common mistakes:** Staging or planting a find; Implying a dramatic history without evidence; Publishing private details about living people or their families
- **Variations:** Note: 'Someone left this on my [CAR OR DOOR]: [CRYPTIC TEXT].'; Second-hand: 'This came inside a [CHEAP ITEM] from a charity shop.'; Digital: an old camera roll, hard drive or voicemail tape
- **Payoff requirement:** Show at least one real investigative step by mid-video, and give an answer (or an honest 'still unknown' with what was ruled out) by the end or in a clearly labelled part 2.
- **Ethics risk:** high (This format invites staging. Never plant a find or invent its history, get consent before naming families, and say so when the answer is ordinary.)
- **Evidence:** [O]

### MYS-003 · What Happens Next Setup

**Structure:** `[SUBJECT] is [N] seconds away from [TRIGGER] for the first time. [OUTCOME UNKNOWN TO EVERYONE, WITHHELD UNTIL IT HAPPENS].`

Shows a subject on the brink of a first encounter whose result nobody, creator included, can predict, and promises the moment within a stated number of seconds. Anticipation of an uncertain outcome is suspense in its simplest form, and because the promised wait is short, staying costs the viewer almost nothing. Unlike a demonstration, the outcome is not known or described in advance.

- **Example:** My parrot is five seconds away from seeing a mirror for the first time. Nobody knows what she'll do, including me.
- **First frame:** A green parrot on a perch, head cocked, as a hand slides a small mirror in from the edge of the frame, on-screen text 'first time'.
- **Modalities:** visual, movement, text · **Mechanisms:** anticipation, information-gap, motion-salience · **Best lengths:** under-15s, 15-30s
- **Categories:** entertainment, comedy, science, experiments, challenges
- **Strengths:** Very low ask: the payoff is seconds away; Works for animals, children, physics and machines; A surprising outcome loops naturally
- **Weaknesses:** Lives or dies on the outcome being interesting; Often overpromised; Needs real footage of the actual outcome
- **Common mistakes:** Promising drama when the reaction is mild; Cutting footage to manufacture an outcome; Padding the wait with slow motion
- **Variations:** Freeze-frame just before the outcome with 'wait for it'; Countdown: '[NUMBER] seconds before [EVENT].'; Point of no return: the moment something tips, launches or lets go
- **Payoff requirement:** Show the outcome within the time promised (ideally under 10 seconds), in footage continuous enough to be believable, then replay the key moment.
- **Ethics risk:** medium (Don't cut or stage footage to manufacture an outcome, and don't frighten or distress animals or people for a reaction.)
- **Evidence:** [O] Suspense as anticipation of a withheld outcome (Brewer & Lichtenstein 1982); untested on short-form.

### MYS-004 · Viewer Knows, Subject Doesn't

**Structure:** `[SUBJECT] has no idea [WHAT THE VIEWER CAN SEE IS ABOUT TO HAPPEN].`

Gives the viewer information the on-screen subject lacks: the party behind the door, the twist on its way. This is suspense in Hitchcock's sense (the viewer knows the event is coming but not exactly when or how the subject will react), and it holds viewers until the subject finds out.

- **Example:** My dad has no idea the whole street is waiting behind that door for his 70th.
- **First frame:** A hallway shot: in the background a man carries shopping up the path toward the front door; in the foreground dozens of neighbours crouch in silence holding balloons. On-screen text 'he has no idea'.
- **Modalities:** visual, text, spoken · **Mechanisms:** anticipation, emotional-arousal, narrative-transportation · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** entertainment, storytelling, comedy, challenges
- **Strengths:** Strong emotional payoff (surprise, joy, laughter); The setup frame is visually rich and readable; Widely shared in family and community circles
- **Weaknesses:** Needs a real event and careful camera placement; The same structure powers cruel pranks; The reaction may be smaller than the build-up
- **Common mistakes:** Using it for humiliation pranks; Staging a 'surprise' the subject knew about; Long waiting footage before the moment of discovery
- **Variations:** Comic: 'He doesn't know the cat is behind the curtain.'; Gift reveal: 'She thinks it's a [SMALL THING].'; Historical dramatic irony with archive footage (handled with care)
- **Payoff requirement:** Show the moment of discovery and the genuine reaction within the time the setup implies (usually under 20 seconds).
- **Ethics risk:** medium (Use it for kind surprises. Don't humiliate or distress people, never fake the subject's ignorance, and get consent before posting.)
- **Evidence:** [O] Suspense from viewer foreknowledge is central to Zillmann's suspense theory; not tested on short-form.

### MYS-005 · Clue-by-Clue Investigation

**Structure:** `Using only [LIMITED EVIDENCE], I worked out [WHERE, WHEN OR WHO]. Clue one: [FIRST CLUE].`

Frames the video as a deduction from limited evidence and starts handing over clues at once. The constraint ('only the shadows') makes the solve impressive, and each clue is a small payoff that moves the gap forward. Viewers play detective alongside.

- **Example:** Using only a shadow, a shop sign and the shape of a number plate, I found where this 1970s holiday photo was taken. Clue one: the shadow.
- **First frame:** A faded square 1970s photo of a family on a seafront, a red circle drawn around a long shadow on the pavement, on-screen text 'clue 1'.
- **Modalities:** visual, spoken, text · **Mechanisms:** information-gap, anticipation, specificity · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** documentary, history, education, entertainment, technology
- **Strengths:** Teaches a method while entertaining; Viewers send in their own mysteries, which feeds a series; Each clue is a built-in retention beat
- **Weaknesses:** Needs real research and sound reasoning; Dangerous with recent photos of private people; Weak clue logic gets picked apart in comments
- **Common mistakes:** Locating or identifying private individuals; Skipping the reasoning so the answer feels arbitrary; Revealing the answer before the clues
- **Variations:** When: date a photo from the objects in it; Who made it: identify a maker from marks or stamps; Viewer-submitted mystery photos, solved on camera
- **Payoff requirement:** Explain each clue quickly (one every 5-10 seconds) and finish with the answer plus a confirming source (map match, archive record).
- **Ethics risk:** medium (Only investigate historical, public or consenting subjects. Never locate or identify private people from their photos.)
- **Evidence:** [O]

### MYS-006 · Records Don't Match

**Structure:** `[OFFICIAL RECORD, LABEL OR MAP] says [X]. [PHYSICAL EVIDENCE] says [Y]. One of them is wrong.`

Sets two sources against each other. Unlike a paradox, one claim must be false, so the conflict poses a clear question (which one, and why?) with an investigative payoff. Physical evidence the viewer can see makes the case concrete.

- **Example:** The plaque says this bridge was built in 1842. The bolts holding it together weren't made until the 1890s.
- **First frame:** Split view: a weathered bronze plaque reading '1842' and a close-up of a machine-made hex bolt on rusted iron girders, on-screen text 'one of these is wrong'.
- **Modalities:** visual, spoken, text · **Mechanisms:** conflict, information-gap, concreteness · **Best lengths:** 30-60s, 60-90s
- **Categories:** history, documentary, education, science
- **Strengths:** Clear stakes: truth against error; Evidence the viewer can see; Teaches source criticism
- **Weaknesses:** Interpreting evidence correctly needs expertise; The resolution is often 'it was repaired later'; Accusatory framing can be unfair to the source
- **Common mistakes:** Assuming fraud when renovation or a clerical error explains it; Misreading the physical evidence; Accusing an institution of lying without evidence
- **Variations:** Phantom map feature: an island charted for decades that a ship sailed straight through; Label against lab test: 'The label says [X]. The test says [Y].'; Two eyewitness accounts of the same moment
- **Payoff requirement:** Explain which source is wrong and why, with evidence, by the end; if unresolved, say exactly what would resolve it.
- **Ethics risk:** medium (Don't accuse people or organisations of lying when error or later repair explains the mismatch; show your evidence.)
- **Evidence:** [O]

### MYS-007 · Last Known Moment

**Structure:** `This is [ONE OF] the last [PHOTOS, RECORDINGS OR SIGHTINGS] of [SUBJECT] before [DISAPPEARANCE OR CHANGE].`

Presents an artefact from just before something changed. The viewer reads the image for clues, and knowing that a loss follows adds emotional weight. Knowing the outcome need not kill interest: in one study, short stories with spoilers were enjoyed as much or more.

- **Example:** This is one of the last photos of Shackleton's ship before the ice crushed her. In 2022, she was found three kilometres down.
- **First frame:** A black-and-white photo of a three-masted ship locked in pack ice, the camera pushing slowly toward the masts, on-screen text '1915'.
- **Modalities:** visual, spoken, text · **Mechanisms:** emotional-arousal, information-gap, narrative-transportation · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** history, documentary, storytelling, science, sports
- **Strengths:** Archive material gives instant gravity; Combines mystery and emotion; Works for history, ecology (the last of a species), buildings and discontinued products
- **Weaknesses:** Easily exploitative when real people died or vanished; Archive rights can be a problem; The sombre tone doesn't fit every audience or feed
- **Common mistakes:** Treating tragedies as entertainment without context or respect; Claiming 'the last photo' without verifying it; Adding colourisation or sound effects without disclosure
- **Variations:** Last of a kind: 'This is the last [ANIMAL OR MACHINE] of its kind.'; Place: 'This street, the day before [EVENT].'; Product: 'The final [PRODUCT] off the line.'
- **Payoff requirement:** Tell what happened next and what is known now (recovery, findings) by the last third, with dates and sources.
- **Ethics risk:** medium (Verify 'last' claims (say 'one of the last' if unsure), treat victims and families with dignity, and disclose colourisation or reconstruction.)
- **Evidence:** [O] Spoilers did not reduce, and sometimes increased, enjoyment of short stories in Leavitt & Christenfeld 2011 (single study, printed stories).

### MYS-008 · Recurring Anomaly Hunt

**Structure:** `Every [INTERVAL], [STRANGE RECURRING PHENOMENON] happens in [PLACE]. I [SET UP A METHOD] to find the cause.`

Describes a repeating personal anomaly and announces a method for catching it. Because it recurs, it can be caught on camera, and the method promises a real answer rather than speculation. Viewers stay for the catch.

- **Example:** Every night at 2:40 a.m., my kitchen makes one loud click. I taped three microphones around it to find out what it is.
- **First frame:** A dark kitchen lit by a laptop showing an audio waveform with a single spike labelled '2:40 a.m.', three small microphones taped to the cupboards.
- **Modalities:** audio, visual, spoken · **Mechanisms:** information-gap, anticipation, concreteness · **Best lengths:** 30-60s, 60-90s
- **Categories:** science, documentary, entertainment, experiments, technology
- **Strengths:** Everyone has a strange noise or habit at home, so it's relatable; The method adds a science-literacy angle; Ordinary answers (a cooling pipe, a pet) are still satisfying
- **Weaknesses:** The answer may be boring; Investigation footage is long and needs tight editing; Paranormal framing tempts exaggeration
- **Common mistakes:** Framing it as paranormal for clicks; Never revealing the cause; Faking or adding the anomaly in post
- **Variations:** Pet behaviour: 'Every evening my dog stares at the same corner.'; Escalation: 'First [ODD THING], then [ODDER THING], then [ODDEST THING].'; Neighbourhood: a sound the whole street hears
- **Payoff requirement:** Show the anomaly being captured and its cause identified by the end, with the recording or footage as evidence.
- **Ethics risk:** medium (Don't imply supernatural causes you don't believe in, don't fake the anomaly, and report an ordinary answer honestly.)
- **Evidence:** [O]

### MYS-009 · Unopened Container Reveal

**Structure:** `This [BOX, SAFE, ROOM OR CAPSULE] hasn't been opened since [DATE]. [WHO SEALED IT OR WHY NOBODY CAN OPEN IT].`

A sealed space with a known closing date implies contents frozen in time. Uncertainty about the contents, plus the certainty that it will be opened, builds suspense, and the opening itself is a strong visual payoff.

- **Example:** This safe came with our farmhouse. The last owner left in 1987, and nobody has the code.
- **First frame:** A heavy green iron safe in a barn, dust on the dial, a locksmith's tool bag open beside it, on-screen text 'unopened since 1987'.
- **Modalities:** visual, spoken, text · **Mechanisms:** anticipation, information-gap, stakes · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** entertainment, history, documentary, storytelling
- **Strengths:** The opening moment is an obvious climax; Works live or as a two-part series; The time-capsule angle adds nostalgia
- **Weaknesses:** Contents are usually disappointing; The format is notorious for staged contents; Opening can take a long time to film
- **Common mistakes:** Hyping 'treasure', then showing old paperwork with no context; Planting or swapping contents; Opening someone else's property without permission
- **Variations:** Slow approach: the camera moving toward a locked door or attic hatch; Time capsule opened on schedule; Sealed vintage product opened for the first time (a boxed game, a tin)
- **Payoff requirement:** Open it on camera within the video (or a clearly labelled part 2) and show the contents unedited, with context for anything found.
- **Ethics risk:** high (This format invites staging. Never plant or swap contents, don't hype treasure you haven't seen, get the owner's permission, and if it's empty, show it empty.)
- **Evidence:** [O]

### MYS-010 · Strange Footage Verified

**Structure:** `This clip of [IMPOSSIBLE-LOOKING EVENT] keeps going round. I tracked down [WHERE, WHEN OR HOW] it was filmed.`

Starts from footage viewers may already have seen and doubted. It turns passive scepticism into an investigation with a binary question (real or not?), and each verification step is a beat on the way to a verdict.

- **Example:** This clip of a lake 'boiling' with no heat source keeps showing up on my feed. I found where it was filmed, and what's actually coming up through the water.
- **First frame:** A phone-screen recording of the viral clip, bubbles erupting across a still lake, a magnifying-glass graphic over it, on-screen text 'real?'.
- **Modalities:** visual, spoken, text · **Mechanisms:** information-gap, conflict, novelty · **Best lengths:** 30-60s, 60-90s
- **Categories:** science, news, documentary, technology, commentary, education
- **Strengths:** Rides existing attention on a circulating clip; Teaches media literacy; Ends with a clear verdict
- **Weaknesses:** Using the original clip raises credit and rights questions; Verification is sometimes inconclusive; Viral topics go stale quickly
- **Common mistakes:** Reusing the original clip without credit or permission; Declaring it fake without evidence; Replaying the false claim so often that it becomes the takeaway
- **Variations:** AI check: 'Is this footage AI? Here are the tells.'; Old photo authenticity: who took it and when; Claim in a clip: tracing a viral statement to its original source
- **Payoff requirement:** Give a clear verdict (real, staged, edited, misattributed or unknown) with the evidence by the end, and keep the verdict on screen so it travels with clips of the video.
- **Ethics risk:** medium (Credit the original, state the verdict clearly so the false version isn't the takeaway, and don't accuse a creator of faking without evidence.)
- **Evidence:** [O] Corrections work better when they supply an alternative explanation rather than only 'false' (Lewandowsky et al. 2012); this concerns belief correction, not watch time.

### MYS-011 · Suspect Lineup

**Structure:** `Someone [DID STRANGE THING]. The suspects: [A], [B] and [C]. [HOW THE CULPRIT WILL BE CAUGHT].`

Lists candidates up front and lets the viewer back one. The lineup gives each viewer a personal stake (their guess), turning the reveal into a test of their prediction, and suspects with personalities add comedy.

- **Example:** Something has been eating only the ripe tomatoes in my garden. Suspects: the neighbour's cat, a fox and my own dog. One trail camera.
- **First frame:** Three printed 'mugshot' photos (a ginger cat, a fox, a golden retriever) pinned above a bitten tomato on a garden table, on-screen text 'who did it?'.
- **Modalities:** visual, spoken, text · **Mechanisms:** anticipation, humor, information-gap · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** comedy, entertainment, storytelling, documentary
- **Strengths:** Built-in participation: viewers post their guesses; Comedy potential with pets and family; A clear, filmable payoff
- **Weaknesses:** If one suspect is obviously guilty, there's no suspense; Needs real evidence for the reveal; Human suspects can turn into public blame
- **Common mistakes:** Naming real people (neighbours, co-workers) as suspects without consent; Faking the culprit footage; Listing more suspects than viewers can remember (keep to three)
- **Variations:** Household: 'Who keeps leaving the freezer open?'; Ingredient: 'Which ingredient ruined the cake? Suspects: [A], [B], [C].'; Historical whodunnit with documented suspects
- **Payoff requirement:** Reveal the culprit with evidence (footage or a test) by the end and acknowledge who guessed right.
- **Ethics risk:** medium (Don't name or shame real people as suspects without their consent, and the evidence footage must be real.)
- **Evidence:** [O]

### MYS-012 · Hidden Message Decoded

**Structure:** `There's a hidden [IMAGE, MESSAGE OR SYMBOL] in [WORK OR OBJECT]. [HOW IT WAS HIDDEN - ANGLE, LIGHT OR CODE].`

Claims something was deliberately concealed in a known work and hints at how to see it. Deliberate concealment implies intent and a story behind it, and the method promises a visual 'click' when the message appears.

- **Example:** There's a skull hidden in this 1533 painting, and you can only see it from one spot in the room.
- **First frame:** A full painting of two richly dressed men with a strange grey smear across the floor at the bottom, the smear faintly outlined, on-screen text 'look at the floor'.
- **Modalities:** visual, spoken, text · **Mechanisms:** information-gap, visual-salience, novelty · **Best lengths:** 15-30s, 30-60s
- **Categories:** history, education, facts-trivia, documentary, gaming
- **Strengths:** A visual 'aha' moment; Art, film, logos, banknotes and games supply examples; Rewatchable: viewers go back to find it themselves
- **Weaknesses:** Famous examples are well known; Many 'hidden messages' are pareidolia or fan myths; Needs high-resolution images and the rights to show them
- **Common mistakes:** Presenting fan theories as the creator's intent; Claiming secret symbolism without documentation; Using low-resolution images where the detail is invisible on a phone
- **Variations:** Logo with a hidden shape; Game Easter egg and how players found it; Cipher or code decoded step by step on screen
- **Payoff requirement:** Make the hidden element clearly visible (change the angle, overlay, decode) within 5-10 seconds of the hook, then explain who hid it and why, if that is known.
- **Ethics risk:** medium (Separate documented intent from fan theory, and don't claim hidden symbolism without evidence.)
- **Evidence:** [O]

### MYS-013 · Unattended Camera Timestamp

**Structure:** `I left a camera running in [PLACE] for [DURATION]. At [TIMESTAMP], [HINT THAT SOMETHING UNEXPECTED APPEARED].`

Unattended footage feels unscripted because nobody controlled what appeared in it. A precise timestamp signals that something definite happened at a definite moment, giving the viewer an exact gap to wait for.

- **Example:** I left a camera by the hollow log at the bottom of my garden for 30 nights. On night 19, at 3:12 a.m., something new showed up.
- **First frame:** A grainy infrared trail-camera frame of a hollow log, the timestamp '03:12 NIGHT 19' burned into the corner, faint movement at the edge of the frame.
- **Modalities:** visual, text, audio · **Mechanisms:** anticipation, information-gap, specificity · **Best lengths:** 15-30s, 30-60s
- **Categories:** documentary, science, entertainment, experiments
- **Strengths:** Camera-trap texture reads as authentic; Suits wildlife, pets, homes and time-lapses; Gives the editor an exact moment to cut to
- **Weaknesses:** Most footage is empty, so sessions are long; The payoff depends on luck; Privacy problems if people walk into shot
- **Common mistakes:** Recording neighbours or passers-by without consent; Hyping a hedgehog as 'something terrifying'; Faking or editing timestamps
- **Variations:** Time-lapse: 'I filmed [PLANT OR PROCESS] for [DURATION]. Watch day [N].'; Pet cam: 'What my dog does at 1 p.m. when nobody's home.'; Underwater or nest-box camera
- **Payoff requirement:** Cut to the timestamped moment within 5-10 seconds, show the event unedited, then identify what appeared.
- **Ethics risk:** medium (Don't record people without consent, describe what appears accurately, and keep timestamps genuine.)
- **Evidence:** [O]

### MYS-014 · Impossible Disappearance

**Structure:** `[THING OR PET] vanished from [SEALED PLACE] - [WHY EVERY EXIT WAS CLOSED]. [HINT THAT IT NEVER LEFT OR TURNED UP SOMEWHERE ODD].`

The locked-room puzzle: something disappears under conditions that seem to rule out every exit. The impossibility is a strong expectation violation, and the viewer stays for the mechanism, which is often funny or clever.

- **Example:** Every window shut, the door locked, and my cat was gone for 26 hours. He never left the flat.
- **First frame:** A small flat's living room with an empty cat bed, every window visibly latched, a hand holding a home-made 'missing cat' flyer, on-screen text 'he never left'.
- **Modalities:** spoken, visual, text · **Mechanisms:** expectation-violation, information-gap, anticipation · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** entertainment, storytelling, comedy, documentary
- **Strengths:** A strong puzzle pull; Answers (inside the sofa lining) are often funny; Relatable for pet owners and anyone who loses things
- **Weaknesses:** Needs a real incident; The answer can be anticlimactic; Distressing if it involves a real missing person, so avoid that
- **Common mistakes:** Using real missing-person cases as puzzles; Staging a pet's disappearance; Revealing the location in the opening line
- **Variations:** Object: 'My keys vanished from a locked car.'; Digital: 'A file disappeared from a drive nobody touched.'; Magic explainer: how a stage illusion made something vanish
- **Payoff requirement:** Reveal where and how by the end, with evidence (footage or a demonstration of the route).
- **Ethics risk:** medium (Never stage a pet's disappearance, and don't turn real missing-person cases into puzzles.)
- **Evidence:** [O]

### MYS-015 · Local Legend Investigation

**Structure:** `Everyone in [PLACE OR COMMUNITY] says [LOCAL LEGEND]. I [GOT ACCESS OR DID THE RESEARCH] to find out if it's true.`

Takes a belief shared by a community and promises to test it with the verdict left open. The open verdict creates suspense, and local identity drives sharing within that community, which seeds a natural first audience.

- **Example:** Every kid in my town swore there was a tunnel under the old railway station. I got permission from the council to look.
- **First frame:** A boarded-up Victorian station platform with a rusted iron hatch in the floor, a torch beam on it, a signed permission letter in the presenter's hand, on-screen text 'is the tunnel real?'.
- **Modalities:** spoken, visual, text · **Mechanisms:** information-gap, identity, anticipation, narrative-transportation · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** documentary, history, storytelling, entertainment
- **Strengths:** Built-in local audience that shares; Combines history and exploration; The verdict is a clear payoff
- **Weaknesses:** Access can be hard to get; The honest answer is often 'no'; Old structures can be dangerous
- **Common mistakes:** Trespassing or entering unsafe buildings; Pretending to find evidence; Mocking the people who believe the legend
- **Variations:** Family legend: 'My family says my great-grandad [CLAIM]. I checked the records.'; School or workplace legend; Game legend: 'Players say if you [ACTION] in [GAME], [RESULT].'
- **Payoff requirement:** Reach a verdict (true, false or partly true) with evidence such as documents or access footage by the end.
- **Ethics risk:** medium (Get permission for access, don't fabricate evidence, and report a 'no' as a no.)
- **Evidence:** [O]

## contrarian

_Myth-busting, truthful but surprising claims, correcting beliefs_

### CON-001 · Stop Doing It

**Structure:** `Stop [COMMON HABIT]. [THE CONSEQUENCE OR A HINT AT THE BETTER WAY].`

Opens with a negative command aimed at a habit many viewers have. Being told you're doing something wrong triggers loss aversion and self-relevance, so viewers stay to check whether they're guilty and to get the fix. Negative words raised click-through in a large archive of news-headline A/B tests.

- **Example:** Stop rinsing raw chicken in the sink. It doesn't clean it, it sprays it.
- **First frame:** Hands holding a raw chicken under a running tap, droplets spraying onto a nearby chopping board and a bowl of salad leaves, red on-screen text 'STOP'.
- **Modalities:** spoken, text, visual · **Mechanisms:** loss-aversion, self-relevance, conflict, utility · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** education, tutorials, science, sports, technology, business
- **Strengths:** Prompts an instant self-check: 'do I do this?'; Pairs well with a visible consequence (the splash); Useful corrections get saved and shared
- **Weaknesses:** A scolding tone can repel viewers; Overused; feeds full of 'stop doing X' breed distrust; Many corrected habits are harmless and the harm gets overstated
- **Common mistakes:** Correcting something harmless and inflating the harm; Not giving the alternative; Basing the correction on one study or an anecdote
- **Variations:** Conditional: 'If you [HABIT], stop.'; Relief: 'You can stop [CHORE]. It doesn't do anything.'; Goal-linked: 'Stop [HABIT] if you want [GOAL].'
- **Payoff requirement:** Show why within 5-10 seconds (the consequence) and give the better method by the end; name the authority behind safety or health corrections.
- **Ethics risk:** medium (Only correct habits where the evidence supports the correction, state the real size of the risk, and always give the alternative.)
- **Evidence:** [M] Negative words increased click-through in Upworthy headline experiments (Robertson et al. 2023, Nature Human Behaviour). Text news headlines, not video, and the per-word effect was small.

### CON-002 · Myth-Fact Split Screen

**Structure:** `FACT - [TRUE STATEMENT]. You've probably heard [MYTH]. [WHY THE MYTH IS WRONG]. So - [FACT RESTATED].`

A labelled correction that leads with the fact, then names the myth, explains the error and restates the fact. This 'truth sandwich' order is what debunking researchers recommend so the myth is not the thing remembered. Clear labels let the viewer see what is true at a glance, and the clash between the two claims holds attention.

- **Example:** FACT: goldfish can learn tasks and remember them for months. The '3-second memory' line isn't backed by the research.
- **First frame:** Split screen: a green 'FACT' label over a goldfish nudging a feeding lever in a tank; a red 'MYTH' label over the words '3-second memory'.
- **Modalities:** text, visual, spoken · **Mechanisms:** conflict, contrast, expectation-violation · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** education, science, facts-trivia, history, tutorials
- **Strengths:** Scannable without sound; The structure lowers the chance viewers remember the myth as true; A repeatable series format
- **Weaknesses:** Less suspense than leading with the myth; A common format, so the content has to be fresh; The myth must be genuinely widespread or there's nothing to correct
- **Common mistakes:** Putting the myth in the biggest text so it's what sticks; Labelling a contested claim a myth; Saying only 'false' without explaining what is true instead
- **Variations:** Quick flip: myth shown and stamped 'FALSE' within one second, then the fact; Three myths about one topic, rapid-fire; Viewer-submitted myths, one per video
- **Payoff requirement:** State the fact in the first 3 seconds, explain why the myth is wrong with a source before the end, and finish on the fact.
- **Ethics risk:** medium (Only label something a myth when the evidence clearly says so, and mark contested claims as contested.)
- **Evidence:** [O] Fact-myth-fallacy-fact order follows The Debunking Handbook 2020 (Lewandowsky, Cook, Ecker et al.); reviews find backfire from repeating a myth is rare (Ecker et al. 2022). Evidence concerns belief correction, not watch time.

### CON-003 · Outdated School Lesson

**Structure:** `What you were taught at school about [TOPIC] [IS WRONG OR HAS CHANGED]. [WHAT CHANGED OR WHERE IT WENT WRONG].`

Targets something viewers learned as children and believe with confidence. Confident beliefs that turn out wrong produce strong surprise and are especially well corrected afterwards (the hypercorrection effect), and shared schooling makes the hook relevant to almost everyone.

- **Example:** The tongue map in your school textbook, sweet at the tip and bitter at the back, came from a misreading of a 1901 German study.
- **First frame:** A textbook diagram of a tongue split into coloured taste zones, a red marker striking through it, on-screen text 'this was wrong'.
- **Modalities:** spoken, visual, text · **Mechanisms:** expectation-violation, identity, information-gap · **Best lengths:** 15-30s, 30-60s
- **Categories:** education, science, history, facts-trivia
- **Strengths:** A near-universal shared reference; The twinge of 'I was taught wrong' drives comments; Revisions in science and history supply true examples
- **Weaknesses:** Curricula differ by country and decade; Some 'school myths' were never actually taught; Can come across as anti-teacher
- **Common mistakes:** Saying 'scientists were wrong' when the lesson was a deliberate simplification; Calling the update settled when it is still debated; Blaming teachers for textbook content
- **Variations:** Textbook revision: 'Textbooks now say [NEW] instead of [OLD].'; Childhood rule: 'The rule your parents taught you about [X].'; Reclassification: 'That's no longer called a [CATEGORY].'
- **Payoff requirement:** Explain the current understanding and when and why it changed by mid-video, with the source.
- **Ethics risk:** medium (Check the lesson really was widely taught, separate simplifications from errors, and don't overstate how settled the update is.)
- **Evidence:** [O] Hypercorrection effect: high-confidence errors are more likely to be corrected after feedback (Butterfield & Metcalfe 2001; Metcalfe 2017 review). Supports remembering the correction, not stopping the scroll.

### CON-004 · Reversed Verdict

**Structure:** `[THING PEOPLE CONSIDER GOOD OR BAD] is actually [THE OPPOSITE VERDICT] - [THE CONDITION THAT MAKES IT TRUE].`

Flips the popular value judgement on something familiar: the 'lazy' option that's fine, the 'smart' habit that backfires. The reversal violates expectations and conflicts with what viewers believe, which demands a justification they stay for.

- **Example:** Frozen peas aren't the lazy option. They're frozen within hours of picking, so they can hold up nutritionally against 'fresh' ones that sat in a shop for a week.
- **First frame:** A bag of frozen peas and a bowl of slightly wilted pea pods side by side on a counter, on-screen text 'lazy?' struck through.
- **Modalities:** spoken, text, visual · **Mechanisms:** expectation-violation, conflict, utility · **Best lengths:** 15-30s, 30-60s
- **Categories:** education, science, commentary, reviews, sports, business
- **Strengths:** A strong 'wait, really?' reaction; Viewers feel smart sharing it; Works for food, money, fitness and tech
- **Weaknesses:** High risk of oversimplification, especially in health; Attracts heated comments; Reversals date quickly as evidence moves
- **Common mistakes:** Dropping the qualifier ('can', 'for some nutrients') that makes it true; Treating one study as proof; Using a reversal as cover for selling a product
- **Variations:** Good-is-bad: '[POPULAR HABIT] is quietly making [OUTCOME] worse.'; Reputation reversal: '[HISTORICAL FIGURE] wasn't [WHAT THEY'RE KNOWN FOR].'; Underrated: '[DISMISSED THING] beat [PREFERRED THING] in my test.'
- **Payoff requirement:** Give the specific evidence and the conditions by mid-video, and say plainly where the old verdict still holds.
- **Ethics risk:** high (Reversals invite overclaiming, especially about health and money. Keep every qualifier, cite the evidence, state where the old verdict still applies and never use it for medical advice.)
- **Evidence:** [O]

### CON-005 · Misleading Name Exposed

**Structure:** `[THING] isn't [WHAT ITS NAME OR LABEL SAYS]. [WHAT IT ACTUALLY IS].`

Uses the gap between a name and reality: misnomers and marketing labels. Because viewers 'know' the name, the contradiction lands instantly, and the correction is short enough to remember and repeat to someone else.

- **Example:** Peanuts aren't nuts. They ripen underground, and they're legumes, closer to peas than to walnuts.
- **First frame:** A peanut plant just pulled from the soil with pods hanging from its roots, held beside a jar labelled 'nuts', on-screen text 'not a nut'.
- **Modalities:** spoken, text, visual · **Mechanisms:** expectation-violation, information-gap, concreteness · **Best lengths:** under-15s, 15-30s
- **Categories:** facts-trivia, education, science, business, reviews
- **Strengths:** A one-line correction that fits under 15 seconds; Endless supply in food, animals, language and product labels; Easy to make visual
- **Weaknesses:** Many examples are worn out (koala 'bears'); Can sound pedantic; Labelling rules differ by country
- **Common mistakes:** Mixing botanical and culinary definitions without saying which you mean; Calling a label illegal or deceptive without checking the regulations; Using the most recycled examples
- **Variations:** Marketing label: '[LABEL] on a [PRODUCT] doesn't mean [ASSUMED MEANING].'; Pair: '[A] isn't a [CATEGORY], but [B] is.' (strawberries and bananas as berries); Place or animal names that point to the wrong origin
- **Payoff requirement:** Give the real classification and why the name stuck within 10 seconds.
- **Ethics risk:** low
- **Evidence:** [O]

### CON-006 · Wrong Person Credited

**Structure:** `[FAMOUS PERSON] didn't [INVENT, SAY OR DO THE FAMOUS THING]. [WHO OR WHAT ACTUALLY DID].`

Corrects a misattribution: a quote never said, an invention made by someone else. The attribution is held as common knowledge, so the correction violates expectation, and the real origin is a fresh story to tell.

- **Example:** Marie Antoinette almost certainly never said 'Let them eat cake'. A version of the line appears in a book written when she was a child.
- **First frame:** An 18th-century portrait of a queen with a speech bubble reading 'Let them eat cake' being crossed out, on-screen text 'never said it'.
- **Modalities:** spoken, visual, text · **Mechanisms:** expectation-violation, novelty, narrative-transportation · **Best lengths:** 15-30s, 30-60s
- **Categories:** history, facts-trivia, education, storytelling, technology
- **Strengths:** Famous names stop the scroll; Setting the record straight is satisfying; History, science and tech have many documented cases
- **Weaknesses:** Credit is often nuanced (improved versus invented); Sources disagree; Comments fill with corrections of the correction
- **Common mistakes:** Replacing one myth with another: many 'real inventor' stories are also oversimplified; Saying someone 'stole' credit without evidence; Ignoring shared credit
- **Variations:** Quote: '[PERSON] never said [QUOTE].'; Invention: '[PERSON] didn't invent [THING]. They [IMPROVED OR SOLD] it.'; Discovery: '[THING] was described [NUMBER] years earlier by [PERSON].'
- **Payoff requirement:** Give the documented origin within 15 seconds with a source, and say how confident historians are.
- **Ethics risk:** medium (Credit is often shared or uncertain; say so, and don't claim someone stole credit without evidence.)
- **Evidence:** [O]

### CON-007 · Viral Tip Fails On Camera

**Structure:** `[POPULAR TIP BEING TRIED AND FAILING ON SCREEN] + '[POPULAR TIP] doesn't work. [THE MEASURED RESULT AND WHAT DOES WORK].'`

Opens on visible proof that a widely shared tip fails. Seeing the failure persuades more than being told, and the conflict with a tip the viewer may have tried makes them stay for the explanation and the method that works.

- **Example:** Salt doesn't make your pasta water boil faster. Same pots, same burner, here's the stopwatch.
- **First frame:** Two identical pots on twin burners, a hand tipping a spoon of salt into one, a stopwatch overlay at 00:00, on-screen text 'faster? no'.
- **Modalities:** visual, spoken, text · **Mechanisms:** conflict, expectation-violation, concreteness, utility · **Best lengths:** 15-30s, 30-60s
- **Categories:** experiments, tutorials, science, reviews, technology
- **Strengths:** Proof is shown, not claimed; Rides the familiarity of a trend; Sets up a natural follow-up: what actually works
- **Weaknesses:** One test isn't conclusive; Fans of the trend push back; Needs a fair, controlled setup
- **Common mistakes:** Doing the tip wrong so it fails; Mocking the person who shared it; Not offering what works instead
- **Variations:** Partial win: 'It works, but only for [CASE].'; Official rebuttal: 'Even [MANUFACTURER OR AGENCY] says don't [TIP].'; Three viral tips, one survives
- **Payoff requirement:** Show the measured result within 10-15 seconds and the method that works by the end; state the limits of your test.
- **Ethics risk:** medium (Run the tip the way its promoters describe it, don't sabotage it, and say that a single test isn't proof.)
- **Evidence:** [O]

### CON-008 · Unpopular Opinion Declaration

**Structure:** `Unpopular opinion: [CONTRARIAN TAKE ON A POPULAR THING]. [ONE-LINE REASON], and here's my case.`

Declares a minority position on something the audience cares about. Disagreement is arousing and identity-relevant: viewers who agree feel seen, and viewers who disagree stay to argue, which drives comments. Unlike a fact correction, it is openly framed as opinion.

- **Example:** Unpopular opinion: the crust is the best part of a pizza, and places that skimp on it are cutting the wrong corner.
- **First frame:** A person holding up a single pizza crust like a trophy over a plate of eaten centres, on-screen text 'unpopular opinion'.
- **Modalities:** spoken, text, visual · **Mechanisms:** conflict, identity, emotional-arousal · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** commentary, entertainment, reviews, sports, gaming, comedy
- **Strengths:** Strong comment generation; Cheap to produce; Builds a distinctive voice
- **Weaknesses:** Comment sections can turn hostile; A steady diet of 'hot takes' erodes trust; Many 'unpopular' opinions are actually popular, which viewers call out
- **Common mistakes:** Faking an opinion for engagement; Attacking groups of people rather than ideas; Making the claim with no reasoning after it
- **Variations:** 'Hot take:' or 'I'll say it:' openers; Overrated and underrated: '[POPULAR THING] is overrated. [ALTERNATIVE] is better.'; Steelman ending: state the best counterargument, then answer it
- **Payoff requirement:** Give at least one concrete reason or test within 10-20 seconds and acknowledge the strongest counterargument.
- **Ethics risk:** high (Invites manufactured outrage. Only post opinions you actually hold, argue with ideas rather than groups, and represent the other side fairly.)
- **Evidence:** [O] High-arousal emotions, including anger, were linked to more sharing of news articles (Berger & Milkman 2012); not specific to opinion hooks or video.

### CON-009 · You Don't Need It

**Structure:** `You don't need [EXPENSIVE OR ASSUMED REQUIREMENT] to [GOAL]. You need [CHEAPER OR SIMPLER ALTERNATIVE].`

Challenges a barrier the viewer assumes stands between them and a goal, often one set by marketing. Removing a cost or prerequisite is high-utility news that violates a belief, and the viewer stays to see the simpler path work.

- **Example:** You don't need a stand mixer for brioche. You need a bowl, a scraper and 12 minutes of slap-and-fold.
- **First frame:** An empty spot on a kitchen counter with a stand mixer's outline marked in tape, a bowl of glossy brioche dough beside it, on-screen text 'no mixer'.
- **Modalities:** spoken, visual, text · **Mechanisms:** utility, expectation-violation, self-relevance · **Best lengths:** 15-30s, 30-60s
- **Categories:** tutorials, business, technology, sports, reviews, education
- **Strengths:** Lowers a real barrier, so it gets saved; Appeals to budget-conscious viewers; Easy to prove by doing it on camera
- **Weaknesses:** Can feel anti-expertise or contrarian for its own sake; The cheaper path is often slower or harder; Conflicts with sponsors in the niche
- **Common mistakes:** Hiding the trade-off (more time, more skill); Claiming an identical result when it isn't; Mocking people who bought the tool
- **Variations:** Credential: 'You don't need [QUALIFICATION] to [TASK].'; Gear: 'You don't need [EXPENSIVE GEAR]. I made this with [CHEAP GEAR].'; Step: 'You don't need to [TIME-CONSUMING STEP].'
- **Payoff requirement:** Show the alternative producing a comparable result by the end, and name the trade-off honestly.
- **Ethics risk:** medium (State the trade-offs, don't claim parity where the expensive option clearly performs better, and disclose sponsorships or affiliate links.)
- **Evidence:** [O]

### CON-010 · Intuition-Breaking Comparison

**Structure:** `[A] is [CLOSER IN TIME, BIGGER, OLDER OR FASTER] [B] than [C].`

Uses a true comparison that breaks intuitive mental scales of time, size or speed. The claim is easy to check yet feels wrong, which produces expectation violation, and a timeline or scale graphic makes the correction stick.

- **Example:** Cleopatra lived closer in time to the Moon landing than to the building of the Great Pyramid of Giza.
- **First frame:** A timeline across the screen with a pyramid icon at the far left, a lunar footprint at the far right and a small portrait marker much nearer the right end, on-screen text 'closer to the Moon'.
- **Modalities:** spoken, visual, text · **Mechanisms:** expectation-violation, contrast, concreteness · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** history, science, facts-trivia, education
- **Strengths:** Highly shareable and easy to verify, which builds trust; Simple timeline or scale visuals; Teaches why intuitions about scale fail
- **Weaknesses:** The famous examples are heavily recycled; Needs exact dates or measurements; Can feel like trivia without depth
- **Common mistakes:** Using approximate figures that break the claim; Reusing the most famous examples without a new angle; Not showing the scale visually
- **Variations:** Size: 'You could fit [NUMBER] [THINGS] inside [Y].'; Speed: '[SLOW-SEEMING THING] is faster than [FAST-SEEMING THING].'; Age: '[THING] is older than [THING].' (sharks and trees)
- **Payoff requirement:** Show the timeline or scale with dates or measurements and a source by the end, plus one line on why intuition fails here.
- **Ethics risk:** low
- **Evidence:** [O]

### CON-011 · Only Half True

**Structure:** `'[COMMON SAYING OR BELIEF]' is only half true. [THE TRUE HALF] - but [THE FALSE HALF].`

Refuses a simple true or false and splits the belief. Granting the true part respects what viewers already know and lowers defensiveness, while the false part still violates expectations; the nuance makes the creator more credible than a blanket debunk.

- **Example:** 'Searing meat seals in the juices' is only half right. Searing builds flavour. It doesn't seal anything.
- **First frame:** A steak hitting a smoking cast-iron pan, with a green tick beside the word 'flavour' and a red cross beside 'seals in juices'.
- **Modalities:** spoken, text, visual · **Mechanisms:** expectation-violation, contrast, utility · **Best lengths:** 15-30s, 30-60s
- **Categories:** education, science, tutorials, sports, facts-trivia
- **Strengths:** Nuanced and credible; Less defensive pushback than 'you're wrong'; Teaches the underlying mechanism
- **Weaknesses:** Less punchy than a full debunk; Requires an accurate account of the mechanism; Two-part claims need tight wording
- **Common mistakes:** Getting the 'true half' wrong; Leaving both halves vague; Over-explaining the true half
- **Variations:** Right result, wrong reason: '[PRACTICE] works, but not for the reason you think.'; Conditional: 'True for [CASE], false for [CASE].'; Old saying taken apart line by line
- **Payoff requirement:** Explain the mechanism behind both halves within 15-20 seconds, with a quick demonstration if possible.
- **Ethics risk:** low
- **Evidence:** [O]

### CON-012 · Do the Opposite Fix

**Structure:** `To [GOAL], don't [WHAT INSTINCT SAYS]. [DO THE COUNTERINTUITIVE ACTION]. [WHY INSTINCT FAILS HERE].`

Leads with a goal and prescribes the action instinct says not to take. The paradoxical instruction violates expectations and promises a memorable, useful rule; the reason instinct fails is the payoff.

- **Example:** If a rip current pulls you out, don't swim straight back to the beach. Swim parallel to it.
- **First frame:** Aerial view of a beach with a darker channel of water flowing out through the breaking waves, an arrow pointing along the shoreline, on-screen text 'not toward the beach'.
- **Modalities:** spoken, visual, text · **Mechanisms:** expectation-violation, utility, stakes · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** education, tutorials, sports, science, motivation
- **Strengths:** A memorable rule; Safety and skill content gets saved and shared; Easy to demonstrate visually
- **Weaknesses:** Safety advice must be exactly right; Invites overgeneralising ('always do the opposite'); Conditions get lost in short cuts
- **Common mistakes:** Giving safety advice without an authoritative source; Leaving out the conditions under which the rule applies; Implying instinct is always wrong
- **Variations:** Skill: 'To [IMPROVE AT X], [COUNTERINTUITIVE TECHNIQUE].'; Money: 'To spend less, [COUNTERINTUITIVE STEP].'; Cooking: 'To keep [FOOD] crisp, [COUNTERINTUITIVE STEP].'
- **Payoff requirement:** Explain why instinct fails and demonstrate the correct action by mid-video; cite the official source (coastguard, lifeguard body) for safety advice.
- **Ethics risk:** medium (Safety and health instructions must match current official guidance and include its conditions; wrong advice here can hurt people.)
- **Evidence:** [O]

### CON-013 · Crowd Versus Pros

**Structure:** `Most people [COMMON PRACTICE]. [PROFESSIONALS OR EXPERTS] [DO SOMETHING DIFFERENT].`

Contrasts what most people do with what professionals do. The contrast poses a question (why the difference?) and offers an aspirational identity: viewers want to be on the pro side. It corrects a practice without telling the viewer off.

- **Example:** Most home bakers measure flour in cups. Almost every professional baker weighs it.
- **First frame:** Split screen: a measuring cup scooping into a bag of flour on the left; flour pouring onto a digital scale reading 500 g on the right. On-screen text 'home vs pro'.
- **Modalities:** visual, spoken, text · **Mechanisms:** contrast, identity, utility, authority · **Best lengths:** 15-30s, 30-60s
- **Categories:** tutorials, education, sports, business, technology, gaming
- **Strengths:** Aspirational rather than scolding; The split-screen visual reads instantly; Offers a clear upgrade path
- **Weaknesses:** What pros do isn't always right for amateurs; Can sound elitist; Generalisations about 'all professionals' are often false
- **Common mistakes:** Claiming all pros do something when practice varies; Ignoring why amateurs do it differently (cost, space); Turning it into an advert for pro equipment
- **Variations:** 'Beginners [X]. Experts [Y].'; Countries: 'In [COUNTRY A] they [X]; in [COUNTRY B] they [Y].'; Over time: 'Pros used to [X]. Now they [Y].'
- **Payoff requirement:** Show the pro method and why it matters (a test or a result) by mid-video, and say when the common method is fine.
- **Ethics risk:** medium (Don't overgeneralise what 'all professionals' do, and say when the common method is perfectly acceptable.)
- **Evidence:** [O]

### CON-014 · Old Advice Vindicated

**Structure:** `Everyone calls [OLD RULE OR GRANDPARENT ADVICE] a myth. [IT'S ACTUALLY RIGHT], and [THE REASON].`

Reverses the usual direction of a debunk by defending old advice that modern audiences dismiss. It surprises viewers who feel savvy about 'myths', and it restores something familiar with a fresh reason, which adds warmth.

- **Example:** Your grandmother's habit of salting aubergine before frying isn't superstition. It changes how much oil the slices soak up.
- **First frame:** Two plates of fried aubergine on paper towels, one towel soaked through with oil, the other nearly dry, a handwritten recipe card reading 'salt first!' in the corner.
- **Modalities:** spoken, visual, text · **Mechanisms:** expectation-violation, identity, utility · **Best lengths:** 15-30s, 30-60s
- **Categories:** science, education, tutorials, history, facts-trivia
- **Strengths:** Warm, nostalgic and surprising at once; Runs against the flood of myth-busting content; Invites family stories in the comments
- **Weaknesses:** Easy to cherry-pick supportive evidence; Old advice is often right for the wrong reason; Limited supply of genuine examples
- **Common mistakes:** Treating one study or an anecdote as vindication; Ignoring the parts of the old advice that are wrong; Making health claims beyond the evidence
- **Variations:** 'Your [PARENT] was right about [X].'; 'Turns out [OLD PRACTICE] has a name in science.'; Right for the wrong reason: 'The old rule works, but not for the reason they gave.'
- **Payoff requirement:** Show the mechanism or a test result by mid-video, and say which parts of the old advice don't hold.
- **Ethics risk:** medium (Don't cherry-pick studies, state the strength of the evidence, and avoid medical claims.)
- **Evidence:** [O]

### CON-015 · The Number Reframe

**Structure:** `'[ALARMING OR IMPRESSIVE STATISTIC]' sounds [BIG OR SCARY]. Here's what it actually means - [THE SAME NUMBER IN ABSOLUTE OR EVERYDAY TERMS].`

Takes a headline number and translates it, for example from relative to absolute risk, or into per-person or per-day terms. The gap between the dramatic framing and the plain meaning surprises viewers and hands them a tool they can reuse on the next headline.

- **Example:** 'Doubles your risk' can mean going from 1 in 10,000 to 2 in 10,000. Here's how to read the next scary headline.
- **First frame:** A newspaper-style headline reading 'DOUBLES YOUR RISK!' beside a grid of 10,000 tiny dots with just two highlighted.
- **Modalities:** text, visual, spoken · **Mechanisms:** expectation-violation, utility, concreteness · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** education, news, science, business, commentary
- **Strengths:** Builds statistical literacy; Applies to any news cycle; High save rate
- **Weaknesses:** Can be misused to downplay real risks; The maths has to be checked carefully; Number-heavy videos lose casual viewers
- **Common mistakes:** Getting the arithmetic wrong; Using the reframe to dismiss a legitimate concern; Not linking the original source
- **Variations:** Per person: '[BIG TOTAL] is only [X] per person.'; Per day: '[ANNUAL FIGURE] works out to [EVERYDAY TERMS].'; Base rate: '[NUMBER]% accurate doesn't mean what you think.'
- **Payoff requirement:** Show the original source and the reframed number with a visual by mid-video, then the general rule viewers can reuse.
- **Ethics risk:** medium (A reframe can mislead in the other direction. Keep the original source, give both relative and absolute figures, and don't trivialise real risks.)
- **Evidence:** [O] Confusion between relative and absolute risk is well documented (Gigerenzer et al. 2007, Psychological Science in the Public Interest). This supports the content, not the hook's performance.

### CON-016 · Corrected Mental Image

**Structure:** `[THE POPULAR IMAGE OF X] next to 'This is what [X] actually looked like.' [THE EVIDENCE BEHIND THE CORRECTION].`

Starts from the picture in everyone's head (from films, cartoons or logos) and replaces it with an accurate one. The contrast is visual and instant, and a corrected image is easier to remember than a corrected sentence.

- **Example:** Forget the film version. A real velociraptor was about the size of a turkey, and it had feathers.
- **First frame:** On the left a large, scaly film-style raptor silhouette; on the right a feathered, turkey-sized reconstruction standing next to an actual turkey for scale.
- **Modalities:** visual, spoken, text · **Mechanisms:** contrast, visual-salience, expectation-violation · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** science, history, education, facts-trivia, entertainment
- **Strengths:** Visual, so it works muted; Pop-culture tie-ins pull in a wide audience; Memorable
- **Weaknesses:** Reconstructions carry uncertainty; Needs good, licensed visuals; Film stills are usually copyrighted
- **Common mistakes:** Presenting one artist's reconstruction as certain; Using copyrighted film footage; Overclaiming details nobody knows (exact colours)
- **Variations:** History: 'Real [GROUP] didn't look like [POPULAR DEPICTION].'; Space: 'This is [PLANET] without the enhanced colours.'; Landmark: 'The real [LANDMARK] is much smaller than the photos suggest.'
- **Payoff requirement:** Show the accurate image and its evidence (fossils, records, measurements) within 10 seconds, noting what is still uncertain.
- **Ethics risk:** low
- **Evidence:** [O]

### CON-017 · Where the Myth Came From

**Structure:** `[MYTH] isn't true. The strange part is where it started - [HINT AT THE ORIGIN].`

Assumes many viewers half-know the myth is false and moves to a fresher question: how did it start? The origin (a misprint, an advert, a joke taken literally) is a story with a specific source, which opens a second gap beyond the debunk itself.

- **Example:** Einstein never failed maths. The myth seems to have spread from a 1930s newspaper feature, and he denied it himself.
- **First frame:** A yellowed 1930s-style newspaper column with a highlighted line about a famous scientist failing maths, beside a school report card showing top marks.
- **Modalities:** spoken, visual, text · **Mechanisms:** information-gap, narrative-transportation, expectation-violation · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** history, facts-trivia, education, storytelling, science
- **Strengths:** A fresh angle on worn-out myths; Teaches how misinformation spreads; Story structure carries retention past the debunk
- **Weaknesses:** Many myth-origin stories are themselves myths; Needs archival sources; Some myths have no traceable origin
- **Common mistakes:** Repeating a popular 'origin' that is also unverified; Overstating certainty about who started it; Spending too long restating the myth
- **Variations:** Advert origin: '[BELIEF] started as a marketing campaign.'; Translation: '[MYTH] comes from a translation error.'; Joke taken literally: a satire piece that became 'fact'
- **Payoff requirement:** Reveal the documented origin with a dated source by mid-video, and say how certain that origin is.
- **Ethics risk:** medium (Origin stories are often unverified themselves; state the strength of the evidence and don't replace one myth with another.)
- **Evidence:** [O]

### CON-018 · The Real Number One

**Structure:** `The [SUPERLATIVE] [CATEGORY] isn't [THE OBVIOUS ANSWER]. It's [THE UNEXPECTED ANSWER OR A HINT AT IT].`

Sets up a ranking with an obvious answer and denies it. Superlatives are easy to grasp, and the obvious answer gives the viewer a belief to have corrected; the real number one then needs a reason, which is the payoff.

- **Example:** The hottest planet isn't the one closest to the Sun. It's the next one out, and the reason is its air.
- **First frame:** A row of planets with the innermost one labelled 'closest' and a thermometer icon hovering over it, then sliding to the second planet, on-screen text 'not this one'.
- **Modalities:** spoken, text, visual · **Mechanisms:** expectation-violation, information-gap, specificity · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** science, facts-trivia, education, sports, history
- **Strengths:** Superlatives stop the scroll; A clean correction with a clear answer; Easy series: deadliest, oldest, biggest, fastest
- **Weaknesses:** Rankings depend on definitions; Commenters dispute rankings; The obvious examples (the mosquito) are overused
- **Common mistakes:** Ignoring the definition that makes the ranking true; Using an outdated record; Stating a ranking without a source
- **Variations:** 'The deadliest [X] in [PLACE] isn't the one you're afraid of.'; Sport: 'The best [STAT] in [LEAGUE] history doesn't belong to [STAR].'; Record update: 'The world's [SUPERLATIVE] [THING] is no longer [OLD HOLDER].'
- **Payoff requirement:** Name the true number one and the reason within 10 seconds, with the definition and source.
- **Ethics risk:** medium (Rankings depend on definitions and dates; state both and use current, sourced records.)
- **Evidence:** [O]

## question

_Questions to the viewer: quiz, self-assessment, hypothetical_

### QUE-001 · Countdown Knowledge Quiz

**Structure:** `[QUESTION ON SCREEN] - [A], [B] or [C]? You have [N] seconds.`

Poses a factual question with options and a visible timer. The viewer commits to an answer and then wants to check it; trying to answer before seeing the answer improves attention to and memory for it (the pretesting effect). The timer sets the exact wait and adds mild pressure.

- **Example:** Which planet has the longest day? A) Jupiter, B) Venus, C) Neptune. Five seconds.
- **First frame:** A question card with three options in bold over a dark starfield, a circular five-second timer already ticking in the corner.
- **Modalities:** text, spoken, visual · **Mechanisms:** information-gap, anticipation, self-relevance · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** education, facts-trivia, science, history, sports, gaming
- **Strengths:** Active participation from the first second; The payoff (the answer) lands within seconds; Multi-question formats get rewatched
- **Weaknesses:** Too easy means no gap; too hard and viewers disengage; A repetitive format that needs strong questions; Viewers may leave right after the answer
- **Common mistakes:** Wrong or ambiguous answers (comments will catch them); A timer long enough to get bored; Not explaining the answer
- **Variations:** Rapid-fire: five questions in 30 seconds with a running score; Difficulty ladder: questions get harder, with the viewer's running score shown after each; False one out: 'Which of these is NOT true?'; Benchmark: 'This was a real question on a [YEAR] [EXAM]. Could you pass?'
- **Payoff requirement:** Reveal the answer exactly as the timer ends, with a one-line explanation; in multi-question videos, keep a visible score.
- **Ethics risk:** low
- **Evidence:** [M] Prequestions and unsuccessful retrieval attempts improve learning of the answer (Richland, Kornell & Kao 2009; review by Pan & Carpenter 2023); curiosity about trivia answers predicts memory for them (Kang et al. 2009). Lab learning studies, not watch behaviour.

### QUE-002 · Callout Question

**Structure:** `Do you [SPECIFIC BEHAVIOUR OR SITUATION]? [IMPLICATION OR PROMISE FOR THOSE WHO SAY YES].`

Asks a yes-or-no question about a specific behaviour so the right viewers identify themselves instantly. A question about 'me' draws attention, the specificity filters the audience, and the implication gives the yes-sayers a reason to stay.

- **Example:** Do you check the minimap less than once every five seconds? That's probably why you keep getting flanked.
- **First frame:** A gameplay frame with the minimap in the corner circled in red while an enemy closes in from behind the player, on-screen text 'do you check this?'.
- **Modalities:** spoken, text, visual · **Mechanisms:** self-relevance, identity, information-gap · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** gaming, tutorials, education, sports, technology, business
- **Strengths:** Precise audience targeting; Instant relevance for the people it fits; Works in any niche
- **Weaknesses:** Viewers who don't match leave at once; Can feel like a cold sales pitch; Health and insecurity callouts can be manipulative
- **Common mistakes:** A behaviour so vague everyone fits ('Do you want to be happier?'); Implying a problem that isn't real; Using fear or insecurity as the lever
- **Variations:** Question stack: 'Do you [A]? Do you [B]? Then [C].' narrowing to one viewer type; 'If you [BEHAVIOUR], this is for you.'; 'Raise your hand if [SITUATION].'
- **Payoff requirement:** Give the specific fix or explanation for the viewers who answered yes within 10 seconds.
- **Ethics risk:** medium (Don't invent problems or play on insecurities, and keep implications accurate: no pseudo-diagnosis of health or personality.)
- **Evidence:** [M] Question headlines, and especially self-referencing ones, drew more clicks in field experiments (Lai & Farbrot 2014); self-reference effect on memory (Symons & Johnson 1997 meta-analysis). Text headlines, not video.

### QUE-003 · Would You Rather Dilemma

**Structure:** `Would you rather [OPTION A WITH A COST] or [OPTION B WITH A DIFFERENT COST]?`

Forces a choice between two balanced options. Picking takes no effort, and balanced costs create real internal conflict, so viewers want to compare their pick with others' and argue in the comments.

- **Example:** Would you rather cook every meal from scratch for a year, or eat the same three meals every day?
- **First frame:** Split screen: on the left a cluttered kitchen full of raw ingredients and a calendar reading '365'; on the right three identical plated meals. On-screen text 'A or B?'.
- **Modalities:** text, spoken, visual · **Mechanisms:** conflict, self-relevance, anticipation · **Best lengths:** under-15s, 15-30s
- **Categories:** entertainment, comedy, commentary, gaming, sports
- **Strengths:** Very cheap to produce; Heavy comment engagement; Endless variations
- **Weaknesses:** Shallow, with little lasting value; A saturated format; Retention drops after the choice unless something follows
- **Common mistakes:** Unbalanced options with an obvious choice; No twist or analysis after the question; More than two options
- **Variations:** Money version with specific amounts and conditions; Hidden consequence: 'If you picked A, here's what you didn't think about.'; Expert pick: 'Here's what a [PROFESSIONAL] would choose, and why.'; Single option: 'Would you try this?'
- **Payoff requirement:** Add value within 10-20 seconds of the question: a hidden consequence, the creator's pick with reasons, or a perspective viewers hadn't considered.
- **Ethics risk:** low
- **Evidence:** [O]

### QUE-004 · What-If Scenario

**Structure:** `What would happen if [EXTREME OR IMPOSSIBLE HYPOTHETICAL]?`

Poses a physical or historical hypothetical and promises a reasoned answer. Viewers start imagining and guessing, the impossible premise is novel, and the answer teaches real science or history through a thought experiment.

- **Example:** What would happen if the Moon were suddenly half as far away?
- **First frame:** A night sky over a rocky coastline with an enormous Moon filling a third of the frame and waves surging up the rocks, on-screen text 'half as far?'.
- **Modalities:** spoken, visual, text · **Mechanisms:** novelty, information-gap, anticipation · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** science, education, history, entertainment, fiction
- **Strengths:** An unlimited supply of scenarios; Strong imagery opportunities; Teaches real mechanisms through play
- **Weaknesses:** Speculation drifts into fiction presented as fact; Needs research or expert input to be credible; Often needs CGI or animation
- **Common mistakes:** Presenting speculation as certainty; Ignoring basic physics; Scenarios too far-fetched to care about
- **Variations:** Counterfactual history: 'What if [EVENT] had gone the other way?'; Body: 'What would happen to your body if [EXTREME CONDITION]?' (with medical care); Scale: 'What if [THING] were [SIZE]?'
- **Payoff requirement:** Give a reasoned answer built on the key mechanism by mid-video, and label what is established science and what is speculation.
- **Ethics risk:** low
- **Evidence:** [O]

### QUE-005 · Rhetorical Frustration Question

**Structure:** `Ever [SPECIFIC, RELATABLE FRUSTRATION]? [IMPLIED CAUSE, FIX OR POINT COMING].`

Asks a question nobody needs to answer because the answer is 'yes'. Rhetorical questions prompt the listener to think harder about the message that follows, which helps when that message is strong and hurts when it is weak, so the follow-up decides whether the hook works.

- **Example:** Ever opened a new jar of peanut butter and found a pool of oil sitting on top?
- **First frame:** A spoon lifting out of a freshly opened jar of natural peanut butter, a glossy layer of oil on the surface.
- **Modalities:** spoken, visual, text · **Mechanisms:** self-relevance, information-gap, humor · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** tutorials, education, comedy, science, technology
- **Strengths:** Instant recognition; A warm, conversational tone; Pairs naturally with a fix or a joke
- **Weaknesses:** Stock openings ('Ever wonder...') feel generic; Viewers who don't relate leave; A weak follow-up actively reduces persuasion
- **Common mistakes:** A generic frustration ('Ever feel tired?'); No concrete visual of the frustration; An obvious or weak explanation afterwards
- **Variations:** 'Isn't it annoying when [X]?'; 'Why does [FRUSTRATION] always happen right when [WORST MOMENT]?'; Commentary: 'Why do we still [OUTDATED PRACTICE]?'
- **Payoff requirement:** Deliver a genuinely useful cause, fix or punchline within 5-10 seconds; the strength of this follow-up is what the hook depends on.
- **Ethics risk:** low
- **Evidence:** [M] Rhetorical questions increase message processing: persuasion rose with strong arguments and fell with weak ones (Petty, Cacioppo & Heesacker 1981; Burnkrant & Howard 1984). Print and audio messages, not video hooks.

### QUE-006 · Guess the Number

**Structure:** `How [MUCH, MANY OR LONG] do you think [SPECIFIC THING] [TAKES OR COSTS]? [RANGE OR VISUAL ANCHOR].`

Asks for an estimate rather than a known fact. Everyone can guess, so nobody is excluded, and the distance between the guess and the real figure produces surprise. A range or a visual anchor sharpens the reveal.

- **Example:** How much water does it take to make one cotton T-shirt? Guess before I start filling these buckets.
- **First frame:** A plain white T-shirt on a hanger in a back garden, a row of empty buckets stretching out of frame behind it, on-screen text 'how many litres?'.
- **Modalities:** text, visual, spoken · **Mechanisms:** information-gap, self-relevance, expectation-violation · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** education, facts-trivia, science, business, sports
- **Strengths:** Inclusive: no prior knowledge needed; Comments fill with guesses; Visual quantity reveals (buckets, stacks of coins) are satisfying
- **Weaknesses:** The number needs solid sourcing; Estimates vary between sources; The reveal can feel like a fact dump
- **Common mistakes:** Presenting a disputed estimate as exact; Not visualising the number; Asking for a number nobody has any intuition about
- **Variations:** Price guess: 'Guess how much this [ITEM] cost.'; Personal: 'How many times do you think you [HABIT] a day?'; Over or under: 'More or less than [NUMBER]?'
- **Payoff requirement:** Reveal the number with its source and a visual representation by mid-video, then explain why it is so high or low.
- **Ethics risk:** low
- **Evidence:** [O]

### QUE-007 · Spot-It Challenge

**Structure:** `Can you find [TARGET] in this [IMAGE OR SCENE] before [TIME RUNS OUT]?`

Turns the screen into a visual search task. The viewer actively scans the frame, which holds attention for the whole search window, and finding (or failing to find) the target prompts a reaction and often a rewatch or pause.

- **Example:** There's one fox hiding in this snowy forest. Find it before the seven-second timer runs out.
- **First frame:** A wide, highly detailed photo of a snowy birch forest with a seven-second countdown in the corner.
- **Modalities:** visual, text · **Mechanisms:** anticipation, visual-salience, self-relevance · **Best lengths:** under-15s, 15-30s
- **Categories:** entertainment, gaming, challenges, facts-trivia
- **Strengths:** Drives pausing and rewatching; Viewers share their time ('found it in 2 seconds'); Simple production if the image is good
- **Weaknesses:** Hard to play on small screens; Fake 'only X% can find it' claims are common and misleading; The reveal can be anticlimactic
- **Common mistakes:** Inventing percentages ('only 1% can find it'); Images too low-resolution for a phone; No clear reveal (no zoom or circle)
- **Variations:** Spot the difference between two images; Odd one out in a grid of near-identical items; Find the error in a recipe, diagram or line of code
- **Payoff requirement:** Reveal the target with a zoom and a circle as the timer ends; optionally explain how the camouflage or trick works.
- **Ethics risk:** medium (Don't invent 'only X% can find it' statistics, and use real images or say clearly that they are edited.)
- **Evidence:** [O]

### QUE-008 · What Would You Do

**Structure:** `[REALISTIC SITUATION WITH A MORAL OR SOCIAL TENSION]. What do you do?`

Puts the viewer in a realistic situation with no clean right answer and asks them to decide. Moral and social dilemmas engage identity and values, so viewers form strong opinions, comment, and stay to see what others or the creator would do.

- **Example:** A cashier gives you 20 euros too much change and is already serving the next person. Do you go back?
- **First frame:** Close-up of a hand holding a receipt and a crumpled 20-euro note, a busy checkout queue blurred behind, on-screen text 'do you go back?'.
- **Modalities:** spoken, text, visual · **Mechanisms:** conflict, identity, self-relevance · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** commentary, entertainment, storytelling, business
- **Strengths:** Strong comment engagement; Reveals the audience's values, useful for future content; Easy to film
- **Weaknesses:** Can stoke unproductive arguments; Invented 'this happened to me' stories are common in the format; Shallow if there's no resolution
- **Common mistakes:** Fabricating a personal story to frame the dilemma; Dilemmas with an obvious answer; Shaming commenters who chose differently
- **Variations:** Judge my choice: 'Was I wrong to [REAL DECISION I MADE]?'; Workplace: 'Your manager asks you to [GREY-AREA TASK].'; Historical: 'You're [HISTORICAL FIGURE] in [YEAR]. Do you [CHOICE]?'
- **Payoff requirement:** Within the video, add a resolution: what the law or an expert says, what the creator did and why, or the strongest argument on each side.
- **Ethics risk:** medium (Don't present invented scenarios as true stories, and keep identifiable real people out of 'judge them' dilemmas.)
- **Evidence:** [O]

### QUE-009 · Predict the Outcome

**Structure:** `Which one [HAPPENS FIRST, WINS OR BREAKS] - [A], [B] or [C]? Lock in your guess.`

Asks the viewer to commit to a prediction before a demonstration. Committing gives them a personal stake in the result, so the demonstration becomes a test of their guess; a failed prediction produces surprise that makes the outcome more memorable.

- **Example:** Which melts first on a 60-degree plate: butter, dark chocolate or coconut oil? Lock in your guess.
- **First frame:** Three equal cubes of butter, dark chocolate and coconut oil on a warm metal plate labelled A, B and C, a probe thermometer reading 60 C, on-screen text 'which melts first?'.
- **Modalities:** visual, text, spoken · **Mechanisms:** anticipation, stakes, information-gap · **Best lengths:** 15-30s, 30-60s
- **Categories:** science, experiments, education, sports, entertainment
- **Strengths:** Gives every viewer a personal stake; Turns demonstration content interactive; Surprising outcomes get shared
- **Weaknesses:** Needs a real, fair test; An obvious outcome has no tension; Slow processes need time-lapse or progress markers
- **Common mistakes:** Rigging the outcome; A slow demonstration with no visible progress; Not explaining why it happened
- **Variations:** Sport: freeze a real race before the finish and ask who wins; Physics: 'Where will the ball land?' with marked zones; Auction: 'Which of these sold for more?'
- **Payoff requirement:** Show the outcome on camera by mid-video, explain why it happened and return to the options so viewers can score their guess.
- **Ethics risk:** low
- **Evidence:** [O] Generating a prediction before seeing an outcome improved learning, partly through surprise (Brod, Hasselhorn & Bjork 2018); a learning context, not watch time.

### QUE-010 · Which Type Are You

**Structure:** `Which [TYPE OF PERSON, PLAYER OR COOK] are you - [A], [B], [C] or [D]?`

Offers a set of recognisable types and asks viewers to place themselves. Self-categorisation taps identity and social comparison, so viewers comment with their type and tag friends who match another.

- **Example:** Which gym-goer are you: the 'one more set', the mirror checker, the chatter or the 20-minute warm-up?
- **First frame:** A four-panel grid of the same person in a gym acting out each type, numbered 1 to 4.
- **Modalities:** visual, spoken, text · **Mechanisms:** identity, self-relevance, humor · **Best lengths:** 15-30s, 30-60s
- **Categories:** comedy, entertainment, sports, gaming, commentary
- **Strengths:** Drives tagging and sharing; Strong comedy potential; Builds shared community language
- **Weaknesses:** Stereotypes can offend; Slides into pseudo-psychology; Shallow on its own
- **Common mistakes:** Presenting the types as scientific personality profiles; Mean-spirited stereotypes; More types than fit on one screen
- **Variations:** 'Tell me your [CHOICE] and I'll guess your [TRAIT].' (played for fun only); Pop culture: 'Which [CHARACTER] are you when [SITUATION]?'; Ranking: 'Rank these [TYPES] from best to worst.'
- **Payoff requirement:** Give each type a punchline or a useful insight within 15-30 seconds, and end with a prompt to share which one they are.
- **Ethics risk:** medium (Keep types playful rather than psychological: vague descriptions feel personally accurate to almost anyone (the Barnum effect). Avoid stereotypes about protected groups.)
- **Evidence:** [O] Vague personality descriptions are rated as highly accurate by most people (Forer 1949, the Barnum effect), a reason to keep this format playful.

### QUE-011 · Settle the Debate

**Structure:** `Is [THING] [CATEGORY A] or [CATEGORY B]? [THE CRITERION OR RULING THAT WILL DECIDE IT].`

Asks viewers to rule on a classification argument with two camps. The low-stakes disagreement invites quick tribal identification, and promising a criterion or official ruling makes the answer feel earned rather than arbitrary.

- **Example:** Is chess a sport? The International Olympic Committee has an answer, and half of you won't like it.
- **First frame:** A chessboard set up on the start line of a running track beside a pair of starting blocks, on-screen text 'sport or not?'.
- **Modalities:** spoken, text, visual · **Mechanisms:** conflict, identity, information-gap · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** sports, comedy, commentary, entertainment, gaming, education
- **Strengths:** Polarising but light-hearted; Heavy comment engagement; Official rulings give a satisfying, citable answer
- **Weaknesses:** Classic debates are worn out; Some have no real answer; Arguments can get heated
- **Common mistakes:** Rehashing a classic debate with no new angle; Claiming a definitive answer where none exists; Mocking one side
- **Variations:** Official ruling: '[COURT OR BODY] actually ruled on whether [X] is [Y].'; Pronunciation or naming debates; 'Does [THING] count as [CATEGORY]?'
- **Payoff requirement:** Present the criterion or official ruling with its source by mid-video and give a clear verdict, or explain why it is genuinely ambiguous.
- **Ethics risk:** low
- **Evidence:** [O]

### QUE-012 · Intuition Trap Question

**Structure:** `Quick: [SHORT PUZZLE WITH AN OBVIOUS BUT WRONG ANSWER]. Answer in [N] seconds.`

Poses a short reasoning question whose intuitive answer is wrong. Viewers answer in a second, then the reveal shows they were caught; the expectation violation is surprising and pushes rewatches and debate. Research on cognitive reflection shows many people give the intuitive wrong answer to items like this.

- **Example:** Quick: a cyclist rides 10 km uphill at 10 km/h, then 10 km back down at 30 km/h. What's her average speed? Three seconds.
- **First frame:** A simple hill graphic with a cyclist icon, '10 km/h' on the climb and '30 km/h' on the descent, a three-second timer in the corner.
- **Modalities:** text, spoken, visual · **Mechanisms:** expectation-violation, self-relevance, information-gap · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** education, science, facts-trivia, entertainment, business
- **Strengths:** A strong 'gotcha' moment; Teaches a real reasoning lesson; Comment debates about the answer
- **Weaknesses:** Famous puzzles (the bat and ball) are recognised instantly; Can make viewers feel stupid; Wording must be airtight
- **Common mistakes:** Ambiguous wording that makes the 'wrong' answer defensible; Copying famous test items word for word; Mocking people who got it wrong
- **Variations:** Visual trap: an illusion posed as a question; Probability trap: a coin or birthday-style puzzle; Money trap: a discount or interest puzzle
- **Payoff requirement:** Reveal the right answer (here 15 km/h) with a simple visual explanation within 10-15 seconds of the question.
- **Ethics risk:** low
- **Evidence:** [O] Cognitive Reflection Test (Frederick 2005): many people give the intuitive wrong answer to items of this type. Not tested as a hook.

### QUE-013 · Perception Self-Test

**Structure:** `[STIMULUS SHOWN OR PLAYED IN THE VIDEO]. Can you [SEE, HEAR OR TELL] [X]? [WHAT YOUR ANSWER REVEALS ABOUT PERCEPTION].`

The video itself is the test: an illusion, a tone, a colour. The answer can't be learned without experiencing the stimulus, so viewers stay through it, and because the result is personal they compare it with others in the comments.

- **Example:** Which of these two squares is darker? Decide before I slide them together.
- **First frame:** Two grey squares labelled A and B on a background that fades from black to white, one square on the dark side and one on the light side, on-screen text 'which is darker?'.
- **Modalities:** visual, audio, text · **Mechanisms:** self-relevance, expectation-violation, visual-salience, audio-salience · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** science, education, entertainment, facts-trivia
- **Strengths:** Can't be skipped without missing the experience; Personal results drive comments; Teaches perception science
- **Weaknesses:** Screens and speakers vary, so results are unreliable across devices; Hearing and vision tests carry health implications; Classic illusions are widely known
- **Common mistakes:** Presenting it as a medical test; Inventing population statistics ('only 5% can hear this'); Audio compression that ruins a sound test
- **Variations:** Audio: a rising tone, with a clear device caveat; Ambiguous image: 'What colour is this?'; Taste or smell test with household items, done along with the video
- **Payoff requirement:** Reveal the trick (slide the squares together, show the spectrum) within 10 seconds, explain the mechanism and add device or medical caveats.
- **Ethics risk:** medium (This is not a medical test: say so, point viewers with hearing or vision concerns to a professional, and don't invent percentages.)
- **Evidence:** [O]

### QUE-014 · Blind Pick Reveal

**Structure:** `Pick one - [OPTION 1], [OPTION 2] or [OPTION 3]. [WHAT EACH PICK DETERMINES, REVEALED ONE BY ONE].`

Asks viewers to choose between options that look identical or unexplained, then reveals what each one meant. Choosing before knowing creates a stake (like opening a gift), and each reveal is a small payoff that holds viewers through every option.

- **Example:** Pick a cup: 1, 2 or 3. One of them is the coffee that costs 40 pounds a bag.
- **First frame:** Three identical white mugs on a wooden table numbered 1, 2 and 3, steam rising from each, on-screen text 'pick one'.
- **Modalities:** visual, spoken, text · **Mechanisms:** anticipation, self-relevance, information-gap · **Best lengths:** 15-30s, 30-60s
- **Categories:** entertainment, reviews, product-demo, gaming, comedy
- **Strengths:** Viewers stay for every reveal, not just their own; Fits blind taste tests, reviews and loot openings; Simple to film
- **Weaknesses:** Can feel random; Reveals must mean something; Gimmicky if overused
- **Common mistakes:** Underwhelming reveals; Too many options; Rigging the 'best' option for a sponsor
- **Variations:** Doors or cards: 'Pick a door and I'll cook whatever's behind it.'; Blind ranking: rate items before learning price or brand; Viewer-chosen path: comments pick the option for the next part
- **Payoff requirement:** Reveal every option in turn within the video, saving the most interesting for last, and say what each pick meant.
- **Ethics risk:** low
- **Evidence:** [O]

### QUE-015 · Real or Fake Test

**Structure:** `One of these [IMAGES, CLIPS OR OBJECTS] is real. The other is [AI-MADE, FAKE OR A REPLICA]. Which one?`

Asks viewers to judge authenticity between two candidates. It taps a live concern (AI images, counterfeits) and lets viewers test a skill they want; the reveal plus the concrete tells teaches them to tell the difference.

- **Example:** One of these two photos of a spice market is a real photograph. The other was made by an image generator. Which one?
- **First frame:** Two side-by-side photos of a busy spice market with similar lighting and colours, labelled A and B, on-screen text 'one is AI'.
- **Modalities:** visual, text, spoken · **Mechanisms:** self-relevance, information-gap, novelty · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** technology, education, news, entertainment, reviews
- **Strengths:** Timely and useful; Teaches media literacy; Viewers rewatch to find the tells
- **Weaknesses:** AI tells change fast, so the video dates; Viewers may doubt that the 'real' one is real; Reposts can spread the fake without the answer
- **Common mistakes:** Not labelling the fake clearly at the end, so it circulates unlabelled; Using real people's likenesses in the fake; Claiming tells that work on every image
- **Variations:** Counterfeit goods: real versus fake trainers or banknote security features; Antiques: original versus replica; Sound: real instrument versus synthesiser
- **Payoff requirement:** Reveal which is real with two or three concrete tells by mid-video, and keep a visible 'AI' or 'FAKE' label on the fake from then on.
- **Ethics risk:** medium (Label the fake permanently on screen, never generate fakes of real people, and note that tells change and people are often poor at spotting fakes.)
- **Evidence:** [O] People struggled to tell AI-generated faces from real ones (Nightingale & Farid 2022, PNAS); the hook format itself is untested.

## results

_Results-first, proof, before/after, transformation_

### RES-001 · Finished Result Cold Open

**Structure:** `[FINISHED RESULT IN FRAME]. [TIME OR EFFORT] ago this was [HUMBLE STARTING MATERIAL]. Here's how it got from there to here.`

Frame 1 shows the end state of a process, then one line names an unlikely starting point. The distance between the impressive result and the humble origin opens a 'how?' question that only the process can close, so the viewer stays for the steps rather than for a reveal. It front-loads proof that the video is worth watching instead of asking for trust.

- **Example:** This end-grain cutting board was six offcuts in a furniture shop's scrap bin on Saturday morning. Here's every step.
- **First frame:** Close-up of a finished checkerboard end-grain cutting board, freshly oiled and glossy, on a workbench under a low side light.
- **Modalities:** visual, spoken, text · **Mechanisms:** information-gap, contrast, concreteness · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** tutorials, product-demo, education, entertainment
- **Strengths:** Proves the payoff exists in the first second, so there is no risk of a disappointing reveal; Works without speech: the result plus a one-line text overlay carries it; Turns an ordinary process into a story about distance travelled from start to finish
- **Weaknesses:** Spends the biggest visual moment up front, so the middle must earn attention through process craft; Weak when the starting material isn't surprising (a kit that becomes the thing on the box); Viewers who only wanted to see the result can leave once they have it
- **Common mistakes:** Naming the starting point vaguely ('some old wood') so there is no contrast; Showing the result too small or too dimly lit to read on a phone; Never returning to the finished result at the end, which leaves the arc open; Skipping the hardest step, the one viewers most wanted to see
- **Variations:** Origin first, then a hard cut to the result: '[RAW MATERIAL]. [TIME] later:'; Result held beside a leftover piece of the original material in one shot; Silent version with a text counter of build hours; Third-person version: 'My [RELATIVE] made this from [ORIGIN]'
- **Payoff requirement:** Show the starting material clearly within the first 5 seconds, cover every step that changes its form, and return to the finished result in the final 3 seconds.
- **Ethics risk:** medium (Show the real finished piece, not a reshoot or a better unit; if steps were skipped, outsourced or redone, say so on screen.)
- **Evidence:** [O] Telling an outcome before its causes produces curiosity in structural-affect theory of stories (Brewer & Lichtenstein 1982); spoiler studies (Leavitt & Christenfeld 2011) found knowing an ending did not reduce enjoyment, but later studies disagree (contested). None tested short-form hooks.

### RES-002 · Simultaneous Split-Screen Before-After

**Structure:** `Same [SUBJECT], [TIME] apart: [BEFORE STATE] and [AFTER STATE] in one frame, both visible from the first moment. It came down to [NUMBER] [CHANGES OR DECISIONS].`

Both states share the frame from frame 1, so the eye makes the comparison instantly and the size of the change registers before any words. Because the result is already given, the open question shifts to the cause, and the stated number of changes makes that cause feel concrete and finite.

- **Example:** Same 4 m² balcony, five months apart: bare concrete on top, 30 pots of herbs and tomatoes below. It came down to three decisions.
- **First frame:** Stacked split screen: the top half shows a bare grey concrete balcony with one plastic chair; the bottom half shows the same balcony from the same corner, crowded with green pots and a tomato vine on a trellis.
- **Modalities:** visual, text · **Mechanisms:** contrast, visual-salience, information-gap, specificity · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** tutorials, education, motivation, product-demo
- **Strengths:** The size of the change is understood in under a second, even with sound off; The stated number of changes promises a finite, digestible explanation; One image carries the hook, so it doubles as the cover frame
- **Weaknesses:** Halves the screen, so detail is lost on small phones; No reveal moment is left, so the video relies entirely on the 'how'; Subtle changes (posture, skin, small repairs) look unconvincing at half size
- **Common mistakes:** Different angles, lenses or lighting in each half, which makes the comparison look rigged; Putting the after where viewers expect the before (top or left); Claiming 'one change' when several were made
- **Variations:** Wipe that sweeps across the frame from the before to the after over 2 seconds; Three panels: before, halfway, after; Picture-in-picture: the before as a small inset in the corner of a full-frame after; Same split with the cost of each change printed under the after
- **Payoff requirement:** Name and show each of the stated changes in order, each with its visible effect, and end on a full-frame after shot in the final 3 seconds.
- **Ethics risk:** medium (Match angle, lens, lighting and season in both halves; disclose filters, staging or paid help, and don't present a best-case result as typical.)
- **Evidence:** [O]

### RES-003 · Matched-Angle Snap Reveal

**Structure:** `[BEFORE SHOT, ONE SECOND] then a hard cut on the beat to [AFTER SHOT FROM THE IDENTICAL ANGLE], with text: '[TIME OR ACTION] later'.`

The before is held just long enough to register, then a cut from the same tripod position swaps it for the after, so only the changed elements jump while everything else stays still. The matched framing turns the change into sudden visual movement the eye can't ignore, and the early payoff invites a rewatch to compare the two frames.

- **Example:** My 1998 hatchback's yellowed, foggy headlight; cut; the same headlight from the same angle, clear. Text: '20 minutes, sandpaper and UV sealant.'
- **First frame:** Tight shot of a car headlight lens clouded yellow with oxidation, red paint and a garage wall visible at the edges.
- **Modalities:** visual, audio, text · **Mechanisms:** contrast, pattern-interrupt, visual-salience · **Best lengths:** under-15s, 15-30s
- **Categories:** tutorials, product-demo, entertainment, education
- **Strengths:** Delivers a satisfying payoff within two seconds, which suits loops and replays; Identical framing reads as honest because nothing else in the shot changes; Pairs naturally with a music beat or a sound effect on the cut
- **Weaknesses:** The transformation is spent by second 2, so the rest of the video needs a tutorial or a second reveal; The shot must be planned before work starts; it can't be made afterwards; Small changes disappear if the camera shifts even slightly
- **Common mistakes:** Moving the camera between shots so the whole frame jumps and the change is lost; Holding the before for longer than about 2 seconds; Cutting off the beat, so the swap feels accidental
- **Variations:** Several matched snaps in a row, one per stage of the work; Reverse snap: the after first, then a cut back to the shocking before; Hand swipe across the lens that hides the cut; Snap, then 'Here's how' and the full tutorial
- **Payoff requirement:** Land the after shot by second 2; if the video continues, show the method that produced it and return to the matched after at the end.
- **Ethics risk:** medium (The after must be the same object after the stated work: don't swap in a new part, a stock image or a filtered shot, and state the true time taken.)
- **Evidence:** [O] Abrupt visual onsets capture attention in lab visual-search tasks (Yantis & Jonides 1984); not tested on feeds.

### RES-004 · Before-Only Transformation Promise

**Structure:** `This [SUBJECT IN BAD STATE] is going to be [TARGET STATE] by the end of this video. [BUDGET, TOOL OR TIME CONSTRAINT].`

Only the starting state is shown and the after is explicitly held back until the end, which turns the whole video into anticipation of one reveal. The worse the starting point and the tighter the constraint, the more doubt the viewer feels, and that doubt is what keeps them watching to see whether it works.

- **Example:** This €5 flea-market armchair with a cat-shredded seat is going to look showroom-new by the end of this video. Budget: €40.
- **First frame:** A worn wooden armchair on a pavement, its seat fabric clawed into strips with yellow foam showing, a handwritten '€5' tag tied to one arm.
- **Modalities:** visual, spoken, text · **Mechanisms:** anticipation, contrast, stakes, information-gap · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** tutorials, entertainment, challenges, product-demo
- **Strengths:** Holds the strongest image until the end, which protects completion; The constraint adds a second question (can it be done for that?) on top of the reveal; Process footage feels purposeful because every step moves toward a promised image
- **Weaknesses:** If the reveal underwhelms, the whole video feels like bait; Tension is hard to hold through a long middle; it needs visible progress every few seconds; Viewers who leave early never see the best image
- **Common mistakes:** Making the before look worse than it was with added mess or harsh lighting; A vague target ('better') instead of an end state the viewer can picture; Teasing the after in a corner of the frame, which kills the anticipation
- **Variations:** Checkpoint cards ('halfway') that show partial change without the final look; Doubter framing: '[PERSON] said this was scrap. Watch.'; Timer version: the target plus a countdown clock in the corner; Inspiration image shown as the target, then the attempt to match it
- **Payoff requirement:** Show visible progress at least every 5-8 seconds and reveal the full after, framed like the opening before shot, in the last 3-5 seconds.
- **Ethics risk:** medium (Don't stage the before as worse than it was; state the real budget including tools and materials, and show the real final piece without beauty filters.)
- **Evidence:** [O]

### RES-005 · Day-Counter Progression Montage

**Structure:** `[SUBJECT OR SKILL]: day 1 to day [N], one [CLIP OR PHOTO] every [INTERVAL], with an on-screen day counter.`

A ticking counter and a series of snapshots turn slow change into visible movement, and each new frame invites comparison with the last. The viewer is pulled forward by wanting to see the final day, and the counter acts as a progress bar that shows how far away the payoff is.

- **Example:** Learning a freestanding handstand: day 1 to day 90, one clip every 10 days. Day 1 lasts 0.4 seconds.
- **First frame:** A person in a park kicking up toward a handstand and falling sideways onto the grass, with a large 'DAY 1' counter in the top third of the frame.
- **Modalities:** visual, text · **Mechanisms:** anticipation, contrast, specificity · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** motivation, sports, challenges, education
- **Strengths:** Makes gradual change visible and satisfying; The counter tells viewers how long until the payoff; Honest early failures build credibility for the final result
- **Weaknesses:** Requires months of consistent documentation before posting; Gaps in the series break the sense of steady progress; If change between steps is small, the middle feels repetitive
- **Common mistakes:** Inconsistent framing and lighting, so frames can't be compared; Opening on the final day, which removes the pull of the counter; Clips that run too long per step; about a second each is usually enough
- **Variations:** Attempt counter instead of days: 'attempt 1 to attempt 400'; Age counter for pets or plants: 'week 8 to week 52'; Countdown version: start at the final day and count back to day 1; Twin counters: two people or two methods progressing side by side
- **Payoff requirement:** Reach the final day in the last 3-5 seconds and hold it for at least 2 seconds; every intermediate step must show real change.
- **Ethics risk:** medium (Use footage from the dates shown in the same angle and conditions, and disclose missing days, coaching, or anything else (supplements, editing) that affected the result.)
- **Evidence:** [O]

### RES-006 · From-A-To-B Metric Headline

**Structure:** `My [METRIC] went from [NUMBER A] to [NUMBER B] in [TIMEFRAME]. It took [SMALL, SPECIFIC INPUT].`

Two precise numbers for the same measure make the change concrete and checkable, and the small stated input creates a mismatch between effort and outcome that the viewer wants explained. Exact figures sound measured rather than estimated, and viewers instantly compare them with their own number.

- **Example:** My 2017 laptop went from a 94-second boot to 19 seconds this afternoon. It took one screwdriver and one part.
- **First frame:** A laptop on a desk with an on-screen stopwatch overlay reading 1:34, the operating system's loading spinner still turning.
- **Modalities:** spoken, text, visual · **Mechanisms:** specificity, contrast, information-gap, self-relevance · **Best lengths:** 15-30s, 30-60s
- **Categories:** technology, tutorials, education, business
- **Strengths:** Numbers stand out as on-screen text and survive sound-off viewing; Viewers can apply it at once, because they know their own figure for the metric; Sets a clear, verifiable payoff the video can prove on camera
- **Weaknesses:** A delta without proof footage invites distrust in the comments; Only works for outcomes that are measurable and meaningful to the audience; Tempts creators to pick the most flattering start and end points
- **Common mistakes:** Rounding to suspiciously neat numbers; Hiding the real cost of the input (the 'one part' was an expensive upgrade) until the end; Measuring A and B under different conditions
- **Variations:** Delta read off a physical instrument in frame: scale, stopwatch, thermometer; Loss version: 'My [METRIC] dropped from [A] to [B]; here's what I did wrong'; Effort ratio: '[CHANGE] for every [MINUTE OR EURO] spent'; Bare numbers only: the two figures as text with no adjectives
- **Payoff requirement:** Show both measurements being taken on camera (or the raw records) and explain the input step by step before the final 5 seconds.
- **Ethics risk:** medium (Use real measurements taken the same way both times and show how they were taken; don't use this structure for health or income claims you can't show are typical.)
- **Evidence:** [O]

### RES-007 · Result With Input Ledger

**Structure:** `[FINISHED RESULT IN FRAME]. Total cost: [AMOUNT]. Total time: [DURATION]. The usual price: [COMPARISON].`

The viewer sees a desirable outcome and its bill at the same time, and the gap between what it looks worth and what it cost is the hook. Money and time are measures everyone carries, so viewers compare against their own spending, which pulls in people who weren't looking for the topic.

- **Example:** Five days of lunches for two, all in these glass boxes: $23.40 at the store and 70 minutes of prep on Sunday. Our usual weekday lunch spend was about $90.
- **First frame:** Ten glass meal-prep containers in two rows on a counter, filled with rice, roasted chicken thighs and green beans, a printed grocery receipt lying across the front row.
- **Modalities:** visual, text, spoken · **Mechanisms:** contrast, specificity, self-relevance, utility · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** business, tutorials, education, motivation
- **Strengths:** Combines visual proof with a number, so it works with sound on or off; Money and time travel beyond any one niche; The ledger sets up an itemised breakdown for the body
- **Weaknesses:** Prices date quickly and differ by country, inviting 'not where I live' replies; Cheapness framing can undervalue skilled or premium work; Viewers fixate on omitted costs (tools already owned, labour)
- **Common mistakes:** Leaving out pantry staples, tools or shipping to shrink the total; No date or location for the prices; A comparison price that is an inflated worst case
- **Variations:** Time-only ledger: '[RESULT]: 14 minutes, start to finish'; Per-unit ledger: '[RESULT] at [COST] per [SERVING OR USE]'; Two ledgers side by side: bought vs made; Running total that climbs on screen as each item is added
- **Payoff requirement:** Itemise every cost and block of time on screen by the end, with receipts or prices visible, and show the full result again in the final seconds.
- **Ethics risk:** medium (Include all costs (staples, tools, shipping), state the date and country of the prices, and say if anything was gifted or sponsored.)
- **Evidence:** [O]

### RES-008 · Disaster Result First

**Structure:** `This is [RUINED OUTCOME]. It happened because of [ONE COMMON ACTION], and [WHO ELSE] probably does it too.`

Opening on a failure engages loss aversion: viewers who own the same thing or do the same task want to learn how to avoid the damage. A ruined object breaks how it should look, which is visually arresting, and naming a common cause makes it self-relevant straight away.

- **Example:** This is my grandmother's cast-iron skillet after one dishwasher cycle: orange rust, edge to edge. If you own one, here's what not to do and how I saved it.
- **First frame:** A cast-iron skillet held up to the camera, its cooking surface covered in patchy orange rust, an open dishwasher behind it.
- **Modalities:** visual, spoken, text · **Mechanisms:** loss-aversion, self-relevance, expectation-violation, concreteness · **Best lengths:** 15-30s, 30-60s
- **Categories:** education, tutorials, reviews, storytelling
- **Strengths:** Failure footage is rarer and more arresting than polished results; Built-in utility: viewers learn what to avoid without paying for the mistake; Showing your own error builds trust
- **Weaknesses:** Can attract comments mocking the mistake; Without a recovery or lesson it reads as misery bait; Staged disasters are easy to spot and damage credibility
- **Common mistakes:** Causing damage deliberately and presenting it as an accident; Revealing the cause only in the last second, so most viewers miss the useful part; Exaggerating how common the mistake is
- **Variations:** Disaster then fix: the recovery becomes the second half; Slow-burn disaster: 'This is what [TIME] of [IGNORED SIGN] did to [OBJECT]'; Near miss: the result that almost happened and the habit that prevented it; A professional's own failed result and the diagnosis
- **Payoff requirement:** Name the exact cause by seconds 5-8, explain how to prevent it, and show the fix or recovery before the end where possible.
- **Ethics risk:** medium (Don't stage accidents or exaggerate damage; if the failure was recreated for the camera, say so, and don't show unsafe recovery methods without warnings.)
- **Evidence:** [O] Loss aversion is well established for decisions (prospect theory, Kahneman & Tversky 1979); its effect on whether people keep watching is untested.

### RES-009 · Promised Versus Delivered

**Structure:** `[PROMISED OR ADVERTISED VERSION]: [IMAGE OR CLAIM]. What I actually got: [REAL OUTCOME].`

A target image and the real outcome are put side by side, and the size and direction of the mismatch is the hook: viewers want to see how far reality fell short or, rarely, beat the promise. It taps the shared experience of listing photos and recipe pictures that don't match life, so it is both relatable and useful as a warning.

- **Example:** Booking photo: 'sea view.' My actual sea view: a 10-centimetre sliver of blue between two parking garages.
- **First frame:** A phone in the foreground showing a hotel listing photo of an open turquoise bay; behind it, slightly out of focus, a window facing a concrete wall.
- **Modalities:** visual, text, spoken · **Mechanisms:** contrast, expectation-violation, humor, self-relevance · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** reviews, comedy, entertainment, commentary, product-demo
- **Strengths:** Instantly legible: everyone knows what the advertised version is supposed to look like; The same skeleton works for comedy and for consumer warnings; The real outcome is cheap to film and needs no skill
- **Weaknesses:** Can turn into unfair pile-ons against small businesses; A crowded format; it needs a specific, surprising gap to stand out; Only works if the gap is large
- **Common mistakes:** Comparing a deliberately bad attempt with a professional photo and implying the product failed; Not showing the source of the promise (listing, box, recipe card) on screen; Ending without a takeaway (refund, fix, what to check next time)
- **Variations:** Beat the promise: the rare case where reality is better than the photo; Recipe photo vs my attempt vs my second attempt; Spec sheet vs measured value (claimed battery capacity vs what I measured); Listing to arrival in one continuous walk-in take
- **Payoff requirement:** Show the source of the promise and the real outcome clearly in the first 3 seconds, then explain why it happened or what to check before the end.
- **Ethics risk:** medium (Compare like with like, show the original listing or claim accurately, and keep complaints about named businesses factual.)
- **Evidence:** [O]

### RES-010 · Reaction Before Reveal

**Structure:** `[PERSON'S FACE REACTING TO SOMETHING OFF-CAMERA] for [1-3 SECONDS], then a cut to what they are seeing: [RESULT].`

A face in the first frame reacting strongly to something out of shot opens an immediate gap: what are they looking at? The hidden result borrows the intensity of the reaction, so it arrives already framed as remarkable.

- **Example:** My 88-year-old grandfather watching the 8 mm film of his 1961 wedding, which nobody had been able to play for 40 years; then the screen: the scanned, colour-corrected footage.
- **First frame:** Close-up of an elderly man in a cardigan on a sofa, lit by the glow of a TV, his hand rising to his mouth and his eyes filling up.
- **Modalities:** visual, audio, spoken · **Mechanisms:** information-gap, emotional-arousal, anticipation · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** storytelling, technology, entertainment, documentary
- **Strengths:** Faces read instantly on small screens and carry emotion without sound; The reaction pre-sells the result, so modest results feel bigger; Works for client reveals, gifts, restorations, tastings and pets
- **Weaknesses:** Depends on a genuine reaction that can't be planned; Faked and exaggerated reactions are common, so audiences are sceptical; Raises privacy and consent questions with family and clients
- **Common mistakes:** Coaching or re-staging the reaction; Holding the reaction so long that viewers leave before the reveal; A result that doesn't justify the reaction, which reads as bait
- **Variations:** Pet reaction: a dog seeing a new yard or toy for the first time; Expert reaction: a professional inspecting the result in silence, then a verdict; Grid of several faces reacting before the reveal; Self-reaction: the creator's own face reading a test result for the first time
- **Payoff requirement:** Cut to the result within 3 seconds, show it long enough to be understood, and keep the reaction and the result from the same moment and person.
- **Ethics risk:** medium (Use only genuine, unprompted reactions from people who agreed to be filmed and posted, and never splice a reaction onto a different moment.)
- **Evidence:** [O] Faces capture attention in lab studies (e.g. Theeuwes & Van der Stigchel 2006); not tested as a short-form hook.

### RES-011 · Achievement Moment Cold Open

**Structure:** `[LIVE FOOTAGE OF THE MOMENT OF SUCCESS] with text 'Attempt [NUMBER]'. Then: '[TIME] ago I couldn't [STARTING ABILITY].'`

The video opens on an event rather than a finished object: the instant a long-pursued goal finally happens, with real motion and real emotion. The attempt count turns a few seconds of success into evidence of a long struggle, which raises the question of how the person got there and makes the journey worth watching.

- **Example:** Attempt 312: the first kickflip I've ever landed, at 38, in an empty supermarket car park. Eight months ago I couldn't stand on the board without holding a fence.
- **First frame:** Low-angle shot of a skateboard flipping beneath a man's feet in mid-air in a car park at dusk, his arms flung out.
- **Modalities:** visual, audio, movement, text · **Mechanisms:** emotional-arousal, specificity, narrative-transportation, motion-salience · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** sports, motivation, storytelling, challenges
- **Strengths:** Authentic emotion and movement in frame 1; The number turns a single clip into a story of persistence; Gives the body a natural shape: the failures, then the moment again
- **Weaknesses:** Only possible if the moment was actually filmed; The success can look small to outsiders unless the struggle is shown; Repeats poorly: a second 'first time' video has far less pull
- **Common mistakes:** Inflating the attempt count; Cutting away before the moment is clearly visible; Leaving out the failures, which are what make the success meaningful
- **Variations:** Gaming: the first clear of a boss after [N] deaths, with the death counter on screen; Music: the first clean run of a passage after [N] weeks; First attempt and the successful attempt played back to back
- **Payoff requirement:** After showing the journey (failures, practice, turning point), replay the success in full so the final seconds land the same moment with context.
- **Ethics risk:** low (Keep the attempt count and timeline honest, and don't splice partial attempts into one 'success'.)
- **Evidence:** [O]

### RES-012 · Third-Party Case Result

**Structure:** `[PERSON, PET OR CLIENT] came to [ME OR US] [SPECIFIC STARTING PROBLEM]. This is [THEM] [TIME] later: [OBSERVABLE NEW STATE].`

The result belongs to someone other than the creator, which shifts the hook from self-promotion to a case study showing that a method worked on a real subject. Viewers with the same problem see themselves in the 'came to me' state, so the before is self-relevant and the after acts as social proof.

- **Example:** Biscuit came to the shelter so afraid of leashes she'd lie flat on the floor. This is Biscuit in week six, walking past a city bus on a loose lead.
- **First frame:** A small brindle dog lying flat on a shelter's tiled floor, a leash clipped to her collar, refusing to move.
- **Modalities:** visual, spoken, text · **Mechanisms:** social-proof, self-relevance, contrast, narrative-transportation · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** storytelling, education, motivation, documentary
- **Strengths:** A result on someone else is more persuasive than a self-reported one; The subject's story supplies emotion and stakes; Suits trainers, coaches, repair shops and other service work
- **Weaknesses:** Needs consent and often a signed release from the subject; One case can be atypical and misleading if presented as standard; Health, finance and legal claims carry regulatory risk
- **Common mistakes:** Presenting the best case ever as the normal outcome; Leaving out how long it really took or what other help the subject had; Using a person's struggle without their full informed consent
- **Variations:** The subject narrates their own before and after; Return visit: the subject a year later; Two cases with different starting points and the same method
- **Payoff requirement:** Show real footage of the before (not just narration) and the after, and explain the key steps that produced the change before the last 5 seconds.
- **Ethics risk:** medium (Get consent, show typical outcomes or label exceptional ones, disclose payment or relationships, and avoid medical or financial outcome claims you can't support.)
- **Evidence:** [O]

### RES-013 · One-Variable Twin Comparison

**Structure:** `These two [ITEMS] had identical [CONDITIONS] except one thing: [SINGLE VARIABLE]. [BOTH OUTCOMES SIDE BY SIDE].`

Two outcomes produced at the same time under the same conditions, differing in one variable, make cause and effect visible in one image. The viewer sees a difference at once and wants to know why the variable caused it, and the setup makes the claim feel tested rather than asserted.

- **Example:** Two tomato seedlings, same soil, same window, same water. The only difference: the one on the right got 10 minutes in front of a desk fan every day for three weeks.
- **First frame:** Two potted tomato seedlings side by side on a windowsill, the left one tall and spindly, the right one shorter with a visibly thicker stem.
- **Modalities:** visual, text, spoken · **Mechanisms:** contrast, information-gap, concreteness, utility · **Best lengths:** 15-30s, 30-60s
- **Categories:** science, experiments, education, tutorials
- **Strengths:** Feels like an experiment, which earns trust and shares; The single variable is a ready-made, memorable takeaway; Good for confirming or debunking common advice visually
- **Weaknesses:** Needs a controlled setup and time; Two samples can't establish a rule, and sceptical viewers will say so; Small differences don't read on a phone
- **Common mistakes:** Changing more than one thing between the two subjects; Not disclosing that the test was rerun until a good result appeared; Presenting one comparison as proof of a general law
- **Variations:** Three-way version: a control and two treatments; Dose version: the same variable at none, normal and double; Variable held back: show both outcomes first and name the variable after a beat
- **Payoff requirement:** State the single variable within 5 seconds, explain the likely mechanism, and say how many times it was tested and how far the result generalises.
- **Ethics risk:** medium (Don't rig the comparison or pick the best of several runs; say how many runs you did and that two samples can't prove a general rule.)
- **Evidence:** [O]

### RES-014 · Long-Term Follow-Up Check

**Structure:** `[TIME] ago I [DID THE THING] and filmed it. Here's what it looks like after [REAL-WORLD WEAR OR USE].`

Most results are shown on day one; this structure revisits one after time and use, which answers the question viewers actually have: does it last? The outcome could be good or bad, and that genuine uncertainty is the tension, while the willingness to look back reads as honesty.

- **Example:** Two winters ago I epoxy-coated this garage floor and posted it. Here's how it held up after road salt, a dropped jack and one leaking pickup.
- **First frame:** A grey epoxy-coated garage floor with visible scuffs, a phone in the foreground playing the original video of the same floor when it was glossy.
- **Modalities:** visual, spoken, text · **Mechanisms:** information-gap, utility, anticipation, contrast · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** reviews, tutorials, education, product-demo
- **Strengths:** Rare compared with day-one results, so it stands out; Honest outcomes, including partial failures, build long-term trust; Reuses existing footage and points back to the original video
- **Weaknesses:** Needs a past video or documented baseline; Can be dull if nothing changed; Slow to make: the wait is the cost
- **Common mistakes:** Only revisiting projects that held up well; Not showing the original footage for comparison; Cleaning or repairing the result before filming without saying so
- **Variations:** 'Would I do it again?' verdict at the end; Follow-up on someone else's widely shared result, tried at home; Interval series: 1 month, 6 months, 2 years
- **Payoff requirement:** Show the original state and the current state at comparable angles, point out every flaw that has appeared, and give a clear verdict before the end.
- **Ethics risk:** low
- **Evidence:** [O]

### RES-015 · No-Cut Proof Take

**Structure:** `This looks [EDITED OR FAKE]. It isn't: [ONE CONTINUOUS TAKE WITH A VISIBLE PROOF DEVICE] while I [ACHIEVE RESULT].`

The hook names the viewer's disbelief before they voice it and promises evidence against it, turning scepticism into a reason to watch closely. A continuous shot with a running clock or unbroken camera move removes the usual explanation (it must be cut), so the viewer watches the whole take to check.

- **Example:** People think this is sped up. One take, phone stopwatch in frame: I solve this scrambled cube blindfolded.
- **First frame:** A scrambled 3x3 puzzle cube on a table beside a phone showing a stopwatch at 0:00.00, a sleep mask resting on top of the cube.
- **Modalities:** visual, text · **Mechanisms:** expectation-violation, information-gap, concreteness · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** entertainment, challenges, sports, experiments
- **Strengths:** Answers 'fake' comments in advance and turns them into engagement; Encourages rewatching to hunt for a hidden cut; Works for skills, rare results and surprising physical effects
- **Weaknesses:** Only as strong as the proof device: a clock added in editing proves nothing; One mistake ruins the take, so it can take many attempts; A false 'no edits' claim is easily exposed
- **Common mistakes:** Calling it 'unedited' after speed changes or stabilisation; The proof device leaving the frame for part of the take; Dead time at the start of the take before the action begins
- **Variations:** Second angle: a wide shot recorded at the same time, shown afterwards; Clip from a live stream as proof of no edits; Audio proof: a song or metronome playing continuously under the take
- **Payoff requirement:** Keep the proof device in frame for the whole take and deliver the result in the same shot; show long takes in full rather than trimming the middle.
- **Ethics risk:** medium (Only say 'no cuts' or 'not sped up' if it's literally true, and disclose any speed change, stabilisation crop or reshoot.)
- **Evidence:** [O]

### RES-016 · Many Results, One Method

**Structure:** `[RAPID MONTAGE OF N DIFFERENT RESULTS, ABOUT HALF A SECOND EACH]. Every one of these came from [ONE TOOL, TECHNIQUE OR RULE].`

A fast stack of varied results shows that something works repeatedly, not once, and the claim that a single method links them opens a specific information gap. Variety in the montage signals range, and the single named cause promises a compact lesson the viewer can learn.

- **Example:** Twelve portraits of twelve different people, all lit with one $8 sheet of white foam board.
- **First frame:** A warmly lit close-up portrait of a woman with soft shadow on one side of her face, which flips to the next portrait within half a second.
- **Modalities:** visual, text, spoken · **Mechanisms:** information-gap, utility, specificity, visual-salience · **Best lengths:** 15-30s, 30-60s
- **Categories:** tutorials, education, technology, product-demo
- **Strengths:** Proves repeatability, which a single before/after can't; Fast cuts create momentum from the first frame; The named method is a concrete lesson people save
- **Weaknesses:** Needs a back catalogue of results; Too fast a montage turns into visual noise on a small screen; Viewers may doubt that the one method was the only factor
- **Common mistakes:** Including results that depended on other gear or techniques; Naming the method only at the end, after most viewers have gone; Near-identical results that don't show range
- **Variations:** Results from viewers who used the method (with permission); Budget montage: everything made for under [AMOUNT]; Montage of failures that share one cause
- **Payoff requirement:** Name the method within 3 seconds of the montage ending and demonstrate it on at least one new example before the end.
- **Ethics risk:** medium (Only include results that genuinely used the stated method, credit other people's work, and don't imply the method alone did what other gear or editing did.)
- **Evidence:** [O]

### RES-017 · Small Habit, Projected Total

**Structure:** `[SMALL DAILY ACTION] doesn't feel like much. Over [LONG PERIOD] it adds up to [PROJECTED TOTAL, SHOWN AS A PHYSICAL PILE OR A NUMBER].`

A tiny repeated input is multiplied out to a large, often physical total, and the jump from trivial to substantial reframes a habit the viewer already has. The arithmetic is simple enough to check, so the surprise feels earned rather than claimed, and viewers apply it to their own habits at once.

- **Example:** Twenty pages a day sounds like nothing. Over a year it's 7,300 pages, which at 300 pages a book is this stack of 24 novels.
- **First frame:** A person sitting in a café chair holding one open paperback, beside a waist-high stack of 24 paperback novels on the floor.
- **Modalities:** visual, spoken, text · **Mechanisms:** self-relevance, contrast, concreteness, utility · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** education, motivation, business, facts-trivia
- **Strengths:** Turns an abstract benefit into a visible, memorable object; Almost everyone has some small daily habit, so relevance is wide; Transparent arithmetic is credible without outside sources
- **Weaknesses:** Projections assume perfect consistency, which few people manage; Money versions depend on assumed returns that mislead if hidden; The surprise is a single beat; the body needs practical steps to hold attention
- **Common mistakes:** Hiding the assumptions (rate, page count, days per year); Compound-interest projections with unrealistic returns; Presenting a projection as a guaranteed result
- **Variations:** Cost version: a small daily spend added up over a decade; Time version: minutes a day expressed as whole days per year; Reverse: a big goal divided down into a tiny daily step
- **Payoff requirement:** Show the arithmetic and every assumption on screen within the first 10 seconds, and end with a concrete way to start or track the habit.
- **Ethics risk:** medium (State every assumption; never present investment returns as guaranteed or use an unrealistic rate, and avoid giving financial advice without the appropriate disclaimers.)
- **Evidence:** [O]

### RES-018 · Winner Revealed First

**Structure:** `Out of [NUMBER] [OPTIONS] I tested for [TEST CONDITION], this one won: [WINNER IN HAND]. Here's how the other [NUMBER MINUS ONE] failed.`

Comparison videos usually save the winner for the end; this structure hands it over at once and makes the losers the content. Viewers who only want the answer get it, which builds goodwill, while the promise of specific failures gives everyone else a reason to stay, and the winner in frame tells shoppers immediately whether the video is for them.

- **Example:** Out of seven budget wireless earbuds I ran in for a week, this $19 pair won. Here's how the other six failed, starting with the pair that bounced into a storm drain.
- **First frame:** A runner's hand holding a small white earbud case open toward the camera, six other earbud cases lined up on a park bench behind it.
- **Modalities:** visual, spoken, text · **Mechanisms:** utility, information-gap, specificity · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** reviews, product-demo, technology, sports
- **Strengths:** Respects the viewer's time, which earns follows and saves; The losers' failures are often more entertaining than the winner's success; Clear relevance signal for shoppers in frame 1
- **Weaknesses:** Viewers who only wanted the answer leave early; Real testing of every option is expensive and slow; Rankings date as products change
- **Common mistakes:** Undisclosed sponsorship of the winner; Test conditions that favour one option; Rushing the losers in one line, which wastes the second half
- **Variations:** Loser first: 'Don't buy this one', then the ranking; Price-tier winners: best under [A], best under [B]; Technique winner: the best of [N] methods I tried for [TASK]
- **Payoff requirement:** Show each loser's specific failure on camera, explain the test method, and restate the winner with its price or source at the end.
- **Ethics risk:** medium (Disclose sponsorships, affiliate links and free products; test every option under the same conditions, and don't leave out a competitor that would have won.)
- **Evidence:** [O]

## demonstration

_Showing a process, trick, product or satisfying action_

### DEM-001 · Mid-Action First Frame

**Structure:** `[HANDS OR TOOL ALREADY MID-ACTION IN FRAME 1, NO INTRO] with text: '[WHAT IS BEING MADE OR DONE]'.`

The first frame is already in motion (a pour, a cut, a swing) with no greeting or setup. Motion onset is one of the strongest bottom-up attention cues, and an action in progress implies an outcome a few seconds away, so the viewer stays to see it complete.

- **Example:** Molten aluminium from 40 crushed soda cans pouring into a sand mould. Text: 'Making a bottle opener from my recycling.'
- **First frame:** A glowing orange stream of molten metal pouring from a steel crucible held in tongs into a packed sand mould, sparks at the edge of the frame.
- **Modalities:** visual, movement, audio · **Mechanisms:** motion-salience, anticipation, visual-salience · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** tutorials, product-demo, entertainment, experiments
- **Strengths:** Captures attention before any words are processed; Removes the dead time of intros that viewers skip; Works on mute and in any language
- **Weaknesses:** Viewers may not know what they're watching without a text label; Needs a visually active process; static work such as typing or writing doesn't qualify; The opening action must be strong enough to justify skipping any explanation
- **Common mistakes:** Starting a moment before the motion begins, so frame 1 is still; Opening on the least interesting part of the process; Camera shake or soft focus that turns the motion into blur
- **Variations:** Open mid-action at the climax, then 'let's go back to the start'; Extreme close-up of the action that pulls back to reveal the context; Freeze on the action with a sound cue, then resume
- **Payoff requirement:** Complete the opening action within 5 seconds (or loop back to it), and show the finished object or outcome by the end.
- **Ethics risk:** low
- **Evidence:** [M] Motion onset captures attention in lab visual-search tasks (Abrams & Christ 2003, Psychological Science); its effect in feeds has not been tested directly.

### DEM-002 · Progressive Surface Reveal

**Structure:** `[FIRST PASS OF A PROCESS THAT VISIBLY UNCOVERS OR COVERS A SURFACE], continued pass by pass to [FULL COVERAGE], with [NATURAL PROCESS SOUND] and no talking.`

The first stroke shows treated and untreated surface side by side, and the viewer's mind immediately extrapolates the finished state. Each further pass closes part of that predicted gap, so the satisfaction comes from steady progress toward completion, and leaving partway feels like abandoning an unfinished pattern.

- **Example:** A pressure washer cuts one clean stripe through a black, moss-covered brick patio, then clears the rest of it pass by pass.
- **First frame:** Top-down shot of a dark green-black brick patio with one bright, clean terracotta stripe running diagonally across it, the pressure-washer nozzle spraying at its edge.
- **Modalities:** visual, audio, movement · **Mechanisms:** anticipation, contrast, visual-salience, audio-salience · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** entertainment, product-demo, tutorials
- **Strengths:** Prediction and completion make it highly rewatchable; Needs no script, language or face; Before and after are visible in every frame, so any moment works as a cover image
- **Weaknesses:** Satisfying formats are crowded; the surface must be unusually dirty or the pattern unusual; Low information value, so it builds less loyalty than teaching content; Long sessions must be compressed without losing the stroke-by-stroke feel
- **Common mistakes:** Starting on a half-finished surface, which removes the contrast; Music that drowns out the process sound; Speeding up so much that strokes blur and the satisfaction disappears
- **Variations:** Peel: protective film coming off a new screen or appliance in one pull; Fill: resin or paint poured into a pattern until it's full; Strip: old paint or tape removed layer by layer; Uncovered detail: the cleaning reveals something hidden (a date stamp, a mosaic)
- **Payoff requirement:** Reach the fully treated surface by the end and hold the finished view for at least 2 seconds; show anything uncovered (text, pattern) clearly.
- **Ethics risk:** low
- **Evidence:** [O]

### DEM-003 · Full-Speed Then Slow Replay

**Structure:** `Watch [TRICK OR FAST MOVE] at full speed. Now again at [SLOWED SPEED]: watch [BODY PART OR DETAIL]; that's [WHAT YOU MISSED].`

The first pass is too fast to decode, which sets a perceptual puzzle; the instruction to watch again slower, with a named place to look, promises the solution. The viewer sees the same footage twice with different understanding, feels clever, and often watches a third time to catch it at full speed.

- **Example:** Watch the coin vanish. Again at quarter speed: keep your eyes on my right thumb, not the hand that opens.
- **First frame:** Close-up of two hands over a dark tablecloth, a silver coin held between the right thumb and fingertips.
- **Modalities:** visual, movement, spoken, text · **Mechanisms:** information-gap, expectation-violation, utility · **Best lengths:** under-15s, 15-30s
- **Categories:** entertainment, tutorials, sports, gaming
- **Strengths:** Built-in rewatch: the same footage is viewed two or three times; Works for magic, sports technique, gaming inputs and martial arts; The named detail gives viewers an active task
- **Weaknesses:** Needs a genuinely fast, hard-to-see move; Exposing methods can upset communities that guard them, such as magicians; Slow motion needs a high frame-rate source or it stutters
- **Common mistakes:** Not saying where to look, so viewers miss the detail in slow motion too; A camera trick in the full-speed pass that the slow replay exposes; A full-speed segment so long that the replay comes too late
- **Variations:** Freeze on the exact moment with an arrow overlay; Three speeds: full, half, frame by frame; Gaming: the controller input display shown during the slowed replay; A pro's move slowed beside an amateur's
- **Payoff requirement:** Run the slow replay within 4 seconds of the first pass, make the hidden detail clearly visible, and end with one more full-speed pass.
- **Ethics risk:** low (If the effect relies on editing, say so; don't present a camera trick as a real skill.)
- **Evidence:** [O]

### DEM-004 · Problem In Action, One-Move Fix

**Structure:** `[COMMON ANNOYANCE HAPPENING ON CAMERA, 1-2 SECONDS], then [SINGLE ACTION OR TOOL], then [PROBLEM GONE]. Text: '[PROBLEM]? [FIX IN 3-5 WORDS].'`

The viewer recognises a frustration they've had themselves, which creates self-relevance in the first second, and the fix arrives in one visible motion. The speed of the solution is the surprise: a problem people have put up with for years disappears in one move.

- **Example:** A hoodie zip jammed halfway. Rub a pencil tip along the teeth, one pull, and it glides up. Text: 'Stuck zip? Pencil graphite.'
- **First frame:** Close-up of a grey hoodie zip stuck halfway, fingers tugging at the pull tab, fabric bunched at the slider.
- **Modalities:** visual, movement, text, spoken · **Mechanisms:** self-relevance, utility, expectation-violation, concreteness · **Best lengths:** under-15s, 15-30s
- **Categories:** tutorials, product-demo, education
- **Strengths:** Instant recognition of the problem makes it highly self-relevant; The whole payoff can land in under 10 seconds; Practical tips are saved and shared
- **Weaknesses:** Only works if the fix is genuinely quick and reliable; Easy to copy, so originality fades fast; Product versions read as ads and get scrolled past if the problem isn't relatable
- **Common mistakes:** Staging a problem nobody actually has; Hiding that the fix took several tries; Showing the fix before the problem is recognisable
- **Variations:** Product version: the tool that solves it, with price and disclosure; Wrong fix first, then the right one; Chain: three related annoyances fixed back to back
- **Payoff requirement:** Show the fix working in real time within 5-8 seconds, with no hidden cut at the moment of the fix, and mention any limits.
- **Ethics risk:** medium (The fix must work as shown, in one take if claimed; disclose sponsorships and affiliate links, and warn about any safety or damage risk.)
- **Evidence:** [O]

### DEM-005 · Unlabelled Object In Use

**Structure:** `[UNFAMILIAR OBJECT DOING ITS JOB, NOT NAMED OR EXPLAINED] for [3-5 SECONDS], then: 'This is [OBJECT NAME], and it [PURPOSE OR ORIGIN].'`

The viewer sees a strange object doing something with obvious mechanical purpose but can't name it, which opens a question about what it is and why it exists. The action gives enough clues to make guessing irresistible, and the delayed name rewards viewers who stayed.

- **Example:** A cast-iron crank clamped to a table spins an apple while a blade peels off one unbroken ribbon of skin. 'This is a 1920s apple parer, and it still beats every gadget in my drawer.'
- **First frame:** A black cast-iron contraption clamped to a wooden table edge, a red apple speared on its prongs, a hand on the crank and a curl of peel starting to fall.
- **Modalities:** visual, movement, audio · **Mechanisms:** information-gap, novelty, motion-salience · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** history, product-demo, facts-trivia, entertainment
- **Strengths:** Comments fill with guesses about the object; Suits antiques, specialist tools, lab equipment and unusual kitchen gadgets; The motion explains half the purpose without words
- **Weaknesses:** Only works for objects with a visibly interesting action; No gap if viewers already know the object; Holding back the name too long frustrates viewers
- **Common mistakes:** Naming the object in the caption or title, which kills the question; An object that looks strange but does something dull; Never explaining why the object exists, which is the real payoff
- **Variations:** A tool from a specific trade (a farrier's, a bookbinder's) used by a practitioner; Modern and historical objects doing the same job side by side; Output first: the strange product (a perfect spiral of peel), then the device that made it
- **Payoff requirement:** Name the object and explain its purpose and origin within 8-10 seconds, then show it finishing its job.
- **Ethics risk:** low
- **Evidence:** [O]

### DEM-006 · Components Laid Out First

**Structure:** `[ALL RAW COMPONENTS LAID OUT NEATLY IN ONE SHOT]. These [NUMBER] things become [TARGET OBJECT] in [TIME].`

Showing every input before the build lets viewers try to predict how these parts could become the stated object, which turns the video into a puzzle they're solving. The tidy layout is satisfying in itself, and the stated time is a concrete expectation the process has to meet.

- **Example:** Nine parts from a hardware store, laid out on plywood: these become a self-watering planter in 25 minutes, for under €15.
- **First frame:** Overhead shot of nine items in a neat grid on plywood: a bucket, a length of PVC pipe, a plastic cup, a drill bit, a roll of tape, a bag of soil, a cotton rope, a seed packet and a marker.
- **Modalities:** visual, text, spoken · **Mechanisms:** information-gap, anticipation, specificity, visual-salience · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** tutorials, product-demo, education, experiments
- **Strengths:** Frame 1 is a shopping list, which encourages saves; The prediction puzzle keeps viewers watching to check their guess; Neat layouts read well as cover images
- **Weaknesses:** Less arresting than motion; the layout must be unusually tidy or surprising; No puzzle if the target object is obvious from the parts; Long builds break the promised time
- **Common mistakes:** Leaving out a component that appears later (glue, tools); A stated time that ignores drying or curing; Letting the finished object appear in the corner of the opening shot
- **Variations:** Cooking: '[N] ingredients, one pan'; Odd components: 'These [ODD ITEMS] become [UNEXPECTED OBJECT]'; Salvage: everything comes from one broken item
- **Payoff requirement:** Use every displayed component on camera, show the finished object by the end, and meet (or honestly correct) the stated time.
- **Ethics risk:** low
- **Evidence:** [O]

### DEM-007 · Counterintuitive Material Behaviour

**Structure:** `Watch what [MATERIAL OR OBJECT] does when I [ORDINARY ACTION]: [BEHAVIOUR THAT BREAKS EVERYDAY INTUITION].`

Viewers hold a strong intuitive model of how materials behave, and the demonstration breaks it in real time, which produces surprise and an urge to understand. Because the effect is shown rather than claimed, it can't be dismissed, and viewers stay for the explanation.

- **Example:** This is cornstarch and water. I punch it: it's solid and my fist bounces off. I rest my hand on it: my hand sinks right in.
- **First frame:** A glass baking dish filled with smooth white liquid, a fist mid-swing about to strike its surface.
- **Modalities:** visual, movement, spoken · **Mechanisms:** expectation-violation, novelty, information-gap, motion-salience · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** science, education, experiments, facts-trivia
- **Strengths:** Physical proof is more convincing than any statement; Viewers rewatch to see it again knowing what happens; Easy to replicate at home, which drives comments and shares
- **Weaknesses:** Classic demos are well known, so they need a fresh angle or scale; Needs a correct scientific explanation or it misinforms; Some materials are hazardous to replicate
- **Common mistakes:** Skipping the explanation, leaving only a 'cool' moment; Editing or effects that undercut the realness; Wrong or oversimplified science in the voiceover
- **Variations:** Scaled up: a whole tub of the material and someone walking across it; Control first: the same action on a normal material, then the odd one; Kitchen version: an everyday item behaving unexpectedly (a candle relighting from its own smoke)
- **Payoff requirement:** Show the effect in the first 3 seconds, explain the real mechanism in plain language by the midpoint, and finish with a bigger version of the effect.
- **Ethics risk:** low (Warn viewers about hazards before they copy it, and keep the science accurate.)
- **Evidence:** [O] Infants explore and learn more after seeing objects violate expectations (Stahl & Feigenson 2015, Science); adult feed behaviour has not been tested.

### DEM-008 · Open It Up Reveal

**Structure:** `Let's [CUT, CRACK, SAW OR TEAR] [OBJECT] open. [OPENING IN PROGRESS], then [INSIDE REVEALED].`

Viewers know the outside of the object but not its inside, and the act of opening it is a short physical countdown to the reveal. Watching the tool move through the object builds anticipation with a clear endpoint, and insides are often stranger than expected, which rewards the wait.

- **Example:** Sawing a 1970s golf ball in half: under the cover, it's packed with tightly wound rubber thread.
- **First frame:** A dimpled, yellowed golf ball clamped in a bench vice with a hacksaw blade resting on its seam.
- **Modalities:** visual, movement, audio · **Mechanisms:** anticipation, information-gap, novelty, motion-salience · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** science, education, product-demo, entertainment
- **Strengths:** The reveal is guaranteed and close, so few viewers leave before it; Works for teardowns, food cross-sections, geodes and unboxings; Insides are novel because few people have seen them
- **Weaknesses:** Destroys the object, which gets expensive; The payoff fails if the inside is boring; Teardowns can drift into long technical videos that lose general viewers
- **Common mistakes:** Cutting off camera and showing only the two halves; A slow opening with no visible progress, which drains anticipation; Not explaining what the inside is or why it's built that way
- **Variations:** Unboxing: packaging opened layer by layer; Teardown: a device taken apart with every part laid out; Cheap vs expensive version cut open side by side; Pause just before the halves separate, then reveal
- **Payoff requirement:** Finish the opening within 5-8 seconds, show the inside in clear close-up, and explain what it is and why it's built that way.
- **Ethics risk:** low (Use safe cutting methods, warn about hazards (batteries, pressurised items), and never fake an inside with a swapped object.)
- **Evidence:** [O]

### DEM-009 · Beyond-The-Eye Camera View

**Structure:** `[EVERYDAY EVENT OR OBJECT] seen through [HIGH-SPEED, MACRO, THERMAL OR UV CAMERA]: [WHAT THE NAKED EYE CAN'T SEE].`

An instrument shows a familiar thing in a way the eye never can, which produces strong perceptual novelty that needs no explanation to be striking. The familiar subject makes the novelty legible: viewers know what a balloon is, so seeing the water hold the balloon's shape after the rubber has gone is instantly surprising.

- **Example:** A water balloon popping at 2,000 frames per second: the rubber snaps away and, for a moment, the water keeps the balloon's shape in mid-air.
- **First frame:** A red water balloon hanging against a black background, a needle tip a centimetre from its side, with the text '2,000 fps'.
- **Modalities:** visual, text · **Mechanisms:** novelty, visual-salience, expectation-violation · **Best lengths:** under-15s, 15-30s
- **Categories:** science, education, entertainment, technology
- **Strengths:** Genuine visual novelty from everyday subjects; Understood instantly without words; Loops and rewatches well
- **Weaknesses:** Needs special equipment (high-speed, thermal or macro gear); Classic subjects such as balloons and droplets are well covered; Beautiful but forgettable without a short explanation
- **Common mistakes:** Software-interpolated slow motion that smears frames; No label for frame rate or magnification, so the sense of scale is lost; A subject where nothing surprising happens at that speed or scale
- **Variations:** Macro: grains of table salt revealed as tiny cubes; Thermal: a house's heat escaping around one badly fitted window; UV camera: the patches of skin your sunscreen missed; Real-time view first, then the same moment through the special camera
- **Payoff requirement:** Show the key hidden moment within 5 seconds, label the frame rate or magnification, and explain in a line or two why it happens.
- **Ethics risk:** low
- **Evidence:** [O]

### DEM-010 · Quantity Made Physical

**Structure:** `[NUMBER] [UNITS] of [THING] sounds abstract. This is what it actually looks like: [PHYSICAL QUANTITY ASSEMBLED ON CAMERA].`

Large numbers are hard to grasp, but a physical pile of the actual stuff is understood at a glance, so the demonstration turns an abstract figure into a visible jolt. The viewer often connects it to their own consumption, adding self-relevance to the visual surprise.

- **Example:** I drink one 330 ml can of cola a day. Here's a year of that: 365 cans, about 120 litres, stacked in my living room.
- **First frame:** A single red soda can on a coffee table, with a wall of stacked cans reaching almost to the ceiling behind the sofa.
- **Modalities:** visual, spoken, text · **Mechanisms:** concreteness, contrast, self-relevance, visual-salience · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** education, facts-trivia, science, experiments
- **Strengths:** Makes numbers memorable and shareable; The visual impact works on mute; Suits consumption, money, time and scale topics
- **Weaknesses:** Gathering or building large quantities takes effort; A wrong number misinforms at scale; Can feel preachy if used to shame viewers' habits
- **Common mistakes:** Using a figure from an unsourced blog; Padding the pile with hidden empty space or digital duplication without saying so; No person or doorway in frame for scale
- **Variations:** Scale model when the real quantity is too big to assemble; Time as objects: a year of screen time shown as a stack of film cases; Money shown in coins or prop notes, with props disclosed
- **Payoff requirement:** Show the arithmetic or the source of the number on screen, complete the physical display by the midpoint, and include a person or doorway for scale.
- **Ethics risk:** medium (Use figures from a cited source or your own visible arithmetic, disclose digital duplication and scale models, and don't use the visual to shame people's bodies or diets.)
- **Evidence:** [O]

### DEM-011 · Two Methods Side By Side

**Structure:** `[TASK]: [USUAL METHOD] and [ALTERNATIVE METHOD] in a split frame, started at the same moment. [VISIBLE DIFFERENCE IN SPEED, MESS OR RESULT].`

Two processes run in parallel in the same frame, so viewers keep comparing; the method they already use is on screen, which makes it immediately self-relevant. Because both start together, the difference unfolds over time instead of being announced, and attention holds until one finishes first.

- **Example:** Folding a T-shirt: the usual fold on top, the pinch-and-flip fold below, both started together. The bottom shirt is in the drawer before the top one is half done.
- **First frame:** Stacked split frame: two identical navy T-shirts lying flat on a white bed, a pair of hands poised over each.
- **Modalities:** visual, text, movement · **Mechanisms:** contrast, self-relevance, utility, anticipation · **Best lengths:** 15-30s, 30-60s
- **Categories:** tutorials, education, product-demo, experiments
- **Strengths:** The viewer's own method is on screen, so relevance is immediate; The race adds light competitive tension; Teaches by comparison rather than instruction
- **Weaknesses:** Both methods must be performed fairly and in sync; The split halves the detail of each technique; If the better method is hard to learn, the race speed misleads
- **Common mistakes:** Doing the usual method badly on purpose; Different camera angles or playback speeds for each side; Not teaching the better method slowly after the race
- **Variations:** Expert vs beginner using the same method; With and without a gadget on the same task; Sequential version for detailed tasks: method A in full, then method B; Three methods racing
- **Payoff requirement:** Let both methods finish on screen, then break the better one down step by step at a learnable speed before the end.
- **Ethics risk:** medium (Perform the usual method competently, at the same playback speed and from the same angle, and disclose if the gadget side is sponsored.)
- **Evidence:** [O]

### DEM-012 · Torture Test Demonstration

**Structure:** `[PRODUCT OR MATERIAL] vs [EXTREME FORCE OR CONDITION]. [THE TEST IN PROGRESS], then [CONDITION OF THE ITEM AFTERWARDS].`

A product is pushed far beyond normal use and the viewer watches to see whether it survives; the outcome is genuinely uncertain, which gives a simple suspense arc. The test also delivers durability evidence that a spec sheet can't.

- **Example:** A $25 hard-shell suitcase vs my hatchback's front wheel. Packed with a dozen eggs.
- **First frame:** A silver hard-shell suitcase lying flat on a gravel driveway directly in front of a car's front tyre, an egg carton visible through the half-open lid.
- **Modalities:** visual, audio, movement, spoken · **Mechanisms:** stakes, anticipation, conflict, utility · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** product-demo, reviews, experiments, entertainment
- **Strengths:** A binary outcome (survives or breaks) creates suspense; Impact and stress are arresting to see and hear; Produces honest durability evidence shoppers value
- **Weaknesses:** Destroyed products are a running cost; Extreme tests may not reflect real use, which can mislead buyers; Dangerous tests invite unsafe imitation
- **Common mistakes:** Rigging the test (a pre-damaged competitor, a reinforced sponsor item); Cutting away at the moment of impact; Not inspecting the item closely afterwards
- **Variations:** Escalation: drops from 1 m, 2 m, 4 m until it fails; Head to head: two brands under the same force; Compressed wear: a year of daily abuse simulated in one session
- **Payoff requirement:** Show the moment of stress uncut (with a slow replay if it's fast), then inspect the item in close-up and say what the result means for normal use.
- **Ethics risk:** medium (Don't rig tests or hide sponsorships; explain how the test relates to normal use, and warn viewers not to copy dangerous tests.)
- **Evidence:** [O]

### DEM-013 · Hidden Function Activation

**Structure:** `[FAMILIAR OBJECT MOST VIEWERS OWN]. [SMALL PRESS, TWIST OR FLIP], then [FEATURE IT HAD ALL ALONG, SHOWN WORKING].`

An object the viewer handles every day does something they didn't know it could, so the surprise is personal: they own one. The physical action makes the reveal concrete, and viewers usually want to go and check their own, which drives saves and shares.

- **Example:** See the little triangle next to the pump icon on your fuel gauge? It points to the side your fuel cap is on. Watch: arrow left, cap left.
- **First frame:** Close-up of a car dashboard fuel gauge, a fingertip pointing at the small triangle beside the fuel-pump icon.
- **Modalities:** visual, movement, text · **Mechanisms:** expectation-violation, self-relevance, utility, concreteness · **Best lengths:** under-15s, 15-30s
- **Categories:** tutorials, facts-trivia, education, technology
- **Strengths:** Personal relevance: viewers own the object; Very short payoff, ideal for loops and saves; Comments fill with people confirming it or adding others
- **Weaknesses:** Many viral 'hidden features' are myths, so credibility is on the line; Once a feature is widely known, the surprise is gone; Model differences bring 'mine doesn't have that' replies
- **Common mistakes:** Repeating an unverified claim about what a design detail is 'for'; Not showing the feature actually working; Claiming 'nobody knows' about something widely known
- **Variations:** Software: a hidden setting or gesture shown on screen; Packaging: the tab or fold built into a box; History: what an old design detail was originally for, with a source
- **Payoff requirement:** Show the feature working on a real object within 5 seconds, and back the claim with a demonstration or manufacturer source before the end.
- **Ethics risk:** medium (Verify the function with a manufacturer source or a demonstration; many popular 'hidden purpose' claims are false, so don't repeat them unchecked, and say when models differ.)
- **Evidence:** [O]

### DEM-014 · Hardest Moment First

**Structure:** `[THE MOST DIFFICULT 2-3 SECONDS OF A SKILLED PERFORMANCE] with text '[TIME SPENT LEARNING]'. Then the full performance from the start.`

Instead of building to the impressive part, the video opens on it, so the viewer sees peak skill at once and wants to see how the performer got there. The practice time frames the clip as mastery, and the full take that follows is watched with anticipation because the viewer knows the climax is coming.

- **Example:** One cucumber, one knife: the moment the paper-thin sheet passes a metre long without tearing. Text: 'Four years of practice.' Then the whole cut from the first slice.
- **First frame:** A chef's hands holding a translucent, continuous sheet of cucumber unrolling over a knife edge and draped across a dark wooden board.
- **Modalities:** visual, movement, text · **Mechanisms:** novelty, anticipation, authority, motion-salience · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** entertainment, tutorials, sports, motivation
- **Strengths:** Peak skill in frame 1; The full take afterwards is watched with anticipation, not impatience; Skill content earns respect and follows, not only views
- **Weaknesses:** Needs real mastery, which can't be faked convincingly; Entertains but doesn't teach unless explained; The full take drags if the climax was the only interesting part
- **Common mistakes:** Opening on a middling moment instead of the hardest one; Speeding up the full take and presenting it as real time; Cutting so often that the continuity that proves the skill is lost
- **Variations:** Gaming: the hardest input sequence with the input display, then the full run; Music: the fastest bar first, then the whole piece; Craft: the final precise fit (a dovetail joint sliding home), then the build
- **Payoff requirement:** Show the full performance, including the opening moment in context, uncut or with cuts disclosed, and end on the completed result.
- **Ethics risk:** low (Don't present sped-up or composited footage as real time.)
- **Evidence:** [O]

### DEM-015 · Try It Along Now

**Structure:** `Do this with me right now: [SIMPLE PHYSICAL INSTRUCTION]. [WHAT YOU'LL NOTICE], because [EXPLANATION].`

The viewer is asked to do a quick action with their own body or an object at hand, so the hook becomes something they experience rather than watch. Their own result is the payoff, which is unusually convincing, and the explanation lands harder because they've just felt the effect.

- **Example:** Close your left eye. Stare at the cross with your right eye and slowly move your face toward the screen. At some point the dot vanishes. That's your blind spot.
- **First frame:** A plain white screen with a black cross on the left, a black dot on the right, and the text 'Close your left eye.'
- **Modalities:** visual, spoken, text, movement · **Mechanisms:** self-relevance, novelty, utility, expectation-violation · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** science, education, facts-trivia, entertainment
- **Strengths:** Taking part holds attention more strongly than watching; The effect is proven on the viewer, not claimed; Comments fill with people reporting whether it worked
- **Weaknesses:** Instructions must be very simple or viewers give up; Results vary between people and screens; Viewers in public or on the move may not join in
- **Common mistakes:** Instructions given only in audio while most viewers watch muted; Too many steps before the effect appears; No explanation afterwards, leaving only a trick
- **Variations:** Object at hand: 'grab a pen and a coin'; Mental version: picture or count something a set way, then the reveal; Phone tilt: an illusion that changes when you tilt or move the screen
- **Payoff requirement:** Make the effect appear within 10 seconds of the first instruction, explain the mechanism straight after, and say what to try if it didn't work.
- **Ethics risk:** low (Avoid instructions that could cause injury, dizziness or eye strain.)
- **Evidence:** [O] Memory research on the enactment effect finds performed actions are remembered better than heard or read ones; effects on watch time are untested.

### DEM-016 · Wrong Tool, Right Job

**Structure:** `[TASK] with [UNEXPECTED EVERYDAY OBJECT INSTEAD OF THE USUAL TOOL]. [DEMONSTRATION], then [CLEAN RESULT].`

Pairing a task with an object that seems wrong for it creates an incongruity the viewer wants resolved: will it actually work? The demonstration answers at once, and if it works the viewer gains a tip that feels clever because it reuses something they already own.

- **Example:** Slicing a soft cheesecake with unflavoured dental floss pulled taut: eight clean wedges, no crumbs dragged across the top.
- **First frame:** A whole white cheesecake on a cake stand, a strand of dental floss held taut between two hands just above its surface.
- **Modalities:** visual, movement, text · **Mechanisms:** expectation-violation, utility, novelty, concreteness · **Best lengths:** under-15s, 15-30s
- **Categories:** tutorials, product-demo, entertainment, education
- **Strengths:** The odd pairing is surprising in a single frame; Practical payoff using things viewers already own; Easy to verify, so good tips spread
- **Weaknesses:** Associated with fake 'life hack' videos, so viewers are sceptical; Many substitutes are worse than the normal tool; Unsafe substitutions (electrical, chemical) can hurt people
- **Common mistakes:** A hack that only works in a staged setup; No comparison with the normal tool, so the benefit is unclear; Ignoring safety or damage risks
- **Variations:** Head to head: the odd tool vs the proper tool on the same task; Chain: one odd object used for three tasks; Honest fail: a popular hack tried on camera and failing
- **Payoff requirement:** Complete the task in real time with the substitute, compare the result with the usual method, and note any limits before the end.
- **Ethics risk:** medium (Only show hacks that work as shown without hidden help, warn about safety and damage risks, and never present dangerous substitutions.)
- **Evidence:** [O]

### DEM-017 · Setup Before The Release

**Structure:** `[ELABORATE SETUP SHOWN IN FULL, STILL] with text '[SETUP TIME] to build, [RUN TIME] to run.' [TRIGGER], then [CHAIN REACTION OR RELEASE].`

Showing a complex, primed setup before anything moves makes the viewer anticipate the release, and the gap between hours of building and seconds of running raises the stakes because one failure wastes it all. The trigger is a clear, visible point to wait for.

- **Example:** 2,400 dominoes across my kitchen and hallway. Text: '9 hours to build, 41 seconds to fall.' The cat is in the next room.
- **First frame:** Wide shot of a kitchen floor covered in coloured domino lines curving under a table and into a hallway, one finger hovering at the first domino.
- **Modalities:** visual, movement, audio, text · **Mechanisms:** anticipation, stakes, visual-salience, specificity · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** entertainment, experiments, challenges, science
- **Strengths:** Anticipation builds before the action starts; The release is a satisfying, loopable payoff; The build time supplies a story of effort for free
- **Weaknesses:** Huge preparation for a short payoff; A failure mid-run can waste the take (though it can become content); If the setup isn't visually clear, viewers don't know what to anticipate
- **Common mistakes:** Hiding cuts in the run while implying one continuous take; Lingering on the setup too long before the trigger; A camera position that can't follow the whole run
- **Variations:** Chain-reaction machine where each step triggers the next; Loaded launch: a catapult or bottle rocket shown primed before firing; Fail and rebuild: the run stops at step 14 and the fix is the second act
- **Payoff requirement:** Trigger the release within 3-5 seconds and show the entire run, preferably uncut; disclose any cuts.
- **Ethics risk:** low (Disclose hidden cuts or multiple takes when presenting a run as continuous.)
- **Evidence:** [O]

### DEM-018 · See-Through Mechanism

**Structure:** `This is a [CLEAR, CUTAWAY OR OPEN-CASE] version of [EVERYDAY MECHANISM]. Watch what happens inside when I [OPERATE IT].`

Everyday mechanisms are black boxes; a transparent or cutaway version shows the hidden parts moving as the viewer watches, so 'how does it work?' is answered by seeing rather than by explanation. The motion of internal parts is engaging on its own, which carries the viewer through the explanation.

- **Example:** This is a clear acrylic pin-tumbler lock. Wrong key: the pins sit at different heights. Right key: every pin lines up at the shear line and the cylinder turns.
- **First frame:** Close-up of a transparent acrylic lock cylinder held between two fingers, its brass and red pins visible inside, a key about to enter.
- **Modalities:** visual, movement, spoken · **Mechanisms:** information-gap, utility, motion-salience, concreteness · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** education, science, technology, product-demo
- **Strengths:** Answers 'how does it work?' visually, which is memorable; Moving internal parts are inherently watchable; Works for locks, engines, cisterns, watches, pumps and joints
- **Weaknesses:** Needs a transparent model, a cutaway or an animation; Complex mechanisms need narration and slow pacing; Viewers may want to see the real thing, not a model
- **Common mistakes:** Operating it too fast for viewers to follow the parts; Not pointing at the key component at the key moment; Animations simplified to the point of being wrong
- **Variations:** Cutaway of a real object (a sawn-open tap or shock absorber); Clear container showing a hidden process (a toilet cistern refilling); Exploded animation that reassembles into the real object
- **Payoff requirement:** Operate the mechanism at a speed viewers can follow, highlight the decisive moment (the click, the release), and connect it to the real-world version before the end.
- **Ethics risk:** low (Explain how a mechanism works without turning lock demos into instructions for defeating locks you don't own.)
- **Evidence:** [O]

## story

_Narrative openings: in medias res, personal stories, characters_

### STY-001 · In Medias Res Crisis

**Structure:** `[LINE OR SHOT FROM THE MOST TENSE MOMENT OF THE STORY]. [TIME] earlier, [ORDINARY STARTING SITUATION].`

The story starts at its point of highest tension and then jumps back, so the viewer gets a crisis without context and wants both the outcome and how it came to this. The flashback is tolerated, even welcomed, because the viewer now knows where it leads.

- **Example:** The ferry was pulling away from the dock in Split, and my passport was in the back of a taxi heading to the airport. Six hours earlier, I'd been very proud of my itinerary.
- **First frame:** Handheld shot from a dock of a white ferry pulling away, the gap of water widening, a backpack strap visible at the bottom of the frame.
- **Modalities:** spoken, visual, text · **Mechanisms:** narrative-transportation, anticipation, information-gap, stakes · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** storytelling, entertainment, comedy, documentary
- **Strengths:** Stakes are set in the first sentence; The flashback has a clear destination, which keeps the middle moving; Works with talking-head narration plus one illustrative shot
- **Weaknesses:** The crisis must be genuinely tense; a mild one sets a weak bar; Two timelines can confuse viewers in very short videos; A slow flashback loses viewers before the story returns to the crisis
- **Common mistakes:** A flashback that drifts into backstory unrelated to the crisis; Never returning to the opening moment; Spending too long on the 'earlier' setup before re-escalating
- **Variations:** Freeze on the crisis with 'Let me explain how I got here'; Crisis delivered as a single line of dialogue, then rewind; Crisis shown from another person's view first, then the narrator's version
- **Payoff requirement:** Return to the opening moment by about two-thirds of the runtime and resolve it clearly before the final 3 seconds.
- **Ethics risk:** medium (Don't invent or inflate the crisis; label dramatised or reenacted scenes.)
- **Evidence:** [M] Structural-affect theory of stories (Brewer & Lichtenstein 1982) links the order in which events are told to suspense and curiosity, studied with written stories; not tested on short-form video.

### STY-002 · Small Cause, Big Consequence

**Structure:** `[TRIVIAL, SPECIFIC ACTION OR ACCIDENT] is the reason [MAJOR, UNEXPECTED OUTCOME IN MY LIFE].`

The ending is given up front, but the chain of events from a trivial start to a big outcome is missing, and that missing chain is the hook. The more mundane the cause and the larger the consequence, the bigger the gap the viewer wants filled.

- **Example:** Leaving my umbrella on a tram in Lisbon in 2019 is the reason I now speak Portuguese and teach it online.
- **First frame:** The narrator on a sunny Lisbon street holding a battered black umbrella toward the camera as a yellow tram passes behind.
- **Modalities:** spoken, text, visual · **Mechanisms:** information-gap, contrast, narrative-transportation, specificity · **Best lengths:** 30-60s, 60-90s
- **Categories:** storytelling, entertainment, motivation, comedy
- **Strengths:** One sentence holds a complete promise: the start and the end; The chain of events gives the body its structure; Easy to source from real life; most people have a turning point like this
- **Weaknesses:** Every link in the chain must genuinely connect; Viewers disengage if the outcome sounds like a humblebrag; Long chains are hard to follow in 30 seconds
- **Common mistakes:** Skipping links, so the chain feels contrived; A cause that wasn't actually trivial (it was a plan); Reaching the turning point too late, after the viewer has lost the thread
- **Variations:** Historical: '[SMALL EVENT] is why [WORLD OUTCOME]'; Loss version: '[TINY MISTAKE] cost me [BIG LOSS]'; Photo chain: the links shown as 3-5 quick photos, one per beat
- **Payoff requirement:** Walk through every link from cause to outcome in order, so the final beat lands on the outcome stated in the hook within the last 5 seconds.
- **Ethics risk:** medium (Keep the chain true: don't compress or invent links to make the story neater, and don't present luck as a repeatable method.)
- **Evidence:** [M] Telling an outcome before its causes is the 'curiosity' ordering in structural-affect theory (Brewer & Lichtenstein 1982), studied with written stories; not tested on short-form video.

### STY-003 · Withheld Truth Confession

**Structure:** `For [TIME], I [HID OR PRETENDED SOMETHING SPECIFIC]. [WHAT CHANGED] made me stop.`

A confession reveals that the narrator has been hiding something, which signals intimacy and risk; viewers lean in because disclosures feel like privileged access. The length of the concealment and the trigger for coming clean promise a story with a turning point.

- **Example:** For two years, the 'homemade' pies at my café came from a supermarket freezer. A nine-year-old customer's question made me stop.
- **First frame:** A café owner in an apron behind a counter, looking straight into the camera, a glass case of pies beside her.
- **Modalities:** spoken, visual · **Mechanisms:** narrative-transportation, emotional-arousal, stakes, information-gap · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** storytelling, business, commentary, motivation
- **Strengths:** Vulnerability builds trust and connection quickly; A specific, surprising admission stops the scroll; Comments fill with viewers sharing their own versions
- **Weaknesses:** A real confession can harm the creator's reputation or business; Fake confessions are common, so audiences are wary; Some confessions implicate people who didn't consent
- **Common mistakes:** Inventing or inflating a confession for reach; A trivial admission dressed in dramatic framing; Oversharing about partners, employers or friends
- **Variations:** Professional: 'I used to tell every client [WRONG ADVICE]'; Comic: a harmless habit admitted with total seriousness; Late admission: the story first, the confession revealed at the end
- **Payoff requirement:** Explain why the secret was kept, what triggered the admission and what happened afterwards, all in this video.
- **Ethics risk:** medium (Only confess true things, never fabricate confessions for reach, and don't reveal other people's private information without consent.)
- **Evidence:** [O] A meta-analysis found people tend to like those who disclose to them (Collins & Miller 1994, Psychological Bulletin), in face-to-face settings; not tested for video hooks.

### STY-004 · Quoted Line Cold Open

**Structure:** `'[STRIKING LINE SOMEONE SAID TO ME, VERBATIM]', said [WHO], [WHEN AND WHERE], about [WHAT].`

The video opens with another person's words out of context, which creates a character and a relationship in one sentence and invites the viewer to work out what prompted it. A quoted line brings a voice different from the narrator's, adding conflict or warmth that plain narration lacks.

- **Example:** 'Your bread is fine. But it is not bread.' That's what an 80-year-old baker in Lyon said about the sourdough I'd spent a year perfecting.
- **First frame:** The quote in large serif type over a close-up of a crusty sourdough loaf on a floury bakery counter.
- **Modalities:** spoken, text, visual · **Mechanisms:** information-gap, conflict, narrative-transportation, specificity · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** storytelling, entertainment, comedy, motivation
- **Strengths:** A strong quote is short, shareable and readable on mute; Introduces a second character instantly; The line often doubles as the title and cover text
- **Weaknesses:** Needs a genuinely memorable real line; Out-of-context quotes can misrepresent the speaker; If the context is duller than the quote, the story deflates
- **Common mistakes:** Paraphrasing the line into blandness; Inventing a quote and attributing it to a real person; Taking too long to say who said it and why
- **Variations:** The narrator's own line: 'The worst thing I ever said to a customer was...'; Two quotes in conflict: what one person said vs what another said; The quote repeated at the end with a new meaning
- **Payoff requirement:** Give the full context of the line by the midpoint, show what happened as a result, and ideally return to the quote at the end with new meaning.
- **Ethics risk:** medium (Quote accurately, never attribute invented lines to real people, and don't identify private individuals unflatteringly without consent.)
- **Evidence:** [O]

### STY-005 · Character Quirk Portrait

**Structure:** `[NAMED PERSON WITH AGE OR ROLE] has [SPECIFIC, UNUSUAL HABIT OR TRAIT] for [DURATION OR FREQUENCY], including [EXTREME INSTANCE].`

A vivid, specific trait creates a character the viewer wants to understand, and the extreme instance proves the trait is real while pushing it into surprising territory. Names and numbers make the portrait feel true rather than invented, and the trait raises an obvious 'why?'.

- **Example:** My neighbour Ruth, 84, has swum in the North Sea every morning since 1979, including the January morning there was ice on the beach.
- **First frame:** An elderly woman in a red swimming cap walking into grey waves at dawn, frost visible on the sand in the foreground.
- **Modalities:** spoken, visual, text · **Mechanisms:** narrative-transportation, novelty, specificity, information-gap · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** storytelling, documentary, entertainment, motivation
- **Strengths:** Memorable characters are what people retell; Needs little footage: one shot of the person plus narration; Opens a natural question about the person's motive
- **Weaknesses:** Needs the real person's consent and goodwill; Can tip into mocking an unusual person; If the motive behind the habit is dull, the payoff disappoints
- **Common mistakes:** A vague trait ('she's really dedicated') instead of a specific one; Filming the person without their knowledge; Never explaining the motive behind the habit
- **Variations:** Self-portrait: the narrator's own odd habit described in the third person; Animal character: a pet or wild animal with a fixed strange routine; Place as character: a café that has done one odd thing every day for decades
- **Payoff requirement:** Reveal why the person does it (in their own words if possible) by the midpoint, and end on a moment that shows who they are, not just what they do.
- **Ethics risk:** medium (Get the person's consent, portray them respectfully, and don't exaggerate their habits for laughs.)
- **Evidence:** [O]

### STY-006 · Dated Historical Moment

**Structure:** `On [DATE], in [PLACE], [SPECIFIC PERSON OR GROUP] [DID OR EXPERIENCED UNEXPECTED THING].`

A precise date and place work like a documentary title card that signals a true story, and an unexpected event in the same sentence makes history feel immediate. The specificity adds credibility, and the strangeness of the event creates the need for context.

- **Example:** On 15 January 1919, in Boston's North End, a huge storage tank burst and a wave of molasses swept through the streets.
- **First frame:** A black-and-white archival photograph of a collapsed steel tank and wrecked buildings, with the text '15 January 1919, Boston'.
- **Modalities:** spoken, text, visual · **Mechanisms:** narrative-transportation, specificity, novelty, expectation-violation · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** history, storytelling, documentary, facts-trivia, education
- **Strengths:** Date-and-place framing signals a true story; Archival images make strong first frames; History micro-stories stay relevant for years
- **Weaknesses:** Well-known events need a fresh angle; Needs careful fact-checking; myths spread easily; Archival material may be low-resolution or under copyright
- **Common mistakes:** Repeating popular myths or exaggerated figures without checking sources; Opening with background ('In the early 1900s...') before the event; Using AI-generated 'archival' images without labelling them
- **Variations:** Present-day anchor: the same location today, then the date; Minute-level timestamp: 'At 12:40 p.m. ...'; Anniversary: 'Exactly [N] years ago today...'
- **Payoff requirement:** Explain what happened, why, and what changed afterwards, with sources in the caption or a pinned comment, before the end.
- **Ethics risk:** medium (Check facts against reliable sources, label reenactments and AI-generated images, and treat disaster victims with respect.)
- **Evidence:** [O]

### STY-007 · Goal, Obstacle, Deadline

**Structure:** `I had [TIME LEFT] to [CONCRETE GOAL], and [OBSTACLE THAT JUST APPEARED].`

One sentence sets up a goal, a clock and a problem, the basic engine of plot. The viewer immediately wants to know whether the narrator makes it, and the deadline tells them the payoff won't be far away.

- **Example:** I had 25 minutes until my girlfriend's parents arrived for dinner, and I'd just dropped the whole salmon on the kitchen floor.
- **First frame:** A whole cooked salmon fillet face-down on a tiled kitchen floor beside a dropped baking tray, a kitchen timer reading 25:00 on the counter.
- **Modalities:** spoken, visual, text · **Mechanisms:** stakes, anticipation, conflict, narrative-transportation · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** storytelling, comedy, entertainment
- **Strengths:** The most compact way to set stakes; Fits almost any real-life story; Viewers root for or against the narrator, which drives comments
- **Weaknesses:** The stakes must be real enough to care about; A predictable outcome removes the tension; A long explanation of the goal kills the momentum
- **Common mistakes:** Giving away the outcome in the caption; Low stakes framed as high drama; Losing track of the clock, so the deadline stops mattering
- **Variations:** Dilemma: 'I had [TIME] to choose between [A] and [B]'; On-screen countdown that runs through the whole story; Third person: 'My dad had 10 minutes to...'
- **Payoff requirement:** Keep the clock visible or mentioned through the story, and reveal clearly whether the goal was met, and how, before the final 3 seconds.
- **Ethics risk:** low
- **Evidence:** [O]

### STY-008 · Message Thread Story

**Structure:** `[SCREEN RECORDING OF A MESSAGE THREAD, FIRST MESSAGES VISIBLE] with caption: 'This is how [RELATIONSHIP] told me [EVENT].'`

The story is told through messages appearing one by one, a format every viewer reads fluently and associates with private, unfiltered talk. Each new message is a small cliffhanger, and the feeling of reading someone else's chat adds pull.

- **Example:** Mum, 7:02 a.m.: 'did you take the turkey out of the freezer'. 7:02: 'the turkey'. 7:03: 'answer me'. Caption: 'This is how Christmas Eve started.'
- **First frame:** A phone screen recording of a chat with a contact named 'Mum', three grey message bubbles timestamped 7:02-7:03 and no replies yet.
- **Modalities:** text, visual, audio · **Mechanisms:** information-gap, narrative-transportation, anticipation, humor · **Best lengths:** 15-30s, 30-60s
- **Categories:** storytelling, comedy, entertainment, fiction
- **Strengths:** Readable on mute; the format is the visual; Timestamps supply built-in pacing; Cheap to make and universally understood
- **Weaknesses:** Strongly associated with fabricated drama, so trust is low; Real people's messages raise privacy problems; Text-only visuals get monotonous after about 30 seconds
- **Common mistakes:** Fabricating threads and presenting them as real; Leaving names, numbers or profile photos of real people visible; Revealing messages too fast to read
- **Variations:** Labelled fiction: an invented thread between two historical figures; Voiced thread: the creator performs both sides aloud; Email thread for workplace stories
- **Payoff requirement:** Reveal the thread at a readable pace (1-2 seconds per short message) and reach the resolution of the event in the thread or in narration before the end.
- **Ethics risk:** high (This format is widely used for fake drama. Use real messages with consent and redact personal details, or label the thread clearly as fiction or a reenactment.)
- **Evidence:** [O]

### STY-009 · Eyewitness Just Now

**Structure:** `I just watched [SPECIFIC PERSON OR CREATURE] [DO SOMETHING UNEXPECTED] at [SPECIFIC PLACE], and [MY REACTION OR WHAT FOLLOWED].`

The narrator speaks as a fresh witness, so the story carries urgency and the feel of news from a friend. 'Just' implies they're still processing it, which makes the telling energetic and the viewer curious about what was seen.

- **Example:** I just watched a seagull on Brighton pier open a bag of chips with its feet, share half with another gull, then steal them back.
- **First frame:** The narrator in a windbreaker on a seaside pier, talking to a front-facing camera, gulls circling over the railing behind her.
- **Modalities:** spoken, visual · **Mechanisms:** novelty, narrative-transportation, emotional-arousal, specificity · **Best lengths:** 15-30s, 30-60s
- **Categories:** storytelling, comedy, entertainment
- **Strengths:** Urgency and energy make small events gripping; Low production: talk to camera at the scene; Feels authentic because it's immediate
- **Weaknesses:** Without footage of the event, viewers have to take the narrator's word; Excitement tempts exaggeration; Stories about strangers raise privacy issues
- **Common mistakes:** Describing or filming strangers in an identifiable, mocking way; Taking too long to say what was seen; Calling an old event 'just now' to fake freshness
- **Variations:** With footage: the clip of the event cut in after the first line; Calmer retelling: 'Yesterday at work I watched...'; Second witness: someone else who saw it adds their version
- **Payoff requirement:** Describe the event fully in the first half, show footage if any exists, and end on what happened next or why it mattered.
- **Ethics risk:** medium (Don't identify or ridicule strangers, don't stage 'witnessed' events, and say when you're retelling something later rather than live.)
- **Evidence:** [O]

### STY-010 · Two-Role Reenactment

**Structure:** `Me vs [OTHER PERSON OR ROLE], reenacted: [CREATOR PLAYS BOTH SIDES, SWITCHING POSITION OR PROP FOR EACH ROLE], opening on '[FIRST LINE OF THE CONFLICT]'.`

The creator acts out a real exchange by playing both characters, cutting between them with a simple costume or position change. Dialogue is the most natural form of conflict, and seeing two characters face off (even played by one person) makes a scene rather than a summary, which draws viewers in faster than narration.

- **Example:** Me vs the car salesman, reenacted. Salesman, in a blazer: 'What would it take to get you in this car today?' Me, in a hoodie: 'Your out-the-door price, in writing.'
- **First frame:** The creator in a navy blazer leaning on a car door in a garage, mid-sentence, looking just off camera to the right.
- **Modalities:** visual, spoken, movement · **Mechanisms:** conflict, narrative-transportation, humor, self-relevance · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** storytelling, comedy, business, entertainment
- **Strengths:** Turns a story into a scene, which is more engaging than summary; Needs only one person and two simple props; Teaches through dialogue (negotiation, customer service) without lecturing
- **Weaknesses:** Needs basic acting and clear role markers; Easily becomes a caricature of a real person or group; Common in comedy niches, so it needs specific content to stand out
- **Common mistakes:** Role markers so subtle viewers lose track of who is speaking; Strawmanning the other side so the narrator always wins; Lines too long for quick back-and-forth cuts
- **Variations:** Inner voice: the narrator vs their own doubts; Historical: two figures' real recorded words, performed; Replay: the conversation as it happened, then as it should have gone
- **Payoff requirement:** Reach the resolution of the exchange (who got what) within the reenactment, and make clear what really happened and what was dramatised.
- **Ethics risk:** medium (Label it a reenactment, keep the gist of what was really said, and avoid demeaning caricatures of identifiable people or groups.)
- **Evidence:** [O]

### STY-011 · Object As Story Anchor

**Structure:** `[SPECIFIC WORN OBJECT HELD TO CAMERA]. This [OBJECT] [SAVED, COST, CARRIED OR CHANGED] [SPECIFIC OUTCOME].`

A physical object in frame 1 gives the viewer something concrete to look at, and the claim attached to it gives an ordinary thing a hidden history. The object becomes a symbol the viewer holds onto through the story, and its visible wear hints at the events to come.

- **Example:** This cracked Game Boy got me through 11 days in a hospital bed when I was nine, and it's the reason I work on a children's ward today.
- **First frame:** A hand holding a scratched grey handheld games console with a crack across its screen, window light behind it.
- **Modalities:** visual, spoken · **Mechanisms:** concreteness, information-gap, narrative-transportation, visual-salience · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** storytelling, gaming, documentary, history
- **Strengths:** A concrete visual anchor for a talking-head story; Objects carry emotional weight without explanation; The object can return at the end as a closing image
- **Weaknesses:** The object needs visible character (wear, damage, age); Sentimental framing feels manipulative if overplayed; Weak for stories not tied to a thing
- **Common mistakes:** A generic, new-looking object; Not showing the object again at the end; A claim about the object that the story doesn't back up
- **Variations:** Place as anchor: standing on the exact spot where it happened; Photo as anchor: an old print held to camera; Three objects, three chapters of one story
- **Payoff requirement:** Show how the object connects to the claimed outcome, show it in close-up at the key moment, and end on the object again.
- **Ethics risk:** low
- **Evidence:** [O]

### STY-012 · Confidently Wrong Reversal

**Structure:** `I was certain [SPECIFIC BELIEF OR PREDICTION]. I told [WHO]. [TIME] later, [EVENT THAT PROVED ME WRONG].`

The narrator sets up their own confident belief and flags its collapse, so the viewer anticipates a reversal and wants to see how it happened. Stories of being wrong are disarming, and the reversal teaches something without the narrator posing as an authority.

- **Example:** I told my whole team the new ticketing system would be dead in a week. I put it in writing. Three weeks later I was asking the person who built it for a job.
- **First frame:** The narrator at a desk holding up a printed email with one sentence highlighted in yellow, looking sheepishly at the camera.
- **Modalities:** spoken, visual, text · **Mechanisms:** expectation-violation, narrative-transportation, humor, identity · **Best lengths:** 30-60s, 60-90s
- **Categories:** storytelling, business, comedy, motivation
- **Strengths:** Humility builds trust and likeability; The reversal is a built-in plot twist; Carries a lesson without lecturing
- **Weaknesses:** The original belief must be one viewers might share, or there's no tension; Reads as false modesty if the 'mistake' is a humblebrag; Needs a clear moment of realisation
- **Common mistakes:** Revealing what proved them wrong in the first sentence; A belief nobody actually holds; Skipping the moment of realisation, which is the emotional centre
- **Variations:** Dated prediction: a screenshot of the old post, then reality; Relationship: 'I was sure [PERSON] couldn't stand me...'; Expert: 'Ten years as a [JOB], and I was wrong about [X]'
- **Payoff requirement:** Show the moment the narrator realised they were wrong, explain why the belief failed, and end with what they think now.
- **Ethics risk:** low
- **Evidence:** [O]

### STY-013 · Escalation Ladder Opening

**Structure:** `First, [SMALL PROBLEM]. Then [BIGGER PROBLEM]. Then [ABSURD OR WORST PROBLEM].`

Three beats of rising trouble in quick succession set a rhythm the viewer can feel, and the third beat breaks the expected scale, which produces surprise or laughter. The climb implies the story will reach a breaking point, so the viewer stays for the peak and the resolution.

- **Example:** First the tent pole snapped. Then the rain started. Then, at 2 a.m., a cow walked straight through our campsite.
- **First frame:** A collapsed orange tent on a dark, rainy hillside lit by a headlamp, a snapped pole poking out of the fabric.
- **Modalities:** spoken, visual, text · **Mechanisms:** anticipation, expectation-violation, humor, narrative-transportation · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** storytelling, comedy, entertainment
- **Strengths:** The rhythm of three is easy to follow and remember; Each beat resets attention; Works for comic and serious stories
- **Weaknesses:** The third beat must clearly top the second or the rhythm collapses; Can become a list of complaints without an arc; 'Worst day ever' framing is overused
- **Common mistakes:** Beats of equal size, so nothing escalates; Too many beats before the story actually starts; No turn or resolution after the ladder
- **Variations:** Upward ladder: three increasingly lucky breaks; Photo ladder: three pictures, each worse than the last; Ladder then reversal: the worst beat turns out to save the day
- **Payoff requirement:** After the ladder, tell what happened at the peak and how it resolved, with a final turn or reflection before the last 3 seconds.
- **Ethics risk:** medium (Don't add invented beats to make the ladder climb; if a beat is exaggerated for comedy, the tone should make that obvious.)
- **Evidence:** [O]

### STY-014 · Non-Human Narrator

**Structure:** `I'm [OBJECT, ANIMAL OR PLACE], [AGE OR DISTINGUISHING DETAIL]. I've [STRING OF PAST EVENTS], and as of [RECENT DATE], [CURRENT SITUATION].`

Giving a voice to something that can't speak is an immediate novelty, and first-person narration lets a long history be told in a few lines. The shift in perspective turns facts (history, journeys, how things work) into a character arc.

- **Example:** I'm a 1964 upright piano. I've lived in a church, a pub and a primary school, and as of Tuesday, I'm in a skip outside a flat in Leeds.
- **First frame:** A battered upright piano standing in a builder's skip on a rainy street, its lid open and a few keys missing.
- **Modalities:** spoken, visual, audio · **Mechanisms:** novelty, narrative-transportation, humor, expectation-violation · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** fiction, storytelling, history, comedy, education
- **Strengths:** A fresh perspective makes familiar topics feel new; Delivers facts as narrative; Works for history, science (a water molecule) and product stories
- **Weaknesses:** Feels gimmicky or childish if the writing is weak; Needs a distinct voice and a good performance; Easy to blur fact and fiction
- **Common mistakes:** Opening with 'Hi, I'm a piano' and no hook in the life events; Mixing real history with invented events without signalling which is which; A voice too cartoonish for the topic
- **Variations:** Animal narrator for wildlife facts; Building narrator recalling who has lived inside it; Product narrator: a pair of running shoes recounting their last 800 km
- **Payoff requirement:** Bring the narrator's story to a clear present-day point or fate by the end, and signal which parts are fact and which are imagined.
- **Ethics risk:** low (Label invented elements when mixing them with real history or science.)
- **Evidence:** [O]

### STY-015 · Primary Source Reading

**Structure:** `[REAL DOCUMENT OR RECORDING ON SCREEN]. '[FIRST STRIKING LINE, READ ALOUD]', written by [WHO], [WHEN], [CIRCUMSTANCE].`

The story is carried by the actual words of someone who lived it, read from a visible letter, diary, logbook or voicemail. A primary source brings authenticity and an intimate voice, and a first line chosen for surprise or emotion opens a gap that the rest of the document and its context fill.

- **Example:** 'Dear Mother, the tea here is worse than the shelling.' A letter from a 19-year-old soldier, dated May 1916, that I found inside a second-hand book I bought for £2.
- **First frame:** Close-up of a folded, yellowed letter in faded pencil handwriting lying in the open pages of an old hardback.
- **Modalities:** spoken, visual, text · **Mechanisms:** narrative-transportation, authority, emotional-arousal, concreteness · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** history, storytelling, documentary, education
- **Strengths:** Authentic voices are emotionally powerful; The document is both a strong visual and proof of the story; Rich material for history, family and workplace stories
- **Weaknesses:** Needs access to genuine documents; Recent material raises copyright and privacy issues; Old handwriting or language needs on-screen transcription
- **Common mistakes:** Presenting fabricated or AI-generated documents as real; Reading the whole document slowly instead of picking the strongest lines; Leaving out who the writer was and what happened to them
- **Variations:** Voicemail or recording played with a transcript; Official record: a court file, a ship's log, an old receipt; Then and now: what the writer believed vs what we know today
- **Payoff requirement:** Give the document's context (who, when, what happened next), read the key lines with captions, and say where the document came from before the end.
- **Ethics risk:** medium (Only present genuine documents as real; label reconstructions, check provenance, and respect the privacy of recent writers and their families.)
- **Evidence:** [O]

### STY-016 · Antagonist Introduction

**Structure:** `For [DURATION], I've been in a [WAR, FEUD OR RIVALRY] with [SPECIFIC ANTAGONIST]. [LATEST ROUND OF THE CONFLICT].`

Conflict drives most stories, and naming a specific antagonist up front tells the viewer exactly what the struggle is. An ongoing rivalry adds the pull of an unresolved contest: viewers want to know who's winning and what the next move is, and often come back for later rounds.

- **Example:** For three summers I've been losing a war with one grey squirrel I've named Gerald. This morning he beat my new 'squirrel-proof' feeder in 40 seconds.
- **First frame:** A grey squirrel hanging upside down from a cylindrical bird feeder in a back garden, cheeks full, the feeder's 'squirrel-proof' label visible.
- **Modalities:** spoken, visual, text · **Mechanisms:** conflict, humor, narrative-transportation, anticipation · **Best lengths:** 15-30s, 30-60s
- **Categories:** storytelling, comedy, entertainment
- **Strengths:** Clear conflict in one line; Antagonists become recurring characters; Low-stakes rivalries are funny and safe
- **Weaknesses:** Human antagonists risk harassment and defamation; The conflict must evolve or it repeats; Needs footage of the antagonist to be convincing
- **Common mistakes:** Targeting an identifiable real person (a neighbour, an ex) and inviting pile-ons; Staging conflict that didn't happen; No round-by-round progress, so the rivalry has no story
- **Variations:** Object antagonist: the office printer, a door that never latches; Self as antagonist: me vs my 6 a.m. alarm; Nature antagonist: a garden pest, the wind, the hill on my commute
- **Payoff requirement:** Show the latest round with footage or clear narration and a result (who won this round), then close with the next move or a truce.
- **Ethics risk:** medium (Keep human antagonists anonymous and the conflict real; don't stage feuds or encourage viewers to target anyone.)
- **Evidence:** [O]

### STY-017 · Overlooked Person In Famous Event

**Structure:** `[FAMOUS EVENT THE VIEWER KNOWS]. Standing [WHERE], [SPECIFIC LESSER-KNOWN PERSON] was [THEIR ROLE IN THE MOMENT].`

The viewer already knows the main event, so the story starts with recognition, and then the frame shifts to someone at its edge. The familiar anchor removes the need for setup, and the new perspective hands viewers a fresh fact about something they thought they knew.

- **Example:** The Wright brothers' first powered flight at Kitty Hawk, 1903. Standing behind the camera was John T. Daniels, a crewman from the nearby lifesaving station, who squeezed the shutter for the famous photo.
- **First frame:** The famous black-and-white photograph of the 1903 Wright Flyer lifting off the sand, with an arrow at the bottom edge and the text 'the man who took this'.
- **Modalities:** spoken, visual, text · **Mechanisms:** novelty, narrative-transportation, expectation-violation, specificity · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** history, storytelling, documentary, facts-trivia, education
- **Strengths:** Recognising the famous event hooks instantly; A fresh angle on overexposed topics; Opens a series: one overlooked person per event
- **Weaknesses:** Relies on the viewer knowing the main event; Minor figures often have thin or unreliable sources; Can drift into myth and anecdote
- **Common mistakes:** Repeating unverified anecdotes about the minor figure as fact; Too much time on the famous event, too little on the person; Implying the minor figure was secretly the 'real hero' without evidence
- **Variations:** Overlooked object at a famous moment; Sport: the player who made the pass before the famous goal; Film: the crew member behind a famous scene
- **Payoff requirement:** Tell the overlooked person's own story (who they were, what they did, what became of them) with sources by the end.
- **Ethics risk:** medium (Check sources for the minor figure, say when details are uncertain, and don't invent dialogue or motives.)
- **Evidence:** [O]

### STY-018 · Prompted Testimony

**Structure:** `I asked [SPECIFIC PERSON WITH AGE, JOB AND PLACE] about [SPECIFIC MOMENT IN THEIR LIFE]. [FIRST SENTENCE OF THEIR ANSWER].`

The creator steps back and another person tells their own story on camera, bringing a new voice, face and authenticity that narration can't fake. The specific question signals the kind of story coming, and the first sentence of the answer is chosen to open a gap the rest of it fills.

- **Example:** I asked a 91-year-old barber in Naples about the strangest request in his 70 years of cutting hair. 'A man asked me to cut only the left side. He came back every week for two years.'
- **First frame:** An elderly barber in a white jacket standing beside a vintage barber's chair in a small tiled shop, looking at the interviewer just off camera.
- **Modalities:** spoken, visual, text · **Mechanisms:** narrative-transportation, novelty, authority, emotional-arousal · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** storytelling, documentary, entertainment, history
- **Strengths:** Real people telling real stories are highly authentic; Faces and voices of older or unusual subjects are compelling; Endless supply: everyone has a story if asked the right question
- **Weaknesses:** Needs willing subjects and good interviewing; Outdoor audio is often poor; Editing can distort what the person meant
- **Common mistakes:** Generic questions ('tell me about your life'); Cutting the answer in a way that changes its meaning; Posting people who haven't agreed to it
- **Variations:** Same question to many people, one answer per video; Family: asking a grandparent about one specific day; Professional: asking someone about the hardest case of their career
- **Payoff requirement:** Let the subject finish the story in their own words with captions, and include the resolution or punchline of their answer before the end.
- **Ethics risk:** medium (Get informed consent to post, don't edit answers out of context, and take extra care with vulnerable subjects.)
- **Evidence:** [O]

### STY-019 · Unfolding Right Now

**Structure:** `I'm filming this because [EVENT IN PROGRESS], and [WHAT HAPPENS NEXT IS UNKNOWN EVEN TO ME]. [LIVE FOOTAGE CONTINUES UNTIL THE OUTCOME].`

The narrator doesn't know the ending yet, so the viewer shares genuine uncertainty in real time and the outcome feels unscripted. Present-tense handheld footage signals authenticity, and the open outcome holds attention until it resolves.

- **Example:** I'm at the finish line of my dad's first marathon. He's somewhere in the last kilometre, and his watch says he's on pace for under four hours.
- **First frame:** Handheld shot over a finish-line barrier at a city marathon, runners streaming toward a gantry clock reading 3:54:10.
- **Modalities:** spoken, visual, movement · **Mechanisms:** anticipation, stakes, narrative-transportation, emotional-arousal · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** storytelling, sports, entertainment, documentary
- **Strengths:** Genuine uncertainty is engaging and hard to fake convincingly; Present-tense footage feels authentic; Emotional peaks are captured as they happen
- **Weaknesses:** The outcome can't be controlled; many attempts produce nothing usable; Strongly associated with staged 'live' drama; Shaky, dim footage can be hard to follow
- **Common mistakes:** Staging an emergency or confrontation and presenting it as unplanned; Filming people in distress or without consent; Stopping before the outcome and teasing a 'part 2'
- **Variations:** Phone call made on camera to learn a result (an exam grade, a job offer); Waiting room: an on-screen timer running until the news arrives; Two angles: the narrator's face and the event at the same time
- **Payoff requirement:** Keep filming until the outcome happens and show it in the same video; if it's delayed, post a clearly marked update rather than a fake cliffhanger.
- **Ethics risk:** high (This structure invites staged drama. Only film real, unplanned events, get consent from the people shown, never film emergencies for content, and never fake uncertainty about an outcome you already know.)
- **Evidence:** [O]

### STY-020 · Lesson-First Story

**Structure:** `The most [EXPENSIVE, PAINFUL OR USEFUL] lesson I've learned about [TOPIC]: [LESSON IN ONE SENTENCE]. Here's how I learned it.`

The moral comes first, which tells the viewer exactly what they'll get, and the story becomes the proof. The cost word ('most expensive') adds stakes and implies a painful event, so the viewer stays for the story that earned the lesson rather than for the lesson itself.

- **Example:** The most expensive sentence I ever wrote to a client was 'Sounds good, let's start Monday.' It cost my design studio $8,000. Here's how.
- **First frame:** A laptop screen showing an email reply that reads 'Sounds good, let's start Monday!', the narrator's face faintly reflected in the screen.
- **Modalities:** spoken, text, visual · **Mechanisms:** utility, stakes, narrative-transportation, information-gap · **Best lengths:** 30-60s, 60-90s
- **Categories:** storytelling, business, motivation, education
- **Strengths:** Pairs a value promise with a story, which appeals to both kinds of viewer; The lesson works as caption, title and takeaway; The cost figure adds stakes and specificity
- **Weaknesses:** Viewers who already agree with the lesson may leave; Can sound preachy; The story has to actually demonstrate the lesson
- **Common mistakes:** A generic lesson ('communication matters') with no specific twist; Telling the story without the moment the cost hit; Ending with a sales pitch disguised as the lesson
- **Variations:** Rule version: 'I never [ACTION] anymore. Here's the day that taught me.'; Borrowed lesson: what a mentor's mistake taught me; Cost first, lesson last: only the price is given up front
- **Payoff requirement:** Tell the specific story including the exact moment the cost happened, and restate the lesson in concrete, usable terms by the end.
- **Ethics risk:** low
- **Evidence:** [O]

## educational

_Value promises, lists, how-to, frameworks, mistakes_

### EDU-001 · Numbered List Promise

**Structure:** `[NUMBER] [ITEMS] that [SPECIFIC OUTCOME] for [AUDIENCE OR SITUATION].`

A countable promise tells the viewer exactly how much value is coming and lets them track progress, so the remaining items feel like an unfinished set worth staying for. The specific outcome and audience do the self-selection work in the first second. Small numbers (3 to 5) fit short videos, and the number itself works as a visible progress bar.

- **Example:** 3 knots that cover a whole camping trip: one for the tarp, one for hanging food, one for joining two ropes.
- **First frame:** Overhead shot of three tied ropes (a taut-line hitch, a bowline and a sheet bend) laid on a weathered picnic table, each with a chalked number 1, 2, 3 beside it; text 'THE ONLY 3 CAMPING KNOTS'.
- **Modalities:** spoken, text, visual · **Mechanisms:** utility, specificity, anticipation, self-relevance · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** education, tutorials, facts-trivia, sports
- **Strengths:** Sets a clear contract the viewer can check, which builds trust when it is kept; Easy to segment visually: one item per beat, one number per cut; Works for almost any topic and reuses well as a series format
- **Weaknesses:** Viewers may leave after the item they wanted, so retention drops at each item boundary; Number-led openings blur together in a feed; the outcome has to carry the hook; Lists of 7 or more rarely fit under 60 seconds without rushing each item
- **Common mistakes:** Padding the list with a weak filler item to reach a round number; Saving every good item for the end, so item #1 disappoints and viewers swipe; The number on screen doesn't match the number delivered after editing
- **Variations:** Countdown order (3 to 1) with the strongest item last, but a strong item first too; Ranked within one category, from 'avoid' to 'buy once'; 'The only [N] [ITEMS] you need': a minimalist cut-down promise; Running counter pinned on screen (1/3, 2/3, 3/3)
- **Payoff requirement:** Deliver item #1 in full before second 5, give each item a visible number, and deliver exactly the promised count with each outcome shown, not just named.
- **Ethics risk:** low
- **Evidence:** [O] Practitioner consensus. Keeping lists short is consistent with working-memory limits of about four chunks (Cowan 2001), but no study tests list hooks on short-form platforms.

### EDU-002 · Costly Mistakes Warning

**Structure:** `[NUMBER] [ACTIVITY] mistakes that cost you [CONCRETE LOSS IN MONEY, TIME OR DAMAGE], and what to do instead.`

Framing knowledge as avoiding a loss draws on negativity bias: potential losses tend to grab attention more than equal gains. Each mistake works as a self-check ('am I doing this?'), which turns passive viewing into self-assessment. Pairing every mistake with its concrete cost makes the stakes specific instead of vague.

- **Example:** Two chain mistakes that wear out a £40 bike cassette years early: oiling over grit, and never checking for chain stretch.
- **First frame:** Macro shot of a black, grit-caked bike chain on a rear cassette, a gloved finger pointing at the gunk between two teeth; text '2 MISTAKES = NEW CASSETTE'.
- **Modalities:** spoken, text, visual · **Mechanisms:** loss-aversion, self-relevance, utility, concreteness · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** education, tutorials, technology, business, sports
- **Strengths:** Loss framing gives a stronger reason to stay than a generic 'tips' promise; Built-in self-assessment keeps viewers checking each item against their own habits; Comment sections fill with people admitting which mistake they make
- **Weaknesses:** Can feel scolding, which drives away beginners who feel judged; Viewers who don't make mistake #1 may assume the rest don't apply and leave; Needs real expertise; a 'mistake' that is actually debatable invites pile-on corrections
- **Common mistakes:** Naming the mistake but never showing the fix, so the video is only a warning; Inflating the cost ('this will wreck your engine') beyond what is true; Listing mistakes only experts make to an audience of beginners
- **Variations:** Single-mistake version: 'The [ACTIVITY] mistake that [COST]'; Ranked by cost, cheapest to most expensive; 'Mistakes I made in my first [TIME] of [ACTIVITY]' with the creator's own receipts; Wrong-then-right pairs filmed in the same spot for each mistake
- **Payoff requirement:** Name and show mistake #1 with its consequence and its fix before second 8; every mistake listed must come with a correct alternative.
- **Ethics risk:** medium (Stated costs must be realistic. Exaggerating damage or money lost to frighten viewers, especially as a lead-in to selling a product or course, is misleading.)
- **Evidence:** [O] Mechanism: negativity bias (Baumeister et al. 2001) and loss aversion (Kahneman & Tversky 1979). The hook structure itself is untested.

### EDU-003 · Nobody Tells You

**Structure:** `What nobody tells you about [MILESTONE OR ROLE] until [MOMENT WHEN IT'S TOO LATE TO PREPARE].`

The claim that useful knowledge is usually left unsaid creates an information gap plus a feeling of insider access, and the 'until' clause sets up a future cost the viewer can still avoid. It targets people standing just before a milestone (first flat, first job, first baby, first marathon), so self-selection is strong. It works because people sense they lack tacit knowledge others only got by experience.

- **Example:** What nobody tells you about renting your first flat until move-out day: photograph every wall, socket and skirting board before you unpack a single box.
- **First frame:** A phone held up in an empty, freshly painted living room, its screen showing a camera roll full of close-up photos of scuffed skirting boards and wall marks; text 'NOBODY TELLS YOU THIS ABOUT YOUR DEPOSIT'.
- **Modalities:** spoken, text · **Mechanisms:** information-gap, self-relevance, loss-aversion, utility · **Best lengths:** 15-30s, 30-60s
- **Categories:** education, tutorials, business, storytelling
- **Strengths:** Strong self-selection by life stage; the right viewer feels singled out; Hindsight knowledge feels exclusive even when it is simple; Invites experienced viewers to add their own items in the comments
- **Weaknesses:** The phrase is heavily used; the milestone and specifics must do the work; If the advice is common knowledge, the 'nobody tells you' claim feels false and viewers say so; Narrow audiences at one life stage cap reach
- **Common mistakes:** Delivering generic advice ('budget carefully') that everyone has heard; Spending too long describing the milestone before the first item; Using it for things that are, in fact, widely told (e.g. 'drink more water')
- **Variations:** 'What I wish I knew before [DECISION]': hindsight with the creator's own cost; 'The part of [MILESTONE] no one prepares you for': one item, quieter tone; '[N] months into [ROLE], here's what surprised me'; Checklist version ending with the one thing to do this week before the milestone
- **Payoff requirement:** Deliver the first non-obvious item by second 5; at least one item must be genuinely unfamiliar to most beginners, and the video should end with an action they can take before the milestone.
- **Ethics risk:** low
- **Evidence:** [O] Mechanism: information-gap theory of curiosity (Loewenstein 1994). The structure itself is untested.

### EDU-004 · Single Tip Payload

**Structure:** `Change [ONE SETTING OR HABIT] and [SPECIFIC VISIBLE IMPROVEMENT]. [CHANGE SHOWN BEING MADE].`

The hook and the value are almost the same sentence, so the cost of watching is tiny and the payoff lands before the viewer can decide to leave. A single, specific change is easy to remember and act on, which makes the video easy to save or send. It suits under-15-second videos where a list would feel rushed.

- **Example:** Turn your camera grid on and put the horizon on the bottom line, not the middle: two-thirds of your sunset photo becomes sky.
- **First frame:** A phone held up against a beach sunset with the camera grid showing, a finger tilting the frame so the horizon drops onto the lower grid line; text 'ONE SETTING'.
- **Modalities:** visual, spoken, text · **Mechanisms:** utility, specificity, concreteness · **Best lengths:** under-15s, 15-30s
- **Categories:** education, tutorials, technology
- **Strengths:** Value arrives in seconds, which suits viewers in a hurry; Highly rewatchable and saveable because it is one concrete action; Easy to batch into a series without each video feeling the same
- **Weaknesses:** Little room for context, so nuanced topics get oversimplified; Low ceiling on watch time; the video ends quickly by design; Tips that already circulate widely feel like reposts
- **Common mistakes:** Building up the tip for 5 or more seconds, which breaks the instant-value promise; Choosing a tip whose effect is invisible on camera; Tacking three more tips onto the end, which turns it into a cluttered list
- **Variations:** 'Do this before you [ROUTINE TASK] tomorrow'; Settings-path format: on-screen path 'Settings > [MENU] > [TOGGLE]'; Text-only version: the change written as one instruction for silent viewing; 'The [TOOL] tip I use every single day'
- **Payoff requirement:** State and show the change by second 3 and show its visible effect by second 8.
- **Ethics risk:** low
- **Evidence:** [O]

### EDU-005 · How-To Without Barrier

**Structure:** `How to [SPECIFIC OUTCOME] without [THING PEOPLE ASSUME YOU NEED].`

Many viewers put off a task because they believe they lack a tool, skill or budget; removing that assumed barrier makes the outcome suddenly feel within reach. The 'without' clause poses a small puzzle (how is that possible?) that the method resolves. It is a how-to with a built-in reason to watch now instead of 'someday'.

- **Example:** How to find the joist behind plasterboard without a stud finder: slide a strong magnet slowly across the wall until it snaps onto a screw head.
- **First frame:** A hand sliding a small silver magnet across a white plasterboard wall, the magnet stuck fast at one point with a pencil cross beside it; text 'NO STUD FINDER?'.
- **Modalities:** spoken, text, visual · **Mechanisms:** utility, expectation-violation, self-relevance · **Best lengths:** 15-30s, 30-60s
- **Categories:** education, tutorials, technology
- **Strengths:** Speaks to a real, common excuse, so the target viewer recognises themselves; The method is often surprising, which adds novelty to a practical tip; Easy to verify on camera, which builds credibility
- **Weaknesses:** The workaround is often worse than the proper tool, and experts will say so; Only works if the assumed barrier is genuinely common; Can drift into unsafe improvisation (electrics, gas, car repair)
- **Common mistakes:** Hiding that the result is a stopgap rather than equal to the proper method; Picking a barrier nobody actually has; Showing the method but not a test of the result
- **Variations:** '...in [TIME] instead of [USUAL TIME]'; '...with what's already in your kitchen drawer'; '...if you've never [PREREQUISITE SKILL] before'; Cost-barrier version: 'without paying for [SERVICE]'
- **Payoff requirement:** Start the method by second 4, prove on camera that the result works (a test, not a claim), and say plainly if it is a temporary fix.
- **Ethics risk:** medium (Never present an unsafe workaround (electrical, gas, structural, medical) as equal to the proper method; say when it is a stopgap and when a professional is needed.)
- **Evidence:** [O]

### EDU-006 · Named Framework Rule

**Structure:** `The [NAME OR NUMBER] rule for [RECURRING DECISION]: [THE RULE IN ONE LINE].`

Packaging advice as a named rule compresses several steps into one memorable chunk that is easy to recall later and repeat to others. The name opens a small gap (what does 3-2-1 stand for?) that the next sentence closes. A framework signals that the advice is a system, not a passing opinion.

- **Example:** The 3-2-1 rule for never losing your photos: 3 copies, on 2 different kinds of storage, with 1 kept somewhere other than your home.
- **First frame:** A laptop, an external hard drive and a phone showing a cloud-backup screen lined up on a desk, each with a large sticky note numbered 3, 2 and 1; text 'THE 3-2-1 RULE'.
- **Modalities:** spoken, text, visual · **Mechanisms:** utility, information-gap, specificity · **Best lengths:** 15-30s, 30-60s
- **Categories:** education, tutorials, technology, business
- **Strengths:** Memorable and repeatable, which helps saves and shares; The name works as a title and as on-screen text; Signals structure and competence quickly
- **Weaknesses:** Coined frameworks feel like gimmicks if the name adds nothing; Oversimplifies decisions that depend on context; Well-known frameworks need a fresh application to avoid feeling recycled
- **Common mistakes:** A 'framework' that is just a vague slogan; Presenting a rule you coined as an established standard; Explaining the acronym but never applying it to a real case
- **Variations:** Acronym version, revealing one letter per beat; Formula version: '[OUTCOME] = [FACTOR A] x [FACTOR B]'; Rule-of-thumb number: 'the [NUMBER]-minute rule for [TASK]'; 'Steal my [SYSTEM] for [RECURRING TASK]' with the system drawn as a diagram
- **Payoff requirement:** State the full rule by second 6, then apply it to one concrete example; if the framework is your own, say so instead of implying it is a standard.
- **Ethics risk:** low
- **Evidence:** [O] Chunking (Miller 1956) suggests compact labels aid recall; the hook effect itself is untested.

### EDU-007 · Everyday Analogy Explainer

**Structure:** `[ABSTRACT CONCEPT] is basically [FAMILIAR OBJECT OR SITUATION]. [ONE PART MAPPED TO ONE PART].`

Pairing a hard concept with a mundane object creates a small incongruity (how is RAM a kitchen counter?) that resolves into understanding. Mapping abstract relations onto something familiar lowers the effort to understand, so viewers get a quick 'click'. The familiar object also gives frame 1 something concrete to show instead of a diagram.

- **Example:** Your computer's RAM is your kitchen counter and the storage drive is the pantry: more counter space means more dishes on the go without running back to the pantry.
- **First frame:** A cluttered kitchen counter covered in chopping boards and bowls, a card reading 'RAM' propped against a jar, and an open pantry door behind labelled 'SSD'.
- **Modalities:** visual, spoken · **Mechanisms:** concreteness, novelty, utility, contrast · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** education, technology, science, business
- **Strengths:** Makes technical topics watchable for non-experts; Physical props give strong, concrete visuals; A good analogy gets quoted and shared on its own
- **Weaknesses:** Every analogy breaks somewhere, and experts will point out where; A forced mapping confuses more than it helps; Can feel patronising to an expert audience
- **Common mistakes:** Stretching one analogy over too many features until it collapses; Not saying where the analogy stops being accurate; Choosing a 'familiar' object the target audience doesn't actually know
- **Variations:** Analogy chain: one object per part of the system (counter, pantry, chef); Scale analogy: 'If [SMALL THING] were the size of [OBJECT], [OTHER THING] would be [DISTANCE] away'; Reverse order: open on the everyday scene and reveal the concept label in the second shot; Physical demo of the analogy (sand through funnels of different widths for bandwidth)
- **Payoff requirement:** State the analogy by second 3, map at least two parts explicitly by second 15, and say where the analogy stops being accurate.
- **Ethics risk:** low
- **Evidence:** [O] Analogies support understanding of new concepts (Gentner 1983, structure-mapping theory; Gick & Holyoak 1980). Not tested as a scroll-stopping device.

### EDU-008 · Symptom Diagnosis Fix

**Structure:** `If your [THING] [LOOKS OR BEHAVES LIKE THIS VISIBLE SYMPTOM], it's [CAUSE]. Here's the fix.`

Opening on a recognisable symptom lets viewers diagnose themselves at a glance: anyone whose plant, bread or car shows that sign feels the video is about them. The conditional 'if' filters the audience instantly and the named cause is an early mini-payoff, while the fix is the reason to stay. It mirrors how people look for help, starting from what they can see.

- **Example:** If your monstera's leaves are yellowing from the bottom up while the soil still feels damp, you're overwatering. Here's the finger test that fixes it.
- **First frame:** Close-up of a potted monstera with its lowest leaf half yellow, a finger pushing into dark, wet soil; text 'YELLOW FROM THE BOTTOM?'.
- **Modalities:** visual, spoken, text · **Mechanisms:** self-relevance, utility, visual-salience, concreteness · **Best lengths:** 15-30s, 30-60s
- **Categories:** education, tutorials, science, technology
- **Strengths:** Instant audience filter: the symptom itself is the hook; Matches how people search, so it also works as searchable content; Solves a current problem, which gives viewers a reason to save it
- **Weaknesses:** Viewers without the symptom swipe at once, which caps reach; Many symptoms have several causes; a single diagnosis can be wrong; Needs footage of the real symptom, which can be hard to get honestly
- **Common mistakes:** Giving one cause for a symptom that has several, without saying so; Describing the symptom in words instead of showing it in frame 1; Diagnosing symptoms in people, which becomes health advice the creator can't give
- **Variations:** Two-symptom contrast: 'yellow from the bottom means water; brown crispy tips mean [OTHER CAUSE]'; Sound symptom: 'If your [MACHINE] makes this noise...' with the sound played; Software version: a screenshot of the error message, then the fix; Three symptoms, each with its cause, as a quick checklist
- **Payoff requirement:** Show the symptom in frame 1, name the cause by second 4 and demonstrate the fix by second 15; mention other likely causes if there are any.
- **Ethics risk:** medium (Don't diagnose human health conditions, and don't replace a professional check for safety-critical systems (gas, brakes, wiring); say when a symptom has other causes.)
- **Evidence:** [O]

### EDU-009 · Reference Card Save

**Structure:** `Every [VALUE TYPE] you need for [RECURRING TASK], on one screen. [REASON TO KEEP IT FOR NEXT TIME].`

Frame 1 shows a complete, well-designed reference (temperatures, conversions, shortcuts) that is clearly useful and too dense to absorb in one look. That density is the hook: viewers pause, screenshot or save it to use later. It trades watch time for lasting usefulness and suits topics people look up again and again.

- **Example:** Safe internal temperatures for meat on one card: chicken 74°C, pork 63°C with a 3-minute rest, minced beef 71°C. Keep it for the next barbecue.
- **First frame:** A laminated, colour-coded temperature chart taped to a kitchen cupboard door, with icons for chicken, pork and beef beside large numbers, and a hand in the foreground pushing a probe thermometer into a chicken thigh.
- **Modalities:** visual, text · **Mechanisms:** utility, visual-salience, specificity · **Best lengths:** under-15s, 15-30s
- **Categories:** education, tutorials, facts-trivia, technology
- **Strengths:** Strong reason to save or screenshot because the value outlasts the video; Works silently; the card carries everything; Evergreen: people look for the same reference year after year
- **Weaknesses:** Low watch time if the whole card appears at once and nothing else happens; Errors on a reference card get copied and spread, so accuracy is critical; Easily screenshotted and reposted without credit
- **Common mistakes:** Cramming in so much text that it can't be read on a phone; Taking values from an unverified source, or mixing °F and °C without labels; Showing the card for a second, too briefly to read
- **Variations:** Row-by-row reveal, explaining one row per beat; Keyboard-shortcut card for one app, each key demonstrated; Conversion card (cups to grams for flour versus sugar); Personal-system card: a packing checklist for a 3-day trip
- **Payoff requirement:** Every value must be accurate and taken from an authority where one exists; keep the card on screen long enough to read (or reveal it row by row) and show at least one row in use.
- **Ethics risk:** low
- **Evidence:** [O] Practical usefulness was associated with more sharing of news articles (Berger & Milkman 2012); not tested for reference-card videos.

### EDU-010 · Skill Level Ladder

**Structure:** `[SKILL] at level 1, level 5 and level 10: [BEGINNER VERSION], then [INTERMEDIATE VERSION], then [EXPERT VERSION].`

Showing the same task at rising levels gives viewers a progression to follow and a reason to stay: each rung promises something better than the last. Viewers place themselves on the ladder, which adds self-assessment, and the top level gives an aspirational payoff. The escalation also creates natural pacing beats.

- **Example:** Free kicks at level 1, 5 and 10: a toe-poke, then laces through the middle of the ball, then a curled side-foot strike over the wall.
- **First frame:** A football on a five-a-side pitch in front of a row of training mannequins, a player's boot drawn back for a toe-poke; label 'LEVEL 1' and a vertical level bar with 1 lit.
- **Modalities:** visual, text, spoken · **Mechanisms:** anticipation, self-relevance, contrast, utility · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** education, tutorials, sports, gaming
- **Strengths:** Built-in escalation creates pacing and a reason to reach the end; Viewers at every skill level find a rung that applies to them; Easy to repeat as a series across skills
- **Weaknesses:** Level 1 can read as mocking beginners; The top level must be genuinely impressive or the climb feels pointless; The creator has to perform every level well, which needs real skill
- **Common mistakes:** Levels that differ only cosmetically, with no new technique at each step; Lingering on level 1 so viewers leave before the good part; Not explaining what changes between levels
- **Variations:** 'Beginner vs intermediate vs pro' labels instead of numbers; Gear ladder: the same result with £10, £100 and £1,000 of equipment; Reverse ladder: open on the expert version, then show the route to it; Gaming version: the same movement trick done by a casual, a regular and a top player
- **Payoff requirement:** Show level 1 within 2 seconds, name the one change at each level, and finish on a top level that is visibly better; three levels should be done by around second 45.
- **Ethics risk:** low
- **Evidence:** [O]

### EDU-011 · There's A Word For It

**Structure:** `There's a word for [EXPERIENCE OR OBJECT EVERYONE KNOWS BUT CAN'T NAME]: [TERM]. [WHAT IT MEANS AND WHY].`

Naming something the viewer has experienced but couldn't label gives a moment of recognition plus a small information gap (what is the word?). Learning the term feels like gaining a tool for conversation, which encourages sending it to someone who does the same thing. The relatable description filters for self-relevance before the term arrives.

- **Example:** There's a name for forgetting why you walked into a room the moment you step through the door: researchers call it the doorway effect.
- **First frame:** A person standing in a kitchen doorway, one foot over the threshold, looking around blankly with one hand raised mid-gesture; text 'THERE'S A WORD FOR THIS'.
- **Modalities:** spoken, text, visual · **Mechanisms:** information-gap, self-relevance, novelty · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** education, facts-trivia, science, history
- **Strengths:** Recognition plus a new label is a quick, satisfying payoff; Very easy to share ('this is you'); Builds into a long-running vocabulary series
- **Weaknesses:** Many viral 'words for X' are invented internet terms, so accuracy is easy to get wrong; The payoff is front-loaded, so retention can fall once the term is said; Claims about 'untranslatable' foreign words are often exaggerated
- **Common mistakes:** Presenting an internet-coined or misattributed word as an established term; Describing the experience too vaguely for anyone to recognise; Stopping at the definition with nothing on why it happens or where the word comes from
- **Variations:** Object version: 'The plastic tip on a shoelace has a name: an aglet'; Jargon version: 'Chefs have a word for [THING YOU DO AT HOME]'; Etymology twist: the surprising origin of a word used every day; Two-term contrast: '[TERM A] vs [TERM B]: the difference most people mix up'
- **Payoff requirement:** Reveal the term by second 5, show it is real (its field or origin), and spend the rest explaining why the experience happens or where the word comes from.
- **Ethics risk:** low
- **Evidence:** [O] Mechanism: information gap (Loewenstein 1994). The structure itself is untested.

### EDU-012 · Versus Decision Guide

**Structure:** `[OPTION A] or [OPTION B] for [SPECIFIC USE]? Use [OPTION A] when [CONDITION], [OPTION B] when [OTHER CONDITION].`

Many viewers have stood in a shop or recipe unsure which of two similar options to pick, and naming both in frame 1 brings back that moment of friction. The promise is a rule that ends the confusion for good. Unlike a review, it doesn't crown a winner; it gives a decision rule tied to the viewer's situation.

- **Example:** Baking soda or baking powder? If the recipe has an acid like buttermilk, yoghurt or lemon, it's soda; if not, it's powder, because powder carries its own acid.
- **First frame:** Two measuring spoons over a mixing bowl, one heaped with baking soda and one with baking powder, each tagged in large letters 'SODA' and 'POWDER'; text 'WHICH ONE?'.
- **Modalities:** visual, spoken, text · **Mechanisms:** utility, contrast, self-relevance, specificity · **Best lengths:** 15-30s, 30-60s
- **Categories:** education, tutorials, science, technology, business
- **Strengths:** Targets a real, repeated point of confusion; A clear two-way visual in frame 1; Decision rules are easy to remember and save
- **Weaknesses:** Only works where the confusion is genuinely common; Real decisions often involve more than two options or more nuance; Can slide into a disguised product review with affiliate bias
- **Common mistakes:** Declaring one option 'better' when it depends on the use; A rule with so many exceptions nobody can remember it; Picking two options nobody actually confuses
- **Variations:** Three-way version for closely related options (table, sea and kosher salt); On-screen decision tree with a single yes/no question; Both options doing the same job side by side, then the rule; Money version: two account or plan types and the one question that decides
- **Payoff requirement:** State the decision rule by second 8 and show one case for each option; disclose any sponsorship if a branded option appears.
- **Ethics risk:** low
- **Evidence:** [O]

### EDU-013 · Do This First

**Structure:** `Before you [COMMON ACTION], [OVERLOOKED PREPARATION STEP], otherwise [SPECIFIC CONSEQUENCE].`

It targets people about to do a common task and inserts a missing step zero, which feels urgent because it must happen before they start. The 'otherwise' consequence adds loss-avoidance, and the timing cue ('before you') makes it immediately actionable. It differs from a mistakes list by focusing on sequence: one step, placed first.

- **Example:** Before you paint a room, wipe the walls with sugar soap and let them dry, otherwise the paint sits on a film of grease and flakes around the light switches.
- **First frame:** A hand in a yellow rubber glove wiping a grey smudge from around a white light switch with a sponge, a paint tin and roller on the floor below; text 'BEFORE YOU PAINT'.
- **Modalities:** spoken, text, visual · **Mechanisms:** utility, loss-aversion, self-relevance, specificity · **Best lengths:** under-15s, 15-30s
- **Categories:** education, tutorials, technology
- **Strengths:** Precise timing makes the viewer act on it right away; One step plus one consequence fits in 15 seconds; Easy to tie to a seasonal moment (before winter, before a trip)
- **Weaknesses:** Only a small audience is at the exact moment of need; The consequence must be believable and visible or the step feels optional; Can feel like nagging if the step is minor
- **Common mistakes:** Stacking five 'before you' steps, which loses the single-step clarity; Exaggerating the consequence; Not showing the step being done properly
- **Variations:** 'Before you buy [ITEM], check [ONE SPEC]'; 'The first thing to do when you get [NEW DEVICE, PET OR HOME]'; Night-before version: 'Do this the night before [EVENT]'; Order-matters version: '[STEP B] before [STEP A], never the reverse'
- **Payoff requirement:** Name and show the step by second 4, and show why it matters (the consequence or the mechanism) by second 12.
- **Ethics risk:** low
- **Evidence:** [O]

### EDU-014 · Hidden Feature Reveal

**Structure:** `The [OVERLOOKED PART] on your [EVERYDAY OBJECT] is there to [SURPRISING FUNCTION].`

Pointing at a part of an object the viewer owns and has always ignored creates a novelty jolt plus an information gap (what is it for?). Because the object is already in their home or pocket, they can check it immediately, which makes the reveal feel personally useful. The 'it was there all along' quality makes it easy to share.

- **Example:** The little push-in tabs on the ends of many foil and cling-film boxes are there to lock the roll in place, so it stops jumping out when you pull.
- **First frame:** Extreme close-up of a thumb pressing a perforated cardboard tab on the end of a foil box, the roll visible through the cut-out; text 'WHAT IS THIS TAB FOR?'.
- **Modalities:** visual, text, spoken · **Mechanisms:** novelty, information-gap, self-relevance, concreteness · **Best lengths:** under-15s, 15-30s
- **Categories:** education, facts-trivia, technology, product-demo
- **Strengths:** Checkable at home, which drives comments ('just looked, it's true'); Works on cheap, universal objects, so the potential audience is huge; Short and highly visual
- **Weaknesses:** Many 'hidden features' only exist on some brands or models, inviting 'mine doesn't have that' replies; Popular ones have been posted many times; Little depth; hard to stretch beyond 20 seconds
- **Common mistakes:** Repeating a 'purpose' that is actually an internet myth without checking the manufacturer's explanation; Not saying which models or brands have the feature; Framing the shot so the feature is hidden until late
- **Variations:** Software version: a buried shortcut or gesture in a common app; Car version: the small arrow by the fuel gauge that shows which side the filler cap is on; Clothing version: what the spare fabric swatch or button bag is for; Series: 'Hidden features in your [ROOM], part [N]'
- **Payoff requirement:** Show the feature in use by second 5 and say which products have it; if the purpose is disputed, say so.
- **Ethics risk:** low
- **Evidence:** [O]

### EDU-015 · Scoped Briefing

**Structure:** `All you need to know about [TOPIC] before [SPECIFIC UPCOMING MOMENT], and what you can safely ignore.`

A tight scope promise (just enough for this moment, nothing more) appeals to viewers who feel overwhelmed by a topic and only need to get through one event. The 'what you can ignore' half is the differentiator: permission to skip details relieves anxiety. Because it is anchored to a moment, viewers approaching that moment feel urgency.

- **Example:** All you need before your first bouldering session: rent shoes snug, start on the easiest colour, and climb down instead of jumping off the top. Grades and chalk can wait.
- **First frame:** A wall of colourful climbing holds with a pair of rental climbing shoes held up close to the camera; text 'FIRST SESSION: ONLY THIS MATTERS'.
- **Modalities:** spoken, text, visual · **Mechanisms:** utility, self-relevance, specificity, anticipation · **Best lengths:** 15-30s, 30-60s
- **Categories:** education, tutorials, sports, business, technology
- **Strengths:** Reduces overwhelm, which suits nervous beginners; Tied to moments people look up (first day, first trip, exam week); The 'ignore' list is unusual and memorable
- **Weaknesses:** Telling people what to ignore can be wrong for some situations; Narrow timing means a small audience at any one moment; Experienced viewers may find it basic
- **Common mistakes:** Claiming 'all you need' and then leaving out a safety-critical point; Overrunning the scope with nice-to-know extras; Not naming the moment, so the scope feels arbitrary
- **Variations:** 'The 20% of [SKILL] that covers your first [GOAL]'; Night-before-the-exam briefing on one topic; Travel version: 'Before you land in [CITY]: transport card, tipping, one phrase'; Ignore-list-first version: open with what not to worry about
- **Payoff requirement:** Deliver the first must-know point by second 5, stay within the stated scope, include any safety-critical items, and name what can be ignored.
- **Ethics risk:** low
- **Evidence:** [O]

### EDU-016 · Situational Rescue Fix

**Structure:** `Out of [NEEDED ITEM] halfway through [TASK]? Use [SUBSTITUTE] in [RATIO OR METHOD].`

It speaks to someone stuck right now and offers an immediate workaround, so the value is urgent and concrete. The exact ratio or method shows the substitution has been worked out, not guessed. Viewers who aren't stuck today save it for the day they will be.

- **Example:** Out of eggs halfway through brownie batter? One tablespoon of ground flaxseed plus three tablespoons of water, left for five minutes, replaces one egg.
- **First frame:** An empty egg carton open on a counter beside a bowl of half-mixed brownie batter, a hand reaching for a jar of ground flaxseed; text 'NO EGGS?'.
- **Modalities:** visual, spoken, text · **Mechanisms:** utility, self-relevance, specificity, concreteness · **Best lengths:** under-15s, 15-30s
- **Categories:** education, tutorials, science, technology
- **Strengths:** Urgent, specific value at the moment of need; Strong reason to save it for later emergencies; Easy to build into a series (no X? use Y)
- **Weaknesses:** Substitutes usually change the result, so the trade-off must be stated; Only a small audience is stuck at that exact moment; A wrong ratio ruins the viewer's project and their trust
- **Common mistakes:** Not testing the substitute on camera; Hiding the trade-off in texture, strength or taste; Suggesting a substitute that needs another item viewers are just as unlikely to have
- **Variations:** Clothing version: 'Zip pull snapped? A paperclip through the slider gets you home'; Gaming version: 'Out of [RESOURCE] before the boss? Here's the closest refill'; Tool version: 'No spirit level? A level app or a glass of water on the shelf'; Ranked substitutes: best, okay and last-resort options for one missing item
- **Payoff requirement:** Give the substitute and exact amount by second 5, show the result on camera, and say how it differs from the original.
- **Ethics risk:** low
- **Evidence:** [O]

### EDU-017 · Distilled Research Summary

**Structure:** `I read [NUMBER] [SOURCE TYPE] on [TOPIC] so you don't have to. Here's [WHAT THEY ALL AGREE ON].`

The viewer gets the benefit of hours of effort in under a minute, and the stated effort signals that the summary has been filtered rather than improvised. 'What they agree on' promises convergent, higher-confidence advice instead of one person's opinion. It works where a topic is noisy and viewers feel unable to sort good advice from bad.

- **Example:** I read The Elements of Style, On Writing Well and Stephen King's On Writing back to back. All three push the same rule: cut every word that isn't doing work.
- **First frame:** Three worn paperbacks stacked on a desk, bristling with sticky tabs, next to a page of handwritten notes with one word circled twice: 'CUT'.
- **Modalities:** spoken, visual, text · **Mechanisms:** utility, specificity, authority · **Best lengths:** 30-60s, 60-90s
- **Categories:** education, business, science, reviews, commentary
- **Strengths:** Strong value exchange: hours of reading for seconds of viewing; Convergent advice feels more trustworthy than a single opinion; Named sources can be checked, which builds credibility
- **Weaknesses:** Viewers may doubt the reading actually happened; Summaries flatten nuance and the places where sources disagree; Each video needs real reading time, which limits output
- **Common mistakes:** Inflating the number of sources, or passing off skimming or AI summaries as reading; Hiding where the sources disagree; Not naming the sources, so the claim can't be checked
- **Variations:** 'I watched [N] hours of [MATCH FOOTAGE OR TALKS] and noticed [PATTERN]'; Disagreement version: 'Where the experts split, and why'; One-book version: 'The one idea from [BOOK] worth your time'; Manual version: 'I read the full manual for [DEVICE]; here are the 3 settings it buries'
- **Payoff requirement:** Name the sources on screen and deliver the core shared point by second 8; any claim about how many sources were read must be literally true.
- **Ethics risk:** medium (The effort claim is part of the hook, so it must be true: don't present skimming or AI summaries as having read the sources, and don't misstate what the sources say.)
- **Evidence:** [O]

### EDU-018 · Copy-This Script

**Structure:** `When [SPECIFIC AWKWARD SITUATION], say exactly this: '[WORD-FOR-WORD LINE]'.`

Many people know what they want but not the words to say it; a word-for-word line removes that barrier and can be used straight away. The awkward situation in the setup triggers recognition (I've been there), and exact wording is more actionable than general advice. Viewers come back to copy the words, which makes it highly saveable.

- **Example:** When your manager asks you to take on another project and your week is already full, say: 'Happy to. Which of my current three should I pause so this gets proper time?'
- **First frame:** Over-the-shoulder shot of a laptop showing a chat message from 'Manager' reading 'Can you pick up the Q3 report too?', the cursor blinking in an empty reply box; text 'SAY THIS'.
- **Modalities:** text, spoken, visual · **Mechanisms:** utility, self-relevance, specificity · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** education, business, tutorials, motivation
- **Strengths:** Immediately actionable; the viewer can use it within the hour; Strong save-and-send behaviour ('sending this to my sister'); Minimal production: a situation and a line
- **Weaknesses:** Scripts sound unnatural if copied without adapting the tone; Workplace and family dynamics vary; one line won't fit every case; Easy to drift into manipulation tactics
- **Common mistakes:** A line that sounds passive-aggressive or robotic; Not explaining why the wording works, so viewers can't adapt it; Framing pressure or guilt tactics as communication advice
- **Variations:** Email template on screen: a subject line plus three sentences; Two columns: what people usually say vs the line to use instead; Negotiation version: the one sentence to say after a job offer; 'Steal my [MESSAGE TEMPLATE] for [RECURRING SITUATION]'
- **Payoff requirement:** Show the exact wording on screen by second 6, then explain in a line or two why it works and when not to use it.
- **Ethics risk:** medium (Scripts must be honest communication, not pressure, guilt or deception tactics; avoid 'say this to make them...' manipulation framing.)
- **Evidence:** [O]

### EDU-019 · Decode The Object

**Structure:** `What every [NUMBER, SYMBOL OR CODE] on your [EVERYDAY OBJECT] actually means, from [FIRST ELEMENT] to [LAST ELEMENT].`

Everyday objects carry codes most people have seen thousands of times without reading; decoding them turns a familiar object into something new. Viewers can check their own object at once, which makes the explanation personal and verifiable. Decoding left to right also gives natural pacing beats.

- **Example:** What the numbers on your tyre mean: 205 is the width in millimetres, 55 is the sidewall height as a percentage of that width, and 16 is the wheel size in inches.
- **First frame:** Tight shot of a tyre sidewall with the code '205/55 R16 91V' lit by a torch, each group of characters underlined in a different colour.
- **Modalities:** visual, spoken, text · **Mechanisms:** novelty, concreteness, utility, information-gap · **Best lengths:** 15-30s, 30-60s
- **Categories:** education, facts-trivia, technology, science
- **Strengths:** Uses objects nearly everyone owns, so it reaches broad audiences; Self-verifiable: viewers go and look at their own tyre, label or receipt; Left-to-right decoding gives one beat per code
- **Weaknesses:** Codes vary by country and maker, so the explanation can be wrong for some viewers; Limited depth once the code is decoded; Text-heavy close-ups can be hard to read on small screens
- **Common mistakes:** Not saying which country's or manufacturer's system is being decoded; Decoding the easy part and skipping the confusing bit viewers actually wondered about; Shooting the object so the code isn't legible
- **Variations:** Laundry care symbols on a clothing label; Food packaging dates: best before vs use by; A utility bill or payslip decoded line by line; Trail markers or road markings decoded for walkers or new drivers
- **Payoff requirement:** Decode the first element by second 4, cover every element the opening promised, and name the region or standard the decoding applies to.
- **Ethics risk:** low
- **Evidence:** [O]

### EDU-020 · Follow-Along Drill

**Structure:** `Do this with me right now: [SHORT ACTION] for [DURATION OR REPS], and notice [WHAT YOU'LL FEEL OR HEAR].`

Asking the viewer to take part turns watching into doing, which holds attention because they are moving or speaking along with the video. The short, fixed duration lowers the commitment, and the promised noticeable effect gives a reason to finish. It suits mobility, breathing, pronunciation and rhythm exercises.

- **Example:** Do this with me at your desk: 10 slow chin tucks, holding each for two seconds, and notice how the back of your neck feels at the end.
- **First frame:** A person sitting at a desk facing the camera, mid chin-tuck with two fingers on their chin, a large on-screen counter reading '1/10' in the corner.
- **Modalities:** movement, spoken, visual, text · **Mechanisms:** utility, self-relevance, anticipation · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** education, tutorials, sports, motivation
- **Strengths:** Active participation holds attention through the whole drill; The counter or timer gives a clear finish line; Viewers come back to repeat it, which can drive rewatches
- **Weaknesses:** Viewers in public or on the move often can't join in, so they skip; Physical drills carry injury risk if form isn't shown clearly; Hard to pace for everyone: too fast for beginners, too slow for others
- **Common mistakes:** Promising a medical or lasting result from one short drill; Filming form from an angle where it can't be seen clearly; Talking over the count so viewers lose the rhythm
- **Variations:** Language version: repeat this sound after me three times, slower then faster; Breathing version: a square that expands and contracts for 4-4-4-4 breathing; Music version: clap this rhythm with me, then double the speed; Desk-safe version labelled for people watching at work
- **Payoff requirement:** Start the first rep by second 3, keep a visible counter or timer, show correct form, and avoid promising medical outcomes.
- **Ethics risk:** medium (Physical drills must show safe form, tell viewers to stop if it hurts, and must not promise cures or lasting results from a single session.)
- **Evidence:** [O]

## emotional

_Relatability, identity, POV, nostalgia, empathy, awe_

### EMO-001 · POV Role-Play Moment

**Structure:** `POV: you're [SPECIFIC ROLE] and [SPECIFIC RELATABLE MOMENT THAT JUST HAPPENED].`

Second-person framing casts the viewer as the protagonist: the camera acts as their eyes while the creator plays the other people in the scene. Dropping the viewer into a precise, familiar moment invites narrative transportation and instant recognition. It works when the role is specific enough for the right audience to think 'that's exactly my life'.

- **Example:** POV: you're the only one in the group who can split a restaurant bill, and everyone just slid it across the table to you.
- **First frame:** Camera at eye level across a restaurant table; three friends look straight into the lens with expectant smiles while one pushes a long paper bill towards the camera.
- **Modalities:** visual, text, movement · **Mechanisms:** narrative-transportation, self-relevance, identity · **Best lengths:** under-15s, 15-30s
- **Categories:** entertainment, comedy, storytelling, fiction
- **Strengths:** Puts the viewer in the scene from frame 1 with no setup; Cheap to film; one person can play every other character; Specific roles build loyal niche audiences
- **Weaknesses:** The 'POV:' label is extremely common, so the role and moment must be sharper than average; Often misused for third-person scenes, which confuses viewers; Relies on acting; flat performances kill it
- **Common mistakes:** Labelling a video 'POV' when the camera isn't the viewer's perspective; A role so broad it singles out no one ('you're someone who likes coffee'); Spending the opening on setup instead of starting at the peak moment
- **Variations:** Job POV: 'POV: you're a [JOB] and [CUSTOMER MOMENT]'; Historical POV: 'POV: you're a [ROLE] in [PLACE] in [YEAR]'; Animal POV filmed at pet height; Future POV: 'POV: it's 2050 and you're explaining [CURRENT THING] to a kid'
- **Payoff requirement:** The moment named in the text must play out on screen within the first 3 seconds, and the scene needs a beat of recognition or resolution before it ends.
- **Ethics risk:** low
- **Evidence:** [O] Mechanism: narrative transportation (Green & Brock 2000). The POV format itself is untested.

### EMO-002 · In-Group Recognition Callout

**Structure:** `If you've ever been a [SPECIFIC IDENTITY OR GROUP], you know [INSIDER DETAIL ONLY THEY WOULD RECOGNISE].`

Naming a group the viewer belongs to grabs attention in the way hearing your own name does, and an insider detail then proves the creator is one of them. Belonging and recognition are rewarding, so members stay and tag others from the group. The more specific the detail, the stronger the in-group signal.

- **Example:** If you've ever been a barista, you know the milk is ready from the sound alone, before the thermometer says a thing.
- **First frame:** Close-up of a steam wand in a stainless-steel milk jug, the barista's palm flat against the side of the jug, eyes closed, listening; text 'BARISTAS KNOW'.
- **Modalities:** spoken, text, visual · **Mechanisms:** identity, self-relevance, specificity · **Best lengths:** under-15s, 15-30s
- **Categories:** entertainment, comedy, storytelling, sports, business
- **Strengths:** Strong tagging and sharing within the group; Builds a community identity around the account; Works with very small, specific niches
- **Weaknesses:** Excludes everyone outside the group by design; Generic details ('you love coffee') read like horoscope statements; Can tip into us-versus-them content
- **Common mistakes:** Using a detail that applies to everyone, so it isn't insider at all; Mocking the group in a way members don't find affectionate; A gatekeeping tone that makes members feel tested
- **Variations:** 'Tell me you're a [GROUP] without telling me' with a visual answer; Generational version: things everyone born in [DECADE] did; Regional version: a phrase only people from [TOWN] use; Job version: the sentence every [JOB] has heard from a customer
- **Payoff requirement:** Deliver the insider detail by second 3 and add at least one more, more specific detail; every detail must ring true to people in the group.
- **Ethics risk:** low
- **Evidence:** [O] Own-name attention capture (Moray 1959) and social identity theory (Tajfel & Turner 1979) support the mechanism; the structure is untested.

### EMO-003 · Universal Micro-Moment

**Structure:** `That [SPECIFIC FEELING] when [TINY EVERYDAY MOMENT ALMOST EVERYONE HAS HAD].`

Naming a fleeting feeling that most people have had but rarely mention produces a jolt of recognition ('I thought that was just me'). Unlike an identity callout it needs no group; it relies on a near-universal experience described with unusual precision. That precision is what turns a vague relatable line into a shareable one.

- **Example:** That half-second of panic when you pat your left pocket, feel nothing, and only then remember you moved your phone to the right one.
- **First frame:** A person mid-stride on a pavement freezing, both hands slapping their jeans pockets, eyes wide; text 'THE HALF-SECOND'.
- **Modalities:** visual, text, movement · **Mechanisms:** self-relevance, specificity, emotional-arousal · **Best lengths:** under-15s, 15-30s
- **Categories:** entertainment, comedy, storytelling
- **Strengths:** Very broad appeal; almost anyone recognises it; Low production: one facial expression and one line; Comment sections fill with people adding their own versions
- **Weaknesses:** Hard to stand out; many micro-moments are already well worn; Too vague and it fits everyone and no one, like a horoscope; Short payoff, so it doesn't suit long formats
- **Common mistakes:** Describing the moment generically ('when you're tired'); Over-explaining after the recognition beat; Acting it so broadly it stops looking real
- **Variations:** Silent version: the moment acted with only on-screen text; A chain of three related micro-moments that escalate; Slow-motion replay with the inner monologue as voiceover; 'Nobody talks about [MICRO-MOMENT]' framing
- **Payoff requirement:** Act the moment within 2 seconds with a clearly recognisable reaction, and end on a beat that resolves or tops it.
- **Ethics risk:** low
- **Evidence:** [O] Practitioner consensus. Vague statements that feel personal resemble the Barnum effect (Forer 1949), which is why precision matters here.

### EMO-004 · Nostalgia Artifact Reveal

**Structure:** `[PHYSICAL OBJECT FROM A PAST ERA] in hand, then [THE SPECIFIC SHARED MEMORY IT TRIGGERS].`

A recognisable object from the viewer's childhood triggers autobiographical memory almost instantly, before any words are processed. Nostalgia is a self-relevant, social emotion that tends to make people reminisce and reach out to others, which shows up as long comment threads of shared memories. The object must be specific to an era and audience to land.

- **Example:** A cassette and a pencil: if you know why these two go together, you rewound albums by hand to save your Walkman's batteries.
- **First frame:** A hand holding a clear cassette tape with a yellow pencil pushed through one spool, against a patterned 1990s bedroom carpet; no text for the first second.
- **Modalities:** visual, spoken, text · **Mechanisms:** emotional-arousal, identity, visual-salience, self-relevance · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** entertainment, history, storytelling, gaming, technology
- **Strengths:** Recognition is instant and visual, so it works silently; Strong comment engagement from shared memories; Renews itself: every generation has its own artifacts
- **Weaknesses:** Only works for the age group that recognises the object; Nostalgia content is plentiful; common artifacts are overused; Feels like empty pandering without a fresh detail or story
- **Common mistakes:** Choosing an object too generic to trigger a specific memory; Talking over the reveal instead of letting the object land; Getting era details wrong, which that age group spots instantly
- **Variations:** Sound version: a startup chime or ringtone from the era; Generational divide: handing the object to a teenager to figure out; Place version: a shop interior or classroom layout from the era; Food version: the packaging of a discontinued snack
- **Payoff requirement:** Reveal the object clearly in frame 1, name the shared memory by second 4, and add one specific detail or story that rewards people who remember.
- **Ethics risk:** low
- **Evidence:** [O] Nostalgia's social and self-related functions are documented (Wildschut et al. 2006); not tested as a hook.

### EMO-005 · Awe Scale Shift

**Structure:** `This is [FAMILIAR REFERENCE]. Now [CUT OR ZOOM TO SOMETHING VASTLY LARGER, OLDER OR MORE COMPLEX].`

Awe is triggered by perceived vastness that forces people to update their sense of scale. Anchoring on something familiar first, then jumping by orders of magnitude, makes the vastness felt rather than stated. High-arousal positive emotions such as awe have been linked to more sharing of content.

- **Example:** This is a full-size football pitch. The container ship sliding past behind it is longer than three of them laid end to end.
- **First frame:** Drone shot looking straight down at a single football pitch beside a harbour, its white lines crisp, with the bow of a container ship just entering the top of the frame.
- **Modalities:** visual, spoken, movement · **Mechanisms:** emotional-arousal, contrast, visual-salience, novelty · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** science, education, documentary, facts-trivia, entertainment
- **Strengths:** Strong, shareable emotional response; Visual-led, so it works silently and across languages; Endless subjects: space, geology, engineering, biology
- **Weaknesses:** Needs accurate scale figures; errors get corrected loudly; Footage or graphics for big scale jumps can be expensive; Overused space comparisons can feel familiar
- **Common mistakes:** Stating the scale in words without showing it; Opening on the vast thing, which removes the anchor that makes it feel big; Using rounded-to-wrong or unsourced numbers
- **Variations:** Time scale: compress a long span into a familiar unit (Earth's history as one calendar year); Small scale: zoom into something tiny inside something familiar; Count scale: 'Every dot on this screen is one [THING]'; Human-effort scale: the size of something built entirely by hand
- **Payoff requirement:** Show the anchor in frame 1, complete the scale jump by second 5, and use accurate, sourced figures for every comparison.
- **Ethics risk:** low
- **Evidence:** [M] Awe is defined by perceived vastness and a need for accommodation (Keltner & Haidt 2003); awe-inspiring news articles were more likely to be widely shared (Berger & Milkman 2012). Not tested on short-form hooks.

### EMO-006 · Shared Grievance Validation

**Structure:** `Why does every [PRODUCT, PLACE OR SYSTEM] [SPECIFIC MILDLY INFURIATING DESIGN]?`

Voicing a small, widely shared annoyance validates viewers who thought it was only them, and the mild frustration raises arousal enough to prompt comments ('and don't get me started on...'). It creates a sense of complaining together against a common enemy, ideally a design or system rather than a person. Its force comes from how specific the annoyance is.

- **Example:** Why does every hotel room have exactly one socket by the bed, and it's behind the headboard?
- **First frame:** A person lying across a hotel bed, arm stretched behind a heavy wooden headboard, phone cable dangling, cheek pressed to the wall; text 'EVERY. HOTEL.'.
- **Modalities:** spoken, visual, text · **Mechanisms:** emotional-arousal, self-relevance, conflict, identity · **Best lengths:** under-15s, 15-30s
- **Categories:** comedy, entertainment, commentary, technology, business
- **Strengths:** High comment engagement as viewers add their own grievances; Relatable to broad audiences; Can carry a useful payoff if there is a real explanation or fix
- **Weaknesses:** Negativity can come to define an account's tone if overused; Grievances aimed at people or groups slide into outrage bait; Without a twist, explanation or fix, it is only complaining
- **Common mistakes:** Aiming at a person, a worker or a group rather than a design or system; Inflating mild annoyance into anger to farm comments; Choosing a grievance few people share
- **Variations:** Grievance plus explanation: why it is actually designed that way; Grievance plus fix: the cheap item that solves it; A rapid list of tiny grievances in one place (airports, supermarkets); Role swap: the same grievance from the staff side of the counter
- **Payoff requirement:** Land the grievance visually by second 3, then add something beyond the complaint (an explanation, a fix or a comic escalation) before the end.
- **Ethics risk:** medium (Frustration lifts engagement, which tempts creators towards rage bait; aim grievances at designs and systems, not people or groups, and don't manufacture outrage.)
- **Evidence:** [O] Berger & Milkman (2012) found anger, a high-arousal emotion, was associated with more sharing of news articles; mild-annoyance hooks themselves are untested.

### EMO-007 · First-Time Reaction

**Structure:** `[PERSON OR ANIMAL] experiencing [MEANINGFUL THING] for the very first time.`

Watching someone meet something for the first time lets the viewer feel it vicariously, often by catching the emotion from their face. The reaction (delight, tears, confusion) is unknown, so viewers wait for it. Genuine first experiences carry a warm, high-arousal emotion people like to pass on.

- **Example:** Our rescue greyhound, who spent four years in a racing kennel, seeing the sea for the first time.
- **First frame:** A grey greyhound on a lead standing at the top of a sandy path, ears up, staring at the sea, with the owner's hand holding the lead in the foreground.
- **Modalities:** visual, movement, audio · **Mechanisms:** emotional-arousal, anticipation, novelty · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** entertainment, storytelling, documentary
- **Strengths:** Strong emotional payoff with wide appeal; The unknown reaction creates natural suspense; Needs little editing when the moment is real
- **Weaknesses:** Real first moments can't be repeated, so a missed shot is lost; Audiences are alert to staged 'first time' reactions; Filming people in vulnerable moments raises consent issues
- **Common mistakes:** Staging or re-enacting a 'first time' and presenting it as real; Cutting away before the reaction has fully played; Swamping it with sad music that tells viewers what to feel
- **Variations:** A toddler tasting lemon or snow for the first time, cut with care for the child's dignity; An adult hearing clearly with a new hearing aid, with explicit consent; A pet meeting a new animal sibling; Someone visiting their grandparents' home country for the first time
- **Payoff requirement:** Show the moment of contact within 3 seconds and let the reaction play in full; if the video says it is the first time, it must be.
- **Ethics risk:** medium ('First time' claims are easy to fake: never stage one and present it as real. Get informed consent, especially with medical devices, children or people in emotional states, and don't exploit vulnerable moments for views.)
- **Evidence:** [O] Emotional contagion (Hatfield, Cacioppo & Rapson 1993) supports the vicarious mechanism; untested as a hook.

### EMO-008 · Reunion Countdown

**Structure:** `[PERSON OR ANIMAL] hasn't seen [PERSON OR ANIMAL] in [SPECIFIC LONG TIME]. [THEY DON'T KNOW WHO IS BEHIND THE DOOR].`

Stating how long two people or animals have been apart sets up a known emotional outcome that hasn't happened yet, so viewers wait for the moment of recognition. Dramatic irony (the viewer knows; the subject doesn't) drives the anticipation. The length of the separation sets the emotional stakes.

- **Example:** My sister has spent 14 months on a research ship in Antarctica. Mum thinks she's still there. She's behind the shed door.
- **First frame:** A garden shed with its door slightly ajar and a hand visible on the inside handle, while an older woman pegs washing on a line in the foreground, unaware; text '14 MONTHS'.
- **Modalities:** visual, text, spoken · **Mechanisms:** anticipation, emotional-arousal, stakes, narrative-transportation · **Best lengths:** 15-30s, 30-60s
- **Categories:** entertainment, storytelling, documentary
- **Strengths:** A clear, powerful emotional payoff everyone understands; Built-in suspense with a defined moment; Strong sharing among families
- **Weaknesses:** Surprises can distress people (older relatives, people with heart conditions, anxious pets); One-off moments; hard to build a repeatable format; Audiences increasingly suspect staging
- **Common mistakes:** Dragging out the wait so long that viewers leave before the reunion; Staging a reunion and presenting it as a genuine surprise; Posting raw distress the person wouldn't have agreed to share
- **Variations:** Pet version: a dog hearing its owner's voice through the door after months away; A long-distance couple at an airport arrivals gate; Reunion with a place: walking back into a childhood home; Reunion with an object: a lost item returned years later
- **Payoff requirement:** State the separation by second 2 and show the reunion within 10 to 15 seconds; let the reaction play without cutting away.
- **Ethics risk:** medium (Surprise reunions can cause real distress; consider health, get consent before posting, and never present a staged reunion as spontaneous.)
- **Evidence:** [O]

### EMO-009 · Tender Detail Close-Up

**Structure:** `The way [CHILD, ANIMAL OR PERSON] [SMALL SPECIFIC TENDER BEHAVIOUR].`

A tight close-up of a tiny, tender behaviour (a paw tucked over a nose, a baby gripping a finger) uses baby-schema features that capture attention automatically. The behaviour is small and quiet, so it stands out against loud feed content. 'The way...' framing invites viewers to notice and share the detail.

- **Example:** The way our hedgehog curls one paw over her nose when she's asleep.
- **First frame:** Extreme close-up of a sleeping pygmy hedgehog in a fleece pouch, one tiny paw curled over its nose, in soft window light.
- **Modalities:** visual, text · **Mechanisms:** visual-salience, emotional-arousal, concreteness · **Best lengths:** under-15s, 15-30s
- **Categories:** entertainment, storytelling, documentary
- **Strengths:** Instant, wordless appeal that crosses languages; A calm contrast to loud content in the feed; Easy to capture with patience and a phone
- **Weaknesses:** Very common genre; the behaviour has to be unusual; Low information limits depth and watch time; Footage of children raises privacy concerns
- **Common mistakes:** Wide shots where the tiny behaviour gets lost; Disturbing or posing the animal to get the shot; Loud music that fights the quiet mood
- **Variations:** Slow-motion replay of the behaviour; A bedtime sequence of three tender behaviours; An older couple's small habitual gesture towards each other; Detail plus explanation: why the animal does it, as an educational payoff
- **Payoff requirement:** Show the behaviour clearly in frame 1 or within 2 seconds; any explanation of why the animal does it must be accurate.
- **Ethics risk:** low (Don't stress, pose or provoke animals for footage, and consider a child's privacy and future consent before posting them.)
- **Evidence:** [M] Infant faces capture attention automatically (Brosch, Sander & Scherer 2007), and baby-schema features raise cuteness ratings and caretaking motivation (Glocker et al. 2009). Evidence is strongest for human infant faces, weaker for animals, and untested on short-form hooks.

### EMO-010 · Empathy Direct Address

**Structure:** `If you're [IN A SPECIFIC HARD SITUATION] right now, [VALIDATING LINE THAT NAMES THE HIDDEN FEELING].`

Speaking directly to someone in a specific hard moment makes them feel seen, because the line names a feeling they assumed was private. The specificity filters for the people who need it and signals understanding rather than generic positivity. The relief of being understood keeps them watching and prompts saves and sends to friends in the same spot.

- **Example:** If you're three months into your first job and still re-reading every email before you hit send, that isn't a sign you're bad at it. It's what caring looks like at month three.
- **First frame:** A person at a home desk at night, lit by a laptop, the cursor hovering over 'Send' on a short email; text 'IF THIS IS YOU RIGHT NOW'.
- **Modalities:** spoken, text, visual · **Mechanisms:** self-relevance, emotional-arousal, identity · **Best lengths:** 15-30s, 30-60s
- **Categories:** motivation, storytelling, education, business
- **Strengths:** Deep connection with a targeted audience; Strong save-and-send behaviour among people in the same situation; Builds trust and long-term followers
- **Weaknesses:** Feels performative or generic if the situation isn't specific; People in real distress need more than a video, and creators can't provide it; Overuse makes an account feel like it is farming sympathy
- **Common mistakes:** A vague situation ('if you're struggling') that fits everyone; Following the validation with a sales pitch; Giving clinical or mental-health advice the creator isn't qualified to give
- **Variations:** Permission version: 'It's okay to [FEEL OR DO THING PEOPLE ARE ASHAMED OF]'; 'You're not behind' reframe for one life stage; Voice-note style, filmed as if talking to one friend; Reply to one viewer's hard moment, shared with their permission
- **Payoff requirement:** Name the situation in the first line and the hidden feeling by second 6, and end with something concrete (a perspective, a next step or a real resource), not just reassurance.
- **Ethics risk:** medium (Vulnerable audiences are easy to exploit: don't use empathy as a lead-in to sales pressure, don't give clinical advice, and point to real support services on mental-health topics.)
- **Evidence:** [O]

### EMO-011 · Unsung Hero Tribute

**Structure:** `This is [PERSON IN AN OVERLOOKED ROLE]. For [LONG SPECIFIC TIME] they've quietly [SPECIFIC ACT OF CARE OR SKILL].`

Showing someone's quiet, sustained goodness or skill evokes elevation and admiration, uplifting emotions that make people want to pass the story on. The overlooked role (cleaner, crossing patrol, groundskeeper) adds contrast between how little attention they usually get and how much they do. The specific long duration makes the dedication concrete.

- **Example:** This is Doreen. For 22 years she's been the school crossing patrol on Mill Lane, and she knows the name of every child who crosses.
- **First frame:** A woman in a hi-vis coat holding a circular stop sign in the middle of a residential road, smiling and high-fiving a child carrying a book bag.
- **Modalities:** visual, spoken, text · **Mechanisms:** emotional-arousal, contrast, specificity, narrative-transportation · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** storytelling, documentary, motivation, news
- **Strengths:** Uplifting emotion people want to share; Can bring real recognition or support to the subject; Comment sections are overwhelmingly positive
- **Weaknesses:** Needs the subject's consent and comfort with attention; Risk of exploitative framing when the role is low-paid; Can look like the creator is using the subject to polish their own image
- **Common mistakes:** Filming or posting the subject without asking; Centring the creator's kindness instead of the subject; Exaggerating hardship to deepen the emotion
- **Variations:** First-person invisible labour: 'What [ROLE] actually looks like at 3 a.m.'; Thank-you montage from people they've helped; Workplace version: the colleague who quietly keeps everything running; Historical version: the overlooked person behind a famous achievement
- **Payoff requirement:** Introduce the person and their specific act by second 5, show them doing it, keep the focus on them, and keep facts about their service accurate.
- **Ethics risk:** medium (Get the subject's informed consent, don't frame poverty or hardship for clicks, and don't make the video about the creator's generosity.)
- **Evidence:** [O] Elevation and admiration as responses to witnessing virtue and skill (Algoe & Haidt 2009); untested as a hook.

### EMO-012 · Letter To Past Self

**Structure:** `To me at [SPECIFIC AGE OR MOMENT]: [SPECIFIC REASSURANCE OR TRUTH I NEEDED THEN].`

Addressing a younger self lets viewers overhear reassurance meant for someone in their shoes, which feels less preachy than direct advice. Old photos or footage set up a then-and-now contrast and an implied story of growth. Viewers who are at that earlier stage project themselves onto the past self.

- **Example:** To me at 19, crying in the test-centre car park after failing my driving test for the third time: you pass on the fifth, and nobody has asked about it since.
- **First frame:** A hand holding a creased photo of a teenager beside a learner car with L plates, in front of the same car park today; text 'TO ME AT 19'.
- **Modalities:** text, spoken, visual · **Mechanisms:** emotional-arousal, narrative-transportation, self-relevance, contrast · **Best lengths:** 15-30s, 30-60s
- **Categories:** storytelling, motivation, entertainment
- **Strengths:** Gentle, indirect advice that avoids lecturing; Authentic when real photos and footage are used; Viewers at that stage feel personally addressed
- **Weaknesses:** Needs real past material and a willingness to be vulnerable; Feels self-indulgent without a lesson others can use; Widely used format; the moment has to be distinctive
- **Common mistakes:** Generic reassurance ('everything will be okay') with no concrete detail; Implying the creator's later success is typical or guaranteed; Using staged 'old' photos
- **Variations:** Letter to future self, opened on camera a year later; Letter to a moment rather than an age ('to me the night before the interview'); Parent version: to myself on the first night home with a newborn; Text-only version over old phone footage
- **Payoff requirement:** Name the age or moment and one concrete detail by second 3, and give at least one specific, honest truth rather than generic reassurance.
- **Ethics risk:** low
- **Evidence:** [O]

### EMO-013 · Last-Time Realisation

**Structure:** `One day you'll [ORDINARY ROUTINE ACT] for the last time, and you won't know it's the last time.`

It makes viewers miss the present before it is gone: an ordinary routine suddenly seems precious because it is finite. The bittersweet feeling is intense and reflective, and viewers often send it to the person involved. The routine must be specific and visible for the realisation to land.

- **Example:** One day you'll carry your kid up to bed asleep for the last time, and you won't know it was the last time.
- **First frame:** A parent climbing a dimly lit staircase carrying a sleeping five-year-old in pyjamas, the child's arm hanging loose over their shoulder.
- **Modalities:** visual, text, spoken · **Mechanisms:** emotional-arousal, loss-aversion, self-relevance · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** storytelling, motivation, entertainment
- **Strengths:** Powerful resonance, especially with parents and adult children; Strong sharing to family members; Simple to film
- **Weaknesses:** Heavy emotion feels manipulative if overused; Can upset viewers who are grieving; The core line is a familiar sentiment; it needs a fresh, specific act
- **Common mistakes:** Piling on sad music and slow motion until it tips into melodrama; Following it with a product pitch; Picking an act that isn't universal for the audience
- **Variations:** Pet version: the last walk on a favourite route; Friendship version: the last time the whole group was in one room; Positive close: a prompt to notice the next ordinary moment; Montage of several 'last times' from a family video archive
- **Payoff requirement:** Show the specific act in frame 1 and close on a reflective or actionable note (notice it, call someone) instead of leaving viewers only sad.
- **Ethics risk:** medium (Grief and parental emotion are easy to exploit; don't pair this hook with sales or engagement bait, and don't let music push the feeling beyond what is honest.)
- **Evidence:** [O] Anticipatory nostalgia (missing the present before it is gone) has been measured as a construct (Batcho & Shikh 2016); untested as a hook.

### EMO-014 · Cozy Contrast

**Structure:** `It's [HARSH CONDITION OUTSIDE] and I'm [SMALL, WARM COMFORT INSIDE].`

Comfort shown against a hostile backdrop (a storm, a freezing night, a frantic city) feels safer by contrast. The calm, low-energy mood stands out in a feed of high-energy videos, and viewers linger in it as a small escape. It sells a feeling, not information, so light and sound carry it.

- **Example:** It's minus 12 and snow is blowing sideways past the cabin, and the bread has just come out of the wood stove.
- **First frame:** A frosted cabin window with snow driving sideways outside and, on the sill inside, a steaming round loaf on a wooden board lit by orange firelight.
- **Modalities:** visual, audio · **Mechanisms:** contrast, emotional-arousal, visual-salience, audio-salience · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** entertainment, storytelling, documentary
- **Strengths:** A calm contrast to loud feed content can make viewers linger; Rewatchable; viewers return for the mood; Works without speech, so it crosses languages
- **Weaknesses:** Low tension; nothing pulls viewers forward; Depends heavily on light, sound and colour; Many accounts make similar content
- **Common mistakes:** Not showing the harsh outside, which removes the contrast; Talking constantly over what should be an atmospheric moment; Wind noise or hum in the audio breaking the mood
- **Variations:** City version: a quiet balcony breakfast above a rush-hour junction; Rainy-day reading nook with the rain audible on the glass; Night-shift version: a hot meal in a quiet staff room at 4 a.m.; Commute version: a warm train carriage passing flooded fields
- **Payoff requirement:** Establish both the harsh outside and the comfort inside in the first shot, keep the sound clean throughout, and include one small progression (bread sliced, tea poured) for a soft ending.
- **Ethics risk:** low
- **Evidence:** [O]

### EMO-015 · Underdog Mismatch

**Structure:** `[UNDERDOG WITH A CLEAR DISADVANTAGE] against [FAVOURITE WITH A CLEAR ADVANTAGE]. [WHAT THE UNDERDOG HAS TO DO].`

A visible gap in size, experience or resources makes viewers root for the weaker side, a tendency documented in studies of underdog appeal. Rooting turns an uncertain outcome into an emotional investment, so viewers stay to see if the underdog pulls it off. Unlike a plain contest, the hook is the felt imbalance, which must be visible in frame 1.

- **Example:** Our under-11 girls' team only formed in March. The county champions haven't lost all season. It's gone to penalties.
- **First frame:** Wide shot of a small girl in an oversized goalkeeper shirt standing in a full-size goal, facing a much taller striker placing the ball on the penalty spot.
- **Modalities:** visual, spoken, text · **Mechanisms:** stakes, contrast, identity, anticipation · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** sports, storytelling, gaming, entertainment, challenges
- **Strengths:** Rooting interest builds investment fast; The uncertain outcome holds attention to the end; Satisfying either way when the effort is shown with dignity
- **Weaknesses:** Needs a real contest with a genuine outcome; A loss can feel flat unless the effort itself is the payoff; Exaggerating the gap feels manipulative
- **Common mistakes:** Inflating how weak the underdog is; Giving away the result in the caption or cover image; Belittling the favourite to make the underdog look better
- **Variations:** Gaming version: a low-ranked player drawn against a top seed; Self as underdog: 'Six weeks of practice against my brother's ten years'; Business version: a corner shop going up against a supermarket on one price check; Animal version: the smallest puppy of the litter at feeding time
- **Payoff requirement:** Show the mismatch in frame 1 and deliver the honest outcome before the end, whether the underdog wins or loses.
- **Ethics risk:** medium (Don't exaggerate the disadvantage or present a rigged contest as real; under-18 participants need guardian consent.)
- **Evidence:** [O] Observers tend to support underdogs (Vandello, Goldschmied & Richards 2007); not tested as a hook.

### EMO-016 · Future-Self Fork

**Structure:** `A year from now you'll either be [SPECIFIC FUTURE SCENE IF YOU START] or [SPECIFIC FUTURE SCENE IF YOU DON'T]. [ONE SMALL FIRST STEP TODAY].`

A vivid, concrete future self makes long-term choices feel personal rather than abstract, and the two contrasting scenes add a loss-aversion edge. The small first step keeps it from being empty motivation. It works best when both futures are realistic and specific.

- **Example:** Next December you'll either be ordering coffee in Spanish on your trip to Seville, or still saying you'll start in January. Ten minutes a day starts tonight.
- **First frame:** Split frame: on the left, a hand holding a small coffee at a café counter in a sunny Spanish square; on the right, the same person on a sofa in a dark room scrolling a phone; text 'NEXT DECEMBER'.
- **Modalities:** visual, spoken, text · **Mechanisms:** self-relevance, loss-aversion, contrast, anticipation · **Best lengths:** 15-30s, 30-60s
- **Categories:** motivation, education, business, sports
- **Strengths:** Concrete future images motivate more than abstract goals; Ends in a clear, small, immediate action; Works across fitness, money, learning and careers
- **Weaknesses:** A guilt-tripping tone alienates viewers; Easily slides into unrealistic promises; Generic futures ('rich and happy') carry no force
- **Common mistakes:** Promising outcomes that aren't realistic in the time frame ('fluent in three months', 'abs by summer'); Making the 'didn't start' future shameful rather than honest; No first step, so the motivation goes nowhere
- **Variations:** Money version: two balances after 10 years from a small monthly difference, with stated, realistic assumptions; Age-progressed photo of yourself asking what you did today; Reverse: the future self speaks to present you; Habit-stacking version: the first step attached to something already done daily
- **Payoff requirement:** Both futures must be realistic for the stated time frame; deliver the concrete first step by the midpoint and show how small it is.
- **Ethics risk:** medium (Motivational hooks must not promise unrealistic results or shame viewers; any financial projection needs stated, realistic assumptions and no guaranteed returns.)
- **Evidence:** [O] Seeing age-progressed images of oneself increased hypothetical saving allocations (Hershfield et al. 2011); not tested as a short-form hook.

### EMO-017 · Companion Invitation

**Structure:** `Come [DO ORDINARY ROUTINE] with me. [ONE SPECIFIC DETAIL THAT SETS THE MOOD AND THE TASK].`

Inviting the viewer into a routine (a commute, a slow Sunday, a late study session) creates a sense of company, the one-sided closeness known as a parasocial relationship. Low stakes and a familiar rhythm make it soothing rather than gripping, and viewers return for the person and the mood. It works when the creator's presence and setting are pleasant to spend time with.

- **Example:** Come open the bakery with me. It's 4:30 a.m., the ovens are cold, and there are 300 croissants to bake before the doors open at seven.
- **First frame:** A dark bakery kitchen, a hand flicking on overhead strip lights to reveal steel tables and racks of unbaked croissant trays, a wall clock reading 4:30.
- **Modalities:** visual, spoken, audio · **Mechanisms:** narrative-transportation, self-relevance, identity · **Best lengths:** 15-30s, 30-60s, 60-90s, 90-180s
- **Categories:** entertainment, storytelling, documentary, business
- **Strengths:** Builds loyal, returning viewers who come for the person; Natural series format across days; Low pressure suits late-night viewing
- **Weaknesses:** Weak at stopping strangers; works better for existing followers; Depends heavily on the creator's personality and setting; Mundane routines bore if nothing changes
- **Common mistakes:** Nothing specific in the first line (just 'come with me'); No small progression or ending, so the video just stops; An obviously staged 'aesthetic' routine that viewers can see through
- **Variations:** Study-with-me with a visible timer, for viewers who work better with company; Commute-with-me on a scenic route; Unusual-job version: a lighthouse keeper's or zookeeper's morning; Reset-with-me: tidying one messy room in real time
- **Payoff requirement:** Establish the routine and one specific detail by second 3, and give the video a clear arc: a start, one small task done and a soft ending.
- **Ethics risk:** low
- **Evidence:** [O] Parasocial interaction (Horton & Wohl 1956) describes the mechanism; untested as a hook.

### EMO-018 · Worthless But Priceless

**Structure:** `This [ORDINARY OBJECT] is worth [TINY MONEY VALUE]. [WHY IT IS IRREPLACEABLE TO ME].`

The gap between an object's market value and its emotional value creates instant contrast and an implied story the viewer wants to hear. Most viewers own an object like this, so it invites reflection and comments about their own. It moves quickly from a concrete object to a personal story.

- **Example:** This chipped mug would sell for 40p in a charity shop. It's the only thing I took from my grandad's flat, because he drank his tea from it every morning for 30 years.
- **First frame:** Two hands holding a chipped brown mug with a faded lighthouse print, steam rising, a charity-shop price sticker reading '40p' stuck on its side.
- **Modalities:** visual, spoken, text · **Mechanisms:** contrast, emotional-arousal, narrative-transportation, concreteness · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** storytelling, entertainment, history
- **Strengths:** Strong contrast in a single sentence; Invites viewers to share their own objects in the comments; Easy to film: one object, one story
- **Weaknesses:** Grief content feels exploitative if repeated for views; Depends on storytelling quality to justify the object; Narrow payoff; little to learn
- **Common mistakes:** Revealing the meaning too late, after a long description of the object; Inventing or embellishing the backstory; Showing other people's private letters or photos without consent
- **Variations:** Reverse: 'This [EXPENSIVE OBJECT] means nothing to me; this [CHEAP ONE] means everything'; Appraisal framing: an expert values it at almost nothing, then the story; A drawer of worthless objects, one line of story each; Viewer-submitted objects as a series
- **Payoff requirement:** Show the object and its trivial value in frame 1, deliver the emotional reason by second 6, and keep the story true.
- **Ethics risk:** low
- **Evidence:** [O]

## humor

_Comedy openings: absurd premise, misdirection, exaggeration_

### HUM-001 · Absurd World Rule

**Structure:** `In a world where [ONE ABSURD RULE], [ORDINARY SCENE] goes like this.`

A single impossible rule is applied to a completely normal scene, and the humour comes from following its logical consequences with a straight face. The premise is understood in one line, so the viewer knows the game immediately and stays to see how far the rule is pushed. Incongruity that resolves into 'oh, of course that would happen' is the engine.

- **Example:** In a world where you have to haggle for everything, even the bus: 'Two pounds forty? I'll give you one-ninety and a compliment on your driving.'
- **First frame:** A person at the front of a bus leaning over the ticket machine, holding out coins and gesturing like a market trader, while the driver shakes his head with arms folded; text 'A WORLD WHERE YOU HAGGLE FOR EVERYTHING'.
- **Modalities:** visual, spoken, text · **Mechanisms:** humor, novelty, expectation-violation · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** comedy, entertainment, fiction
- **Strengths:** One clear premise is grasped in a second; Endless scenes from a single rule make it a ready-made series; Logical escalation gives the sketch a built-in structure
- **Weaknesses:** A weak premise dies instantly; there is no story to fall back on; Needs acting and timing; Topical premises date quickly
- **Common mistakes:** Explaining the premise at length instead of dropping straight into a scene; Breaking the world's own rule halfway through; Stopping after one joke instead of escalating the rule's consequences
- **Variations:** Time-travel version: 'If [MODERN THING] existed in [ERA]'; Job swap: 'If [JOB A] were run like [JOB B]' (a dentist run like a pit crew); Role reversal: kids putting their parents to bed; Montage: the same rule in three increasingly absurd settings
- **Payoff requirement:** Establish the rule in the first line, land the first joke by second 4, and escalate the rule's consequences at least twice.
- **Ethics risk:** low
- **Evidence:** [O] Incongruity-resolution model of humour (Suls 1972); untested as a hook.

### HUM-002 · Serious Format Trivial Subject

**Structure:** `Tell [TRIVIAL DOMESTIC EVENT] with the music, narration and graphics of [SERIOUS GENRE LIKE TRUE CRIME, NATURE DOCUMENTARY OR SPORTS COMMENTARY].`

The genre's music, narration and graphics signal importance while the subject is trivial, and the gap between form and content is the joke. Viewers recognise genre conventions within a second, so the parody lands almost immediately. Committing to the genre's tone all the way through is what sustains it.

- **Example:** True-crime narration: 'The last yoghurt was in the fridge at 10:42 p.m. By 7 a.m., only the lid remained. Three flatmates. Three alibis.'
- **First frame:** A fridge shelf in moody blue light holding a peeled yoghurt lid on a saucer, a strip of yellow tape stretched across the shelf; text 'CASE 0417: THE YOGHURT'.
- **Modalities:** audio, spoken, visual, text · **Mechanisms:** humor, contrast, expectation-violation · **Best lengths:** 15-30s, 30-60s
- **Categories:** comedy, entertainment, fiction, documentary
- **Strengths:** Genre cues are instantly recognisable, so the joke lands fast; Highly reusable as a recurring format; Production craft (lighting, music, graphics) becomes part of the humour
- **Weaknesses:** Needs convincing mimicry of the genre's conventions; Wears thin if nothing escalates inside the genre; Recognisable theme music is usually copyrighted
- **Common mistakes:** Winking at the camera, which breaks the commitment; Choosing a subject that is already dramatic, so there is no contrast; Using copyrighted genre music without rights
- **Variations:** Nature-documentary narration of a commuter, a toddler or an office; Infomercial parody: 'Are you tired of [TRIVIAL PROBLEM]? Introducing [ABSURD PRODUCT]'; Live sports commentary on two pigeons fighting over a chip; A formal ranking system (tier list, star ratings) applied to trivial items
- **Payoff requirement:** Establish the genre and the trivial subject in the first 2 seconds, then escalate within the genre (a twist, a suspect, a replay) so it doesn't plateau.
- **Ethics risk:** low
- **Evidence:** [O]

### HUM-003 · Misdirection Pull-Back

**Structure:** `Open tight on [SHOT AND NARRATION IMPLYING SITUATION X], then pull back to reveal [THE REAL, MUNDANE OR ABSURD SITUATION Y].`

Framing and narration lead viewers to build one interpretation, and a wider shot then forces a sudden reinterpretation. Incongruity followed by resolution is a classic humour pattern. The opening looks serious or impressive, which earns the first seconds, and the reveal has to arrive fast.

- **Example:** Tight on a sweating, focused face: 'Eight months of training. This is the moment.' Pull back: he is coaxing a cat through its new cat flap with a slice of ham.
- **First frame:** Extreme close-up of a man's face, sweat on his brow, eyes locked forward, lit like a film poster; text '8 MONTHS OF TRAINING'.
- **Modalities:** visual, movement, spoken · **Mechanisms:** expectation-violation, humor, visual-salience, information-gap · **Best lengths:** under-15s, 15-30s
- **Categories:** comedy, entertainment, fiction
- **Strengths:** Strong surprise with very little production; The reveal is a natural rewatch trigger; Crosses languages when the reveal is visual
- **Weaknesses:** Viewers who know the pattern start expecting a reveal; Single-joke structure; hard to sustain past 20 seconds; The reveal must be funny, not merely different
- **Common mistakes:** Holding the setup so long that viewers leave before the reveal; Giving the reveal away in the caption or cover image; A reveal that only confuses instead of reinterpreting the setup
- **Variations:** Tonal fake-out: solemn music and 'I need to tell you something', leading to a trivial confession; Sound reveal: dramatic audio that turns out to be a kettle; Scale reveal: a 'huge' structure that turns out to be a tabletop model; Double reveal: a second pull-back that flips it again
- **Payoff requirement:** Deliver the reveal by second 5 at the latest, and make sure it reinterprets the setup rather than just changing the subject.
- **Ethics risk:** low
- **Evidence:** [O] Incongruity-resolution model of humour (Suls 1972); untested as a hook.

### HUM-004 · Rule-Of-Three Break

**Structure:** `Things I [PACKED, BOUGHT OR NEED] for [SITUATION]: [NORMAL ITEM], [NORMAL ITEM] and [ABSURD ITEM THAT BREAKS THE PATTERN].`

Two normal items set up a pattern and the third violates it: the brain predicts more of the same and gets an incongruity instead. The predictable rhythm makes the break land sharply, and the whole joke fits in one line. It suits on-screen text and quick spoken openings.

- **Example:** Packing for a three-day hike: water filter, head torch, a whole rotisserie chicken in a gift bag.
- **First frame:** Flat-lay on a wooden floor of a rucksack, a water filter and a head torch in a neat row, ending with a whole rotisserie chicken in a sparkly gift bag.
- **Modalities:** text, spoken, visual · **Mechanisms:** pattern-interrupt, expectation-violation, humor · **Best lengths:** under-15s, 15-30s
- **Categories:** comedy, entertainment, sports, gaming
- **Strengths:** The fastest joke structure: it lands in one line; Works as text overlay without sound; Easy to attach to any topic, including educational content
- **Weaknesses:** The rhythm is familiar, so the break must genuinely surprise; One joke; needs a follow-up beat to fill a video; If the third item is unrelated to the context, it reads as random
- **Common mistakes:** Making the third item random rather than loosely tied to the context; Explaining the joke; Pacing the list so slowly that the rhythm breaks before the punchline
- **Variations:** Object version: three items laid out, the third absurd; Escalating three: each item more extreme than the last; CV version: three skills, the third oddly specific; Callback: the absurd item returns at the end of the video
- **Payoff requirement:** Land the third item by second 3, then use, justify or escalate it so the video continues past the joke.
- **Ethics risk:** low
- **Evidence:** [O]

### HUM-005 · Tiny Problem Epic Reaction

**Structure:** `Something tiny goes wrong: [EVERYDAY SETBACK]. I react as if it were a catastrophe: [WILDLY DISPROPORTIONATE REACTION, PLAYED SINCERELY].`

Exaggeration creates incongruity between the size of the problem and the size of the reaction. The setback is familiar, so viewers recognise their own private overreactions, which makes it relatable as well as funny. The performer's sincerity sells it; the genre around them stays ordinary.

- **Example:** The last tortilla chip snaps off in the dip, and I sink to my knees in slow motion as a choir swells.
- **First frame:** Close-up of a tortilla chip snapping in a bowl of guacamole, the broken half sinking, a hand frozen in mid-air above it.
- **Modalities:** movement, visual, audio · **Mechanisms:** humor, contrast, self-relevance · **Best lengths:** under-15s, 15-30s
- **Categories:** comedy, entertainment
- **Strengths:** Relatable and physical, so it works silently; Setups come free from daily life; Performer-driven; builds a recognisable persona
- **Weaknesses:** Depends on acting commitment and comic timing; Feels try-hard if the reaction isn't sincere; Overreaction videos are common
- **Common mistakes:** An overreaction with no recognisable setback to anchor it; Breaking character and laughing; Lingering on the reaction after the joke has landed
- **Variations:** A solemn funeral for an everyday object (a lost sock, a broken mug); Victory version: a triumphant celebration for parallel parking first time; A tearful farewell monologue to an inanimate object; Breaking-news text banner announcing the tiny setback
- **Payoff requirement:** Show the setback within 1 second and the reaction by second 3, then escalate or add a twist before the end.
- **Ethics risk:** low
- **Evidence:** [O]

### HUM-006 · Deadpan Understatement

**Structure:** `Show [CHAOTIC OR DISASTROUS SCENE] while a flat, calm voice says: [UNDERSTATED LINE THAT IGNORES THE CHAOS].`

The gap between chaos on screen and a calm voice is the joke; understatement is the inverse of exaggeration. Viewers do the work of noticing what the narrator won't say, which is satisfying. It suits creators with a dry persona and works best when the disaster is plainly visible.

- **Example:** Smoke alarm beeping, black smoke rising from what used to be pancakes: 'The recipe said medium heat. I took that as a suggestion.'
- **First frame:** A hazy kitchen with a blackened frying pan on the hob, the creator facing the camera in an apron with no expression, a smoke alarm flashing on the ceiling.
- **Modalities:** spoken, visual · **Mechanisms:** humor, contrast, expectation-violation · **Best lengths:** under-15s, 15-30s
- **Categories:** comedy, entertainment, storytelling
- **Strengths:** A distinctive persona viewers return for; Cheap: the disaster provides the visual, the voice provides the joke; Doesn't depend on trends, so it ages well
- **Weaknesses:** Dry humour can be missed by viewers watching without sound; Needs a real visual disaster to understate; A monotone can feel low-energy in a fast feed
- **Common mistakes:** Cracking a smile, which breaks the deadpan; Creating a genuinely dangerous situation (a real fire) for the joke; Narration that explains the joke instead of understating it
- **Variations:** Text-only deadpan captions over chaotic footage; Pet chaos narrated as a calm 'status update'; Customer-service voice describing a DIY disaster; Understated product review of something that has clearly failed
- **Payoff requirement:** Show the chaos in frame 1 and land the first understated line by second 3, then add one or two more that escalate.
- **Ethics risk:** low
- **Evidence:** [O]

### HUM-007 · Expectation Versus Reality Split

**Structure:** `Expectation: [IDEALISED VERSION OF ACTIVITY]. Reality: [HONEST, MESSY VERSION OF THE SAME ACTIVITY], shown side by side or back to back.`

Pairing a polished ideal with a messy reality exposes the gap between aspiration and lived experience. Viewers recognise their own failed attempts, so the humour is warm rather than mocking. Nothing is hidden: the joke is the open juxtaposition, readable in a single frame without sound.

- **Example:** Expectation: a calm family picnic on a hilltop at golden hour. Reality: the same blanket in a gale, one child eating sand, a wasp in the lemonade.
- **First frame:** Split screen: on top, a sunlit picnic blanket with neatly arranged sandwiches; below, the same blanket blown into a hedge and a toddler sitting in sand clutching half a sandwich.
- **Modalities:** visual, text · **Mechanisms:** contrast, humor, self-relevance · **Best lengths:** under-15s, 15-30s
- **Categories:** comedy, entertainment, storytelling, sports, gaming
- **Strengths:** Readable in one frame and works silently; Relatable self-deprecation builds warmth; Adapts to any hobby or life stage
- **Weaknesses:** A very familiar format; the reality needs a specific, funny detail; One contrast; needs escalation to fill more than 15 seconds; Can drift into mocking other people's failures
- **Common mistakes:** A reality shot that isn't worse or funnier, just different; Using someone else's failure without their consent; Staging the reality so crudely it isn't believable
- **Variations:** Three-way: how it was advertised, how I pictured it, how it went; Schedule version: the plan for the day vs the hour-by-hour truth; Gaming version: the tutorial clip vs my first attempt; Recipe-card photo vs my plate
- **Payoff requirement:** Show both halves (or the first cut) by second 2, include at least one specific comic detail in the reality, and escalate if the video runs past 15 seconds.
- **Ethics risk:** low
- **Evidence:** [O]

### HUM-008 · Every Type Of Person

**Structure:** `Every [KIND OF PERSON] at [SPECIFIC PLACE OR SITUATION], all played by me: [TYPE 1], [TYPE 2], [TYPE 3].`

One performer plays a gallery of recognisable characters in a shared setting, and viewers spot themselves and people they know. Each character is a quick, self-contained joke, so curiosity about the next type holds attention. Tagging friends ('this is you') drives sharing.

- **Example:** Every person at a self-checkout: the one who scans like a speedrunner, the one who argues out loud with 'unexpected item in bagging area', and the one who just walks to a staffed till.
- **First frame:** The creator at a supermarket self-checkout in sunglasses and a sweatband, scanning items at a blur; caption 'THE SPEEDRUNNER'.
- **Modalities:** visual, spoken, movement, text · **Mechanisms:** humor, self-relevance, identity, specificity · **Best lengths:** 15-30s, 30-60s
- **Categories:** comedy, entertainment, sports, gaming, business
- **Strengths:** Self-recognition plus tagging drives shares; Each type is a micro-joke that resets attention; Works in any niche (gyms, offices, game lobbies)
- **Weaknesses:** Costume and character changes take editing time; Easy to fall back on lazy stereotypes; Popular settings are hard to find fresh types for
- **Common mistakes:** Types based on race, gender, disability or nationality rather than behaviour; So many types that none gets enough time; Opening with the weakest type
- **Variations:** 'Types of [PEOPLE] when [EVENT HAPPENS]'; Pet version: every kind of dog at the vet; Escalation: types ranked from normal to unhinged; Part two built from the types viewers say were missing
- **Payoff requirement:** Introduce the first type by second 2 with a sharp behavioural detail; give each type 3 to 6 seconds and put strong types first and last.
- **Ethics risk:** medium (Base types on behaviour, not on race, gender, disability, religion or nationality stereotypes that demean groups.)
- **Evidence:** [O]

### HUM-009 · Said Versus Thought Track

**Structure:** `Out loud: '[POLITE OR NORMAL LINE]'. Inner voice on screen: '[HONEST, ABSURD OR PANICKED THOUGHT]'.`

Two simultaneous channels contradict each other, usually speech and on-screen text, exposing the gap everyone feels between social politeness and private thought. That gap is a recognisable truth, so the joke is funny and relatable at once. It can run as a gag through a whole scene.

- **Example:** Out loud: 'No, honestly, I love it, it's so you!' On screen: 'WHY IS IT A JUMPER WITH MY OWN FACE ON IT.'
- **First frame:** The creator holding up a knitted jumper printed with their own face, smiling broadly, with a text box above their head reading 'INNER VOICE: WHY'.
- **Modalities:** spoken, text, visual · **Mechanisms:** humor, contrast, self-relevance · **Best lengths:** under-15s, 15-30s
- **Categories:** comedy, entertainment, storytelling, business
- **Strengths:** A relatable social truth that people want to share; The text layer works for silent viewers; Fits workplace, family and dating situations
- **Weaknesses:** Text-heavy; hard to read on small screens at speed; Common format; needs a specific, surprising inner line; Feels mean if aimed at an identifiable real person
- **Common mistakes:** Inner thoughts that are merely negative rather than funny; Text that disappears before it can be read; Many exchanges with no escalation
- **Variations:** Translation gag: 'What [GROUP] says vs what it means' (an estate-agent dictionary); Body vs brain: what my body did vs what my brain asked for; Two-frame split: the same person as outer self and inner self; Job version: what the customer hears vs what staff mean by 'let me check in the back'
- **Payoff requirement:** Show the first said-versus-thought contrast by second 3, keep the text up long enough to read, and escalate the inner voice across exchanges.
- **Ethics risk:** low
- **Evidence:** [O]

### HUM-010 · Pet Or Object Voiceover

**Structure:** `[REAL FOOTAGE OF A PET OR OBJECT] with a voiceover in its 'own voice', explaining [ITS BEHAVIOUR] as [A MISMATCHED PERSONALITY].`

Giving an animal or object an inner voice with a specific, mismatched personality (a cat as a weary lawyer, a robot vacuum as an anxious intern) turns ordinary footage into a character. The footage supplies real, unpredictable behaviour while the voice supplies the joke. Personification makes viewers invest in the character and return for it.

- **Example:** Our Labrador, caught beside a shredded cushion, in the voice of a smooth defence barrister: 'My client was not in the room at the time of the incident.'
- **First frame:** A Labrador sitting upright beside a shredded sofa cushion, foam stuffing stuck to its nose, looking guiltily away from the camera.
- **Modalities:** visual, spoken, audio · **Mechanisms:** humor, narrative-transportation, novelty · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** comedy, entertainment, fiction
- **Strengths:** Real animal behaviour supplies endless free footage; A consistent voice character builds a recurring series; Wide, all-ages appeal
- **Weaknesses:** Voice performance quality decides everything; A crowded genre, especially with pets; Jokes depend on footage that happens to catch good behaviour
- **Common mistakes:** A generic silly voice with no specific personality; Provoking or staging animal distress to get footage; Lines that don't match what the animal is doing on screen
- **Variations:** Object version: a houseplant's diary of being forgotten on the windowsill; Two-character dialogue between pets; Courtroom or interview format with the pet as the witness; Appliance version: the dishwasher's opinion of how it has been loaded
- **Payoff requirement:** Land the first in-character line by second 3, synced to a visible behaviour, and keep the persona consistent throughout.
- **Ethics risk:** low
- **Evidence:** [O]

### HUM-011 · Literal Interpretation Gag

**Structure:** `When [INSTRUCTION, IDIOM OR SIGN] says '[FAMILIAR PHRASE]' and someone takes it completely literally.`

Everyday language is full of figures of speech, and acting one out literally creates an incongruity that viewers resolve the instant they recognise the phrase. The joke rests on a familiar phrase and an unexpected but logical reading of it. It is a visual pun, so it often works silently if the phrase is on screen.

- **Example:** The recipe said 'let the dough rest', so I tucked it into a tiny bed with a blanket and a night light.
- **First frame:** A ball of bread dough tucked into a doll's bed under a folded tea towel, a small night light glowing beside it on the kitchen counter; text 'LET THE DOUGH REST'.
- **Modalities:** visual, text, spoken · **Mechanisms:** humor, expectation-violation, novelty · **Best lengths:** under-15s, 15-30s
- **Categories:** comedy, entertainment, fiction
- **Strengths:** A fast, recognisable joke anchored in shared language; The visual pun works silently; Adapts to any field's jargon (cooking, office, sport)
- **Weaknesses:** Idioms don't translate, which limits international reach; Puns divide audiences; Each gag is one beat; a video needs several or an escalation
- **Common mistakes:** Choosing a phrase the audience doesn't know; Over-explaining the pun; A literal reading that is confusing rather than clever
- **Variations:** Office jargon acted out ('let's circle back' as a lap of the meeting room); A child following a parent's instructions word for word; Sports-commentary phrases taken literally; Garden-path line: a spoken sentence that flips meaning on its last word
- **Payoff requirement:** Show the phrase and the literal reading by second 3, and deliver at least two literal gags or one that escalates.
- **Ethics risk:** low
- **Evidence:** [O]

### HUM-012 · Absurd Escalation Timeline

**Structure:** `[DATE OR DAY 1]: [SMALL, REASONABLE START]. [LATER DATE]: [ESCALATED STEP]. [LATEST DATE]: [ABSURD CURRENT STATE].`

Each time-stamped jump shows a small, reasonable step that adds up to an absurd result, so viewers stay to see how far it went. The creep mirrors how hobbies and habits really spiral, which makes it relatable. The first timestamp promises a journey and the final jump delivers the incongruity.

- **Example:** March: I bought one houseplant. June: I bought it a humidifier. October: there's a misting rota, a grow-light spreadsheet, and the plants have the best bedroom.
- **First frame:** A single small pothos in a terracotta pot on a bare windowsill; text 'MARCH: JUST ONE'.
- **Modalities:** text, visual, spoken · **Mechanisms:** humor, anticipation, contrast · **Best lengths:** 15-30s, 30-60s
- **Categories:** comedy, entertainment, storytelling, gaming, sports
- **Strengths:** Built-in progression gives viewers a reason to stay; Relatable 'how did I get here' humour; Every timestamp is a natural cut point
- **Weaknesses:** Needs footage or staging for several stages; The escalation must accelerate or it feels flat; Can read as a straight transformation video without a comic angle
- **Common mistakes:** Each step no funnier than the last; Steps that skip the logic, so it feels random rather than a creeping spiral; Too many timestamps, which slows the pace
- **Variations:** Group-chat version: a family chat thread escalating over one week; Single-day version stamped by the hour; Rewind version: open on the absurd present, then 'how it started'; Delivery boxes piling up in the hallway as the visual timeline
- **Payoff requirement:** Show the first timestamp in frame 1, include at least three escalation steps, and reach the most absurd state by around second 30.
- **Ethics risk:** low
- **Evidence:** [O]

### HUM-013 · Deliberately Terrible Tutorial

**Structure:** `How to [TASK] like a professional. Step 1: [OBVIOUSLY WRONG METHOD, DELIVERED WITH FULL CONFIDENCE].`

It parodies tutorial conventions (confident tone, step numbers, close-ups) while every step is wrong. Viewers enjoy knowing better than the presenter, and the comments fill with mock corrections. The confident packaging is what makes the incompetence funny.

- **Example:** How to wrap a present like a professional. Step 1: use the entire roll.
- **First frame:** A small box completely mummified in a whole roll of shiny wrapping paper on a table, the creator presenting it with a confident two-handed flourish; text 'PRO TIP #1'.
- **Modalities:** spoken, visual, text · **Mechanisms:** humor, expectation-violation, contrast · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** comedy, entertainment, tutorials, fiction
- **Strengths:** The tutorial format is so familiar that the parody is instant; Mock corrections in the comments drive engagement; Low production; the failure is the content
- **Weaknesses:** Viewers who miss the joke may take it as real advice; Comment corrections can turn genuinely hostile; Wears thin without escalation
- **Common mistakes:** Parodying a task where copied advice could hurt someone (electrics, food safety, medicine); Playing it so straight that it reads as a genuinely bad tutorial; No escalation from step to step
- **Variations:** 'Life hacks' that make life harder; Over-engineered tutorial: 47 steps for a slice of toast; Fake-credential parody ('as a professional sock folder of 20 years'); A tutorial going wrong in real time, narrated calmly
- **Payoff requirement:** Make the parody unmistakable by step 1 (by second 3) and escalate the wrongness; never parody safety-critical tasks in a way that could be copied.
- **Ethics risk:** medium (Wrong advice delivered confidently can be copied by people who miss the joke; avoid safety-critical topics and make the parody unmistakable.)
- **Evidence:** [O]

### HUM-014 · Overkill Solution

**Structure:** `[TINY TRIVIAL PROBLEM], so I [BUILT OR USED AN ABSURDLY POWERFUL OR ELABORATE METHOD].`

The mismatch between grand means and a trivial end is the joke, and viewers stay to see whether the absurd method actually works. It combines comedy with a demonstration payoff, so there is suspense as well as humour. Over-engineering also signals skill, which earns respect alongside the laugh.

- **Example:** My toddler won't eat peas, so I built a three-metre chain-reaction machine to deliver one pea to her spoon.
- **First frame:** A living room filled with a chain-reaction machine of dominoes, toy cars and marble runs, ending at a child's high chair with a small spoon; one green pea waits on the starting ramp.
- **Modalities:** visual, movement, spoken · **Mechanisms:** humor, contrast, novelty, anticipation · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** comedy, entertainment, technology, experiments, product-demo
- **Strengths:** Comedy plus a satisfying mechanical payoff; Showcases maker or coding skill; Highly rewatchable when the mechanism is visual
- **Weaknesses:** Time-consuming to build; Needs a funny plan for when the method fails; Some overkill (fire, power tools) creates real safety risk
- **Common mistakes:** Overkill that is merely expensive, not inventive; Hiding the tiny problem until late, so the mismatch never lands; Dangerous setups viewers might copy
- **Variations:** Industrial tool for a kitchen job (a leaf blower to dry one sock); A full spreadsheet model or app built to decide what's for dinner; Military-style briefing, with maps, for a trip to the corner shop; Gaming version: a 40-minute build to automate a two-second task
- **Payoff requirement:** State the trivial problem and show the overkill method by second 3, then show it running and the outcome, success or funny failure.
- **Ethics risk:** low
- **Evidence:** [O]

### HUM-015 · Feels Illegal But Allowed

**Structure:** `Feels [ILLEGAL, RUDE OR FORBIDDEN], is completely [ALLOWED AND HARMLESS]: [SPECIFIC SMALL ACT].`

The joke pairs a felt rule-break with harmlessness: benign violation theory proposes that things are funny when they seem wrong and safe at the same time. Viewers recognise the guilty thrill of small, permitted transgressions. Each item works as a quick shared confession.

- **Example:** Feels illegal, completely allowed: going to the cinema alone at 11 a.m. on a Tuesday and having the whole screen to yourself.
- **First frame:** A person slouched in the middle seat of an otherwise empty cinema with a huge popcorn bucket, glancing left and right as if they might be caught.
- **Modalities:** visual, text, spoken · **Mechanisms:** humor, self-relevance, expectation-violation · **Best lengths:** under-15s, 15-30s
- **Categories:** comedy, entertainment, storytelling
- **Strengths:** Relatable guilty pleasures prompt viewers to comment their own; Light, warm tone; Fits single-item or list formats
- **Weaknesses:** Some 'harmless' acts are actually rude or against the rules, which flips the reaction; A common premise; needs fresh, specific acts; Limited depth
- **Common mistakes:** Including acts that are actually illegal, unsafe or unfair to others; Generic acts with no specific detail; Acting the guilt so broadly that it loses the relatable feel
- **Variations:** Work version: things that feel like a sackable offence but are fine (leaving exactly on time); Childhood version: things that felt forbidden as a kid and are allowed now; Travel version: things that feel wrong in an airport but are allowed; Reverse: things that feel fine but are quietly rude
- **Payoff requirement:** Show the first harmless 'violation' by second 2; every act must actually be allowed and harmless.
- **Ethics risk:** low
- **Evidence:** [M] Benign violation theory: things are judged funny when they are a violation and benign at once (McGraw & Warren 2010). The structure maps directly onto it; not tested on short-form video.

## challenge

_Stakes, challenges, experiments, tests, constraints_

### CHL-001 · Real-Time Countdown Task

**Structure:** `I have [SHORT TIME] to [DIFFICULT TASK]. [VISIBLE TIMER STARTS].`

A visible running clock turns any task into a race with an uncertain finish, and viewers stay to see whether the creator beats it. The deadline creates pacing and urgency without extra editing tricks. It works best when the task is clearly hard but just possible in the time.

- **Example:** I have 15 minutes to make a three-course meal from what's in my student fridge: half a cabbage, four eggs and a jar of kimchi.
- **First frame:** A digital kitchen timer reading 15:00 in the foreground, an open, nearly empty fridge behind it holding half a cabbage, four eggs and a jar of kimchi.
- **Modalities:** visual, spoken, text, audio · **Mechanisms:** stakes, anticipation, motion-salience · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** challenges, entertainment, tutorials, gaming, sports
- **Strengths:** Universally understood stakes; The timer provides structure and pacing for free; Genuine uncertainty keeps viewers to the end
- **Weaknesses:** Real-time footage has to be cut hard, which can make the timer look fake; Too easy means no tension; too hard means no satisfying finish; A common format in cooking and gaming
- **Common mistakes:** Cuts that obviously skip time while the on-screen clock runs smoothly; A time limit that is obviously generous; Holding the result back for a separate video
- **Variations:** Speed-learning: 60 seconds to learn a phrase in Japanese; Shot-clock version: a fixed time for each step; Shrinking timer: each round gets less time; Viewer race: 'Start now and see if you finish before me'
- **Payoff requirement:** Start the timer within 2 seconds, keep the clock honest across cuts, and show the final result against the clock before the video ends.
- **Ethics risk:** medium (Editing can fake a timer; keep the clock continuous or show cut points honestly, and don't claim a real-time result that wasn't.)
- **Evidence:** [O]

### CHL-002 · Single-Resource Constraint

**Structure:** `[TASK] using only [ONE LIMITED RESOURCE SUCH AS A BUDGET, TOOL, INGREDIENT OR CONTROL].`

Taking away the normal resources forces creative solutions, and viewers stay to see how the limit is worked around. A constraint makes the result easy to judge and turns every step into a small problem to solve. Budget versions add a running total that works like a score.

- **Example:** Kitting out a first flat's kitchen with only £50, using charity shops and a pound shop.
- **First frame:** A hand fanning two £20 notes and a £10 note in front of a charity-shop window full of mismatched pans; text '£50. WHOLE KITCHEN.'.
- **Modalities:** spoken, text, visual · **Mechanisms:** novelty, stakes, specificity, anticipation · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** challenges, entertainment, tutorials, gaming, business
- **Strengths:** Clear rules make the result easy to judge; Budget versions are useful as well as entertaining; Constraints produce original solutions that stand out
- **Weaknesses:** Viewers may question whether the rule was really kept; Prices vary by country and year, so budget videos date fast; An arbitrary constraint with no point feels gimmicky
- **Common mistakes:** Quietly bending the rule (using things already owned off camera); No receipts or running total in a budget version; A constraint that makes the task trivially easy
- **Variations:** Gaming: finish a level using only the jump button; Cooking: a three-course meal from one ingredient; Single-tool DIY: build a shelf with only a handsaw; End-reveal budget: hide the total until the final shot
- **Payoff requirement:** State the constraint in the first line, show proof (receipts, running total, rule checks) throughout, and reveal the finished result and whether the rule held.
- **Ethics risk:** medium (Quietly breaking the constraint (pre-owned items, off-camera help) misleads viewers; show receipts and disclose any exceptions.)
- **Evidence:** [O]

### CHL-003 · Daily Habit Experiment

**Structure:** `I [DID ONE BEHAVIOUR] every day for [DURATION] and tracked [MEASURABLE METRIC]. Day 1: [BASELINE READING].`

A personal experiment turns a familiar behaviour change into a question with an unknown answer, and viewers stay to see the outcome as if trying it themselves. The baseline reading makes the result checkable and sets up an end measurement viewers anticipate. People considering the same habit get a preview of what it involves.

- **Example:** I walked 10,000 steps every day for 30 days and logged my resting heart rate each morning. Day 1: 68 beats per minute.
- **First frame:** A wrist with a fitness watch showing '68 BPM' held beside a paper calendar with day 1 circled in red and 29 empty squares.
- **Modalities:** visual, text, spoken · **Mechanisms:** anticipation, self-relevance, information-gap, specificity · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** experiments, challenges, motivation, sports, science
- **Strengths:** A built-in start-to-finish arc with a clear metric; Relatable to viewers weighing up the same habit; Spawns follow-ups and long-term check-ins
- **Weaknesses:** One person's result proves nothing general; Long production; the creator must actually do it; Results are often underwhelming
- **Common mistakes:** Presenting a one-person result as proof the habit works for everyone; No baseline or metric, just feelings; Changing several habits at once and crediting one
- **Variations:** Quit version: 'I gave up [HABIT] for [DURATION]'; With-and-without: two weeks doing it, two weeks not; Join-in version: 'Start with me today and we'll compare on day 30'; Six-month check-in on the same experiment
- **Payoff requirement:** Show the baseline metric in the first 3 seconds and the final measurement by the end, presented honestly as a personal result rather than a general finding.
- **Ethics risk:** medium (Personal experiments are anecdotes: don't present them as scientific proof, especially for health, diet or supplements, and report disappointing results honestly.)
- **Evidence:** [O]

### CHL-004 · Elimination Bracket Test

**Structure:** `[NUMBER] [COMPETING OPTIONS], one [OBJECTIVE TEST], eliminated one by one until [ONE IS LEFT].`

A field of contenders and a single fair test make a tournament: viewers pick a favourite and stay to see who survives. Each elimination is a mini payoff that keeps momentum. Viewers who own one of the options have a personal stake in the result.

- **Example:** Eight supermarket own-brand bin bags, one test: each filled with 5 kg of wet sand and dropped from kitchen-counter height. Weakest goes first.
- **First frame:** Eight different bin bags hanging from hooks along a garage wall, each labelled with its price, with a bucket of wet sand and a bathroom scale on the floor below.
- **Modalities:** visual, spoken, text · **Mechanisms:** anticipation, stakes, utility, self-relevance · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** challenges, experiments, reviews, product-demo, technology
- **Strengths:** Tournament structure gives a reason to watch to the end; Useful buying information; Viewers backing a contender argue in the comments
- **Weaknesses:** The test must be fair and repeatable or the results mean nothing; Brands may dispute results; Buying many products is expensive
- **Common mistakes:** Different conditions for different contenders; Not disclosing sponsorship or free products; Showing the winner on the cover image
- **Variations:** Head-to-head bracket rounds instead of one test for all; Blind-judged version; Budget versus premium bracket; Gaming: every weapon tested against the same boss
- **Payoff requirement:** Show all contenders and the test in the first 3 seconds, apply the same test to each, eliminate visibly, declare a winner with the evidence, and disclose any sponsorship.
- **Ethics risk:** medium (Product tests must be fair, consistent and disclosed; a rigged test or undisclosed sponsorship misleads buyers.)
- **Evidence:** [O]

### CHL-005 · Viral Claim Test

**Structure:** `Does [VIRAL HACK OR POPULAR CLAIM] actually work? Testing it with [CONTROL OR FAIR COMPARISON].`

Viewers have often met the claim already and aren't sure whether to believe it, so the test answers a question they already hold. The outcome is genuinely open, which makes the result the payoff. A control or side-by-side comparison shows the test is honest.

- **Example:** Does a wooden spoon laid across the pot really stop pasta boiling over? Two identical pots, same heat, only one gets a spoon.
- **First frame:** Two identical steel pots on side-by-side burners, one with a wooden spoon laid across the rim, both uncovered with the water starting to foam.
- **Modalities:** visual, spoken, text · **Mechanisms:** information-gap, anticipation, utility · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** experiments, challenges, science, tutorials, facts-trivia
- **Strengths:** Answers a question viewers already have; A visible control makes it credible; The result is shareable whichever way it goes
- **Weaknesses:** Some claims can't be tested fairly at home; A home test isn't proof; results may vary; Debunking can come across as smug
- **Common mistakes:** No control or comparison; Rerunning the test until it gives the interesting result; Testing dangerous hacks (electrical, chemical) that viewers might copy
- **Variations:** Own-hypothesis version: 'I think [PREDICTION]; let's find out'; Advertised-claim version: checking what a product's box promises; Replication: redoing a classic school-science experiment properly; Three-condition test of the same hack
- **Payoff requirement:** Show the setup and the control in the first 3 seconds, run the test fairly, and state the result plainly, including 'it partly worked' or 'inconclusive'.
- **Ethics risk:** medium (Report results honestly, including null results; don't rerun until the outcome is dramatic, and don't demonstrate dangerous hacks viewers could copy.)
- **Evidence:** [O]

### CHL-006 · Forfeit Wager

**Structure:** `If I [FAIL A SPECIFIC GOAL], I [CARRY OUT A CONCRETE FORFEIT]. [ATTEMPT BEGINS].`

A concrete forfeit makes failure costly, which raises the stakes beyond 'will they do it?'. Viewers anticipate both outcomes, and some are rooting for the forfeit. A stated penalty tends to feel weightier than an equivalent reward.

- **Example:** If I don't run this 10K in under 50 minutes, I donate £100 to my rival running club's kit fund.
- **First frame:** A runner at a start line holding up a handwritten cardboard sign reading 'SUB-50 OR £100 TO THE HARRIERS', a stopwatch in the other hand.
- **Modalities:** spoken, text, visual · **Mechanisms:** stakes, loss-aversion, anticipation · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** challenges, entertainment, sports, gaming
- **Strengths:** Clear stakes in both directions; Even failure is entertaining; Easy to escalate across a series
- **Weaknesses:** A fake or unpaid forfeit destroys trust; Dangerous or humiliating forfeits invite copycats; Money wagers can look like gambling promotion
- **Common mistakes:** Not carrying out the forfeit after failing; Unsafe forfeits (eating extreme amounts, cold exposure); A goal so easy the forfeit is never in doubt
- **Variations:** Charity forfeit: failure means a donation; Viewer-picked forfeit from a shortlist of safe options; Friend-versus-friend wager; Stacking forfeit: each failed attempt adds a penalty
- **Payoff requirement:** State the goal and the forfeit in the first 3 seconds, show the outcome, and if the goal is missed, show the forfeit actually being carried out.
- **Ethics risk:** high (Forfeits must be real, carried out and safe: no dangerous eating, exposure or self-harm forfeits viewers could copy, and nothing that promotes gambling.)
- **Evidence:** [O] Mechanism: loss aversion (Kahneman & Tversky 1979); the structure is untested.

### CHL-007 · Viewer Try-It Dare

**Structure:** `Try to [SIMPLE PHYSICAL OR MENTAL TASK] without [SPECIFIC FAILURE]. [WHY IT IS HARDER THAN IT SOUNDS].`

Inviting viewers to attempt a quick task right now turns watching into doing, and 'harder than it sounds' makes them want to prove it wrong. The outcome happens in the viewer's own body or mind, so it is as self-relevant as a hook can be. Comments fill with results and people send it to friends to try.

- **Example:** Sitting down, circle your right foot clockwise, then draw a 6 in the air with your right hand. Watch your foot try to change direction.
- **First frame:** A person on an office chair with the right foot raised mid-circle and the right index finger drawing a '6' in the air, a curved arrow graphic showing the foot's clockwise path.
- **Modalities:** spoken, movement, visual, text · **Mechanisms:** self-relevance, expectation-violation, anticipation · **Best lengths:** under-15s, 15-30s
- **Categories:** challenges, entertainment, science, facts-trivia, sports
- **Strengths:** Immediate participation from viewers; Comments and shares from people reporting their results; Can carry a real science explanation as the payoff
- **Weaknesses:** Pass-rate claims ('only 2% can do this') are almost always invented; Physical dares can be unsafe; Viewers who can't try it where they are scroll past
- **Common mistakes:** Using invented statistics such as '99% fail'; Dares that risk injury (breath-holding, balancing on furniture, swallowing things); No explanation of why it is hard
- **Variations:** Mental version: name the ink colour, not the word (the Stroop task); Perception version: stare at a dot for 20 seconds, then look at a white wall; Rhythm version: tap this pattern on the desk with both hands; Two-person version: try it with whoever is next to you
- **Payoff requirement:** Give the instruction by second 3, leave time to try it, then explain the real reason it is hard, without invented pass-rate statistics.
- **Ethics risk:** medium (Never dare viewers to do anything risky (breath-holding, swallowing substances, heights), and never invent 'only X% can do this' statistics.)
- **Evidence:** [O]

### CHL-008 · Escalate Until Failure

**Structure:** `Adding [ONE MORE UNIT] to [SETUP] each round until [IT BREAKS OR I FAIL]. Round 1: [STARTING VALUE].`

Step-by-step escalation promises a failure that is certain to come at an unknown point, so viewers watch for the exact moment it happens. Each increment is a small suspense cycle, and the counter makes progress easy to read. Viewers often post their predicted breaking point in the comments.

- **Example:** Hanging one more 1 kg weight plate on a 3D-printed shelf bracket each round until it snaps. Round 1: 1 kg.
- **First frame:** A small orange 3D-printed bracket screwed to a plank with a single 1 kg plate hanging from it, a whiteboard behind reading 'ROUND 1: 1 KG'.
- **Modalities:** visual, text, audio · **Mechanisms:** anticipation, stakes, motion-salience · **Best lengths:** 15-30s, 30-60s
- **Categories:** challenges, experiments, science, technology, entertainment
- **Strengths:** A certain climax at an uncertain time keeps viewers watching; The counter makes progress easy to follow; The failure moment is highly rewatchable
- **Weaknesses:** Slow increments drag; A gradual failure can look anticlimactic on camera; Some setups are hazardous when they fail
- **Common mistakes:** Showing every early round in full instead of speeding through them; No safety precautions around falling loads or pressures; Cutting away at the moment of failure
- **Variations:** Height version: dropping an egg in protective packaging from one metre higher each round; Gaming: one more enemy per wave until I lose; Balance version: one more item on a stack until it topples; Slow-motion replay of the failure from two angles
- **Payoff requirement:** Show the first increment by second 3, keep a visible counter, speed through early rounds, and show the failure clearly with a replay.
- **Ethics risk:** low
- **Evidence:** [O]

### CHL-009 · Head-To-Head Showdown

**Structure:** `[CHALLENGER] vs [OPPONENT]: same [TASK], same [RULES]. [WHAT THE WINNER GETS OR THE LOSER HAS TO DO].`

Direct competition under matched rules creates conflict and a binary outcome viewers can predict and argue about. Comparing two approaches side by side (parent and child, cook and machine) also teaches through contrast. The stated prize or penalty adds stakes.

- **Example:** Me vs my dad: same flat-pack bookcase, same tools, and he refuses to read the instructions. Loser does the washing-up for a month.
- **First frame:** Two identical unopened flat-pack boxes side by side on a living-room floor, a father and son kneeling behind them holding screwdrivers up like swords.
- **Modalities:** visual, spoken, text · **Mechanisms:** conflict, stakes, anticipation, contrast · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** challenges, entertainment, sports, gaming, comedy
- **Strengths:** Conflict is understood instantly; Viewers pick sides in the comments; Side-by-side footage is easy to follow
- **Weaknesses:** Needs a genuine contest; staged outcomes get spotted; Lopsided matchups kill the suspense; Needs a willing second participant
- **Common mistakes:** Rules that aren't really the same for both sides; Giving the winner away early; Filming one side much better than the other, so the comparison is unfair
- **Variations:** Human vs machine: a cook's knife against a food processor; Professional vs amateur on the same task; Generations: grandparent vs grandchild on a skill from each other's era; Split-screen race with one shared timer
- **Payoff requirement:** Introduce both sides and the rules within 3 seconds, cut between them fairly, and show the honest result and the stated consequence.
- **Ethics risk:** medium (Don't stage outcomes or pass off scripted contests as genuine; minors need guardian consent and shouldn't face humiliating penalties.)
- **Evidence:** [O]

### CHL-010 · Blind Identification Test

**Structure:** `[PARTICIPANT], blindfolded or with labels hidden, has to tell [CHEAP OPTION] from [EXPENSIVE OR EXPERT OPTION].`

Removing the labels tests whether a claimed difference is real, challenging both the participant's expertise and the viewer's own beliefs about price and quality. The viewer may know the answer while the participant doesn't, which creates dramatic irony. The reveal either confirms or overturns a common assumption.

- **Example:** A professional chef blind-tastes a £2 supermarket olive oil against a £28 single-estate bottle. She has to pick the expensive one.
- **First frame:** A chef in whites wearing a black blindfold at a steel counter, two small white bowls of olive oil and two cubes of bread in front of her, price tags turned face down.
- **Modalities:** visual, spoken, text · **Mechanisms:** anticipation, expectation-violation, stakes, information-gap · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** challenges, experiments, reviews, entertainment, product-demo
- **Strengths:** Dramatic irony when the viewer knows and the participant doesn't; Challenges assumptions about price and expertise; A clean reveal moment
- **Weaknesses:** A single trial can be luck; results are anecdotal; Hard to keep it fully blind on camera; A wrong answer can embarrass the participant
- **Common mistakes:** Visible cues (bottle shape, colour, smell of the packaging) that break the blinding; Presenting one trial as conclusive; Editing that implies a different outcome from what happened
- **Variations:** Five trials with a score out of five; Play-along version: viewers note their guess before the reveal; Expert and novice both tested blind; Listening version: two guitars played behind a screen
- **Payoff requirement:** Show the setup and the stakes by second 3, keep the test genuinely blind, reveal the answer alongside the participant's verdict, and say that one trial isn't conclusive.
- **Ethics risk:** medium (Leaked cues, selective editing or presenting one lucky guess as proof misleads viewers about products and people.)
- **Evidence:** [O]

### CHL-011 · Record Attempt

**Structure:** `My [PERSONAL OR OFFICIAL] record for [MEASURABLE FEAT] is [NUMBER]. Today I'm going for [TARGET NUMBER].`

A known benchmark plus a specific target gives viewers a clear success condition and a number to watch. Personal records add a sense of growth; official ones add prestige and scrutiny. A live counter builds tension as the attempt nears the target.

- **Example:** My best for keepy-uppies with a tennis ball is 143. Today I'm going for 200 in the back garden.
- **First frame:** A person balancing a tennis ball on one foot in a back garden, with a chalkboard propped on a chair reading 'PB: 143 · TARGET: 200'.
- **Modalities:** visual, text, spoken · **Mechanisms:** stakes, anticipation, specificity · **Best lengths:** 15-30s, 30-60s
- **Categories:** challenges, sports, gaming, entertainment
- **Strengths:** A simple, clear success condition; The counter drives tension; A natural series of attempts and progress
- **Weaknesses:** A single success can take many attempts; Videos of failed attempts only can feel flat; Official record claims invite scrutiny
- **Common mistakes:** Claiming an official or world record without confirmation from the record-keeping body; Cutting out failed attempts while implying it was the first try; A target so far above the personal best that it is plainly out of reach
- **Variations:** Attempt counter: 'Attempt 37 at beating my record'; Official attempt with an adjudicator on camera; Gaming speedrun personal-best attempt; Beating a friend's or a family member's record
- **Payoff requirement:** State the current record and the target in the first 3 seconds, keep a visible count, show whether the target is reached, and say how many attempts it took.
- **Ethics risk:** medium (Never claim an official or world record that hasn't been confirmed, and don't present a cherry-picked attempt as a first try.)
- **Evidence:** [O]

### CHL-012 · Endurance Ordeal

**Structure:** `Lasting [CONTINUOUS DURATION] [IN, WITH OR WITHOUT AN EXTREME CONDITION]. Hour 0: [STARTING STATUS].`

A continuous ordeal raises the question 'can they last?', and time stamps let viewers track both the decline and the resilience. The discomfort is felt vicariously, from safety. The appeal is strong, but so is the potential for harm, which is why visible safeguards matter.

- **Example:** 24 hours in a snow cave I dug myself, with a mountain guide checking on me every two hours. Hour 0: minus 9 and getting dark.
- **First frame:** A person kneeling at the entrance of a freshly dug snow cave at dusk, a thermometer clipped to their jacket reading -9°C, a guide in a red jacket standing in the background.
- **Modalities:** visual, spoken, text · **Mechanisms:** stakes, anticipation, novelty · **Best lengths:** 60-90s, 90-180s
- **Categories:** challenges, entertainment, documentary, sports
- **Strengths:** High stakes with a natural time-stamp structure; Strong curiosity about human limits; Suits longer formats and multi-part series
- **Weaknesses:** Real physical risk; dangerous challenges cause injuries and copycats; Platform community guidelines restrict dangerous challenges; Expensive and slow to do safely
- **Common mistakes:** No visible safety measures or expert supervision; Faking the hardship (sleeping indoors off camera); Encouraging viewers to copy the conditions
- **Variations:** Digital version: 7 days without a smartphone; Social version: 24 hours saying yes to every safe request; Last-to-leave group contest with clear safe limits; Silence version: a whole weekend without speaking
- **Payoff requirement:** Show the starting condition and time stamps throughout, show the safety measures on screen, and end with the honest outcome, including quitting early.
- **Ethics risk:** high (Dangerous endurance stunts can injure creators and inspire copycats, and platform community guidelines restrict dangerous challenges; show supervision and safety measures, and never fake hardship.)
- **Evidence:** [O]

### CHL-013 · Chance Decides Constraint

**Structure:** `A [RANDOM DEVICE] decides [KEY VARIABLE] for [TASK], and I have to go with whatever it lands on.`

Handing control to a die, wheel or card means even the creator doesn't know the outcome, which creates genuine uncertainty and a fresh mini-reveal with every roll. Watching the device land is a strong anticipation cue, and bad luck makes good reactions. It is a reusable engine for variety in series content.

- **Example:** A dice roll picks every ingredient for tonight's dinner from my list of six: 1 is anchovies, 6 is marshmallows.
- **First frame:** An oversized foam die in mid-air above a kitchen counter, with a whiteboard behind it listing six numbered ingredients from anchovies to marshmallows.
- **Modalities:** visual, movement, spoken, text · **Mechanisms:** anticipation, novelty, stakes, motion-salience · **Best lengths:** 30-60s, 60-90s
- **Categories:** challenges, entertainment, gaming, comedy
- **Strengths:** Genuine uncertainty for creator and viewer alike; Each roll is a mini-reveal that resets attention; Endlessly repeatable as a series engine
- **Weaknesses:** Viewers suspect rigged rolls; Bad rolls can make the result unwatchable or wasteful; Randomness without a meaningful task is just noise
- **Common mistakes:** Re-rolling off camera when the result is inconvenient; So many random choices that nothing builds; An options list where no outcome is interesting
- **Variations:** Spinner wheel picks a day-trip destination within a set budget; Card draw sets the exercises in a workout; Map pin: eat at whichever café is nearest to where it lands; Comments fill the options list, then the die picks
- **Payoff requirement:** Show the device and the options in the first 3 seconds, show every roll unedited, and complete the task with whatever was rolled.
- **Ethics risk:** medium (Faking randomness (re-rolls, weighted wheels) deceives viewers; show rolls in one continuous take where possible.)
- **Evidence:** [O]

### CHL-014 · Skill Deadline Sprint

**Structure:** `Day 1: I can't [SKILL] at all. I have [NUMBER] days to pass [PASS OR FAIL TEST OF THE SKILL].`

An honest beginner baseline and a pass-or-fail test at a fixed deadline create a learning arc with a clear finish line. Viewers enjoy watching skill emerge, and the deadline adds pressure an open-ended 'learning journey' lacks. People who want the same skill follow along.

- **Example:** Day 1: I can't even stand still on a skateboard. I have 14 days to land a clean ollie over this folded newspaper.
- **First frame:** A person wobbling on a skateboard on a garage driveway with arms flailing, a folded newspaper lying on the tarmac ahead; text 'DAY 1 OF 14'.
- **Modalities:** visual, text, spoken, movement · **Mechanisms:** anticipation, stakes, self-relevance, narrative-transportation · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** challenges, motivation, sports, education, gaming
- **Strengths:** A clear arc from baseline to test; Aspirational and relatable to learners; A natural series with daily or weekly updates
- **Weaknesses:** Needs real practice time; Can imply timelines that are unrealistic for typical learners; Failing at the deadline needs honest framing
- **Common mistakes:** Hiding prior experience so the progress looks faster; A vague goal ('get good at piano') with no pass-or-fail test; Implying anyone can do the same in the same time
- **Variations:** Language: 30 days to order a full meal in Japanese, judged by a native speaker; Music: 7 days to play one song cleanly start to finish; Fitness: 8 weeks to a first unassisted pull-up; Recap version: the whole sprint compressed into 60 seconds
- **Payoff requirement:** Show the honest baseline in the first 3 seconds and the final pass-or-fail test by the end, and disclose prior experience and practice hours.
- **Ethics risk:** medium (Hiding prior experience or implying the timeline is typical sets unrealistic expectations; disclose practice hours and prior skill.)
- **Evidence:** [O]

### CHL-015 · One-Shot Irreversible Attempt

**Structure:** `I get one attempt at [IRREVERSIBLE ACTION]. If I [MISS], [SPECIFIC PERMANENT CONSEQUENCE].`

Irreversibility concentrates all the suspense into one moment: there is no second take, so every second before the action carries tension. Viewers stay because the outcome will be decided once, in plain view. It works when the consequence is concrete and the action is precise (a cut, a pour, a shot).

- **Example:** One cut. If I misjudge it, this £400 walnut slab ends up too short for the table it was bought for.
- **First frame:** A track saw resting on a long walnut slab along a pencil line, the creator's hand on the trigger and a tape measure stretched along the edge.
- **Modalities:** visual, spoken, text · **Mechanisms:** stakes, anticipation, loss-aversion · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** challenges, entertainment, sports, technology
- **Strengths:** Maximum tension in a single moment; Short setup; works under 30 seconds; A satisfying release whether it succeeds or fails
- **Weaknesses:** Viewers suspect hidden retakes; Hard to repeat as a series without new stakes; The consequence may be too small to care about
- **Common mistakes:** Claiming 'one shot' while spare materials wait off camera; A long setup that drains the tension; Cutting the moment of truth so it's unclear whether it worked
- **Variations:** Sport: one free throw, one penalty or one putt that decides something; Kitchen: one flip of a full-pan omelette; Art: a single brushstroke of calligraphy on the final sheet; Haircut: one snip of a fringe
- **Payoff requirement:** Establish the single attempt and the consequence in the first 3 seconds, show the action in one continuous shot, and show the outcome clearly.
- **Ethics risk:** medium (If spares or retakes exist, 'one shot' is deceptive; only claim it when it is true.)
- **Evidence:** [O]

## audio

_Sound-led hooks: SFX, music drop, voice, ASMR, silence_

### AUD-001 · Silence Then Impact

**Structure:** `Total silence on [A STILL FRAME] for half a second → one loud, sharp sound synced to [A VISIBLE ACTION] → on-screen [CLAIM OR PREMISE] by 2 s`

The video opens in complete silence, then lands a single abrupt sound (a crack, slam, clap or impact) exactly on a visible action. An abrupt sound onset after silence is a textbook trigger of the orienting response, so attention snaps to the screen before the viewer has decided to watch, and the visual sync tells them the sound mattered. The silent beat sets a low baseline, so the hit reads as loud even after platform loudness normalisation.

- **Example:** Silence on a coconut with a cleaver held above it, then a sharp THWACK as it splits clean in one hit. Text: 'How to open a coconut in one hit. No drill, no hammer.'
- **First frame:** Tight shot of a brown coconut on a wooden board with a cleaver held motionless above it. Nothing is heard for the first half-second, then a sharp crack lands inside the first second as the blade comes down.
- **Modalities:** audio, visual, text · **Mechanisms:** audio-salience, pattern-interrupt, contrast · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** tutorials, product-demo, sports, experiments, entertainment
- **Strengths:** Works in the first second without the viewer reading or understanding anything; The silent beat gives real dynamic contrast, so the impact sounds big without clipping; Fits content that already contains a physical hit (chops, slams, kicks, breaks), so no extra footage is needed
- **Weaknesses:** Lost entirely on muted viewing: the silent still frame then looks like a frozen or broken upload; The orienting response habituates, so the same trick on every video of an account weakens fast; Feels aggressive in calm niches (sleep, wellness, ASMR audiences)
- **Common mistakes:** Holding the silence longer than about a second, so the frame reads as stalled and people scroll; Dropping in a stock 'boom' that matches no visible action, which feels like cheap bait; Letting music or room noise bleed into the silent beat and killing the contrast; Clipping or distorting the impact so it sounds broken on phone speakers
- **Variations:** Silence → whispered line → impact (three-step build); Silence over a black frame, and the impact cuts in the picture (sound brings the image); Quiet room tone instead of true silence, for a more natural feel; Impact first, then silence while the viewer takes in the aftermath
- **Payoff requirement:** The impact must start the actual content (the result of the hit, the technique, the break) and the on-screen claim must be demonstrated by the video's midpoint; the sound cannot be a decoy in front of unrelated talking.
- **Ethics risk:** low
- **Evidence:** [M] Abrupt sound onsets reliably elicit the orienting response, which habituates with repetition (Sokolov 1963). Lab evidence supports the attention capture; the effect on feed scrolling has not been tested directly.

### AUD-002 · Sound Before Source

**Structure:** `Unusual sound plays while its source stays hidden ([DISTINCTIVE SOUND]) + text teasing [WHAT MAKES IT] → source revealed in sync with the sound by 3–8 s`

The viewer hears a strange, specific sound but cannot see what is making it. People automatically try to identify sound sources, so hearing without seeing opens an information gap, and the delay between sound and source keeps them watching to confirm their guess. The sound itself is the question; no wordy setup is needed.

- **Example:** A low, rhythmic metallic thrum over a dark shot of a house at night. Text: 'This noise kept my neighbour awake for a week. It's not an animal.' Reveal at 5 s: a loose gutter bracket vibrating in the wind.
- **First frame:** A dark, out-of-focus shot of a house wall at night with only a porch light visible. In the first second a low, rhythmic metallic humming-thrum is heard with no visible source.
- **Modalities:** audio, visual, text · **Mechanisms:** audio-salience, information-gap, novelty · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** science, facts-trivia, documentary, entertainment, technology
- **Strengths:** The sound carries the mystery, so the opening needs almost no words; Guess comments ('it's a pipe', 'it's an owl') come naturally; Works across nature, machines, instruments, cooking and DIY diagnostics
- **Weaknesses:** Useless on muted viewing unless the text carries the mystery on its own; Phone speakers drop low frequencies, so bass-heavy sounds may be unrecognisable; An ordinary sound opens no gap; it has to be genuinely unusual
- **Common mistakes:** Showing the source in the cover image, thumbnail or first frame; Holding the reveal too long without adding clues, so guessing turns into frustration; Laying music over the sound and masking the detail people need to guess
- **Variations:** Guessing game: 'Comment what you think this is before the reveal'; Slowed-down or sped-up version first, then real speed with the source; Two candidate sources on screen, the sound plays, then which one it was; Diagnostic version: 'If your car makes this sound, stop driving'
- **Payoff requirement:** Show the actual source clearly with the sound synced to it within about 3–8 seconds, then add at least one explanation of why it sounds that way.
- **Ethics risk:** low
- **Evidence:** [O] Builds on information-gap theory of curiosity (Loewenstein 1994); not tested as a short-form hook.

### AUD-003 · Build And Drop Reveal

**Structure:** `Rising musical build over a shot that withholds [THE SUBJECT] for 1–3 s → the beat drop lands on the cut that reveals it`

A short build (rising pitch, accelerating snare, synth riser) creates musical anticipation, and the visual reveal lands exactly on the drop. Listeners know the build-drop grammar, so they wait for the release, and research on musical pleasure links both the anticipation and the peak to reward. The audio turns an ordinary reveal into an event.

- **Example:** A riser plays over a slow push-in on a dented garage door. On the drop the door flies up to reveal a restored 1970s motorbike under work lights. Text: '14 months. One bike.'
- **First frame:** A closed, dented garage door filmed at dusk with the camera slowly pushing in. In the first second a rising synth sweep and a quickening snare roll are heard.
- **Modalities:** audio, visual, movement · **Mechanisms:** anticipation, audio-salience, motion-salience · **Best lengths:** under-15s, 15-30s
- **Categories:** entertainment, product-demo, sports, gaming, motivation
- **Strengths:** Universal grammar: viewers recognise a build and stay for the drop; Makes simple reveals (a room, a plate, a car, an outfit) feel like an occasion; Easy to cut to any track with a clear drop
- **Weaknesses:** Commercial tracks can be muted or restricted, and business accounts may be limited to a commercial music library; A build longer than about 3 seconds pushes the hook past the point where many viewers decide; Muted viewers get only the picture, so the reveal must also work visually
- **Common mistakes:** Cutting the reveal a few frames off the drop, which feels wrong even if viewers can't say why; A huge build followed by an underwhelming reveal; Using the same overused trending drop as thousands of other videos
- **Variations:** Ticking clock or heartbeat as the build instead of music; False drop: build, a beat of silence, then the real drop; Several micro-drops, one per reveal, for a list; Build over the 'before' state, drop on the 'after'
- **Payoff requirement:** The subject revealed on the drop must be the main subject and clearly visible within the first 3 seconds; after the drop the video must explain or expand on it rather than repeat the trick.
- **Ethics risk:** low
- **Evidence:** [O] Dopamine release is linked to both anticipation and peak moments in music (Salimpoor et al. 2011); expectation theory of music (Huron 2006). The hook use itself is untested.

### AUD-004 · Trending Sound Recontext

**Structure:** `First second of a recognisable trending sound ([SOUND AND ITS SHARED MEANING]) + picture or text applying that meaning to [NEW SITUATION IN YOUR NICHE]`

A sound that viewers have heard many times carries a shared meaning (triumph, awkwardness, dread, irony). Opening on it lets them recognise the template in under a second, and the new picture adds novelty by fitting or twisting that meaning. Familiarity lowers the effort to understand; the recontext is the reward.

- **Example:** A well-known 'dramatic reveal' meme sound plays over text: 'My sourdough starter after I skipped feeding it for two weeks.' Cut to a jar that has overflowed across the counter.
- **First frame:** A glass jar of sourdough starter on a kitchen counter, slightly out of focus, with text across the top. In the first second the opening notes of a widely used meme sound are heard.
- **Modalities:** audio, visual, text · **Mechanisms:** novelty, expectation-violation, identity, audio-salience · **Best lengths:** under-15s, 15-30s
- **Categories:** comedy, entertainment, gaming, commentary, sports
- **Strengths:** Near-instant recognition for viewers who know the sound; On TikTok and Reels a used sound links the video to that sound's page, an extra discovery route; Low production cost: the audio supplies the emotional framing
- **Weaknesses:** Trend sounds fade fast, and a dated one signals stale content; Licensing: many trending songs are cleared for personal accounts only; brand accounts may be restricted and reposts can be muted; Viewers who don't know the sound miss the point, and muted viewers get nothing
- **Common mistakes:** Using a sound without matching its implied meaning, so the video feels random; Joining a trend after it has clearly peaked; Copying the exact visual everyone else uses instead of transferring it to your niche
- **Variations:** A famous melody played on an unexpected instrument (the composition's licence still applies); Sped-up or slowed version of the trending sound; Play the sound straight, then subvert it with a cut halfway; Original audio designed so others can reuse it as a sound
- **Payoff requirement:** The new situation must land the sound's meaning within its first phrase (usually 2–5 seconds); anything longer needs a second beat, because the viewer has already got the joke.
- **Ethics risk:** low (Check the sound's licence for your account type, and do not strip credit from original audio made by other creators.)
- **Evidence:** [O] Relies on familiarity and processing fluency (mere-exposure effect, Zajonc 1968) plus novelty from the new context; untested as a hook.

### AUD-005 · Close-Mic ASMR Texture

**Structure:** `Extreme close-up of [TACTILE ACTION] with close-mic, high-detail sound of it, no music and little or no text`

The microphone is a few centimetres from a crisp, soft or crunchy action (slicing, brushing, peeling, tapping) and every detail is audible. For people who experience ASMR these sounds produce a pleasant, relaxed tingling response; for others the hyper-detailed sound still reads as unusually intimate next to the music-heavy feed. The missing music is itself a contrast.

- **Example:** Close-mic sound of a knife pressing through a frozen block of honeycomb, every cell crackling like thin glass. Text: 'Slicing frozen honeycomb.'
- **First frame:** Macro shot of a blade pressing into a golden frozen honeycomb on a slate board. In the first second a crisp, glassy crackle is heard with no music.
- **Modalities:** audio, visual · **Mechanisms:** audio-salience, novelty, emotional-arousal · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** entertainment, product-demo, tutorials, experiments, reviews
- **Strengths:** Stands apart from the music-led feed because there is no track; High rewatch value among viewers who seek these sounds out; Needs no language, so it travels across regions
- **Weaknesses:** Some viewers find chewing, tapping or mouth sounds actively unpleasant (misophonia) and swipe at once; Needs a quiet room and a decent microphone; phone-mic hiss ruins it; Muted viewers see a slow close-up with little reason to stay
- **Common mistakes:** Adding music, which buries the texture; Over-boosting or compressing the audio so it hisses and pumps; Picking actions whose sound is too low or muffled to survive phone speakers
- **Variations:** Unboxing or unwrapping with close-mic sound; Restoration or deep-cleaning with close-mic scrubbing; Two textures back to back: crunchy vs soft; A single whispered line over the texture
- **Payoff requirement:** Keep the sound clean and continuous and complete the action on screen (the slice all the way through, the peel fully off); viewers stay for the whole texture, so cutting away early breaks the promise.
- **Ethics risk:** low
- **Evidence:** [O] ASMR produces reliable self-reported and physiological changes in people who experience it (Poerio et al. 2018), but not everyone does; its use as a scroll-stopping hook is untested.

### AUD-006 · Whisper Lean-In

**Structure:** `Presenter leans in close to the lens and whispers '[QUIET OPENING LINE]' → switches to a normal voice once [THE POINT] lands`

A sudden whisper in a feed full of loud voices changes the timbre and the intimacy of the voice at once. Whispering carries a cultural signal of something private or not meant for everyone, so viewers lean in to catch the words, and the close framing reinforces the feeling of being let in on something.

- **Example:** Whispering between library shelves: 'This is the only copy of a 1912 cookbook in the city, and you're not allowed to take it home.' Then at normal volume outside: 'So I read it in there. Here's the strangest recipe.'
- **First frame:** The presenter's face filling most of the frame, close to the lens, between tall library shelves. In the first second a soft, breathy whisper begins.
- **Modalities:** audio, spoken, visual · **Mechanisms:** audio-salience, contrast, information-gap · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** storytelling, history, entertainment, facts-trivia, comedy
- **Strengths:** Stands out precisely because most hooks are loud; Signals secrecy without having to say the word 'secret'; Needs no equipment beyond a decent microphone
- **Weaknesses:** Barely audible on phone speakers in noisy places, so on-screen text is essential; Becomes a gimmick if nothing about the content is actually private, quiet or surprising; Muted viewers see only a close-up face talking
- **Common mistakes:** Whispering the whole video, which tires listeners; Boosting the whisper so loud in the mix that the intimacy disappears; Whispering filler ('hey guys') instead of the hook line itself
- **Variations:** Whisper where silence is expected (museum, golf green, exam hall); Hushed commentary over a tense moment (a gaming clutch, a final putt); Slow, low-pitched narrator voice instead of a whisper; Starts whispering, gets 'caught', switches to normal voice
- **Payoff requirement:** The whispered line must point to something genuinely surprising or private, the reason for whispering should be obvious, and the promised detail must arrive within the first third of the video.
- **Ethics risk:** low
- **Evidence:** [O]

### AUD-007 · Sound-On Prompt Card

**Structure:** `Text card says turn sound on (or volume down) because [REASON] over [PICTURE HINTING AT THE SOUND] → the promised sound plays within 2–4 s`

An explicit volume instruction tells the viewer the sound is the point and sets up an expectation of an unusual noise. It is the audio hook built for muted viewers: the text carries the hook and recruits them as listeners. A 'volume down' warning works the other way, through anticipation of something very loud.

- **Example:** Text: 'SOUND ON. This is what a frozen lake sounds like when the ice shifts.' A wide shot of the lake, then eerie, laser-like 'pew' tones ring out across the ice.
- **First frame:** A wide shot of a flat, snow-dusted frozen lake under a pale sky with bold white text 'SOUND ON' in the upper third. In the first second only faint wind is heard.
- **Modalities:** text, audio, visual · **Mechanisms:** anticipation, information-gap, self-relevance · **Best lengths:** under-15s, 15-30s
- **Categories:** science, documentary, entertainment, facts-trivia, experiments
- **Strengths:** Recruits muted viewers instead of losing them; Sets a precise expectation that the sound can meet; Useful on any surface that may autoplay muted
- **Weaknesses:** Adds a reading step before the payoff; If the sound underwhelms, the instruction feels like bait; The phrase is common enough that some viewers ignore it
- **Common mistakes:** Saying 'sound on' when the audio is just a music track; Making the sound wait more than a few seconds after the instruction; Writing the instruction so small that muted viewers never read it
- **Variations:** 'Volume down' warning before something very loud (an engine, a jet, a jump scare); 'Headphones on' for stereo or binaural audio; 'Wait for the sound' with a short visible countdown; Caption that describes the sound for viewers who can't play audio (accessibility)
- **Payoff requirement:** The promised sound must play within about 2–4 seconds of the card and be genuinely unusual; captions or a text description should let deaf and muted viewers follow.
- **Ethics risk:** low
- **Evidence:** [O]

### AUD-008 · Genre Sting Cue

**Structure:** `Short library sting with a shared meaning ([RECORD SCRATCH, CASH REGISTER, LEVEL-UP CHIME OR SUSPENSE HIT]) on frame 1 + a picture of [SUBJECT] that fits or contradicts it`

Some short sounds are shared shorthand: a record scratch means 'it went wrong', a cash register means money, a game chime means success, a low sting means a reveal. Opening on one tells the viewer the genre and emotional direction in under a second without words, and contradicting the sound's meaning adds surprise. Unlike a trending sound, it doesn't depend on a meme cycle.

- **Example:** An 8-bit 'level up' chime plays as a 74-year-old woman pulls her chin over a doorway bar for the first time. Text: 'Grandma unlocked a new skill.'
- **First frame:** An older woman gripping a pull-up bar in a home doorway, chin just clearing the bar. In the first second a bright 8-bit 'level up' chime plays.
- **Modalities:** audio, visual · **Mechanisms:** audio-salience, expectation-violation, concreteness · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** sports, gaming, comedy, business, motivation, entertainment
- **Strengths:** No trend dependence, and no licensing problems when the effect comes from a properly licensed library; Communicates tone to viewers of any language; Can become a signature: the same sting opening every episode builds recognition
- **Weaknesses:** Clichéd stings (record scratch, 'dun dun dun') can feel dated or cheesy; Muted viewers miss the framing entirely; Meanings are culture-dependent; some stings don't travel
- **Common mistakes:** Stacking several stings in the first seconds until it's just noise; Choosing a sting whose meaning accidentally clashes with the content; Mixing it too quietly under music
- **Variations:** Signature series sting: the same one-second sound opens every episode; Ironic sting: a triumphant fanfare over a minor fail; Sting plus freeze-frame and a text label; Notification ping or ringtone implying an incoming message
- **Payoff requirement:** The content must deliver the genre the sting announced (a success chime needs a real success, a suspense sting needs a reveal) within the first few seconds.
- **Ethics risk:** low
- **Evidence:** [O]

### AUD-009 · Beat-Synced Cut Opening

**Structure:** `Three to eight rapid shots of [SUBJECT], each cut landing on a beat, in the first 2 s → hold on [KEY SHOT] as the premise text appears`

The first two seconds are a burst of short shots cut exactly on the beat. Every cut is a fresh visual onset, the steady beat lets viewers predict the next change, and rhythm-matched editing reads as deliberate and polished. It previews the best moments of the video before the premise is stated.

- **Example:** Eight shots on eight beats: passport stamp, train doors, a wok flaring at a street stall, temple steps, night-market lights, then a hold on a rooftop at dawn. Text: 'Seven days in Taipei on a student budget.'
- **First frame:** A close-up of a hand pressing a rubber stamp onto a passport page, the cut landing on the first kick drum within the first quarter-second.
- **Modalities:** audio, visual, movement · **Mechanisms:** motion-salience, audio-salience, anticipation · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** entertainment, sports, documentary, gaming, motivation
- **Strengths:** Energy and polish read as quality in the first second; Shows viewers what's coming, so they know the video has payoffs; Each cut renews attention with a new visual onset
- **Weaknesses:** Heavily music-dependent: licensing limits and muted viewing both hurt; Montage openers look like generic travel or sports reels unless a premise follows; Precise beat editing takes time
- **Common mistakes:** No premise after the montage, so viewers don't know why to keep watching; Cuts drifting a few frames off the beat; Spending the best shot in the montage and having nothing better later
- **Variations:** Cut rate speeds up into the hold; Beat-synced single words instead of shots; Cuts synced to natural rhythmic sounds (footsteps, chopping, dribbling) instead of music; Montage of failed attempts, then one success on the hold
- **Payoff requirement:** The text on the hold must state a clear premise by about 3 seconds, and the rest of the video must contain more than the montage previewed.
- **Ethics risk:** low
- **Evidence:** [O]

### AUD-010 · Audio Dropout Freeze

**Structure:** `Full sound bed of [MUSIC OR LIVE AUDIO] → all audio cuts to silence at [THE DECISIVE INSTANT], often with slow motion → sound crashes back with the outcome`

The video opens loud and busy, then every sound disappears at the decisive instant: the ball in the air, the knife over the cake, the rider at the top of the jump. A sudden change in an ongoing sound, including its removal, marks the moment as important, and the silence stretches it so the viewer waits for the outcome. It is the reverse of Silence Then Impact: attention is drawn by taking sound away.

- **Example:** Crowd noise and a whistle as an under-12s striker steps up for the final penalty; at the kick, total silence and slow motion as the ball curls; the roar crashes back as it clips the post. Text: 'Cup final. Last kick.'
- **First frame:** Wide shot of a youth football goal with the keeper bouncing on the line and a striker placing the ball. In the first second loud parent cheering and a referee's whistle are heard.
- **Modalities:** audio, visual, movement · **Mechanisms:** pattern-interrupt, anticipation, contrast, audio-salience · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** sports, gaming, entertainment, experiments, challenges
- **Strengths:** Turns a single moment into suspense with no extra footage; Silence stands out in a loud feed; Works with any clip that has one clear decisive instant
- **Weaknesses:** Needs the decisive moment early; slow build-ups delay the hook; Muted viewers lose the contrast, so the slow motion or freeze must carry it; Heavily used in sports edits, so it can feel familiar
- **Common mistakes:** Dropping the audio at a moment that isn't actually decisive; Holding silence so long it feels like a glitch; An anticlimactic outcome after a dramatic dropout
- **Variations:** Drop to a single heartbeat or breath instead of silence; Drop to a muffled 'underwater' filter; Freeze-frame with a text question during the silence; Repeat the dropout at a second key moment later in the video
- **Payoff requirement:** The outcome must arrive within a few seconds of the dropout and be clearly visible; if the build-up runs past about 3 seconds, open with a flash-forward of the peak instead.
- **Ethics risk:** low
- **Evidence:** [O] Inferred from orienting-response research, in which a change from an established stimulus pattern is treated as novel (Sokolov 1963); applying it to sound removal in video is a hypothesis.

### AUD-011 · Raw Location Soundscape

**Structure:** `Untreated ambient sound of [SPECIFIC PLACE], no music, under a wide or point-of-view shot of it + text naming [WHERE AND WHEN]`

Instead of music, the first second is the real sound of a place: a station departure melody, monsoon rain on a tin roof, an auctioneer at a fish market, cicadas at dusk. Distinctive real-world sound is immediately transporting and signals authenticity in a feed where many videos share the same tracks, and the specificity makes the viewer feel present.

- **Example:** A short platform departure melody and hundreds of shuffling footsteps. Text: '6:12 a.m., Shinjuku Station, Tokyo. Just listen for a second.'
- **First frame:** A point-of-view shot down a crowded train platform with commuters in dark coats walking past. In the first second a short melodic platform chime and the shuffle of many footsteps are heard.
- **Modalities:** audio, visual, text · **Mechanisms:** narrative-transportation, novelty, concreteness, audio-salience · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** documentary, entertainment, storytelling, history, science
- **Strengths:** Feels authentic and immersive; hard to fake convincingly with stock audio; Avoids music licensing entirely; Transports viewers in travel, nature and history content
- **Weaknesses:** Wind noise and clipping ruin it; needs a windscreen or a decent mic; Ambience is subtle, so on phone speakers it can sound like nothing is happening; Muted viewers lose the immersion
- **Common mistakes:** Choosing generic ambience (traffic, chatter) that could be anywhere; Laying music on top of it; No text to anchor where it is and why it matters
- **Variations:** Same place, two soundscapes: empty at dawn vs festival night; Historic site with the sounds of its era, clearly labelled as a recreation; Binaural recording with a 'headphones on' card; Workplace soundscape (a restaurant kitchen at rush, a factory line)
- **Payoff requirement:** The video must stay in that place and deliver what the location promised (the scene, the story, the facts) within the first third; keep the ambient sound under the content rather than switching to a generic track.
- **Ethics risk:** low
- **Evidence:** [O]

### AUD-012 · Two-Sound Comparison

**Structure:** `Two look-alike versions of [THING] make two sounds back to back + text says one is good and one is [FAULTY OR FAKE] → reveal which is which and why they differ`

Two short sounds play back to back from things that look identical: two mugs tapped, two bike wheels spun, two coins dropped. The viewer instinctively compares them and tries to hear the difference, which turns passive listening into an active test, and the answer is immediately useful knowledge.

- **Example:** Two identical thrift-store mugs, two taps with a spoon: one rings like a bell, one clunks. Text: 'One of these has a hidden crack. Listen.'
- **First frame:** Two identical white mugs side by side on a thrift-store shelf with a spoon raised beside the left one. In the first second a clear, bell-like ring is heard as the spoon taps it.
- **Modalities:** audio, visual, text · **Mechanisms:** utility, contrast, information-gap, audio-salience · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** tutorials, product-demo, reviews, science, technology
- **Strengths:** Delivers practical value through the ear, which is rare and memorable; Viewers rewatch to hear the difference again; Prompts comments from people trying it at home
- **Weaknesses:** Subtle differences vanish on phone speakers; only obvious contrasts work; Fails muted unless a waveform or meter shows the difference; Limited to topics where sound genuinely diagnoses something
- **Common mistakes:** Choosing two sounds that aren't clearly different on phone audio; Never labelling which sound was which; Overstating how reliable the sound test is
- **Variations:** Waveform or decibel meter on screen so muted viewers can see the difference; Three sounds, one odd one out; Expensive vs cheap version of a product (guitar strings, headphones); Diagnostic pair: a healthy machine vs a failing part
- **Payoff requirement:** Reveal which sound is which within a few seconds, explain the physical reason they differ, and say plainly how reliable the test is.
- **Ethics risk:** low
- **Evidence:** [O]

### AUD-013 · Voicemail Playback Opening

**Structure:** `Phone-quality playback of a real [VOICEMAIL, VOICE NOTE OR CALL] with an on-screen transcript, over a shot of the phone or the listener → [WHAT HAPPENED NEXT]`

The tinny, compressed sound of a voicemail or voice note signals private, unscripted communication. That texture makes viewers feel they are overhearing something real, and the message usually sets up a situation that needs resolving. The caller's tone of voice delivers emotion before any context is given.

- **Example:** A crackly voice note: 'Hi, it's the vet. The X-ray's back and, um, you'll want to call me. It's a sock. A whole sock.' Text: 'The day Biscuit ate the laundry.'
- **First frame:** A phone lying on a kitchen table with a voice-note waveform on its screen and a guilty-looking beagle out of focus behind it. In the first second a tinny, compressed voice says 'Hi, it's the vet—'.
- **Modalities:** audio, text, visual · **Mechanisms:** narrative-transportation, novelty, information-gap · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** storytelling, comedy, entertainment, documentary
- **Strengths:** Lo-fi texture reads as authentic and personal; The caller's tone carries emotion instantly; The transcript keeps it working for muted viewers
- **Weaknesses:** Needs consent from the person whose voice is used; privacy and recording laws apply; Staged voicemails are easy to spot and damage trust; Compressed audio can be hard to understand
- **Common mistakes:** Posting someone's private message without permission; Presenting a re-enactment as the real recording; No transcript, so phone-quality audio is unintelligible
- **Variations:** Answering-machine tape from decades ago for family history; A customer's voicemail to a small business (with permission); A voice memo the creator recorded years ago to their future self; A recorded support call (with consent and disclosure)
- **Payoff requirement:** Resolve the situation the message set up within the video, and make clear whether the audio is a real recording or a re-enactment.
- **Ethics risk:** medium (Use real messages only with the speaker's consent and within local call-recording laws; label re-enactments; never fake a message from a real organisation or person.)
- **Evidence:** [O]

### AUD-014 · Warning Sound Foreshadow

**Structure:** `[OBJECT UNDER STRAIN] makes its own warning sound ([CREAK, HISS, CRACKLE OR BEEP]) while clearly in shot → viewer waits → [THE EVENT THE SOUND PREDICTED]`

A sound that predicts an event (a shelf creaking under weight, a pressure valve hissing, ice cracking, a low-battery chirp) makes the viewer anticipate what comes next. Unlike Sound Before Source, the source is visible; the tension comes from knowing something is about to give and waiting to see when and how.

- **Example:** A long creak as a homemade floating shelf loaded with three cast-iron pans dips slightly. Text: 'I used plastic drywall anchors. Let's see.'
- **First frame:** A wooden floating shelf on a white wall stacked with three cast-iron pans, filmed straight on. In the first second a long, low wooden creak is heard.
- **Modalities:** audio, visual · **Mechanisms:** anticipation, stakes, audio-salience · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** experiments, tutorials, entertainment, science, challenges
- **Strengths:** Builds suspense from the real object's own sound; Stakes are clear without explanation; The moment of failure (or survival) gets rewatched
- **Weaknesses:** If nothing happens, viewers feel cheated; Dubbed-in creaks are noticeable and cost trust; Muted viewers lose the foreshadowing, so visible strain or a text cue is needed
- **Common mistakes:** Adding a fake creak to an object that isn't under stress; Leaving too long between the warning sound and the event; Cutting away at the moment of failure
- **Variations:** An appliance's beeping countdown (oven, timer, microwave); Low-battery chirp just before a device dies mid-task; A bridge or ladder creak before a load test, filmed safely; The warning sound, a cut to 'what I did wrong', then the event
- **Payoff requirement:** The predicted event must happen on camera, ideally within 5 seconds of the warning; for DIY failures, explain the cause and the correct fix.
- **Ethics risk:** low (Don't stage dangerous failures or encourage unsafe imitation (hot oil, thin ice, overloaded ladders).)
- **Evidence:** [O]

## visual

_First-frame composition, on-screen text, scale, motion, faces_

### VIS-001 · Direct-Gaze Face Lock

**Structure:** `Tight close-up of a face, eyes on the lens, already mid-expression at 0.0 s + first words on frame 1 naming [THE SUBJECT]`

Frame 1 is a face filling much of the vertical frame, looking straight down the lens with a readable expression (disbelief, urgency, amusement), already talking. Faces and direct eye contact are among the most reliable attention-capturing stimuli in visual research, and starting mid-expression removes the dead 'hi guys' beat. The expression sets the emotional tone before the words do.

- **Example:** Eyebrows up, straight into the lens, mid-sentence: '—and my grandad's medal is from a battle that isn't in a single one of my school textbooks.'
- **First frame:** A young man's face filling the top two-thirds of the frame, eyes on the lens, eyebrows raised, mouth mid-word, holding a tarnished military medal just below his chin.
- **Modalities:** visual, spoken · **Mechanisms:** visual-salience, emotional-arousal, self-relevance · **Best lengths:** 15-30s, 30-60s, 60-90s, 90-180s
- **Categories:** storytelling, commentary, education, history, motivation, news
- **Strengths:** Faces and eye contact capture and hold attention in lab research; The expression signals the tone before any words land; Needs only a phone and decent light
- **Weaknesses:** Talking heads are everywhere, so a face alone doesn't differentiate; A neutral expression or a filler first line wastes the advantage; In some niches (gaming, cooking, DIY) leading with the subject beats leading with a face
- **Common mistakes:** Starting with a breath, a smile and a greeting; Framing so wide the face is small on a phone screen; Looking at the screen preview instead of the lens, which breaks eye contact
- **Variations:** Face plus the story's key object held in frame; Face reacting to something off-screen, so the gaze pulls the viewer to it; Two faces, both to the lens; Face lit by one hard, dramatic light
- **Payoff requirement:** The first spoken line must name or tease the subject by about 1.5 seconds, and the expression must match what follows; a shocked face on a mundane topic reads as bait.
- **Ethics risk:** low
- **Evidence:** [M] Faces capture visual attention (Theeuwes & Van der Stigchel 2006; Cerf et al. 2008) and direct gaze has an attention-holding 'eye contact effect' (Senju & Johnson 2009). Lab findings; the effect in a scrolling feed is untested.

### VIS-002 · Gaze-And-Point Cue

**Structure:** `[PRESENTER IN ONE SIDE OF THE FRAME] turns, looks and points at [THE KEY OBJECT OR DETAIL ON THE OTHER SIDE] on frame 1 + [LINE NAMING WHAT IS ODD ABOUT IT]`

The presenter's eyes and finger send the viewer straight to the one thing that matters in the frame. People reflexively follow another person's gaze and pointing, so the face captures attention and then hands it over to the subject, which cuts the time needed to find the hook in a busy shot.

- **Example:** Creator in a supermarket aisle turns and points at two shelf labels: 'Look at the price per kilo on the big bag versus the small one.'
- **First frame:** A woman on the left of the frame in a supermarket aisle, head turned and finger pointing at two shelf price labels in sharp focus on the right.
- **Modalities:** visual, movement, spoken · **Mechanisms:** visual-salience, information-gap, concreteness · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** tutorials, education, business, reviews, facts-trivia, product-demo
- **Strengths:** Directs attention without any graphics; Combines the pull of a face with a concrete subject; Works in busy real-world locations
- **Weaknesses:** The target must be legible on a small phone screen; Exaggerated pointing looks staged; Overused, it reads as a stock thumbnail pose
- **Common mistakes:** Pointing at something too small or out of focus to read; Looking at the lens while pointing, which splits attention; Pointing at a spot the platform's buttons or caption cover
- **Variations:** Gaze only, no pointing, for subtler content; A hand enters from the frame edge and taps the object; Two presenters looking at the same object; Presenter on a green screen pointing at part of a background image
- **Payoff requirement:** Explain what is significant about the indicated object within 3–5 seconds, then go deeper; that object must actually be the subject of the video.
- **Ethics risk:** low
- **Evidence:** [M] Seeing another person's gaze triggers reflexive shifts of attention toward where they look (Friesen & Kingstone 1998). Lab finding; its scroll-stopping effect is untested.

### VIS-003 · Toward-Lens Looming Entry

**Structure:** `[OBJECT OR PERSON] moves fast toward the lens or into an empty frame in the first 0.5 s → stops close, filling the frame + line naming [WHAT IT IS]`

Something moves fast toward the camera or bursts into the frame in the first half-second: a plate slid toward the lens, a skateboarder rolling straight at it, a hand thrusting a gadget into shot. In visual-search studies new motion and looming objects capture attention automatically, and looming in particular reads as 'coming at me'. The movement ends on a clear, large view of the subject.

- **Example:** A chef slides a sizzling cast-iron plate of birria tacos across a steel counter until it fills the frame. Text: 'The taco I spent a year getting right.'
- **First frame:** A cast-iron plate of tacos already in motion, sliding across a steel counter toward the lens with steam trailing behind it, slightly motion-blurred.
- **Modalities:** visual, movement · **Mechanisms:** motion-salience, visual-salience, pattern-interrupt · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** product-demo, sports, tutorials, reviews, entertainment
- **Strengths:** Captures attention in the first frames with no context needed; Easy on a phone: move the object, not the camera; Makes the subject of the video obvious immediately
- **Weaknesses:** Gimmicky if every video opens the same way; Fast motion blurs in low-light phone footage; Objects very close to the lens can fall out of focus
- **Common mistakes:** Starting the motion after a still beat instead of on frame 1; Ending with the subject soft or partly hidden behind platform buttons; Showing the subject but never naming it
- **Variations:** Object tossed toward the lens and caught just in front of it; Person walks into an empty frame and stops in close-up; Fast push-in of the camera toward a still subject; Item dropped into frame from above
- **Payoff requirement:** Name the subject within a second of the motion stopping, and make the rest of the video about that object or person.
- **Ethics risk:** low
- **Evidence:** [M] Motion onset (Abrams & Christ 2003) and looming motion (Franconeri & Simons 2003) capture attention in visual-search experiments. Lab findings; untested in feeds.

### VIS-004 · Snap Zoom Punch-In

**Structure:** `Medium shot of [SUBJECT] → instant digital zoom onto [ONE DETAIL] timed to the key word → hold on the detail with a text label`

A sudden zoom onto a detail, timed to the key word, creates a jolt of motion and tells the viewer exactly where to look. The abrupt change of scale works like underlining a word, and it breaks the visual monotony of a static shot in the first second.

- **Example:** Medium shot of a used car's engine bay; on 'look at THIS bolt', a snap zoom to a wing bolt with fresh wrench marks in the paint. Text: 'How to spot a hidden crash repair.'
- **First frame:** A medium shot of an open car bonnet, engine bay visible, with a hand hovering near the bolts along the front wing a split second before the zoom.
- **Modalities:** visual, movement, spoken · **Mechanisms:** motion-salience, pattern-interrupt, specificity · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** tutorials, reviews, product-demo, education, commentary
- **Strengths:** Takes seconds in any editor; Points attention at small details precisely; Adds energy to static talking or product shots
- **Weaknesses:** Zooming into low-resolution footage looks soft; Overused, it becomes visual noise; Feels frantic in calm niches
- **Common mistakes:** Zooming on every sentence, so emphasis means nothing; Zooming onto a detail that isn't the point; Shooting at too low a resolution to zoom cleanly
- **Variations:** Zoom paired with a whoosh or impact effect; Two-step zoom: medium, close, extreme close; Snap zoom out to reveal context; Zoom synced to a highlighted word in the on-screen text
- **Payoff requirement:** Explain the zoomed detail straight after the zoom, within a couple of seconds; it should be the visual evidence for the video's main point.
- **Ethics risk:** low
- **Evidence:** [O]

### VIS-005 · Whip Pan Reveal

**Structure:** `Opening shot of [SETUP, QUESTION OR PRESENTER] → fast whip pan with motion blur → lands on [SUBJECT OR NEW LOCATION] within 1.5 s`

The camera whips sideways in a blur and lands on the subject. The blur hides any cut and the sudden motion makes the landing feel like a reveal, so a creator can pose a setup and show the answer in the same breath.

- **Example:** Holding up a note at a Lisbon market: 'Twenty euros here gets you—' whip pan to a crate piled with sardines, figs, cheese and a loaf of bread.
- **First frame:** A woman in a sunlit market aisle holding a twenty-euro note up to the lens, the camera already starting to swing to the right.
- **Modalities:** visual, movement, spoken · **Mechanisms:** motion-salience, anticipation, expectation-violation · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** entertainment, documentary, reviews, sports, comedy
- **Strengths:** Builds a setup and reveal into the first two seconds; Hides cuts between places or times; Feels dynamic without special equipment
- **Weaknesses:** Heavy motion blur can cause discomfort for some viewers if used often; Matching two separately shot whip pans takes practice; The reveal has to be impressive enough to justify the move
- **Common mistakes:** Mismatched whip speed or direction between the two halves; Landing off-centre or out of focus; A long setup before the whip
- **Variations:** Hand covers the lens, then pulls away to reveal (hand-wipe); Whip to a different city or season for travel transitions; Whip back and forth between two options; A full spin instead of a pan
- **Payoff requirement:** What the whip lands on must be the main subject, shown or explained in detail immediately; don't reveal and then cut away to unrelated talking.
- **Ethics risk:** low
- **Evidence:** [O]

### VIS-006 · Macro Pull-Back Reveal

**Structure:** `[EXTREME CLOSE-UP THAT IS HARD TO IDENTIFY] (1–2 s, optional text inviting a guess) → [PULL BACK OR CUT WIDE TO SHOW WHAT IT IS AND HOW BIG IT IS]`

Frame 1 is an ambiguous texture (a pattern, a surface, a field of colour) that the viewer can't place. The brain tries to recognise it, which opens a perceptual information gap, and the pull-back closes it with a satisfying 'oh!' when the context and scale appear.

- **Example:** Macro shot of rows of shimmering blue-green tiles. Text: 'Guess what this is before I zoom out.' Pull back: a butterfly's wing, then the whole butterfly resting on a child's finger.
- **First frame:** A macro image filling the frame with rows of overlapping iridescent blue-green scales, like roof tiles, with no recognisable outline.
- **Modalities:** visual, movement, text · **Mechanisms:** information-gap, visual-salience, expectation-violation · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** science, facts-trivia, entertainment, documentary, experiments
- **Strengths:** Ambiguity opens a strong information gap with no words; Invites guess comments; Ideal for nature, science, food texture and craft detail
- **Weaknesses:** Too abstract, and viewers don't bother guessing; Needs a macro lens or high-resolution footage; Obvious objects fall flat; the answer must surprise
- **Common mistakes:** The cover image or thumbnail shows the whole object; Pulling back too slowly; Picking a close-up that is easy to guess
- **Variations:** Reverse: start wide and punch into a hidden detail; Microscope footage pulling back to the everyday object; Aerial view of a pattern that turns out to be fields, crowds or traffic; Food texture (bread crumb, marbling) before the finished dish
- **Payoff requirement:** Reveal within 2–4 seconds, then explain something interesting about what was seen up close, such as why it looks that way.
- **Ethics risk:** low
- **Evidence:** [O]

### VIS-007 · Scale Reference Pairing

**Structure:** `[UNUSUALLY LARGE OR SMALL SUBJECT] beside a familiar reference ([HAND, COIN, PERSON OR CAR]) in frame 1 + text giving the exact [SIZE OR WEIGHT]`

Size only becomes striking when there is something familiar to compare it with. Putting an extreme object next to a known reference makes the scale readable at a glance on a small screen, and the mismatch with what viewers expect ('pumpkins aren't that big') violates a familiar pattern.

- **Example:** A lumpy orange pumpkin wider than the hatchback parked next to it at a county fair. Text: 'Grown in my back garden. It needed a forklift.'
- **First frame:** A huge orange pumpkin on fairground grass, wider than the small hatchback parked beside it, with a man standing next to it for scale.
- **Modalities:** visual, text · **Mechanisms:** expectation-violation, concreteness, contrast, visual-salience · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** facts-trivia, entertainment, science, documentary, product-demo
- **Strengths:** Makes size impressive in one glance, even small on a phone; Works fully muted; Needs no translation
- **Weaknesses:** Only works when the size is genuinely surprising; Viewers suspect forced perspective; The wide shot needed for scale can make the subject small on screen
- **Common mistakes:** Choosing a reference object viewers don't know; Bringing the reference in late, so the first frame has no scale; Using forced perspective or digital enlargement without saying so
- **Variations:** Tiny object on a fingertip; Size by stacking: 'how many bananas tall'; A person walking up to a huge object so the scale grows gradually; The same reference object across a growth timeline
- **Payoff requirement:** Explain how the extreme size came about (made, grown, found) within the video, and keep any measurements real and checkable.
- **Ethics risk:** low (Disclose forced perspective, compositing or AI enlargement.)
- **Evidence:** [O]

### VIS-008 · Vertical Tilt Reveal

**Structure:** `Frame 1 on the base or bottom detail of [TALL SUBJECT] → brisk continuous tilt or rise up the vertical frame → the top reveals [FULL HEIGHT OR SURPRISE]`

The 9:16 frame is tall, so a tilt or rise from the bottom of a subject to its top uses the shape of the format instead of fighting it. Starting low withholds the full picture and the upward move builds anticipation until the height, or the surprise at the top, appears.

- **Example:** Starts on a climber's chalky shoes on a ledge, tilts up the rock face to her hand clipping the final bolt high above. Text: 'Six months ago I couldn't do one pull-up.'
- **First frame:** A close-up of a climber's chalk-dusted shoes on a narrow rock ledge with a rope trailing below, the camera already beginning to tilt upward.
- **Modalities:** visual, movement · **Mechanisms:** anticipation, motion-salience, visual-salience · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** sports, entertainment, documentary, motivation, product-demo
- **Strengths:** Fits the vertical frame naturally; The climb of the camera builds anticipation by itself; Strong for architecture, nature, stacks, builds and outfits
- **Weaknesses:** A slow tilt loses viewers; the move must be brisk; Needs a genuinely tall or surprising subject; Handheld tilts can look shaky
- **Common mistakes:** Showing the top in the cover image; Tilting for longer than about 3 seconds; Nothing interesting at the top
- **Variations:** Drone rise from ground level to above the subject; Top-down: start at the top and drop to a surprising base; Feet-to-face outfit or costume reveal; Stacked items counted on screen as the camera rises
- **Payoff requirement:** The reveal at the top must happen within about 3 seconds and be the point of the video; then explain or celebrate what was revealed.
- **Ethics risk:** low
- **Evidence:** [O]

### VIS-009 · Isolated Colour Pop

**Structure:** `Muted or black-and-white frame where only [ONE VIVIDLY COLOURED SUBJECT] keeps its colour on frame 1 → that element drives [THE STORY]`

Everything in the frame is grey or muted except the subject, which is vivid. A single unique colour is a classic pop-out feature in visual search, so the eye lands on the subject immediately, and the stylised look stands apart from naturally graded footage in the feed.

- **Example:** A black-and-white kitchen with one glossy red chilli on the chopping board. Text: 'This one pepper ruined dinner for six people.'
- **First frame:** A fully black-and-white shot of a kitchen counter and chopping board with one glossy, vividly red chilli in the centre.
- **Modalities:** visual · **Mechanisms:** visual-salience, contrast, pattern-interrupt · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** storytelling, entertainment, documentary, history, product-demo
- **Strengths:** Focuses attention on the subject without graphics; Distinctive enough to become a recognisable creator style; Works muted and in any language
- **Weaknesses:** Needs colour grading or a controlled set; Can look dated or clichéd if overdone; The effect weakens at small cover-image sizes
- **Common mistakes:** Leaving other saturated objects in the frame; Choosing a pop colour that clashes with captions or interface colours; Popping an element that isn't central to the story
- **Variations:** Whole frame in one bold colour (an all-yellow room) to stand out in the feed; Colour gradually returns as the story progresses; One colourised element in an archive photo, disclosed as colourised; Colour marks the one wrong item in a set
- **Payoff requirement:** The coloured element must be the centre of the story, and why it matters must be clear within the first few seconds.
- **Ethics risk:** low
- **Evidence:** [M] A unique colour 'pops out' in visual search (feature-integration theory, Treisman & Gelade 1980; saliency model, Itti, Koch & Niebur 1998). Supports where the eye lands in the frame; the scroll-stopping effect is untested.

### VIS-010 · Giant Single-Word Text

**Structure:** `One [WORD OR NUMBER] fills most of frame 1 over a plain or blurred background → it shrinks away or cuts to [CONTENT THAT EXPLAINS IT]`

One enormous word or number is the whole first frame. It reads in a fraction of a second, faster than any sentence, and the missing context raises a question ('why £3.12?') that keeps the viewer watching to find out what it refers to.

- **Example:** '£3.12' fills the frame in white block type over a blurred supermarket shelf, then shrinks to a corner: 'That's what this whole dinner for four cost me. Here's how.'
- **First frame:** Huge white block text '£3.12' covering most of a vertical frame over a blurred, colourful supermarket shelf.
- **Modalities:** text, visual · **Mechanisms:** visual-salience, information-gap, specificity · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** business, tutorials, facts-trivia, education, motivation, sports
- **Strengths:** Readable in well under a second, even at cover-image size; Works muted; A precise number or word makes the topic concrete at once
- **Weaknesses:** Without a striking word or number the frame just looks empty; Large text can collide with platform buttons and captions; A static text frame gives up the motion advantage of video
- **Common mistakes:** Using a vague word ('INSANE', 'WOW') that raises no specific question; Placing text in the bottom or right-hand zones that platform controls cover; Leaving the word up so long the video feels like a slideshow
- **Variations:** Black card with one word, then a hard cut to footage; Number counting up or down to its final value; Short sentence typed out letter by letter; Word spelled with physical objects (flour, chalk, snow)
- **Payoff requirement:** Explain the word or number within about 2 seconds and make it the backbone of the video; any figure must be accurate and either sourced or clearly personal.
- **Ethics risk:** low
- **Evidence:** [O]

### VIS-011 · Interface Mockup Text

**Structure:** `Generic interface element ([SEARCH BAR, CHAT BUBBLE, NOTIFICATION OR MAP PIN]) on frame 1 showing a typed [QUESTION OR MESSAGE] → content that answers it`

The hook text appears inside a familiar piece of interface: a search bar being typed into, a chat bubble, a map pin dropping. People read interfaces automatically because they handle them all day, and a typed search query mirrors the exact question the viewer may have had, which makes it feel personally relevant.

- **Example:** A plain search bar types out 'can you eat a potato with green bits'; cut to a farmer holding a greened potato: 'Short answer: peel the green away. Here's why it turns green.'
- **First frame:** A plain white search bar centred over a blurred kitchen background, a blinking cursor, and the first words 'can you eat a pot' being typed.
- **Modalities:** text, visual · **Mechanisms:** self-relevance, information-gap, concreteness, visual-salience · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** education, tutorials, technology, facts-trivia, business, commentary
- **Strengths:** Mirrors a question viewers may actually have searched; The typing animation holds the eye as each word appears; Works muted
- **Weaknesses:** Copying a specific brand's interface can mislead and infringe trademarks; Made-up messages or notifications presented as real erode trust; A common format; generic queries feel templated
- **Common mistakes:** Recreating a real app's exact interface or logo; Showing an invented message as if a real person sent it; Typing so slowly that the hook takes four seconds or more to read
- **Variations:** Chat bubble from a 'friend' asking the question, clearly a dramatisation; Map pin dropping on a location, then a cut to footage there; Autocomplete suggestions as a list of questions to answer; Alarm or calendar screen that sets up a time-based story
- **Payoff requirement:** Answer the typed question directly within the first third of the video, and make any message shown either real or clearly labelled as a dramatisation.
- **Ethics risk:** medium (Use generic, unbranded interface designs; never fake messages, notifications, reviews or DMs from real people or companies and present them as genuine.)
- **Evidence:** [O]

### VIS-012 · Red Circle Annotation

**Structure:** `Paused frame of [REAL FOOTAGE OR PHOTO] with a hand-drawn circle or arrow around [ONE SMALL DETAIL] + text saying what is odd → zoom into the detail`

A bright circle or arrow drawn over a detail tells the viewer there is something to find. The instinct to inspect it opens an information gap that the zoom closes, and the annotation turns a single still into a small puzzle.

- **Example:** A paused frame from a ranked match with a red circle around a faint shimmer in a bush. Text: 'Look in the bush. That's why I lost.'
- **First frame:** A paused gameplay screenshot of a forest map with a bright red hand-drawn circle around a faint shimmer in a bush in the lower-left quarter of the frame.
- **Modalities:** visual, text · **Mechanisms:** visual-salience, information-gap, specificity · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** gaming, sports, history, commentary, facts-trivia, documentary
- **Strengths:** A clear 'look here' instruction that works muted; Turns one still image into a puzzle; Cheap to make from existing footage
- **Weaknesses:** Strongly associated with clickbait thumbnails, which can cost trust; Details too small for a phone screen frustrate viewers; A paused frame has no motion, so the zoom must follow fast
- **Common mistakes:** Circling something irrelevant, or nothing at all; Placing the circle where captions or buttons cover it; Holding the still too long before zooming
- **Variations:** Arrow that draws itself onto the frame; Spotlight: everything darkens except the detail; Several numbered circles for a list; Sports-replay telestration lines and arrows
- **Payoff requirement:** Zoom in and explain the circled detail within about 3 seconds; the detail must genuinely justify the attention.
- **Ethics risk:** medium (Circle only what is really there; never alter the detail, and don't imply wrongdoing from ambiguous pixels in photos of real people.)
- **Evidence:** [O]

### VIS-013 · Dual-Feed Split Screen

**Structure:** `Split frame from frame 1: top half carries [PRIMARY CONTENT], bottom half runs continuous moving footage of [CRAFT PROCESS OR GAMEPLAY]`

The frame is split: the main content sits on top while continuously moving secondary footage (frosting a cake, a marble run, gameplay) runs underneath. The constant secondary motion keeps the eye busy during slower, voice-led content, which is why the layout is often used for narrated stories.

- **Example:** Top: a creator in a hotel corridor telling the story of the worst booking of her life. Bottom: one continuous take of a cake on a turntable being smoothly frosted.
- **First frame:** A vertical frame split in two: on top, a woman talking to camera in a hotel corridor; underneath, a cake on a turntable being frosted in white buttercream.
- **Modalities:** visual, movement · **Mechanisms:** motion-salience, visual-salience, novelty · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** storytelling, gaming, entertainment, commentary, education
- **Strengths:** Keeps motion on screen during voice-led content; Can rescue slower narration; The secondary footage can be reused across many videos
- **Weaknesses:** Often read as low-effort styling, which can cost credibility; Halves the size of the main content; Frequently paired with reposted clips; platforms may limit reach for unoriginal content
- **Common mistakes:** Using other creators' footage or gameplay without permission or transformation; A bottom clip more interesting than the top, so viewers ignore the actual content; Captions sitting on the split line, hard to read
- **Variations:** Bottom half shows the process the narrator is describing, not unrelated footage; Picture-in-picture instead of a hard split; Reaction face in the bottom half; Left-right split for a side-by-side comparison
- **Payoff requirement:** The primary content must carry the value: the hook comes from the top line or story within 2 seconds, and the bottom footage supports it rather than being the reason to watch.
- **Ethics risk:** low (Use footage you own or have licensed; don't repost other people's videos as the primary half.)
- **Evidence:** [O]

### VIS-014 · Green-Screen Backdrop Commentary

**Structure:** `Creator cut out in a lower corner in front of a full-frame background image of [SCREENSHOT, PHOTO, MAP OR ARTICLE] + line reacting to [ONE PART OF IT]`

The creator stands in front of a full-screen image that is itself the subject: a photo, a satellite map, a product listing, a headline. The background does the hooking in frame 1 while the creator's face and gestures add personality and direct attention to the part that matters.

- **Example:** In front of a satellite image of a village built as a perfect ring with fields radiating outward: 'Why is this whole village built in a circle?'
- **First frame:** A satellite view of a ring-shaped village with fields fanning out around it fills the frame; the creator, cut out at chest height, stands in the lower-left corner looking up at it.
- **Modalities:** visual, spoken · **Mechanisms:** concreteness, visual-salience, information-gap · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** commentary, history, news, education, facts-trivia, technology
- **Strengths:** Fast to produce and puts the evidence on screen; The image hooks while the creator adds personality; Suits maps, documents, photos and products
- **Weaknesses:** Rough cut-out edges look cheap; Headline screenshots can be out of context or out of date; Busy backgrounds compete with captions
- **Common mistakes:** A background image too detailed to read at phone size; The creator's body covering the key part of the image; Using copyrighted photos without permission or transformation
- **Variations:** The background changes with each point; Creator points to parts of the image (combine with Gaze-And-Point Cue); Video background instead of a still; Image on top, creator underneath, in a split layout
- **Payoff requirement:** Explain what is in the image within the first few seconds and stay on its subject; when the image is a headline or claim, the commentary must check it, not only react to it.
- **Ethics risk:** medium (Background screenshots must be current and in context; show the source and date of any headline or post, and blur private individuals' details.)
- **Evidence:** [O]

### VIS-015 · Out-Of-Place Object Frame

**Structure:** `Familiar setting ([PLACE]) containing one object or person that clearly does not belong ([MISPLACED THING]) in frame 1 → the reason it is there`

The frame shows an ordinary place with one wildly wrong element: a grand piano on a beach, a rowing boat in a living room, a drum kit on a frozen lake. The scene violates expectations about what belongs where, which captures attention and raises an immediate 'why?' that only the video can answer.

- **Example:** A full drum kit standing in the middle of a frozen lake at dawn. Text: 'Testing whether drums sound different on ice.'
- **First frame:** Wide shot of a white frozen lake at dawn with one complete red drum kit in the centre and a person in a parka walking toward it.
- **Modalities:** visual · **Mechanisms:** expectation-violation, visual-salience, information-gap · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** entertainment, experiments, comedy, challenges, science
- **Strengths:** Readable at a glance, muted; Raises a strong, specific 'why?'; Memorable and easy to describe when sharing
- **Weaknesses:** Logistically demanding to set up; A weak reason makes it feel like a pointless stunt; Can tip into absurd comedy when the content is meant to be serious
- **Common mistakes:** The object is too small in frame to read as out of place; Never explaining why it's there; Damaging or littering a natural site for the shot
- **Variations:** Person in formal wear doing a messy job; Frame starts rotated or upside down and rights itself; Everyday object in an extreme place (a toaster on a summit); Digitally placed object, disclosed as an edit
- **Payoff requirement:** Give the reason for the object within the first 3–5 seconds, and make the video about that reason (an experiment, a story, a test).
- **Ethics risk:** low
- **Evidence:** [O]

### VIS-016 · Speed Ramp Impact

**Structure:** `[ACTION] at normal or fast speed → ramp down to slow motion at the decisive instant → ramp back to speed after impact, all inside the first 2 s`

The footage runs fast, then slams into slow motion at the key instant (a splash, a catch, a crack) before snapping back to speed. The change of speed is a visual pattern interrupt that marks 'this instant matters', and the slow section shows detail the eye normally misses.

- **Example:** A rider bunny-hops a kerb at full speed; slow motion as both wheels clear a puddle and water sheets out beneath; back to speed on landing. Text: 'Bunny hop on flat pedals: the one move that makes it work.'
- **First frame:** A low, side-on shot of a mountain-bike rider mid pedal stroke approaching a kerb with a puddle in front of it, already moving fast.
- **Modalities:** visual, movement · **Mechanisms:** motion-salience, pattern-interrupt, anticipation · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** sports, tutorials, entertainment, gaming, experiments
- **Strengths:** Makes a short action feel cinematic; Reveals technique too fast to see at normal speed; Pairs naturally with an impact sound
- **Weaknesses:** Needs high-frame-rate footage for smooth slow motion; Very common in sports edits; Speed changes can misrepresent difficulty or pace in skill and fitness claims
- **Common mistakes:** Ramping just before or after the key instant; Slowing low-frame-rate footage so it stutters; Ramping repeatedly with no purpose
- **Variations:** Freeze-frame at the peak with a label; Reverse ramp: slow into fast; Ramp timed to a beat drop; Ramp on a pour, splash or crack in cooking
- **Payoff requirement:** The ramped instant must be the moment the video explains or celebrates, shown clearly within 2 seconds; say when footage is sped up or slowed in any claim about skill or performance.
- **Ethics risk:** low
- **Evidence:** [O]

## social

_Community, participation, replies, series, callbacks_

### SOC-001 · Comment Reply Sticker

**Structure:** `Real viewer comment shown on screen as a reply sticker: '[COMMENT]' + first line that answers, proves or pushes back → [THE ANSWER OR DEMONSTRATION]`

The video opens with a real viewer comment, often through the platform's reply-to-comment feature, and the creator answers it. The comment frames the video as part of an ongoing conversation, signals that other people want this answer, and carries built-in tension when the comment is a doubt or a challenge.

- **Example:** Comment sticker: 'No way that knife gets through a frozen squash.' Creator, squash in hand: 'Let's find out on camera.'
- **First frame:** A white comment bubble at the top of the frame reading 'No way that knife gets through a frozen squash', above a person holding a rock-hard butternut squash and a chef's knife over a board.
- **Modalities:** text, visual, spoken · **Mechanisms:** social-proof, conflict, self-relevance · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** commentary, tutorials, reviews, product-demo, education, entertainment
- **Strengths:** Shows that real people want the answer; Built-in conflict when replying to a doubter; Endless topic source: comments become videos
- **Weaknesses:** New viewers lack the original video's context; Replying to hostile comments can amplify negativity or invite harassment; Too many reply videos make an account feel insular
- **Common mistakes:** Inventing comments nobody wrote; Showing a commenter's username while mocking them; Answering vaguely, or only after a long preamble
- **Variations:** Calm reply to a critic that proves the point; Reply to a question many people asked, with several comments shown; Reply to a request with the finished result; Resurfaced old comment: 'You asked this a year ago'
- **Payoff requirement:** Answer or demonstrate exactly what the comment asked or doubted within the first third, so the video stands on its own for viewers who never saw the original.
- **Ethics risk:** medium (Use only real comments; never invent doubters or questions. Hide usernames when a reply could invite a pile-on, and don't punch down at ordinary viewers.)
- **Evidence:** [O]

### SOC-002 · Named Group Callout

**Structure:** `'[SPECIFIC GROUP OF PEOPLE], this one is for you' + a problem or moment only that group will recognise: [SPECIFIC MOMENT]`

The opening names a specific group (left-handed guitarists, night-shift nurses, people who drive a 15-year-old car) so its members recognise themselves instantly. Self-relevant information gets processed preferentially and being singled out as a member activates identity; non-members can tell quickly it isn't for them, which keeps the audience focused.

- **Example:** 'Left-handed guitarists: you can borrow a right-handed guitar without restringing it. Here's how.'
- **First frame:** A left-handed person holding a right-handed acoustic guitar flipped upside down, looking at the lens, with text 'LEFT-HANDED GUITARISTS' across the top of the frame.
- **Modalities:** spoken, text · **Mechanisms:** self-relevance, identity, specificity · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** tutorials, education, motivation, sports, technology, business
- **Strengths:** Strongly self-relevant for the named group; Tells both the viewer and the platform who the video is for; Prompts members to share with others in the group
- **Weaknesses:** Narrow groups limit reach outside them; Broad groups ('guys', 'everyone') lose the effect; Groups defined by sensitive traits can feel stereotyping or exclusionary
- **Common mistakes:** Naming a group too vague to feel personal; A specific callout followed by generic advice; Using demographics (age, gender) when a situation or interest would be sharper
- **Variations:** Situation callout: 'If you just signed your first lease…'; Local callout: '[CITY] people, settle this'; Past-self callout: 'If you're where I was a year ago…'; Callout plus a warning specific to that group
- **Payoff requirement:** Deliver advice, a story or a moment that is specific to that group within the first third; generic content after a specific callout breaks the promise.
- **Ethics risk:** low
- **Evidence:** [O] Builds on the self-reference effect in memory (Rogers, Kuiper & Kirker 1977; meta-analysis Symons & Johnson 1997) and social identity theory (Tajfel & Turner 1979); applying them to group callouts in feeds is an inference.

### SOC-003 · Numbered Series Episode

**Structure:** `[SERIES NAME], episode or day [NUMBER] on screen + one-line recap of where things stand → this episode's new step: [NEW STEP]`

A consistent series label ('Restoring a 1962 tractor with zero experience, day 14') tells new viewers there is an ongoing story with more to watch and tells returning viewers the next instalment has arrived. Series build habit: people who watched earlier parts want to see it through, and new viewers often go back to the start.

- **Example:** Text: 'Restoring a 1962 tractor with zero experience. Day 14.' Creator: 'Last time the engine turned over. Today: brakes.'
- **First frame:** A rusted red tractor in a barn, the creator in overalls holding up a brake drum, with large text 'DAY 14' at the top of the frame.
- **Modalities:** text, spoken, visual · **Mechanisms:** anticipation, narrative-transportation, social-proof · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** storytelling, tutorials, challenges, entertainment, documentary, education
- **Strengths:** Builds returning viewers and binge-watching; Each episode suggests the next, which lowers ideation cost; The number itself shows sustained commitment
- **Weaknesses:** Later parts confuse new viewers without a recap; Viewers may skip if they feel they've missed too much; 'Part 2' bait with no Part 2 damages trust
- **Common mistakes:** No recap, so newcomers are lost; Inconsistent naming that makes the series hard to find; Promising future parts and never posting them
- **Variations:** Countdown series: 'Ten days until the marathon'; Fixed weekly slot: 'Every Friday I rebuild one viewer's budget'; Season format with a planned finale; Episode number plus a pointer to where part 1 is
- **Payoff requirement:** Each episode must deliver its own visible progress or payoff while advancing the series; link or point to earlier parts where the platform allows (playlists, linked videos, pinned comments).
- **Ethics risk:** medium (Label something 'Part 1' only if the next part is genuinely planned, and don't split a short answer across parts just to farm views.)
- **Evidence:** [O]

### SOC-004 · Previous Video Callback

**Structure:** `Inset clip from an earlier video + 'Remember [EARLIER SITUATION]?' + [UPDATE OR CONSEQUENCE] → what has happened since`

The creator returns to unfinished business from an earlier video: the plant everyone said was dead, the bet, the prediction, the dog's surgery. For returning viewers it closes a loop they remember; for new viewers the inset clip supplies context in a second and the update carries the hook. Unlike a numbered series, it follows up a one-off that the audience cared about.

- **Example:** Inset clip of a bare, leafless fig tree from three months ago. 'Remember the fig tree you all told me to bin? I didn't.' Cut to the same tree covered in leaves.
- **First frame:** A small inset video in the top corner showing a bare potted fig tree, over a full-frame shot of the creator on a patio standing beside a plant pot covered by a sheet.
- **Modalities:** spoken, visual, text · **Mechanisms:** narrative-transportation, anticipation, information-gap · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** storytelling, documentary, experiments, challenges, entertainment
- **Strengths:** Rewards loyal viewers and builds continuity; 'What happened next' updates are naturally compelling; Reuses earlier footage efficiently
- **Weaknesses:** Works best when many viewers saw the original; An update with no real change is a letdown; Too many callbacks make an account hard for newcomers to enter
- **Common mistakes:** Assuming everyone remembers the original; Burying the update after a long recap; Following up on things nobody cared about
- **Variations:** Promise kept: 'I said if this happened I'd do that. Here it is.'; Prediction check: 'Six months ago I predicted X. Was I right?'; Running-joke callback for long-time followers; Return visit to a person or place from an old video
- **Payoff requirement:** Show the update clearly within the first third and keep the video understandable without the original; link the earlier video where possible.
- **Ethics risk:** low
- **Evidence:** [O]

### SOC-005 · Viewer Vote Execution

**Structure:** `'You voted [WINNING OPTION] over [LOSING OPTION], so [I'M DOING IT]' + [SHOT OF THE COMMITMENT BEGINNING] → [HOW IT TURNED OUT]`

The creator ran a poll (in an earlier video, a story or the comments) and now carries out the winning option. Voters have a personal stake in the result, other viewers see a community that steers the content, and the public choice commits the creator, which adds stakes.

- **Example:** 'You voted bright green over grey for my kitchen cabinets. I already regret asking. Here we go.'
- **First frame:** A person holding a paint roller dripping bright green paint in front of grey kitchen cabinets, with a poll-result graphic reading 'GREEN' at the top of the frame.
- **Modalities:** spoken, text, visual · **Mechanisms:** social-proof, stakes, anticipation, identity · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** entertainment, challenges, gaming, comedy, product-demo
- **Strengths:** Gives voters a personal stake; Built-in suspense about how the choice turns out; Natural continuation from an earlier video
- **Weaknesses:** Needs an engaged audience to run meaningful polls; Low-stakes options make it dull; Viewers who didn't vote may not care
- **Common mistakes:** Faking or rigging the result; Offering two options that are both boring; Never showing the final outcome clearly
- **Variations:** Most-liked comment picks the next move; Vote on a game strategy or character build; Running votes across a series, best of three; Two recipes put to a vote, then cook the winner
- **Payoff requirement:** Show the consequence of the vote, good or bad, by the end, and reference the actual poll so voters know it was real.
- **Ethics risk:** medium (Report results honestly; don't say viewers 'chose' something decided in advance, and don't invent vote counts.)
- **Evidence:** [O]

### SOC-006 · Stitch Response Opener

**Structure:** `A few seconds of another creator's credited video stating [CLAIM OR QUESTION] → creator cuts in with an answer, test, correction or addition: [RESPONSE]`

The video opens on a short clip from another creator, through the platform's stitch or remix tool, and then the creator responds. The borrowed clip supplies a ready-made hook (a claim, a question, a cliffhanger), and the cut promises a second perspective, often with disagreement or added expertise.

- **Example:** Clip: a creator asking 'Why are plane windows always round?' Cut to a creator holding a model fuselage: 'Former aircraft mechanic. Square corners crack. Let me show you why.'
- **First frame:** A stitched clip of a young man in a parked car asking a question to camera, with the platform's credit label naming the original creator at the top of the frame.
- **Modalities:** visual, spoken · **Mechanisms:** conflict, social-proof, information-gap · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** commentary, education, facts-trivia, science, entertainment, reviews
- **Strengths:** Joins a conversation that is already happening; The original clip is an instant hook; Adds value by answering, testing or correcting
- **Weaknesses:** Depends on the other creator's content and permission settings; Easily slides into dunking or harassment; Clipping can misrepresent the original's context
- **Common mistakes:** Clipping the original so it says something it didn't mean; Using too long a section of someone else's video; Responding with nothing new
- **Variations:** Side-by-side duet reaction instead of a stitch; Stitching your own older video; Stitching a question and answering with a demonstration; Stitching a viral claim and fact-checking it with sources
- **Payoff requirement:** Deliver a substantive response within a few seconds of the clip and credit the original fairly.
- **Ethics risk:** medium (Represent the original creator's point fairly, keep the platform's attribution, and don't steer pile-ons toward small or private accounts.)
- **Evidence:** [O]

### SOC-007 · Viewer Submission Rating

**Structure:** `'You sent me your [SUBMISSIONS]. I'm rating them.' + [FIRST SUBMISSION ON SCREEN, CREDITED WITH PERMISSION] → [RATING AND SPECIFIC FEEDBACK]`

Viewers send in their own work (desk setups, sourdough crumb shots, golf swings, room layouts) and the creator reviews them one by one. Submitters watch to see if they made it, other viewers compare their own work to what's on screen, and every episode reminds the audience they can take part.

- **Example:** 'You sent me photos of your sourdough crumb. Rating them as a baker. First up, Leah: that's not an open crumb, Leah, that's a tunnel.'
- **First frame:** A full-screen photo of a sliced sourdough loaf with one huge hole through the middle, the creator's face in a small circle in the bottom corner, wincing.
- **Modalities:** visual, spoken, text · **Mechanisms:** identity, social-proof, self-relevance, anticipation · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** reviews, commentary, entertainment, education, sports, gaming
- **Strengths:** Steady supply of content from the audience; Rewards participation and builds community; Viewers learn by comparing real examples
- **Weaknesses:** Needs an audience large enough to submit; Harsh ratings can humiliate people; Repetitive if every episode runs identically
- **Common mistakes:** Featuring submissions without explicit permission; Mocking amateurs for laughs; Giving a score without saying why, which teaches nothing
- **Variations:** Fixing one submission on camera (redesign, retouch, correction); Tier list of submissions; One submission chosen for a deep dive; Ranked from worst to best
- **Payoff requirement:** Give each submission specific, useful feedback and a clear verdict; the first submission must be on screen within 2 seconds.
- **Ethics risk:** medium (Get explicit consent to feature submissions and names, keep criticism constructive, and never fabricate submissions.)
- **Evidence:** [O]

### SOC-008 · Send-To-Someone Opener

**Structure:** `'Send this to the [FRIEND, PARTNER OR HOUSEMATE] who [DOES A SPECIFIC THING]' + that behaviour shown on screen`

The hook addresses the viewer as someone who knows a person with a specific habit, which brings a real person to mind at once. Thinking of someone specific makes the video relevant through a relationship and turns it into a social token to pass along.

- **Example:** Text: 'Send this to whoever in your house loads the dishwasher like this.' Top-down shot of plates jammed face to face and a frying pan blocking the spray arm.
- **First frame:** A top-down shot of an open dishwasher with plates jammed face to face and a frying pan blocking the spray arm, text across the top: 'Send this to whoever loads it like this.'
- **Modalities:** text, visual · **Mechanisms:** self-relevance, identity, humor · **Best lengths:** under-15s, 15-30s
- **Categories:** comedy, entertainment, tutorials, education, commentary
- **Strengths:** Builds the reason to share into the opening; Highly relatable when the behaviour is specific; Works for comedy and practical tips alike
- **Weaknesses:** Explicit share requests can count as engagement bait (Facebook announced demotions for it in 2017; check each platform's current guidance); The phrase is common enough that some viewers tune it out; Can tip into mocking partners or friends
- **Common mistakes:** Naming a behaviour so common it identifies no one; Asking for shares without giving anything worth sharing; Targeting a trait that is cruel to point out
- **Variations:** Send it to your past self; Send it to the group chat that needs this plan; Send it to someone who needs to hear this (supportive); Tag-a-friend version, where the platform allows it
- **Payoff requirement:** Deliver the relatable or useful moment that makes the video worth sending (the fix, the joke) within a few seconds.
- **Ethics risk:** low
- **Evidence:** [O]

### SOC-009 · Two Camps Divide

**Structure:** `'There are two kinds of [GROUP]: [CAMP A] and [CAMP B].' + [SPLIT VISUAL OF BOTH CAMPS] → [VERDICT, TEST OR INSIGHT ABOUT EACH]`

The opening splits the audience into two recognisable camps (map people vs app people, rinse-the-rice vs don't). Viewers instantly sort themselves into one, which activates identity, and the implied rivalry invites them to defend their side in the comments.

- **Example:** 'There are two kinds of hikers: map people and app people.' Split frame: one unfolding a paper map, one holding a phone up looking for signal.
- **First frame:** A vertical split frame on a mountain trail: top half, a hiker unfolding a paper map; bottom half, a hiker holding a phone in the air searching for signal.
- **Modalities:** spoken, text, visual · **Mechanisms:** identity, conflict, self-relevance · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** comedy, commentary, entertainment, sports, gaming, education
- **Strengths:** Instant self-sorting creates identity engagement; Comments come naturally as people defend their side; Cheap to produce
- **Weaknesses:** Can produce hostile comment sections; Trivial divides feel recycled; Viewers in neither camp feel left out
- **Common mistakes:** Choosing divides based on sensitive identities (religion, politics, ethnicity); Strawmanning one camp to provoke anger; Never adding anything beyond the split itself
- **Variations:** A surprise third camp; Reveal that both camps are wrong; Test both approaches and show the results; Creator confesses which camp they're in
- **Payoff requirement:** Go beyond the split with a test, a verdict or a real insight about each camp; the division alone is not a payoff.
- **Ethics risk:** medium (Keep divides playful and about behaviours, not identities; don't manufacture outrage or caricature a group to farm angry comments.)
- **Evidence:** [O]

### SOC-010 · Show Me Yours Prompt

**Structure:** `'Show me your [OBJECT, PLACE OR STORY]. I'll go first.' + [CREATOR'S OWN EXAMPLE] → [INVITATION TO RESPOND BY DUET, STITCH OR COMMENT]`

The creator sets a simple prompt for viewers to share their own version (the oldest thing in their kitchen, their first car, their worst haircut) and goes first. Modelling the response lowers the bar to take part, and viewers instinctively compare their own example with the creator's.

- **Example:** 'Show me the oldest thing in your kitchen that still works. I'll go first: my nan's 1974 hand mixer.' Close-up of the mixer whirring.
- **First frame:** Close-up of a cream-and-chrome vintage hand mixer whirring in a glass bowl of batter, held by an older hand, with text 'Show me yours' across the top.
- **Modalities:** spoken, text, visual · **Mechanisms:** identity, self-relevance, social-proof · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** entertainment, storytelling, history, commentary, technology
- **Strengths:** Generates audience responses that extend the conversation; The creator's example gives the video standalone value; Responses supply material for follow-up videos
- **Weaknesses:** The creator's example must be interesting enough to carry the video alone; Small audiences or demanding prompts get few responses; Responses can expose private details (addresses, children's faces)
- **Common mistakes:** A prompt too broad to answer quickly; Not going first; Never acknowledging the responses
- **Variations:** Prompt that asks specifically for duets or stitches; Seasonal or date-based prompt; Photo replies in the comments where supported; Follow-up video showcasing the best responses
- **Payoff requirement:** The creator's own example must be worth watching on its own within the first few seconds, and responses should be acknowledged in the comments or a follow-up.
- **Ethics risk:** low
- **Evidence:** [O]

### SOC-011 · Crowd Identification Request

**Structure:** `'Can anyone identify this [MYSTERY OBJECT, PLANT, SONG OR PLACE]?' + clear shot showing every clue + what is already known: [KNOWN FACTS]`

The creator asks the audience to solve a real puzzle: an object found inside a wall, a bird at the feeder, a half-remembered song. Being asked for help taps the collective expertise of viewers, many of whom enjoy showing what they know, and the unsolved puzzle holds attention while people look for clues.

- **Example:** 'Found this inside the wall of my 1920s house during renovation. Can anyone tell me what it is?' A small brass device with a hand crank and a tiny glass window.
- **First frame:** A palm holding a small tarnished brass device with a hand crank and a round glass window, against exposed wooden lath and crumbling plaster.
- **Modalities:** spoken, visual, text · **Mechanisms:** information-gap, social-proof, identity · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** history, documentary, science, entertainment, facts-trivia
- **Strengths:** Comment sections fill with genuine answers and expertise; A built-in follow-up once the mystery is solved; Authentic help-seeking builds goodwill
- **Weaknesses:** The answer may never come, leaving the loop open; Easily identifiable objects make it look staged; Viewers resent fake helplessness when the creator clearly knows
- **Common mistakes:** Pretending not to know in order to bait comments; Filming the object so poorly that nobody can identify it; Never posting the solution
- **Variations:** Name a song from a hummed tune; Identify the location of an old family photo; Translate a mysterious note or inscription; Diagnose a strange noise from a car or appliance
- **Payoff requirement:** Show the object clearly with all useful clues in the first few seconds, and post a follow-up or pinned comment with the answer once it's found.
- **Ethics risk:** low (Ask only when you genuinely don't know, and credit the person who solves it.)
- **Evidence:** [O]

### SOC-012 · Do-It-With-Me Invite

**Structure:** `'[ACTIVITY] with me for [DURATION OR COUNT]. Start now.' + [CREATOR ALREADY DOING THE ACTIVITY] + [VISIBLE TIMER OR PROGRESS MARKER]`

The creator invites the viewer to do something alongside them in real time: a 60-second neck stretch, one chord practised ten times, one drawer tidied. Seeing someone else already started makes it easier to begin, and the invitation turns passive viewing into shared participation with a clear, visible end point.

- **Example:** 'Sixty-second neck stretch with me. Start now.' Creator at a desk tilting her head to one side, a countdown timer in the corner.
- **First frame:** A person at a desk facing the lens with her head tilted to one side in a stretch and a large countdown timer reading 60 in the top corner.
- **Modalities:** spoken, visual, text · **Mechanisms:** self-relevance, utility, identity · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** motivation, tutorials, sports, education, entertainment
- **Strengths:** Immediate, practical participation; Repeatable daily format that builds a habit; Real-time pacing makes the length feel purposeful
- **Weaknesses:** Many viewers watch without joining in; Long real-time sessions don't fit short-form lengths; Generic activities offer little novelty
- **Common mistakes:** An intro before the activity starts; No timer, so viewers don't know the commitment; Picking an activity too long for the format
- **Variations:** Streak series: 'Day 12 of stretching with me'; Cook-along for one step in real time; Short study-with-me focus sprint; Play-along for musicians: one chord, ten times, with me
- **Payoff requirement:** Finish the activity on screen within the stated time and end on a clear completion moment ('done', a before/after of the drawer).
- **Ethics risk:** low
- **Evidence:** [O] 'Body doubling' (working alongside someone to start a task) is a practitioner and community concept with little formal research; treat as opinion.

### SOC-013 · Community Correction Update

**Structure:** `'A lot of you corrected me about [CLAIM FROM AN EARLIER VIDEO], and you were right.' + [WHAT I GOT WRONG] → [THE CORRECT VERSION AND HOW I CHECKED IT]`

The creator publicly acknowledges that viewers caught a mistake and walks through the fix. Admitting error is unusual in a feed full of certainty, it validates the commenters' expertise, and it signals honesty, which builds trust with the existing community.

- **Example:** 'Loads of you told me I wired that light switch wrong in last week's video. You were right, and here's why it matters for safety.' Close-up of the switch with its cover off.
- **First frame:** Close-up of a wall light switch with the faceplate removed and two wires visible, the creator's finger pointing at one terminal, with text 'YOU WERE RIGHT' at the top.
- **Modalities:** spoken, text, visual · **Mechanisms:** expectation-violation, social-proof, identity · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** tutorials, education, commentary, science, technology
- **Strengths:** Builds trust and credibility; Rewards the community's expertise and keeps experts engaged; Corrects misinformation that may have spread
- **Weaknesses:** Advertises a mistake to new viewers, who may discount the account; Can't be repeated often without eroding authority; Only worth it if the original reached enough people
- **Common mistakes:** Burying the correction under excuses; Performing corrections of trivial nitpicks as theatre; Leaving the original video unlabelled
- **Variations:** 'I tested what you told me in the comments, and…'; Correction delivered with an expert commenter, with their permission; Pinned correction on the original plus the update video; Rating the corrections viewers sent, best to worst
- **Payoff requirement:** State the correct information clearly within the first third, show how it was verified, and label the original video with the correction.
- **Ethics risk:** low
- **Evidence:** [O]

## authority

_Credibility, insider access, expertise, news, receipts_

### AUT-001 · Credential-First Advice

**Structure:** `'I'm a [VERIFIABLE ROLE] with [EXPERIENCE], and [SPECIFIC ADVICE OR WARNING].' + text label showing the credential`

Leading with a credential gives viewers a reason to trust the advice before they've judged it. Source credibility is one of the most studied factors in persuasion, and a specific, relevant credential signals this isn't just another opinion. Specificity matters: 'ER nurse' says more than 'healthcare worker'.

- **Example:** 'I've been a commercial pilot for 12 years, and this is the row I book when I fly with my own kids.'
- **First frame:** A woman in a white pilot's shirt with epaulettes sitting at an airport gate, looking at the lens, with text 'Commercial pilot, 12 years' at the top of the frame.
- **Modalities:** spoken, text · **Mechanisms:** authority, specificity, utility · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** education, tutorials, commentary, business, science, news
- **Strengths:** A fast trust signal that also tells the viewer what the video is about; Differentiates advice in crowded topics; Works as speech or as a text label
- **Weaknesses:** Credentials viewers can't check invite scepticism and are easy to fake; A credential followed by thin content feels like posturing; Some viewers react against perceived condescension
- **Common mistakes:** Claiming or inflating credentials; A credential irrelevant to the topic (a dentist giving investment tips); Spending seconds on a résumé instead of getting to the advice
- **Variations:** Experience count instead of a title: 'I've repaired over [NUMBER] [ITEMS]'; Credential plus a recent case: 'As a vet, here's what came into the clinic this week'; Credential shown by the setting rather than stated (see Workplace Uniform Signal); Two credentials in tension: 'I'm a chef and a dietitian'
- **Payoff requirement:** Deliver advice that reflects the credential's real expertise within the first few seconds, keep it accurate, and state its limits where relevant (e.g. general information, not advice for your specific case).
- **Ethics risk:** high (State only credentials you hold and can verify, stay within your field, and disclose conflicts of interest (sponsors, employers). Health, legal and financial advice needs particular care.)
- **Evidence:** [M] Source credibility increases persuasion (Hovland & Weiss 1951; review by Pornpitakpan 2004) and authority is a core influence principle (Cialdini 1984). Supports trust and persuasion, not attention capture; untested as a scroll-stopper.

### AUT-002 · Insider Backstage Reveal

**Structure:** `'I spent [TIME] working [ROLE] inside [INDUSTRY OR WORKPLACE]. Here's [WHAT CUSTOMERS NEVER SEE].' → [ONE SPECIFIC INSIDER DETAIL]`

The creator speaks from inside a workplace rather than as a formal expert: a former hotel night manager, a supermarket stocker, a game tester. Insider knowledge combines authority with exclusivity, giving viewers access to how something works behind the counter, which feels scarce and useful.

- **Example:** 'I did five years on a cruise ship's night crew. Here's what happens to the buffet at 2 a.m.'
- **First frame:** A man in a plain navy work polo at the rail of a ship's deck at night, the lit superstructure behind him, with text 'Ex-cruise night crew' at the top of the frame.
- **Modalities:** spoken, text, visual · **Mechanisms:** authority, information-gap, novelty · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** business, documentary, storytelling, commentary, entertainment
- **Strengths:** Combines curiosity with credibility; Workplace specifics are hard to find anywhere else; Personal and story-rich
- **Weaknesses:** May breach employment or confidentiality agreements; Unverifiable insider claims can spread misinformation; One workplace is easily sensationalised into a whole industry
- **Common mistakes:** Generalising one employer's practices to an entire industry; Revealing confidential or personally identifying information; Exaggerating to keep the 'secret' feeling alive
- **Variations:** Former employee ranks customer habits; A day in a role most people never see; Insider explains a staff code or sign (where it's not confidential); What customers assume vs what actually happens
- **Payoff requirement:** Reveal the specific insider detail within the first third and frame it honestly (one workplace, not the whole industry); vague 'secrets' that never arrive break the promise.
- **Ethics risk:** high (Respect confidentiality agreements and privacy, say how far the experience generalises, and don't present one workplace's practices as industry-wide fact.)
- **Evidence:** [O]

### AUT-003 · Restricted Access Shot

**Structure:** `Frame 1 is already inside a place most people can't enter ([RESTRICTED PLACE]) + line saying how access was granted → close look at [THE RAREST DETAIL]`

Frame 1 is already inside somewhere off-limits: a museum storage basement, a stadium tunnel before kick-off, an air-traffic control tower. The image itself proves access and scarcity, which creates curiosity, and saying how access was granted adds credibility. Here the picture, not a spoken credential, carries the authority.

- **Example:** Text: 'The museum let me into the storage rooms the public never sees.' A curator slides open a drawer of pinned beetles.
- **First frame:** A long, dim corridor of floor-to-ceiling metal cabinets with one drawer pulled open to show rows of pinned beetles under glass, a staff lanyard visible at the bottom of the frame.
- **Modalities:** visual, text, spoken · **Mechanisms:** novelty, authority, visual-salience · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** documentary, history, science, sports, education, entertainment
- **Strengths:** Visual proof of access convinces instantly; Images rarely seen in the feed; Builds relationships with institutions for future videos
- **Weaknesses:** Needs permission and logistics; Filming restrictions may limit what can be shown; Can feel like PR when the tour is arranged by the institution
- **Common mistakes:** Not disclosing sponsored or institution-arranged access; Implying trespass is fine (urban exploration without permission); Spending the rare access on generic shots instead of the specific detail
- **Variations:** Before-opening access: 'The stadium at 5 a.m.'; The off-limits part of a familiar place (behind a theme-park ride); Archive access: handling a historical document with gloves; A staff guide showing the space
- **Payoff requirement:** Show the promised rare detail within a few seconds and explain why the space is restricted and what it's for; disclose any partnership.
- **Ethics risk:** medium (Film only with permission, disclose partnerships or arranged access, never present trespassing as acceptable, and never fake a 'restricted' location.)
- **Evidence:** [O]

### AUT-004 · Breaking News Brief

**Structure:** `'[VERIFIED EVENT] just [HAPPENED OR WAS ANNOUNCED]. Here's what it means for [SPECIFIC AUDIENCE].' + [SOURCE AND TIMESTAMP ON SCREEN]`

Timeliness makes information valuable: viewers want to know what changed today and whether it affects them. Pairing a fresh, verified event with 'what it means for you' adds self-relevance, and an on-screen source and time signal that the checking has been done.

- **Example:** 'Tonight's patch notes just dropped, and two maps are leaving ranked. Here's what that means for your rank this season.' Text: 'Source: developer patch notes, 20 Dec, 18:00.'
- **First frame:** A creator at a gaming desk holding up a phone showing the developer's patch-notes page, with on-screen text 'Source: developer patch notes, 20 Dec, 18:00' under a 'JUST ANNOUNCED' label.
- **Modalities:** spoken, text, visual · **Mechanisms:** novelty, self-relevance, utility, authority · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** news, gaming, technology, business, sports, commentary
- **Strengths:** Clear reason to watch now; Practical relevance when the implication is spelled out; Being early and accurate builds a reputation as a go-to source
- **Weaknesses:** Short shelf life: the video dates fast; Pressure to be first causes errors; Facts may change after posting
- **Common mistakes:** Posting rumours as breaking news; No source or timestamp; Not correcting or updating when facts change
- **Variations:** 'Developing' label separating confirmed from unconfirmed; Rule or policy change explained for one audience; Sports result or transfer with its knock-on effects; Price or release-date announcement
- **Payoff requirement:** State the verified facts and the practical implication within the first 10 seconds, separate confirmed from unconfirmed, and pin or post corrections when facts change.
- **Ethics risk:** high (Verify with a primary source or several reliable ones before posting, label what is unconfirmed, never fabricate 'breaking' events or use alarm to drive views, and correct publicly if wrong.)
- **Evidence:** [O]

### AUT-005 · Fine Print Receipt

**Structure:** `[PRIMARY DOCUMENT ON SCREEN, E.G. CONTRACT, TERMS, WARRANTY, POLICY, BILL] + [HIGHLIGHT ON ONE LINE] + 'This is [DOCUMENT]. Read [CLAUSE].' → [WHAT IT MEANS AND WHAT TO DO]`

The creator shows the actual document and highlights the one clause that matters. A document on screen works as evidence ('receipts'), which persuades more than an assertion, and the highlighted line raises a concrete question about its meaning and consequences.

- **Example:** 'This is the warranty card that came with my blender. Third paragraph: void if used to crush ice. The box has ice cubes on the front.'
- **First frame:** A creased warranty card on a kitchen counter beside a blender box printed with ice cubes, one sentence on the card highlighted in bright yellow.
- **Modalities:** visual, text, spoken · **Mechanisms:** concreteness, authority, information-gap, loss-aversion · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** business, commentary, news, reviews, education, product-demo
- **Strengths:** Evidence on screen is persuasive and checkable; One concrete clause is memorable; Real consumer-protection value
- **Weaknesses:** Cropping can strip the context that changes a clause's meaning; Legal language is easy to misread; Wrong claims about a company carry legal risk
- **Common mistakes:** Highlighting a clause without its surrounding exceptions; Misinterpreting legal terms; Leaving personal details (account numbers, addresses) visible
- **Variations:** Marketing claim vs fine print, side by side; Old vs new version of the same terms; An itemised bill with the hidden fee highlighted; A public record or official document explained
- **Payoff requirement:** Explain accurately what the clause means and what viewers can do about it, showing enough context that the reading is fair.
- **Ethics risk:** high (Show the clause in context, don't crop selectively or misread, redact personal data, and check interpretations (ideally with a qualified person) before accusing a company.)
- **Evidence:** [O]

### AUT-006 · Single Chart Lead

**Structure:** `[ONE CLEAN FULL-FRAME CHART WITH A STRIKING SHAPE, E.G. SPIKE, CLIFF, CROSSOVER] + 'This is [WHAT IS MEASURED] since [START]. Look at [POINT].' → [WHAT CAUSED IT]`

A single chart with a dramatic shape (a sudden spike, a cliff, two lines crossing) shows a pattern in one glance and raises the question of what caused it. Data framing signals rigour, and the visible anomaly is a concrete information gap.

- **Example:** 'This is how many hours my watch says I slept every night this year. Look at March.' A deep dip in the line. 'That's the month we got the puppy.'
- **First frame:** A full-frame line chart, flat across most months with a sharp dip in March, the March point circled and the vertical axis labelled 'hours slept'.
- **Modalities:** visual, text, spoken · **Mechanisms:** information-gap, authority, visual-salience, concreteness · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** education, business, science, news, sports, technology
- **Strengths:** Shows a pattern instantly; Signals evidence and rigour; An anomaly creates natural curiosity
- **Weaknesses:** Cluttered charts are unreadable on a phone; Truncated axes and cherry-picked ranges mislead easily; Data can feel dry without a story attached
- **Common mistakes:** Too many lines or labels for a phone screen; Unlabelled or truncated axes; No source for the data
- **Variations:** Animated line drawing itself up to the anomaly; Two lines crossing: 'the year X overtook Y'; Personal data: own spending, steps, sleep; Map heat chart instead of a line
- **Payoff requirement:** Explain the anomaly with evidence within the video, show axes and source, and avoid implying causation the data can't support.
- **Ethics risk:** medium (Label axes, show the source and date range, avoid axis tricks that exaggerate change, and don't claim causation from correlation.)
- **Evidence:** [O]

### AUT-007 · Expert Rates Format

**Structure:** `'[EXPERT ROLE] rates [SET OF ITEMS, CLIPS OR CLAIMS]' + first item on screen with an immediate verdict and one reason`

An expert works through a set of items (cheap padlocks, film sword fights, viral cleaning hacks) and gives a verdict on each. The format pairs authority with a list, so every item is a small payoff, and viewers enjoy checking their own judgement against an expert's.

- **Example:** 'Locksmith rates the five cheapest padlocks I could buy online. Number one: open in eight seconds.'
- **First frame:** A locksmith at a workbench holding a cheap brass padlock in one hand and a pick in the other, five padlocks lined up in front of him, '#1' in the corner of the frame.
- **Modalities:** visual, spoken, text · **Mechanisms:** authority, anticipation, contrast · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** reviews, commentary, education, entertainment, product-demo, sports
- **Strengths:** Credibility plus a list that paces itself; Every item is a mini payoff; Works in any field with a clear expert
- **Weaknesses:** Rating other people's clips raises copyright and fairness issues; Verdicts without reasons feel arbitrary; Only works if the expertise is real
- **Common mistakes:** Using third-party clips with no transformative commentary; Rating things outside the expert's competence; A slow first item
- **Variations:** The same question put to several experts, answers compared; Expert reacts to how films or games depict their job; Viral tips ranked worst to best by an expert; Blind test by the expert
- **Payoff requirement:** Give every item a clear verdict with a specific reason; the first verdict lands within a few seconds and the best or worst is revealed by the end.
- **Ethics risk:** medium (Credentials must be real and relevant; disclose sponsorship of any rated product; use third-party clips only with permission or genuinely transformative commentary.)
- **Evidence:** [O]

### AUT-008 · Expert Pratfall Admission

**Structure:** `'I've been a [EXPERT ROLE] for [TIME], and I was [DOING A BASIC THING] wrong until [MOMENT].' → [WHAT CHANGED AND THE RIGHT WAY]`

An established expert admits a basic, relatable mistake. A small blunder can make a competent person more likeable (the pratfall effect), the honesty makes the advice feel trustworthy, and the gap between expertise and a beginner's error is surprising.

- **Example:** 'I've been a professional baker for nine years and I was measuring flour wrong until last month.' A measuring cup scooped straight into the flour bag.
- **First frame:** A baker in an apron scooping a metal measuring cup straight into a paper flour bag, a puff of flour in the air, with text 'Baker, 9 years' at the top of the frame.
- **Modalities:** spoken, visual, text · **Mechanisms:** authority, expectation-violation, identity · **Best lengths:** 15-30s, 30-60s
- **Categories:** tutorials, education, motivation, commentary, sports
- **Strengths:** Humanises experts and builds trust; Surprise makes the advice stick; Viewers likely make the same mistake
- **Weaknesses:** Depends on established competence; for an unknown creator it can lower credibility; Staged humility is easy to spot; 'I was doing it wrong' is a worn phrase
- **Common mistakes:** Inventing a mistake for engagement; A mistake too obscure for viewers to share; Long backstory before the fix
- **Variations:** 'My students taught me this'; Expert compares the old method with the new one; Expert tries a viewer's method and admits it's better; Early-career mistake with real consequences
- **Payoff requirement:** Show the correct method and why it matters within the first half, and be truthful about the original mistake.
- **Ethics risk:** medium (The mistake must be real; staged humility misleads viewers about the expert and the advice.)
- **Evidence:** [O] Pratfall effect (Aronson, Willerman & Floyd 1966): a blunder increased liking for a highly competent person; later work shows it depends on perceived competence and context (contested).

### AUT-009 · Trend Context Explainer

**Structure:** `'You've seen [VIRAL TREND OR TOPIC] everywhere this week. Here's [CONTEXT FROM RELEVANT EXPERTISE].' + [CLIP OR IMAGE OF THE TREND, VERIFIED]`

When a topic is everywhere, viewers already know part of it and feel a need to understand the rest. An explainer that adds missing context (mechanics, history, risks) from a credible angle gets the trend's timeliness without racing to be first, and it fills a gap the viewer has already noticed. Unlike a breaking brief, depth beats speed.

- **Example:** 'You've seen that hailstone the size of a tennis ball all over your feed. I'm a meteorologist: here's how hail grows that big.'
- **First frame:** A creator in front of a green-screen still of a tennis-ball-sized hailstone resting in a palm, with text 'Meteorologist explains' at the top of the frame.
- **Modalities:** spoken, visual, text · **Mechanisms:** novelty, information-gap, authority, utility · **Best lengths:** 30-60s, 60-90s
- **Categories:** news, education, science, commentary, technology, facts-trivia
- **Strengths:** Rides trend interest without needing to be first; Adds real value to a crowded conversation; Usually outlives a breaking-news clip
- **Weaknesses:** Loses force as the trend fades; Many creators explain the same trend; Viral clips may be fake or miscaptioned
- **Common mistakes:** Explaining a viral clip that turns out to be fake; Restating what everyone already knows; Using the trend's footage without permission
- **Variations:** Context behind a viral historical photo; The science of a viral hack and whether it works; Rules context for a controversial sports moment; The origin of a meme format
- **Payoff requirement:** Deliver new context, not a recap, within the first third, and verify the viral clip before building on it.
- **Ethics risk:** medium (Check viral clips (original source, reverse image or video search) before explaining them, and say so when authenticity is uncertain.)
- **Evidence:** [O]

### AUT-010 · On This Day Anniversary

**Structure:** `'[NUMBER] years ago this week, [VERIFIED HISTORICAL EVENT].' + archive image or related object → why it still matters now`

An anniversary gives history a reason to be watched today. The exact date and number add concreteness and authority, and the 'still matters' link connects the past to the viewer's present.

- **Example:** '123 years ago this week, the first powered aeroplane flight lasted 12 seconds. That's about how long you've been watching this.'
- **First frame:** A black-and-white archive photo of an early biplane just lifting off a sandy field, with large text '17 DEC 1903' across the top of the frame.
- **Modalities:** text, spoken, visual · **Mechanisms:** novelty, concreteness, specificity, authority · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** history, education, facts-trivia, documentary, science, sports
- **Strengths:** Gives history content a 'why now'; The exact date adds credibility; An evergreen calendar of ideas
- **Weaknesses:** Fixed date: posting late weakens the hook; Archive image rights can be complicated; Dates and details need careful fact-checking
- **Common mistakes:** Getting the date, number or details wrong; Listing facts with no link to the present; Using archive images without checking rights
- **Variations:** Anniversary of a product launch or game release; Countdown to an upcoming anniversary; 'This week in [YEAR]' recurring series; Then-and-now photo of the same place on the anniversary
- **Payoff requirement:** Give accurate details of the event and a clear link to the present within the video, and cite sources for dates and figures.
- **Ethics risk:** low (Check dates against reliable sources; don't invent or round anniversaries to make a hook fit.)
- **Evidence:** [O]

### AUT-011 · Study On Screen

**Structure:** `[TITLE PAGE OF A REAL PAPER, WITH JOURNAL, YEAR AND AUTHORS VISIBLE] + 'In this [YEAR] study, researchers [WHAT THEY DID]. Here's what they found, and what it doesn't show.'`

The creator opens with the actual research paper on screen and describes what the researchers did. The visible paper is a strong authority signal, and the method setup ('they scanned people's brains while…') raises a question that the result answers. Naming method and limits separates it from vague 'studies show' claims.

- **Example:** 'In this 2011 study, researchers measured dopamine release while people listened to their favourite music. They found it not only at the peak moment but in the build-up just before it.'
- **First frame:** The title page of a 2011 Nature Neuroscience paper on music and dopamine shown on a tablet held up to the lens, with the journal name and year highlighted.
- **Modalities:** visual, text, spoken · **Mechanisms:** authority, information-gap, concreteness · **Best lengths:** 30-60s, 60-90s, 90-180s
- **Categories:** science, education, facts-trivia, commentary, technology
- **Strengths:** Strong credibility when the source is real and visible; Teaches viewers how research works; Stands apart from vague 'science says' claims
- **Weaknesses:** Findings, especially from single small studies, are easy to overstate; Academic framing can feel dry; Paywalled papers are hard for viewers to check
- **Common mistakes:** Saying 'proves' or 'cures' about one study; Showing the paper but working from a press-release summary; Ignoring sample size, animal models or stated limitations
- **Variations:** Old study vs the newer replication; Two studies that disagree; A study set against a viral claim; Paper plus a clip of one of its authors explaining it
- **Payoff requirement:** State the finding accurately with its limits (sample, design, replication) within the video and give the full citation so viewers can check it.
- **Ethics risk:** high (Read the paper, not just the headline; don't overstate single studies; mention limitations and conflicts of interest; never invent or misattribute research.)
- **Evidence:** [O]

### AUT-012 · Instrument Readout Proof

**Structure:** `[CLAIM ON A LABEL OR BOX] + measuring instrument ([STOPWATCH, SCALE, THERMOMETER OR METER]) in frame with its reading visible → reading confirms or contradicts the claim`

A visible measurement replaces opinion with a number the viewer can see for themselves: a stopwatch against a kettle's 'three-minute boil', a kitchen scale under a 'family size' bag, a thermometer in an 'even-heat' oven. The readout is on-screen evidence, and the claim-versus-reading setup creates a question that the number answers.

- **Example:** 'This kettle's box says it boils a full litre in three minutes. Stopwatch is running.' The kettle clicks off as the stopwatch reads 4:41.
- **First frame:** A glass kettle filled to the one-litre line beside a phone stopwatch reading 0:00, the kettle's box behind them printed with '3 MIN BOIL'.
- **Modalities:** visual, text, spoken · **Mechanisms:** concreteness, authority, contrast, specificity · **Best lengths:** under-15s, 15-30s, 30-60s
- **Categories:** reviews, product-demo, experiments, technology, science
- **Strengths:** Objective-looking evidence builds trust; A satisfying confirm-or-contradict moment; Works muted
- **Weaknesses:** Instruments can be uncalibrated or misused; One measurement under one set of conditions can mislead; Accusing a product on the back of a flawed test carries legal risk
- **Common mistakes:** Unfair test conditions (wrong setting, starting temperature, cable or load); Not showing how the instrument was set up; Presenting one reading as definitive
- **Variations:** Before/after reading of a fix (temperature after cleaning a fan); Several products measured side by side with the same instrument; Stopwatch against a recipe's claimed time; Measurement requested by viewers
- **Payoff requirement:** Show the setup and conditions, repeat or explain the measurement, and say what the reading does and doesn't prove, all within the video.
- **Ethics risk:** medium (Use calibrated instruments and fair conditions, repeat measurements, disclose limits and any sponsorship, and don't condemn a product on a single test.)
- **Evidence:** [O]

### AUT-013 · Workplace Uniform Signal

**Structure:** `Creator in real work gear and setting ([SCRUBS, HARD HAT, CHEF WHITES OR COCKPIT]) on frame 1, no credential spoken + line about [A PROBLEM THEY KEEP SEEING]`

Expertise is shown rather than stated: the uniform, tools and workplace in frame 1 signal the creator's role before a word is spoken. Visible authority cues, uniforms in particular, have been shown to increase compliance, and real work settings add authenticity and novelty.

- **Example:** An electrician through a ceiling hatch: 'I pull this out of houses built in the seventies almost every week.' He holds up a brittle, cloth-covered cable.
- **First frame:** An electrician in a hard hat and tool belt on a ladder, head and shoulders through an open ceiling hatch, holding a frayed cloth-covered cable up to the lens.
- **Modalities:** visual, spoken · **Mechanisms:** authority, visual-salience, novelty · **Best lengths:** 15-30s, 30-60s, 60-90s
- **Categories:** education, documentary, tutorials, business, storytelling
- **Strengths:** Credibility in a glance, even muted; Real workplaces are visually interesting; Skips the résumé-style intro
- **Weaknesses:** Costume authority (lab coats, scrubs) is easy to fake; Filming at work may breach employer policy or privacy; The setting can distract from the point
- **Common mistakes:** Wearing the gear of a job you don't do; Filming patients, customers or colleagues without consent; Letting the uniform do all the work while giving generic advice
- **Variations:** Tools of the trade laid out in frame 1; Mid-task shot with the creator turning to the lens; Uniform plus a text credential label; Workplace at an unusual hour (an empty hospital corridor at 4 a.m.)
- **Payoff requirement:** Deliver an insight only someone in that role would know within the first few seconds, accurately and within the role's actual expertise.
- **Ethics risk:** high (Wear only the uniform of a job you actually do; follow employer and privacy rules (no identifiable patients, customers or confidential information); costumes in fiction must be clearly fiction.)
- **Evidence:** [M] Uniforms increased compliance with requests in a field experiment (Bickman 1974), consistent with authority research (Milgram 1963; Cialdini 1984). Supports trust and compliance, not attention capture; untested in feeds.
