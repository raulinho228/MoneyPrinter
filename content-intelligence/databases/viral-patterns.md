# Viral Patterns: Recurring Features of Viral and Consistently Successful Short-Form Content
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: 28 recurring patterns (VP-01 to VP-28) seen across viral and consistently successful short-form video, each with mechanism, evidence, evidence tag, described examples, failure modes and ethical use; plus a summary of what academic studies of short-video popularity actually found. · Related: [case studies](case-studies.md) · [psychology](../research/psychology.md) · [retention](../research/retention.md) · [hooks research](../research/hooks.md) · [hook library](hook-library.md) · [content formats](content-formats.md) · [platform algorithms](../research/platform-algorithms.md) · [content research framework](../frameworks/content-research.md)

---

## How to read this file

- **A pattern is something that recurs among successful videos. It is not a proven cause.**
  Successful videos are a biased sample: the same patterns appear in thousands of videos that
  failed (survivorship bias; see [case studies, "How to read"](case-studies.md#how-to-read-these-case-studies)).
- **Evidence tags apply to the mechanism or the study, not to "this pattern makes videos go
  viral".** No study shows that adding a pattern to a given video raises its views. Where the
  only support is creator practice, the tag is [O]; where it is our inference, [H].
- **Important correction (2026-12-20):** Berger's (2011) lab finding that *any* physiological
  arousal increases sharing failed in two replications. The field correlation between
  high-arousal *content* and sharing (Berger & Milkman 2012) still stands, but is now tagged
  **[M] (contested)**. See [PSY-24](../research/psychology.md). This file never claims that
  "more arousal = more shares".
- **Mechanism names** come from the controlled vocabulary in [CONVENTIONS](../CONVENTIONS.md).
  Detailed mechanism evidence lives in [psychology](../research/psychology.md) and
  [retention](../research/retention.md); this file links to it rather than repeating it.
- **Platform rules** (engagement bait, originality, recommendation eligibility) are in
  [platform algorithms](../research/platform-algorithms.md) (PLT-xx). Several patterns here
  turn into penalised behaviour when overdone; each entry says where the line is.
- **Source note:** web sources were seen through search-result summaries in this session and are
  marked "(via search summary)". Research papers without a retrieved URL are listed as
  bibliographic references and marked "(no URL retrieved)".

---

## What academic studies of short-video popularity actually found

### Study table

| Study | Platform / data | Measure of success | Main findings | Main limits | Tag |
|-------|-----------------|--------------------|---------------|-------------|-----|
| Berger & Milkman 2012 | About 7,000 *New York Times* articles and the most-emailed list | Making the most-emailed list | Positive content more viral than negative; high-arousal emotions (awe, anger, anxiety) more viral, low-arousal sadness less; practical value, interest and surprise also linked to sharing | Text news, email era, correlational; the companion lab claim (any arousal increases sharing) failed two replications (PSY-24) | [M] (contested) |
| Tellis, MacInnis, Tirunillai & Zhang 2019, *Journal of Marketing* | YouTube video ads from 109 brands among the top 100 US advertisers (2012), 11+ emotion measures, 60+ ad traits, plus a hold-out prediction test | Sharing of ads | Positive emotions (amusement, excitement, inspiration, warmth) raise sharing; information-focused content lowers it except for risky purchases; prominent brand placement (early, long, persistent) lowers it; emotion is driven by plot, authenticity and characters, with babies and animals doing more than celebrities; sharing peaked at moderate length (about 1.0–1.7 minutes; sources differ) | Ads, not organic shorts; 2012 data; long-form era | [M] |
| Ling, Blackburn, De Cristofaro & Stringhini 2022 (WebSci '22), "Slapping Cats, Bopping Heads, and Oreo Shakes" | 400 labelled TikTok videos; classifiers tested on outside samples | Likes (as a proxy for virality) | Creator follower count was the most powerful indicator; text captions in the video helped virality (unlike earlier image-meme studies); classifiers trained on trending videos predicted virality of random TikToks shared on Twitter and of the most viral TikToks | Small sample; likes are not views, shares or watch time; follower count confounds content; 2021 data; full results on the "algorithm" hypothesis not checked this session | [M] |
| Klug, Qin, Evans & Kaufman 2021 (WebSci '21), "Trick and Please" | 28 user interviews; 300,617 videos from TikTok's trending section | Appearing in trending | Users believed engagement, posting time and piling up hashtags drive the algorithm; in the data, higher engagement (comments, likes, shares) was associated with a higher chance of trending. Results for posting time and hashtags were not visible in the summaries seen | Trending section only (selection on outcome); engagement and trending can cause each other | [M] |
| Violot, Elmas, Bilogrevic & Humbert 2024 (WebSci '24), "Shorts vs. Regular Videos on YouTube" | About 70,000 channels; 9.9 million Shorts and 6.9 million regular videos, 2021–2022 | Views, likes and comments per view | Shorts drew more views and more likes per view but fewer comments per view; in the preprint Shorts averaged far more views than the same channels' regular videos; Shorts concentrate on entertainment and lag in education and politics; creators steadily increased Shorts output | First two Shorts years only; YouTube changed how Shorts views are counted in 2025 (YTS-09), so view comparisons are dated; one co-author is listed on Google Research's site (affiliation worth noting) | [M] |
| Rathje, Van Bavel & van der Linden 2021, *PNAS* | About 2.7 million Facebook and Twitter posts from news media and US congressional accounts | Shares and retweets | Each term referring to the political out-group raised the odds of sharing by about 67%; out-group language was a stronger predictor than negative affect or moral-emotional language; posts about the out-group were shared about twice as often as posts about the in-group | Political text posts, not short video; Facebook/Twitter | [M] |
| Brady et al. 2017, *PNAS* (no URL retrieved) | Hundreds of thousands of tweets on moral-political topics | Retweets | Each moral-emotional word was associated with a higher retweet rate (about 20% per word in the paper's main analysis) | Political text; Twitter; within-group spread | [M] |
| Salganik, Dodds & Watts 2006, *Science* (see PSY-23) | Artificial music market, about 14,000 participants | Downloads | Social influence made hits more unequal and less predictable | Lab-like web experiment; music | [S] |
| Prediction literature: Szabo & Huberman 2010; Pinto, Almeida & Gonçalves 2013; Cheng et al. 2014; Martin et al. 2016 (no URLs retrieved) | YouTube, Digg, Facebook, Twitter | Later views / cascade size | Early popularity predicts later popularity well; content features add less; there are hard limits to predicting cascade size in advance | Mostly pre-short-video; platform-specific | [S] for "early traction predicts later traction"; [M] for limits |
| Non-peer-reviewed TikTok prediction projects (Zenodo 2026 record on view growth for creators with ≤20,000 followers; GitHub pre-registered content-feature study) | TikTok samples | Views / above-expected popularity | Traffic-only models did as well or better than adding creator and content features (Zenodo record); content features separated above-expected posts better than chance but could not separate video from account (GitHub) | Not peer reviewed; small; one post per user in the GitHub set | treat as [H] |
| "Revisiting Algorithmic Audits of TikTok: Poor Reproducibility and Short-term Validity of Findings" (arXiv 2025) | Re-run of earlier TikTok audits | n/a | Title states the core result: earlier audit findings reproduced poorly and held only briefly (full text not read) | Preprint; read before citing details | [M] (preprint) |
| Qualitative / cultural studies: Shifman 2012; Schellewald 2021; Abidin 2021; Zulli & Zulli 2022; Vizcaíno-Verdú & Abidin 2022 (no URLs retrieved) | YouTube memes; TikTok ethnography | n/a | Memetic videos share traits such as ordinary people, humour, simplicity, repetitiveness and whimsy (Shifman); TikTok is organised around imitation of sounds and templates ("imitation publics", Zulli & Zulli) and recurring communicative forms such as comedic, documentary, explanatory and interactive videos (Schellewald) | Descriptive, not causal | [M] |

### What the studies agree on

1. **Who posts and early traction predict popularity better than coded content features.** In
   the one labelled TikTok study, follower count was the strongest indicator (Ling et al. 2022)
   [M]; the wider prediction literature finds early views predict later views [S]. This sits
   uneasily with TikTok's statement that follower count is not a *direct* ranking factor
   (PLT-05). Both can be true: accounts with good content collect followers, and followers
   provide the first viewers. **Practical reading:** content features shift odds; they do not
   guarantee outcomes.
2. **Emotion shapes sharing.** Positive, activating emotions (amusement, inspiration, warmth,
   excitement, awe) are linked to sharing in news and ads [M]. Negative and out-group content
   drives engagement in political text [M], converging across studies. The *causal* claim that
   arousal itself increases sharing is contested (PSY-24).
3. **Selling and informing do not travel; useful and moving content does.** Information-heavy
   ads and prominent branding are shared less (Tellis et al. 2019) [M], but practically useful
   news was shared more (Berger & Milkman 2012) [M]. The difference is plausibly *who benefits*:
   information useful to the viewer's friends travels, information that serves the advertiser
   does not [H].
4. **On-screen text helps.** Text captions were associated with virality on TikTok (Ling et al.
   2022) [M], consistent with sound-off design advice (HOOK-R-14).
5. **Shorts are an entertainment-heavy, like-heavy, comment-light medium** compared with long
   videos (Violot et al. 2024) [M]. Education and politics are under-represented, which is a
   possible opportunity and a possible sign of weaker demand [H].
6. **Popularity is partly unpredictable.** Social influence amplifies small early differences
   (Salganik et al. 2006) [S], and TikTok audit findings are hard to reproduce and decay fast
   (2025 preprint) [M]. **No pattern list can promise a hit.**

### Limits of this literature (read before using any finding)

- **Correlation, not causation.** Almost all studies observe existing videos. A feature that
  co-occurs with success may be a marker of skilled creators, not a cause.
- **Selection on the outcome.** Samples drawn from "trending" or "viral" lists cannot tell you
  how many non-viral videos had the same feature.
- **Weak proxies.** Likes, trending status, or email-list rank are not the signals platforms
  rank on (watch time, completion, sends, satisfaction; PLT-02, PLT-04). No academic study we
  found had second-by-second retention data, which platforms keep private.
- **Small or old samples.** The TikTok studies are small (hundreds of labelled videos) or from
  2020–2022. Platforms change ranking, length limits and view definitions often (PLT-07, PLT-13).
- **Text-first evidence.** The strongest sharing studies are about news articles, tweets and
  ads, not 15–60 second organic videos (see PSY-26: research on why people share short videos
  specifically is thin).
- **Coder subjectivity.** Features like "humour" or "authenticity" are human-coded and vary
  between coders.
- **Geography and language.** Most data are US/English; Douyin and non-English markets are
  under-studied in the sources seen.
- **Data access.** Platform research APIs are restricted, which shapes what can be studied.

**What to do with this:** Use the patterns below as *options to test* in
`experiments/experiments.md` (planned), compare against your own baseline, and treat
creator consensus [O] as a reason to test, not a reason to believe.

---

## Quick-pick table

| ID | Pattern | Main mechanisms | Evidence (mechanism) | Misuse risk |
|----|---------|-----------------|----------------------|-------------|
| VP-01 | High-arousal emotion and sharing | emotional-arousal | [M] (contested) | Medium |
| VP-02 | Warmth, inspiration and "being moved" | emotional-arousal, identity | [M] | Medium (staged kindness) |
| VP-03 | Humour from benign violation and incongruity | humor, expectation-violation | [S] mechanism, [M] for sharing | Low–Medium |
| VP-04 | Practical value: save-worthy utility | utility, self-relevance | [M] | Low |
| VP-05 | Identity and "this is so me" relatability | identity, self-relevance | [S] mechanism, [O] for format | Medium (tag-bait) |
| VP-06 | Concrete curiosity gap ("how does X work?") | information-gap, concreteness | [S] mechanism | Medium (clickbait) |
| VP-07 | Seamless loops | anticipation, pattern-interrupt | [O] | Medium (fake loops) |
| VP-08 | Series and recurring characters | narrative-transportation, anticipation | [S] concept, [O] format | Low |
| VP-09 | Brand as a character | humor, identity | [M] | Medium |
| VP-10 | Trend participation via sounds and templates | social-proof, novelty | [M] descriptive | Medium |
| VP-11 | Response formats (stitch, duet, reply) | information-gap, conflict | [O] | Medium |
| VP-12 | Participatory prompts | social-proof, identity | [O] | High (engagement bait) |
| VP-13 | Transformation reveal | anticipation, contrast | [S] mechanism | Medium (fake results) |
| VP-14 | Satisfying process and ASMR | audio-salience, visual-salience | [M] | Low |
| VP-15 | Unexpected scale ("wow factor") | novelty, stakes | [O] | Medium (escalation) |
| VP-16 | Illusion: "how did they do that?" | expectation-violation | [S] mechanism | Low (if framed as trick) |
| VP-17 | Expert in a minute | authority, concreteness | [O]; misinformation risk [M] | High (accuracy) |
| VP-18 | Stakes, challenges and countdowns | stakes, anticipation | [S] mechanism | Medium |
| VP-19 | Non-verbal universality | visual-salience, humor | [O]; universality claim [S] contested | Low |
| VP-20 | On-screen text that carries the premise | concreteness, visual-salience | [M] | Low |
| VP-21 | Start in conflict | conflict, stakes | [M] | Medium (fabrication) |
| VP-22 | Debate and controversy in the comments | conflict | [M] | High |
| VP-23 | Outrage and out-group animosity | conflict, emotional-arousal | [M], convergent | Very high |
| VP-24 | Cute animals and babies | emotional-arousal, visual-salience | [M] | Medium (welfare) |
| VP-25 | Peak-moment compression | motion-salience, emotional-arousal | [O] | Medium (rights) |
| VP-26 | Behind the scenes and access | novelty, authority | [O] | Low |
| VP-27 | Fixed format and signature ritual | anticipation, identity | [H] | Low |
| VP-28 | Volume, iteration and clipping | (distribution) | [S] for unpredictability; [O] for practice | High (inauthentic content) |

---

## Patterns

### VP-01: High-arousal emotion and sharing
- **Description:** Videos that make viewers feel something activating (awe, amusement,
  excitement, anger, anxiety) are more often shared than videos that leave them calm or sad.
- **Mechanism:** emotional-arousal. Activating emotions seem to push people to act and to
  talk; sharing is also a way to manage one's own feelings with others. See
  [PSY-24, PSY-25](../research/psychology.md).
- **Evidence:** Field correlation in news (Berger & Milkman 2012) and ads (Tellis et al. 2019:
  positive activating emotions), with video-sharing studies pointing the same way (Nelson-Field,
  Riebe & Newstead 2013; Guadagno et al. 2013; no URLs retrieved). The causal lab result that
  incidental arousal (e.g. jogging) increases sharing **failed two replications** (PSY-24).
- **Evidence tag:** [M] (contested) · **Confidence:** Medium
- **Observable examples (described):** a skateboarder lands a trick nobody expected; a time-lapse
  of a storm forming over a city; a stranger's huge reaction to a small surprise.
- **Seen in:** [CS-01](case-studies.md#cs-01-mrbeast-production-guide-and-shorts), [CS-12](case-studies.md#cs-12-nba).
- **When it backfires:** manufactured emotion that the content cannot justify (shocked face,
  ordinary footage) breaks the hook's promise (HOOK-R-01); constant intensity tires viewers;
  negative high-arousal content (anger, anxiety) carries trust and wellbeing costs (VP-23).
- **Apply it ethically:** aim for honest awe and amusement; let the footage earn the reaction;
  never fake danger or distress.

### VP-02: Warmth, inspiration and "being moved"
- **Description:** Kindness, reunions, people overcoming odds, a stranger helped. The viewer
  feels warm or moved and often shares to pass the feeling on.
- **Mechanism:** emotional-arousal, identity (sharing signals one's values). Tellis et al. list
  inspiration and warmth among emotions that raise sharing; researchers describe the feeling of
  being moved as a distinct emotion ("kama muta", Zickfeld et al. 2019; no URL retrieved).
- **Evidence:** Tellis et al. 2019 [M]; kama muta research [M].
- **Evidence tag:** [M] · **Confidence:** Medium
- **Observable examples:** a surprise gift to a delivery driver; a grandparent learning a new
  skill; a team carrying an injured opponent off the field.
- **Seen in:** [CS-01](case-studies.md#cs-01-mrbeast-production-guide-and-shorts), [CS-06](case-studies.md#cs-06-nas-daily).
- **When it backfires:** staged kindness, filming vulnerable people without real consent, or
  "charity as content" that exploits the recipient. Viewers who find out a moment was staged
  turn on the creator.
- **Apply it ethically:** get informed consent, do not stage need, give the recipient dignity
  (and the right to say no to being filmed), and do the kind act even if the camera fails.

### VP-03: Humour from benign violation and incongruity
- **Description:** Something is "wrong" but safe: a norm is broken, an expectation is set up and
  flipped in a way that makes sense afterwards.
- **Mechanism:** humor, expectation-violation. See [PSY-16, PSY-17](../research/psychology.md)
  (McGraw & Warren 2010; incongruity-resolution).
- **Evidence:** The benign-violation mechanism is well supported [S]; amusement is linked to ad
  sharing (Tellis et al. 2019) [M]; a TikTok/Douyin user study linked humour to enjoyment
  (Wang 2020; no URL retrieved) [M].
- **Evidence tag:** [S] mechanism, [M] for sharing · **Confidence:** Medium-High
- **Observable examples:** a calm grandmother cooking while the edit explodes around her; an
  airline that mocks its own legroom; an office mascot reacting to a pop-culture moment.
- **Seen in:** [CS-03](case-studies.md#cs-03-khaby-lame), [CS-08](case-studies.md#cs-08-duolingo), [CS-09](case-studies.md#cs-09-ryanair), [CS-11](case-studies.md#cs-11-the-washington-post-tiktok-dave-jorgenson), [CS-13](case-studies.md#cs-13-cooking-with-lynja).
- **When it backfires:** the violation is not benign for some viewers (jokes about tragedy,
  identity, or people who cannot answer back); humour about serious news trivialises it.
- **Apply it ethically:** punch at situations, products and yourself, not at vulnerable people;
  check how the joke reads to the people it is about.

### VP-04: Practical value: save-worthy utility
- **Description:** A tip, recipe, shortcut, checklist or warning the viewer can use, or wants to
  pass to someone who can.
- **Mechanism:** utility, self-relevance. Useful content helps others, which also makes the
  sharer look helpful ([PSY-25](../research/psychology.md)).
- **Evidence:** Practical value was linked to sharing of news (Berger & Milkman 2012) [M].
  **Contradiction:** information-focused *ads* were shared less (Tellis et al. 2019) [M]. Our
  reading: utility for the viewer travels; product information for the seller does not [H].
  Instagram names sends per reach as a key signal (IGR-03), and saves are a natural action
  for reference content [V for the signal; H for saves driving reach].
- **Evidence tag:** [M] · **Confidence:** Medium-High
- **Observable examples:** "three settings to change on a new phone"; a 20-second knot-tying
  demonstration; a pantry recipe shown in four steps.
- **Seen in:** [CS-15](case-studies.md#cs-15-hank-green); formats F-07, F-46, F-47 in [content formats](content-formats.md).
- **When it backfires:** tips that are wrong, unsafe, or already common knowledge; "hacks" that
  are slower than the normal way (the joke behind [CS-03](case-studies.md#cs-03-khaby-lame)).
- **Apply it ethically:** test the tip yourself; add the caveat when one exists; do not dress up
  advertising as advice.

### VP-05: Identity and "this is so me" relatability
- **Description:** A recognisable everyday experience for a specific group (a job, a sibling
  role, a hobby, a life stage). Viewers comment "this is me" and send it to people who share
  the identity.
- **Mechanism:** identity, self-relevance. Self-referential information is processed and
  remembered better ([PSY-15](../research/psychology.md)); sharing defines the self to others
  ([PSY-25](../research/psychology.md)); disclosing about the self is intrinsically rewarding
  (Tamir & Mitchell 2012; no URL retrieved).
- **Evidence:** mechanism [S]; the format's success is creator consensus [O].
- **Evidence tag:** [S] mechanism, [O] for format · **Confidence:** Medium
- **Observable examples:** "things every night-shift nurse knows"; the oldest sibling at a family
  dinner; the first week of owning a puppy.
- **Seen in:** [CS-03](case-studies.md#cs-03-khaby-lame) (shared irritation), many POV skits (F-03).
- **When it backfires:** stereotypes that insult the group; "tag someone who…" calls are
  engagement bait on Meta platforms (PLT-04, PLT-10).
- **Apply it ethically:** write from inside the group or with its members; let recognition, not
  a prompt, drive the send.

### VP-06: Concrete curiosity gap ("how does X work?")
- **Description:** A specific question about an everyday object, the body, or a strange event,
  answered within the video.
- **Mechanism:** information-gap, concreteness. Curiosity is a felt gap that peaks at moderate
  confidence and depends on believing it will be closed
  ([PSY-01, PSY-02, PSY-05, PSY-29](../research/psychology.md); HOOK-R-24).
- **Evidence:** the curiosity mechanism is well replicated in trivia paradigms [S]; its effect on
  short-video performance is creator consensus [O].
- **Evidence tag:** [S] mechanism · **Confidence:** Medium-High
- **Observable examples:** why a dessert spoon has a hollow handle; what happens inside a cut as
  it heals; why plane windows are round.
- **Seen in:** [CS-05](case-studies.md#cs-05-zack-d-films), [CS-15](case-studies.md#cs-15-hank-green).
- **When it backfires:** the answer is disappointing or never arrives (clickbait;
  [PSY-33](../research/psychology.md)); the question is too vague ("you won't believe this").
- **Apply it ethically:** ask a real question and answer it fully; the answer should be at least
  as interesting as the question.

### VP-07: Seamless loops
- **Description:** The last frame or line flows into the first, so the video replays without a
  visible restart, and the second viewing reveals something new.
- **Mechanism:** anticipation, pattern-interrupt (the restart is hidden). See
  [RET-10, RET-31](../research/retention.md).
- **Evidence:** No peer-reviewed study found. Creators (e.g. Jenny Hoyos, via summaries) treat
  loops as central [O]. Platform view counting has changed: since 2025-03-31 every Shorts replay
  counts as a view, while monetisation uses "engaged views" (YTS-09) [V]. So loops now inflate
  *views* more than they reflect *interest*.
- **Evidence tag:** [O] · **Confidence:** Medium-Low
- **Observable examples:** a sentence that starts at the end ("…and that's why") and completes
  at the start ("the ocean is salty"); a pan that ends on the shot it began with.
- **Seen in:** [CS-04](case-studies.md#cs-04-jenny-hoyos).
- **When it backfires:** cutting the payoff to force a loop; confusing endings that lower
  satisfaction (YTS-07); "fake loops" that trick replays without adding value.
- **Apply it ethically:** loop only when the ending naturally leads back; always deliver the
  payoff first.

### VP-08: Series and recurring characters
- **Description:** Episodes with the same characters, setting or premise ("Part 3", named series,
  recurring cast). Each episode stands alone but rewards regulars.
- **Mechanism:** narrative-transportation, anticipation, parasocial bonds
  ([PSY-13, PSY-27](../research/psychology.md)). **Note:** the Zeigarnik "unfinished tasks are
  remembered better" effect does not reliably exist ([PSY-21](../research/psychology.md)); do
  not justify cliffhangers with it.
- **Evidence:** parasocial interaction is a well-established concept [S]; the series advantage on
  short-form is creator practice [O].
- **Evidence tag:** [S] concept, [O] format · **Confidence:** Medium
- **Observable examples:** a school-drama series told one scene per Short; a weekly "rating every
  bakery in my town" run; a recurring office character.
- **Seen in:** [CS-07](case-studies.md#cs-07-alan-chikin-chow--alans-universe), [CS-12](case-studies.md#cs-12-nba) (named playlists), F-34.
- **When it backfires:** episodes that need prior viewing lose new viewers; "Part 2 on my page"
  splits that withhold the payoff feel like bait (VP-21 Reddit-story risk).
- **Apply it ethically:** every episode pays off something; cliffhangers are for the *next*
  question, not for the answer this one promised.

### VP-09: Brand as a character
- **Description:** A brand appears as a personality (a mascot, a product with a face, a filter)
  inside the joke, not as an advertiser outside it.
- **Mechanism:** humor, identity. Ads with early, prominent branding are shared less (Tellis et
  al. 2019) [M]; emotional appeals where the brand is integral to the story are linked to both
  sharing and brand outcomes (Akpinar & Berger 2017; no URL retrieved) [M]. "Brand early" is
  contested for organic content (HOOK-R-06).
- **Evidence tag:** [M] · **Confidence:** Medium
- **Observable examples:** a mascot sulking after users skip lessons; an aeroplane with a cartoon
  face answering complaints; a smiling sponge reacting to a messy kitchen.
- **Seen in:** [CS-08](case-studies.md#cs-08-duolingo), [CS-09](case-studies.md#cs-09-ryanair), [CS-10](case-studies.md#cs-10-scrub-daddy).
- **When it backfires:** when the company itself is in a controversy, a jokey persona looks
  tone-deaf; copying another brand's persona (The Spinoff's warning, CS-09) rarely works.
- **Apply it ethically:** ground the persona in something true about the product; agree risk
  limits with leadership in advance; disclose paid partnerships.

### VP-10: Trend participation via sounds and templates
- **Description:** Using a currently popular sound, format or meme template, adapted to your
  niche.
- **Mechanism:** social-proof, novelty within familiarity. TikTok culture is organised around
  imitation of sounds and templates ("imitation publics", Zulli & Zulli 2022; music challenge
  memes, Vizcaíno-Verdú & Abidin 2022; no URLs retrieved). Memetic videos tend to be simple and
  repeatable (Shifman 2012).
- **Evidence:** descriptive studies [M]; reach benefit of trending audio is creator consensus [O].
- **Evidence tag:** [M] descriptive, [O] for reach · **Confidence:** Medium
- **Observable examples:** a trending "expectation vs reality" template applied to a plumbing
  job; a popular sound used for a historical fact.
- **Seen in:** [CS-08](case-studies.md#cs-08-duolingo), [CS-09](case-studies.md#cs-09-ryanair), [CS-12](case-studies.md#cs-12-nba).
- **When it backfires:** joining late (the trend is already stale); the trend's original meaning
  is offensive or tied to a tragedy; commercial use of licensed music outside the platform's
  commercial library.
- **Apply it ethically:** check the trend's origin; credit the creator who started it; use
  cleared audio for brand accounts.

### VP-11: Response formats (stitch, duet, green screen, reply to comment)
- **Description:** Start with someone else's clip or a viewer's comment, then respond.
- **Mechanism:** information-gap (the question already exists), conflict, social-proof (the
  original has attention). Comments are social acts ([PSY-28](../research/psychology.md)).
- **Evidence:** creator practice [O]; Klug et al. found engagement associated with trending [M],
  not response formats specifically.
- **Evidence tag:** [O] · **Confidence:** Medium
- **Observable examples:** a doctor stitching a dubious health tip and correcting it; a creator
  answering "how do you afford travel?" in a reply video; a silent reaction to an over-complicated
  hack.
- **Seen in:** [CS-03](case-studies.md#cs-03-khaby-lame), [CS-15](case-studies.md#cs-15-hank-green); F-04, F-06.
- **When it backfires:** pile-ons against small creators; low-effort reactions that add nothing
  are "unoriginal" under platform rules (PLT-08); misquoting the original by cutting context.
- **Apply it ethically:** add real value (correction, explanation, a better method); respond to
  the idea, not the person; do not stitch minors or private individuals to mock them.

### VP-12: Participatory prompts
- **Description:** The video invites the viewer to create or contribute: "duet this with your
  answer", a challenge, an open question that people actually want to answer.
- **Mechanism:** social-proof, identity; giving viewers something to say to someone
  ([PSY-28](../research/psychology.md)).
- **Evidence:** creator practice [O]. Platforms draw a line: Meta lists engagement bait
  ("comment YES", "share with 5 friends") as non-recommendable; TikTok prohibits tricks that
  manipulate engagement (PLT-04, PLT-10) [V].
- **Evidence tag:** [O] · **Confidence:** Medium-Low
- **Observable examples:** "show us the oldest thing in your kitchen" with a duet layout; a
  harmony part left blank for others to sing.
- **Seen in:** music and dance challenges (not covered as a case; gap).
- **When it backfires:** a prompt that asks for the reaction instead of earning it is bait and
  can lose recommendation eligibility; dangerous challenges cause real harm and removals.
- **Apply it ethically:** invite contributions that are fun on their own; never prompt risky
  stunts; avoid like/comment/share demands.

### VP-13: Transformation reveal (before/after)
- **Description:** Show the starting state, hint at the end, and reveal the finished
  transformation (a room, a car, a haircut, a garden).
- **Mechanism:** anticipation, contrast; reward prediction error makes "better than expected"
  results satisfying ([PSY-07, PSY-30](../research/psychology.md)).
- **Evidence:** mechanism [S]; format success is creator consensus [O].
- **Evidence tag:** [S] mechanism, [O] format · **Confidence:** Medium
- **Observable examples:** a rusty bicycle restored in 30 seconds of process; a cluttered
  garage sorted, ending on the wide shot.
- **Seen in:** [CS-10](case-studies.md#cs-10-scrub-daddy); F-11, F-12.
- **When it backfires:** fake or exaggerated "after" shots (filters, different lighting, staged
  "before" mess); health and beauty transformations that imply results a product cannot give.
- **Apply it ethically:** same light and angle for before and after; disclose edits; no
  misleading claims about products or bodies.

### VP-14: Satisfying process and ASMR
- **Description:** Close-up, rhythmic, clean processes (cutting, pouring, pressure-washing,
  frying) with crisp sound, ending on a completed result.
- **Mechanism:** audio-salience, visual-salience, anticipation of completion. ASMR produced
  reliable changes in affect and physiology in people who experience it (Poerio et al. 2018; no
  URL retrieved) [M].
- **Evidence tag:** [M] · **Confidence:** Medium
- **Observable examples:** a knife slicing a layered cake in one stroke; a pressure washer
  revealing a pattern on a patio; wordless cooking with loud frying sound.
- **Seen in:** [CS-14](case-studies.md#cs-14-bayashi), [CS-10](case-studies.md#cs-10-scrub-daddy); F-13, F-14.
- **When it backfires:** sounds that some viewers find unpleasant (misophonia); no end payoff;
  overlong process with nothing new.
- **Apply it ethically:** record real sound (do not misrepresent food or products); keep the
  process honest.

### VP-15: Unexpected scale ("wow factor")
- **Description:** Something done at a size, cost, quantity or extremity viewers have never seen.
- **Mechanism:** novelty, stakes, awe (Keltner & Haidt 2003; no URL retrieved).
- **Evidence:** the MrBeast production guide's "wow factor" principle [O]; novelty capturing
  attention is well supported (see [attention](../research/attention.md)) [S for mechanism].
- **Evidence tag:** [O] · **Confidence:** Medium
- **Observable examples:** a thousand dominoes; the world's largest version of a snack; a whole
  town taking part in one game.
- **Seen in:** [CS-01](case-studies.md#cs-01-mrbeast-production-guide-and-shorts), [CS-14](case-studies.md#cs-14-bayashi) (giant dishes).
- **When it backfires:** escalation treadmill (each video must be bigger); waste and safety
  issues; small creators faking scale with misleading framing.
- **Apply it ethically:** scale can be access, skill or patience, not just money; avoid waste;
  never fake numbers.

### VP-16: Illusion ("how did they do that?")
- **Description:** One impossible moment, shown cleanly, that invites rewatching to find the trick.
- **Mechanism:** expectation-violation; surprise attracts attention (Itti & Baldi 2009) [S];
  rewatch peaks line up with visual transitions ([RET-09](../research/retention.md)).
- **Evidence tag:** [S] mechanism · **Confidence:** Medium
- **Observable examples:** a cup poured into a phone screen; a person stepping through a
  painting; a book that becomes a staircase.
- **Seen in:** [CS-02](case-studies.md#cs-02-zach-king).
- **When it backfires:** presenting edits as real events (deception); realistic AI edits without
  disclosure (PLT-12).
- **Apply it ethically:** make it clear it is a trick or an edit; disclose realistic synthetic
  media.

### VP-17: Expert in a minute
- **Description:** A credible person explains one thing fast and clearly: a doctor, engineer,
  historian, lawyer, or a reporter on their own story.
- **Mechanism:** authority, concreteness, information-gap. Short explanations can also create an
  illusion of understanding (Rozenblit & Keil 2002; no URL retrieved).
- **Evidence:** creator practice [O]. Studies of health content on TikTok have found many popular
  videos to be misleading; for example, a study of popular ADHD videos found a large share
  misleading (Yeung, Ng & Abi-Jaoude 2022; no URL retrieved; check the exact figure) [M].
  Violot et al. 2024 found education under-represented in Shorts [M].
- **Evidence tag:** [O]; misinformation risk [M] · **Confidence:** Medium
- **Observable examples:** an electrician explaining why one socket trips; a historian answering
  a comment about a myth; a reporter explaining their own scoop in a sketch.
- **Seen in:** [CS-11](case-studies.md#cs-11-the-washington-post-tiktok-dave-jorgenson), [CS-15](case-studies.md#cs-15-hank-green).
- **When it backfires:** oversimplification that becomes wrong; false credentials; health,
  finance and legal claims (platforms restrict recommendations on sensitive claims, PLT-10).
- **Apply it ethically:** state real credentials; give the caveat; link to the source; correct
  errors publicly.

### VP-18: Stakes, challenges and countdowns
- **Description:** A clear goal, a clock, a cost of failure: "last to leave wins", "can I cook
  this for under a dollar?", "five seconds to answer".
- **Mechanism:** stakes, anticipation; suspense needs an outcome the viewer cares about
  ([PSY-18, PSY-31](../research/psychology.md)).
- **Evidence tag:** [S] mechanism, [O] format · **Confidence:** Medium
- **Observable examples:** a timed puzzle with the clock on screen; two friends racing to finish
  a meal; a budget challenge with the total updating.
- **Seen in:** [CS-01](case-studies.md#cs-01-mrbeast-production-guide-and-shorts), [CS-04](case-studies.md#cs-04-jenny-hoyos); F-21, F-22.
- **When it backfires:** fake stakes (the outcome was fixed); dangerous challenges; stakes that
  are not explained in the first seconds.
- **Apply it ethically:** keep outcomes real; disclose staging; avoid challenges others might
  copy unsafely.

### VP-19: Non-verbal universality
- **Description:** The video works with no spoken language: expression, action, sound and
  visual payoff carry it.
- **Mechanism:** visual-salience, humor; no language barrier, no sound-off barrier.
- **Evidence:** creators' own explanations [O] (Khaby Lame: "Silence is a universal language").
  **Caveat:** facial expressions are recognised across cultures above chance but much less
  universally than claimed (Barrett et al. 2019; Jack et al. 2012) [S] (contested).
- **Evidence tag:** [O]; universality claim [S] (contested) · **Confidence:** Medium
- **Observable examples:** a deadpan reaction to an absurd product; a wordless cooking clip; a
  physical-comedy fall with a perfect landing.
- **Seen in:** [CS-02](case-studies.md#cs-02-zach-king), [CS-03](case-studies.md#cs-03-khaby-lame), [CS-14](case-studies.md#cs-14-bayashi), [CS-12](case-studies.md#cs-12-nba).
- **When it backfires:** gestures that mean different (or rude) things in other cultures; humour
  that depends on local context.
- **Apply it ethically:** check gestures for other markets; do not use stereotypes as shorthand.

### VP-20: On-screen text that carries the premise
- **Description:** A short line of text states the premise or question in the first frame, so
  the video is understood with the sound off.
- **Mechanism:** concreteness, visual-salience; signalling what matters
  ([RET-21](../research/retention.md); [HOOK-R-14](../research/hooks.md)).
- **Evidence:** text captions were associated with TikTok virality (Ling et al. 2022) [M].
- **Evidence tag:** [M] · **Confidence:** Medium
- **Observable examples:** "I tried every free museum in London in one day"; "Why your bread is
  dense"; captions that highlight one word at a time.
- **Seen in:** [CS-04](case-studies.md#cs-04-jenny-hoyos), [CS-06](case-studies.md#cs-06-nas-daily), [CS-16](case-studies.md#cs-16-alex-hormozi).
- **When it backfires:** text that covers the action or the platform's UI; full transcripts over
  busy visuals (RET-22); text that promises something the video does not deliver.
- **Apply it ethically:** text must match what the video shows (HOOK-R-17).

### VP-21: Start in conflict
- **Description:** Open in the middle of a problem, argument or dilemma, then explain.
- **Mechanism:** conflict, stakes; structural-affect theory links an unresolved situation to
  suspense or curiosity ([PSY-10](../research/psychology.md)); moral-emotional content spreads
  further in social networks (Brady et al. 2017) [M].
- **Evidence tag:** [M] · **Confidence:** Medium
- **Observable examples:** "My landlord just told me I have to pay for the roof"; a referee
  making a call the crowd hates, followed by the rule explained.
- **Seen in:** [CS-17](case-studies.md#cs-17-genre-reddit-story--faceless-narration-channels), [CS-07](case-studies.md#cs-07-alan-chikin-chow--alans-universe).
- **When it backfires:** fabricated stories presented as true; using real people's posts without
  permission; conflict with no resolution.
- **Apply it ethically:** label fiction as fiction; get permission or transform heavily; resolve
  the conflict on screen.

### VP-22: Debate and controversy in the comments
- **Description:** A take that splits viewers ("ranking every fast-food fry", "pineapple belongs
  on pizza") so that people comment to agree or disagree.
- **Mechanism:** conflict; comments are social acts ([PSY-28](../research/psychology.md)).
  Research on word of mouth found moderate controversy increases conversation, while high
  controversy can reduce it because people feel uncomfortable (Chen & Berger 2013; no URL
  retrieved) [M].
- **Evidence:** Shorts receive fewer comments per view than long videos (Violot et al. 2024)
  [M], so comment-driving needs a reason.
- **Evidence tag:** [M] · **Confidence:** Medium-Low
- **Observable examples:** a confident tier list of coffee chains; "the most overrated city in
  Europe" with reasons.
- **Seen in:** F-27 ranking, F-32 hot take.
- **When it backfires:** low-stakes debate becomes harassment; "rage bait" (saying things you do
  not believe to provoke) erodes trust and can fall under platforms' manipulation rules (PLT-10).
- **Apply it ethically:** only take positions you hold; keep controversy on tastes and ideas, not
  on groups of people; moderate comments.

### VP-23: Outrage and out-group animosity
- **Description:** Content that attacks or mocks a group the viewer is not part of ("them").
- **Mechanism:** conflict, emotional-arousal, identity. Out-group language was the strongest
  share predictor in political posts (Rathje et al. 2021: about 67% higher odds per out-group
  term) [M]; moral-emotional words increase spread (Brady et al. 2017) [M]; social reward teaches
  people to express more outrage over time (Brady et al. 2021; no URL retrieved) [M]. Negative
  words in headlines raised click rates in a large field dataset (Robertson et al. 2023; no URL
  retrieved) [M]. The studies converge, though all are text-based.
- **Evidence tag:** [M] (convergent across studies) · **Confidence:** Medium for text; Low for
  short video
- **Observable examples:** (described only to recognise it) a clip framed as "look what [group]
  did now"; a stitched video mocking a stranger's opinion.
- **When it backfires:** almost always for the creator's long-term trust, brand safety and
  monetisation; borderline and hateful content is demoted or removed (PLT-10, PLT-11); it
  harms the people targeted.
- **Apply it ethically:** **do not use it as a growth tactic.** If criticism is warranted,
  criticise actions with evidence, name the specific actor, and avoid group-blaming language.

### VP-24: Cute animals and babies
- **Description:** Animals and babies doing something expressive, funny or tender.
- **Mechanism:** emotional-arousal, visual-salience; "baby schema" features attract attention and
  care (Glocker et al. 2009; no URL retrieved). Tellis et al. found babies and animals drove
  emotion in ads more than celebrities [M]; watching cat videos online was associated with more
  positive emotion and energy in a large survey (Myrick 2015; no URL retrieved) [M].
- **Evidence tag:** [M] · **Confidence:** Medium
- **Observable examples:** a dog "helping" fold laundry; a toddler's first taste of lemon.
- **Seen in:** the "slapping cats" in Ling et al.'s title hints at how common animal content is
  in viral samples (no case study here; gap).
- **When it backfires:** animal distress staged for laughs; children filmed without regard for
  their privacy and future consent; "rescue" videos that are staged (a documented abuse genre).
- **Apply it ethically:** never cause or stage distress; limit identifying details of children;
  stop filming when the animal or child is uncomfortable.

### VP-25: Peak-moment compression
- **Description:** Skip the build-up and show only the peak: the buzzer-beater, the save, the
  reaction, with context in a line of text.
- **Mechanism:** motion-salience, emotional-arousal; endings and peaks dominate memory
  ([RET-24](../research/retention.md)).
- **Evidence:** league and creator practice [O].
- **Evidence tag:** [O] · **Confidence:** Medium
- **Observable examples:** a last-second goal with the score on screen; the best three seconds
  of a two-hour stream.
- **Seen in:** [CS-12](case-studies.md#cs-12-nba), [CS-16](case-studies.md#cs-16-alex-hormozi) (clipping); F-44.
- **When it backfires:** footage you do not own (takedowns, Content ID); context removed so the
  clip misleads.
- **Apply it ethically:** use footage you have rights to; keep enough context to be fair.

### VP-26: Behind the scenes and access
- **Description:** Show what viewers normally cannot see: the tunnel before a game, how an effect
  was made, a newsroom at work, a factory line.
- **Mechanism:** novelty, authority, information-gap.
- **Evidence:** league award entries list behind-the-scenes and celebrity-at-game content among
  top performers (CS-12) [O]; creator practice [O].
- **Evidence tag:** [O] · **Confidence:** Medium-Low
- **Observable examples:** a pastry chef's 4 a.m. prep; how a magic transition was built with a
  mirror; a theatre's quick costume change.
- **Seen in:** [CS-02](case-studies.md#cs-02-zach-king), [CS-11](case-studies.md#cs-11-the-washington-post-tiktok-dave-jorgenson), [CS-12](case-studies.md#cs-12-nba); F-30.
- **When it backfires:** revealing confidential or unsafe information; "access" that is staged.
- **Apply it ethically:** get permission from people shown; keep it real.

### VP-27: Fixed format and signature ritual
- **Description:** A constant frame (length, structure, sign-off, gesture, catchphrase) that makes
  each video recognisable within a second.
- **Mechanism:** anticipation, identity; familiarity from repeated exposure (Zajonc 1968; no URL
  retrieved) [S for mere exposure].
- **Evidence:** our inference from cases [H].
- **Evidence tag:** [H] · **Confidence:** Low-Medium
- **Observable examples:** the same closing line each episode; a hand gesture after every
  punchline; a counter showing "day 214".
- **Seen in:** [CS-03](case-studies.md#cs-03-khaby-lame), [CS-06](case-studies.md#cs-06-nas-daily).
- **When it backfires:** the ritual becomes stale or slows the opening; a template so rigid the
  account cannot evolve.
- **Apply it ethically:** low risk; keep rituals short and at the end, not in the hook.

### VP-28: Volume, iteration and clipping
- **Description:** Publish many variations (topics, hooks, clips from long recordings), learn
  from results, and double down on what works.
- **Mechanism:** distribution, not psychology. Because popularity is partly unpredictable
  (Salganik et al. 2006) [S] and early traction predicts later traction [S], more independent
  attempts give more chances of a breakout [H].
- **Evidence:** creator practice (Hormozi, Zack D. Films) [O]; Hormozi's own later comments (as
  summarised) favour fewer, better pieces, so the evidence on *how much* volume is mixed
  (contested).
- **Evidence tag:** [S] for unpredictability; [O] for practice · **Confidence:** Medium
- **Observable examples:** ten clips from one podcast, each with its own first line; the same
  explainer tested with three hooks over three weeks.
- **Seen in:** [CS-05](case-studies.md#cs-05-zack-d-films), [CS-16](case-studies.md#cs-16-alex-hormozi), [CS-17](case-studies.md#cs-17-genre-reddit-story--faceless-narration-channels).
- **When it backfires:** mass-produced, repetitive or templated videos are ineligible for YouTube
  monetisation under the "inauthentic content" rule (from 2025-07-15) and penalised for
  originality on other platforms (PLT-08, PLT-11); quality drops train viewers to swipe.
- **Apply it ethically:** vary real content, not just thumbnails; keep a quality floor; never
  re-upload others' work. **Relevance for MoneyPrinter:** automated pipelines are exactly the
  case the inauthentic-content rule targets; every video needs real variation and value (see
  F-41 in [content formats](content-formats.md)).

---

## Combining patterns

Successful cases usually stack three to four patterns, one per job [H]:

| Job | Typical pattern choices |
|-----|------------------------|
| Stop the scroll (first second) | VP-06 curiosity gap, VP-15 scale, VP-21 conflict, VP-20 text premise, VP-16 illusion |
| Hold to the end | VP-18 stakes, VP-13 reveal, VP-14 process, VP-08 series |
| Make it shareable | VP-04 utility, VP-05 identity, VP-02 warmth, VP-03 humour |
| Bring them back | VP-08 series, VP-27 ritual, VP-09 brand character |

Example stack (original): a 30-second video about why old bridges have expansion gaps: text
premise (VP-20) plus a concrete question (VP-06) in the first frame, a time-lapse of a gap
opening in summer heat (VP-14), and a closing line that a civil engineer viewer would send to a
friend (VP-04). Check each layer against [hooks](../research/hooks.md) and
[retention](../research/retention.md) before scripting.

---

## Sources

Web sources accessed 2026-12-20 via search-result summaries ("(via search summary)" applies to each).

**Short-video and sharing studies with retrieved URLs**
1. Ling, C., Blackburn, J., De Cristofaro, E., & Stringhini, G. (2022). [Slapping Cats, Bopping Heads, and Oreo Shakes: Understanding Indicators of Virality in TikTok Short Videos](https://arxiv.org/abs/2111.02452v1). ACM WebSci '22. arXiv record; also [NSF PAR record](https://par.nsf.gov/biblio/10399977) (via search summary).
2. Violot, C., Elmas, T., Bilogrevic, I., & Humbert, M. (2024). [Shorts vs. Regular Videos on YouTube: A Comparative Analysis of User Engagement and Content Creation Trends](https://arxiv.org/abs/2403.00454). ACM WebSci '24. Also [Google Research listing](https://research.google/pubs/shorts-vs-regular-videos-on-youtube-a-comparative-analysis-of-user-engagement-and-content-creation-trends/) and [arXiv HTML v1](https://arxiv.org/html/2403.00454v1) (via search summary). A third-party summary at [alphaXiv](https://www.alphaxiv.org/overview/2403.00454) gives median-view figures we could not verify; not used.
3. Tellis, G. J., MacInnis, D. J., Tirunillai, S., & Zhang, Y. (2019). What drives virality (sharing) of online digital content? The critical role of information, emotion, and brand prominence. *Journal of Marketing*, 83(4), 1–20. [AMA "JM Insights in the Classroom"](https://www.ama.org/2020/06/11/what-drives-virality-sharing-of-online-digital-content-the-critical-role-of-information-emotion-and-brand-prominence), 2020-06-11; [AMA research insight](https://ama.org/research-insights/research-insight-what-drives-sharing-of-digital-content); [EurekAlert news release](https://www.eurekalert.org/news-releases/858239); [Phys.org, "The hidden secrets of creating a viral YouTube ad"](https://phys.org/news/2019-06-hidden-secrets-viral-youtube-ad.html), 2019-06 (via search summary).
4. Klug, D., Qin, Y., Evans, M., & Kaufman, G. (2021). [Trick and Please. A Mixed-Method Study On User Assumptions About the TikTok Algorithm](https://www.aminer.org/pub/60d6fbc291e011fcba739849/trick-and-please-a-mixed-method-study-on-user-assumptions-about-the). ACM WebSci '21, 84–92. [Crossref record](https://api.crossref.org/works/10.1145%2F3447535.3462512) (via search summary).
5. Rathje, S., Van Bavel, J. J., & van der Linden, S. (2021). [Out-group animosity drives engagement on social media](https://pmc.ncbi.nlm.nih.gov/articles/8256037). *PNAS*, 118(26). Also [ADS abstract](https://ui.adsabs.harvard.edu/abs/2021PNAS..11824292R/abstract) and [University of Cambridge story](https://www.cam.ac.uk/stories/viralpolitics) (via search summary).
6. [Revisiting Algorithmic Audits of TikTok: Poor Reproducibility and Short-term Validity of Findings](https://arxiv.org/pdf/2504.18140), arXiv preprint, 2025 (title only seen; via search summary).
7. [View Growth Dynamics and Early Popularity Prediction of TikTok Videos](https://globalresearchspace.com/space?star=W7240933210), Zenodo record, 2026 (non-peer-reviewed; via search summary).
8. [short-video-virality: which content features correlate with TikTok videos beating their account's expected popularity](https://github.com/lou1sxluv2302/short-video-virality), GitHub, pre-registered correlational project (non-peer-reviewed; via search summary).
9. [Counting How the Seconds Count: Understanding TikTok](https://dprg.cs.uiuc.edu/data/files/2026/TikTok-CHI2026.pdf), CHI 2026 paper PDF (title only seen; not used for claims; via search summary).

**Sharing and emotion findings held in other KB files (sources listed there)**
- Berger & Milkman (2012); Berger (2011); the two failed replications of Berger (2011); Berger (2014) — see [PSY-24, PSY-25](../research/psychology.md).
- Salganik, Dodds & Watts (2006) and herding — see [PSY-22, PSY-23](../research/psychology.md).
- Platform signals, engagement bait and originality rules — see [PLT-02, PLT-04, PLT-05, PLT-07, PLT-08, PLT-10, PLT-11, PLT-12](../research/platform-algorithms.md), [IGR-03](../research/instagram-reels.md), [YTS-07, YTS-09](../research/youtube-shorts.md).
- Case-level sources (MrBeast guide, Khaby Lame, Jenny Hoyos, YouTube inauthentic-content rule, etc.) — see [case studies, Sources](case-studies.md#sources).

**Bibliographic references (no URL retrieved this session; verify before quoting)**
- Akpinar, E., & Berger, J. (2017). Valuable virality. *Journal of Marketing Research*, 54(2).
- Abidin, C. (2021). Mapping internet celebrity on TikTok: Exploring attention economies and visibility labours. *Cultural Science Journal*, 12(1).
- Barrett, L. F., Adolphs, R., Marsella, S., Martinez, A. M., & Pollak, S. D. (2019). Emotional expressions reconsidered. *Psychological Science in the Public Interest*, 20(1).
- Brady, W. J., Wills, J. A., Jost, J. T., Tucker, J. A., & Van Bavel, J. J. (2017). Emotion shapes the diffusion of moralized content in social networks. *PNAS*, 114(28).
- Brady, W. J., McLoughlin, K., Doan, T. N., & Crockett, M. J. (2021). How social learning amplifies moral outrage expression in online social networks. *Science Advances*, 7(33).
- Chen, Z., & Berger, J. (2013). When, why, and how controversy causes conversation. *Journal of Consumer Research*, 40(3).
- Cheng, J., Adamic, L., Dow, P. A., Kleinberg, J., & Leskovec, J. (2014). Can cascades be predicted? *Proceedings of WWW '14*.
- Glocker, M. L., et al. (2009). Baby schema in infant faces induces cuteness perception and motivation for caretaking in adults. *Ethology*, 115(3).
- Guadagno, R. E., Rempala, D. M., Murphy, S., & Okdie, B. M. (2013). What makes a video go viral? An analysis of emotional contagion and Internet memes. *Computers in Human Behavior*, 29(6).
- Itti, L., & Baldi, P. (2009). Bayesian surprise attracts human attention. *Vision Research*, 49(10).
- Jack, R. E., Garrod, O. G. B., Yu, H., Caldara, R., & Schyns, P. G. (2012). Facial expressions of emotion are not culturally universal. *PNAS*, 109(19).
- Keltner, D., & Haidt, J. (2003). Approaching awe, a moral, spiritual, and aesthetic emotion. *Cognition and Emotion*, 17(2).
- Martin, T., Hofman, J. M., Sharma, A., Anderson, A., & Watts, D. J. (2016). Exploring limits to prediction in complex social systems. *Proceedings of WWW '16*.
- McGraw, A. P., & Warren, C. (2010). Benign violations: Making immoral behavior funny. *Psychological Science*, 21(8).
- Myrick, J. G. (2015). Emotion regulation, procrastination, and watching cat videos online: Who watches Internet cats, why, and to what effect? *Computers in Human Behavior*, 52.
- Nelson-Field, K., Riebe, E., & Newstead, K. (2013). The emotions that drive viral video. *Australasian Marketing Journal*, 21(4).
- Pinto, H., Almeida, J. M., & Gonçalves, M. A. (2013). Using early view patterns to predict the popularity of YouTube videos. *Proceedings of WSDM '13*.
- Poerio, G. L., Blakey, E., Hostler, T. J., & Veltri, T. (2018). More than a feeling: ASMR is characterized by reliable changes in affect and physiology. *PLoS ONE*, 13(6).
- Robertson, C. E., Pröllochs, N., Schwarzenegger, K., Pärnamets, P., Van Bavel, J. J., & Feuerriegel, S. (2023). Negativity drives online news consumption. *Nature Human Behaviour*, 7.
- Rozenblit, L., & Keil, F. (2002). The misunderstood limits of folk science: An illusion of explanatory depth. *Cognitive Science*, 26(5).
- Schellewald, A. (2021). Communicative forms on TikTok: Perspectives from digital ethnography. *International Journal of Communication*, 15.
- Shifman, L. (2012). An anatomy of a YouTube meme. *New Media & Society*, 14(2).
- Szabo, G., & Huberman, B. A. (2010). Predicting the popularity of online content. *Communications of the ACM*, 53(8).
- Tamir, D. I., & Mitchell, J. P. (2012). Disclosing information about the self is intrinsically rewarding. *PNAS*, 109(21).
- Vizcaíno-Verdú, A., & Abidin, C. (2022). Music challenge memes on TikTok: Understanding in-group storytelling videos. *International Journal of Communication*, 16.
- Wang, Y. (2020). Humor and camera view on mobile short-form video apps influence user experience and technology-adoption intent, an example of TikTok (DouYin). *Computers in Human Behavior*, 110.
- Yeung, A., Ng, E., & Abi-Jaoude, E. (2022). TikTok and attention-deficit/hyperactivity disorder: A cross-sectional study of social media content quality. *Canadian Journal of Psychiatry*, 67(12).
- Zajonc, R. B. (1968). Attitudinal effects of mere exposure. *Journal of Personality and Social Psychology*, 9(2, Pt. 2).
- Zickfeld, J. H., et al. (2019). Kama muta: Conceptualizing and measuring the experience often labelled being moved across 19 nations and 15 languages. *Emotion*, 19(3).
- Zulli, D., & Zulli, D. J. (2022). Extending the Internet meme: Conceptualizing technological mimesis and imitation publics on the TikTok platform. *New Media & Society*, 24(8).

---

## Open questions / gaps

1. **No causal study of short-video patterns.** We found no randomised test showing that adding
   a pattern (loop, text premise, trend sound) to the same video raises watch time or shares.
   Every VP entry is a candidate for `experiments/experiments.md` (planned) using A/B
   uploads or platform test tools where they exist.
2. **Loops (VP-07)** have no academic evidence and their metric value changed with YouTube's
   2025 view definition; test against *engaged views* and average view duration, not raw views.
3. **Full texts not read:** Ling et al. 2022 (results on the algorithm hypothesis and specific
   visual features), Klug et al. 2021 (posting time and hashtag results), the 2025 TikTok audit
   reproducibility preprint, and the CHI 2026 TikTok paper. Read them and update VP-20,
   VP-10 and the study table.
4. **Bibliographic references** without URLs (Chen & Berger 2013, Brady 2017/2021, Robertson
   2023, Myrick 2015, Poerio 2018, Yeung 2022 and others) need URL retrieval and a check of exact
   figures before any are quoted in public work.
5. **Short-video sharing motives** remain under-researched compared with news and tweets
   (PSY-26). Studies using platform data (sends, saves) would change several tags.
6. **Non-English markets** (Douyin, Kuaishou, India, Brazil, Indonesia) are missing; patterns such
   as VP-19 may behave differently there.
7. **Patterns not yet written up:** music and dance trends as a creator category, nostalgia,
   "storytime" confession formats, live-stream highlight culture, and AI-generated spectacle (now
   subject to disclosure rules, PLT-12).
8. **Contradictions to resolve with data:** follower count as strongest predictor (Ling et al.)
   vs. TikTok's "not a direct factor" statement; information hurts ad sharing (Tellis) vs.
   practical value helps news sharing (Berger & Milkman); volume vs. fewer, better pieces (VP-28).
