# Hooks — Evidence Base (first frame, first second, first three seconds)
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: what is known, and how well, about the opening of a short-form video: the first frame, the first 1–3 seconds, hook modalities, hook categories, platform metrics that measure the hook, practitioner frameworks and ethical limits. This is the evidence file behind the hook library; it does not contain the library itself.
> Related: [retention](./retention.md) · [psychology](./psychology.md) · [attention](./attention.md) · [editing](./editing.md) · [hook library](../databases/hook-library.md) · [retention analysis framework](../frameworks/retention-analysis.md)

---

## How to read this file (method and limits of this pass)

- Evidence tags follow [CONVENTIONS.md](../CONVENTIONS.md): **[V]** platform-stated, **[S]** strong/replicated research, **[M]** single study or disclosed-method industry data, **[O]** practitioner opinion, **[H]** our hypothesis.
- **Research limits for this pass (2026-12-20):** direct page fetching was blocked for the main platform hosts (ads.tiktok.com, support.google.com, kantar.com) by the session's network allowlist, and the shared web-search budget ran out part-way through. As a result:
  - Every web source below was seen **as a search-result summary**, not read in full. Each is marked "(via search summary)". Exact wording may differ from the original page.
  - Peer-reviewed papers marked "(not retrieved this session)" are cited from the established literature by author, year, title and journal. Their URLs/DOIs were not retrieved, so none are given. Only their core, well-known findings are used; check the paper before quoting any number.
- A hook that stops the scroll is only half the job. What happens after the hook is covered in [retention.md](./retention.md).

### Summary of the strongest conclusions

1. Every platform that gives creative guidance says to front-load: show the point, the subject or the value immediately. The *window* they name varies from "one second" to "3–6 seconds"; no platform publishes a hard threshold for organic content (HOOK-R-04).
2. The numbers behind "the first seconds matter most" come mainly from **ad recall** research commissioned by platforms (TikTok, Facebook). They support front-loading but do not measure organic completion (HOOK-R-05).
3. The hook is a **promise**. A hook that stops viewers but is not paid off produces a stop-then-leave pattern: good "viewed vs swiped away", poor retention after second 3–5 (HOOK-R-01, HOOK-R-02, HOOK-R-11).
4. Two official, named metrics isolate the hook: YouTube's **Viewed (vs swiped away)** and Instagram's **Reels skip rate** (share of views skipped within the first 3 seconds). Since 2025 both YouTube Shorts and Instagram count a "view" when playback starts (replays included), so raw views no longer measure the hook (HOOK-R-08, HOOK-R-09, HOOK-R-10).
5. Two popular "rules" are contested: (a) *cut fast in the first seconds* (Snap data found the opposite for one ad category; TV research finds within-scene edits help but cuts to unrelated scenes cost processing capacity), and (b) *brand early* (Google says yes; eye-tracking/zapping research finds prominent early branding increases avoidance) (HOOK-R-06, HOOK-R-13).

---

## A. What a hook is and how it relates to the rest of the video

### HOOK-R-01: The hook is a promise that the body must keep
- **What:** The opening seconds tell the viewer what kind of video this is and what they will get for staying. Practitioners from very different niches agree that the hook's job is to set an expectation the rest of the video confirms, not merely to stop the thumb.
- **How it works:** From the first frame and first line, the viewer forms a prediction ("this will show me X", "this will end with Y"). They keep watching while the expected value of staying beats the value of the next video in the feed. They leave when the prediction is broken, when the promised value has been delivered and nothing new is promised, or when the promised value feels too far away.
- **Why it works:** Curiosity is motivated by a perceived gap between what one knows and wants to know, and it only motivates while the gap seems closable (information-gap theory, Loewenstein 1994 — see HOOK-R-24). Advertising research finds that moment-to-moment entertainment value keeps viewers watching commercials, while high moment-to-moment information value made them more likely to stop, with the two interacting (Woltman Elpers, Wedel & Pieters 2003 — see [retention RET-15](./retention.md)). The leaked MrBeast production guide describes the first minute of a long-form video as the place where the expectation created by the thumbnail must be confirmed; Brendan Kane separates a "hook point" from clickbait by whether it delivers substance; Jenny Hoyos describes promising in the hook and delivering quickly.
- **When to use:** Always. Write the payoff first, then write the hook that promises exactly that payoff.
- **When NOT to use:** Never write a hook for a payoff the video does not contain, or that arrives only in a follow-up "part 2".
- **Example:** Hook text "This $4 brush removes rust in one pass". If the footage shows three passes, change the promise ("…in under a minute") rather than hoping viewers will not notice.
- **Evidence:** [O] (consistent practitioner consensus) with [M]/[S] support for the mechanism · **Confidence:** High
- **Sources:** [How to succeed in MrBeast production (leaked PDF)](https://gwern.net/doc/economics/advertising/2024-mrbeast-howtosucceedinmrbeastproduction.pdf), hosted by gwern.net, 2024, accessed 2026-12-20 (via search summary); [Simon Willison's Weblog: How to succeed in MrBeast production](https://simonwillison.net/2024/Sep/15/how-to-succeed-in-mrbeast-production/), 2024-09-15, accessed 2026-12-20 (via search summary); [Hook Point summary](https://www.blinkist.com/en/books/hook-point-en), Blinkist, n.d., accessed 2026-12-20 (via search summary); Loewenstein (1994), Psychological Bulletin (not retrieved this session).

### HOOK-R-02: Hook–content mismatch causes early drop-off
- **What:** When the opening promises something the next few seconds do not begin to deliver, the typical result is a steep fall in the retention curve right after the hook, even though the hook itself "worked" (viewers stopped).
- **How it works:** Watching is a two-stage decision. Stage 1 (stop): the first frame/second earns a pause. Stage 2 (stay): seconds ~2–8 must show that the promise is real and on its way. A mismatched hook passes stage 1 and fails stage 2. Common mismatches: the visual hook is about one thing and the spoken line about another; the hook's energy (loud, fast) does not match the body (slow talking head); the hook promises a result but the body opens with background.
- **Why it works:** A violated expectation without an explanation is read as bait. Zapping research shows that low moment-to-moment entertainment value predicts stopping (and, in commercials, dense information increased stopping) (Woltman Elpers et al. 2003). Platforms that rank on watch time and satisfaction (see [retention](./retention.md)) have no reason to keep promoting a video that people stop on and then abandon.
- **When to use:** As a diagnostic: if "viewed vs swiped away" (or the first-second retention) is good but the curve collapses between seconds 3 and 8, suspect a mismatch before you suspect the topic.
- **When NOT to use:** Do not over-read small dips; some early loss is unavoidable because some viewers stop on anything that moves.
- **Example:** A video opens on a dramatic kitchen fire (visual hook) but the voice says "Three tips for meal prep". Viewers who stopped for the fire leave at second 3; viewers who wanted meal prep never stopped. Fix: open on the meal-prep result, or make the video about the fire.
- **Evidence:** [H] (our synthesis), supported by [M] (zapping research) and [O] (practitioners) · **Confidence:** Medium
- **Sources:** Woltman Elpers, Wedel & Pieters (2003), Journal of Marketing Research (not retrieved this session); [Understand your YouTube content performance](https://support.google.com/youtube/answer/12220281), YouTube Help, n.d., accessed 2026-12-20 (via search summary).

### HOOK-R-03: The first frame works before the video "starts"
- **What:** In autoplay feeds, the first frame is judged in a fraction of a second, often before sound registers. Facebook-commissioned research by Fors Marsh Group (reported 2016) found that people could recall mobile feed content at a statistically significant rate after **0.25 seconds** of exposure, and Facebook's own data put average time spent with a piece of feed content at **1.7 seconds on mobile vs 2.5 seconds on desktop**.
- **How it works:** Scrolling viewers sample the feed glance by glance. A frame with one clear subject, a face, visible motion or large readable text gives an immediate reason to pause. A logo slate, a black fade-in or a cluttered wide shot gives none.
- **Why it works:** Visual salience and faces capture attention before deliberate evaluation (see HOOK-R-12 and [attention](./attention.md)). The feed sets a very low time budget for that first judgement.
- **When to use:** Design frame 1 as a standalone image: subject large and centred, contrast high, text (if any) readable at phone size, no transition in.
- **When NOT to use:** Do not cram everything into frame 1; one clear idea beats three competing ones. The figures above are 2016 Facebook data and should not be quoted as current TikTok or Shorts facts.
- **Example:** A woodworking short starts on the finished, glossy table in close-up with the text "Built from pallets", instead of a black screen fading up to a wide garage shot.
- **Evidence:** [M] (dated 2016; platform-commissioned, method not reviewed) · **Confidence:** Medium
- **Sources:** [Facebook: Why mobile video ads must work fast](https://www.marketingdive.com/news/facebook-why-mobile-video-ads-must-work-fast/446217/), Marketing Dive, c. 2016–2017 (exact date not shown), accessed 2026-12-20 (via search summary); [Brands have split second to connect with mobile users](https://www.mediapost.com/publications/article/268748/brands-have-split-second-to-connect-with-mobile-us.html), MediaPost, 2016, accessed 2026-12-20 (via search summary).

### HOOK-R-04: What platforms officially say about the hook window — front-load, but no magic number
- **What:** Platform creative guidance consistently says to front-load, but names different windows:
  - **TikTok** (Ads Help Centre, creative best practices): introduce the content proposition **in the first 3 seconds** for better recall and awareness; TikTok guidance also says to prioritise the hook in the **first 6 seconds** using suspense, surprise or other emotion.
  - **TikTok SMB Creative Playbook:** "the first **3–6 seconds** of your video are crucial", and the hook should be tied to the message and narrative.
  - **TikTok Creative Center** notes that its playbook observations are not rules that must be followed.
  - **Google/YouTube ABCD framework:** "Attract" — hook and hold attention from the start.
  - **Meta** (via trade press): put the most important visuals in the first second; put the message up front because later information may be missed.
  - **Practitioners on YouTube's own blog:** Jenny Hoyos: "I really do think you have one second to hook someone, especially on Shorts."
- **How it works:** All of these say the same thing at different resolutions: the viewer must know *what this is and why to stay* almost immediately.
- **Why it works:** Feed viewing gives each video a tiny time budget (HOOK-R-03); ad-recall data shows most effect accrues early (HOOK-R-05).
- **When to use:** Treat "1 second to stop, 3 seconds to understand the promise, 6 seconds to start delivering" as a working design target ([H]), not a platform rule.
- **When NOT to use:** Do not quote "3 seconds" as an algorithm threshold. None of the sources says the ranking system uses a 3-second cut-off for organic posts. Most of this guidance is written for **ads**.
- **Example:** A 25-second recipe: second 0 shows the finished dish being cut; by second 2 the voice says "Crispy chicken, no oil, 12 minutes"; by second 5 the first step is on screen.
- **Evidence:** [V] (platforms' own statements; mostly ad guidance) · **Confidence:** High that platforms recommend front-loading; Low that any specific number is a threshold.
- **Sources:** [Creative best practices for performance ads](https://ads.tiktok.com/help/article/creative-best-practices), TikTok Ads Help Centre, n.d., accessed 2026-12-20 (via search summary); [SMB Creative Playbook (PDF)](https://ads.tiktok.com/business/library/SMB_Creative_Playbook.pdf), TikTok for Business, n.d., accessed 2026-12-20 (via search summary); [About the ABCDs of effective video ads](https://support.google.com/google-ads/answer/14783551), Google Ads Help, n.d., accessed 2026-12-20 (via search summary); [Facebook's 11 tips for better video ads](https://www.searchenginejournal.com/facebooks-11-tips-for-better-video-ads/416559/), Search Engine Journal, 2021, accessed 2026-12-20 (via search summary); [YouTube Shorts deep dive (Jenny Hoyos and Todd Sherman)](https://blog.youtube/creator-and-artist-stories/youtube-shorts-deep-dive/), YouTube Official Blog, n.d., accessed 2026-12-20 (via search summary).

### HOOK-R-05: The front-loading numbers come from ad-recall research, not organic retention
- **What:** The most quoted figures:
  - TikTok *Creative Codes* (May 2023): **90% of ad recall impact and ~80% of awareness impact are captured within the first 6 seconds**. TikTok's footnotes cite a TikTok "Value of View" analysis (2020) and a TikTok Marketing Science Global Creative First Study conducted by Ipsos (2022); a TikTok Pulse page attributes a similar figure to a MediaScience study.
  - Facebook (c. 2016): on mobile, **47% of a video campaign's value is delivered in the first 3 seconds and 74% in the first 10 seconds**; a Nielsen-based Facebook figure said 38% of brand recall, 23% of awareness and 25% of purchase intent came from impressions **under 2 seconds**.
  - A third-party summary claims "over 63% of the highest-CTR TikTok ads highlight the key message in the first 3 seconds". **(unverified stat)** — not traced to TikTok's original document.
- **How it works:** These studies measure brand recall, awareness or ad value as a function of exposure time. Because most viewers see only the first seconds, most of the measurable effect sits there.
- **Why it works:** The audience shrinks every second, so whatever is shown first is seen by the most people.
- **When to use:** As support for front-loading the core idea and the subject.
- **When NOT to use:** Do not cite them as evidence about organic completion rates, watch time or the For You algorithm. They are platform-commissioned and their methods were not reviewed here.
- **Example:** For a sponsored integration in a creator video, show the product in use while stating the one benefit in the first 3–6 seconds instead of saving it for the end card.
- **Evidence:** [M] (platform-commissioned; methods not inspected) · **Confidence:** Medium (for ads); Low (for organic content)
- **Sources:** [Creative Codes (May 2023, PDF)](https://www.tiktok.com/business/library/Creative_Codes_May_2023.pdf), TikTok for Business, 2023-05, accessed 2026-12-20 (via search summary); [The power of TikTok Pulse](https://www.tiktok.com/business/en/blog/power-of-tiktok-pulse), TikTok for Business, n.d., accessed 2026-12-20 (via search summary); [Facebook releases new guide to help advertisers maximize video ad performance](https://www.socialmediatoday.com/news/facebook-releases-new-guide-to-help-advertisers-maximize-video-ad-performan/450818), Social Media Today, c. 2017, accessed 2026-12-20 (via search summary); [Facebook IQ video one-sheeter (UK, PDF)](https://iabeurope.eu/wp-content/uploads/facebookiq_video_one_sheeter_uk.pdf), IAB Europe, n.d., accessed 2026-12-20 (via search summary).

### HOOK-R-06: "Brand early" is contested
- **What:** Platform ad frameworks recommend early branding: Google's ABCD has a dedicated "Brand" step (brand early and throughout). TikTok's Creative Codes adds a caveat: branding in the first seconds **should be subtle and must not compromise the hook**. Independent eye-tracking and zapping research found that **prominent or long brand presence increases the chance that viewers stop watching**, and that brief, repeated ("pulsed") brand appearances reduce avoidance while keeping brand memory (Teixeira, Wedel & Pieters 2010).
- **How it works:** A logo or a "sponsored by" line signals "this is an ad / a pitch", which triggers avoidance in a feed where the viewer chose entertainment. Pulsing keeps each brand exposure short.
- **Why it works:** Persuasion knowledge: once content is classified as advertising, viewers discount it and many leave. The same logic applies to creator self-branding ("Hey guys, welcome back to my channel").
- **When to use:** Brand identity that is *part of the content* (the product doing the interesting thing, the creator's recognisable face) can appear in second 0. Logos, slates and channel intros should be brief and later.
- **When NOT to use:** Do not open on a logo animation or a channel intro on short-form. Do not hide sponsorship disclosure to avoid avoidance; disclosure rules apply regardless.
- **Example:** A sponsored phone-camera short opens on the striking night photo the phone took (product as content), the brand name appears as a small lower-third at second 4 and again at the end.
- **Evidence:** [M] (contested): platform guidance [V] vs one well-cited peer-reviewed study [M]. A Meta-linked claim that ROI is highest when the logo appears within the first 2 seconds was seen only in truncated form **(unverified stat)** · **Confidence:** Medium
- **Sources:** [About the ABCDs of effective video ads](https://support.google.com/google-ads/answer/14783551), Google Ads Help, n.d., accessed 2026-12-20 (via search summary); [Creative Codes (May 2023, PDF)](https://www.tiktok.com/business/library/Creative_Codes_May_2023.pdf), TikTok for Business, 2023-05, accessed 2026-12-20 (via search summary); Teixeira, Wedel & Pieters (2010), "Moment-to-moment optimal branding in TV commercials: Preventing avoidance by pulsing", Marketing Science (not retrieved this session).

### HOOK-R-07: The ABCD "30% sales lift" is a modelled correlation commissioned by Google
- **What:** Google describes the ABCDs (Attract, Brand, Connect, Direct) as associated with a **30% lift in short-term sales likelihood and a 17% lift in long-term brand contribution**, citing a Google/Kantar study, "The Short & the Long of ABCDs Effectiveness" (April 2021, n = 11,000 ads). Kantar's own case study says it built a custom model to identify creative features likely to drive short-term sales and long-term equity, scored 11,000 ads through **Link AI** in one month, and found a strong correlation between the ABCDs and **predicted** sales lift and brand equity. Google's wording varies: the Ads Help page says "as much as" 30%; the 2022 playbook and some summaries say "on average". The 2022 playbook was developed with Ipsos and reviewed by Nielsen Neuro and Kantar.
- **How it works:** An AI model trained on Kantar's ad-testing database predicts outcomes; the ABCD features correlate with the predictions.
- **Why it matters:** It is evidence that ABCD features resemble features of ads that test well in Kantar's system. It is not a measured, causal sales lift from live campaigns, and it is about ads, not creator content.
- **When to use:** Use ABCD as a checklist for branded or sponsored short-form, especially "Attract" (hook) and "Direct" (clear call to action).
- **When NOT to use:** Do not quote "ABCD = +30% sales" as a proven causal effect, and do not apply ad-branding rules to organic entertainment without testing.
- **Example:** A brand team reviewing a Reels ad uses ABCD to check: is there a hook in the first seconds, is the brand present, is there a human connection, is there one clear action?
- **Evidence:** [M] (vendor/platform-commissioned; modelled) · **Confidence:** Medium for ads; Low for organic creator content
- **Sources:** [Validating Google's ABCD framework with the power of artificial intelligence](https://www.kantar.com/north-america/industries/technology-and-telecoms/validating-googles-abcd-framework-with-the-power-of-artificial-intelligence), Kantar, n.d., accessed 2026-12-20 (via search summary); [The ABCDs of effective video ads](https://www.youtube.com/intl/en_ae/ads/abcds-of-effective-video-ads), YouTube Ads, n.d., accessed 2026-12-20 (via search summary); [ABCDs PDF Playbook (April 2022)](https://thinkwithgoogle.com/_qs/documents/15987/ABCDs_PDFPlaybook_April2022_Final.pdf), Think with Google, 2022-04, accessed 2026-12-20 (via search summary); [About the ABCDs of effective video ads](https://support.google.com/google-ads/answer/14783551), Google Ads Help, n.d., accessed 2026-12-20 (via search summary).

---

## B. Metrics that measure the hook

### HOOK-R-08: YouTube Shorts "Viewed (vs swiped away)" is the official hook metric
- **What:** YouTube Studio reports, in the Reach tab and per video, **"Viewed (vs. swiped away): the percentage of times viewers viewed your Shorts versus swiped away."** YouTube publishes **no official benchmark** for it. Todd Sherman (then YouTube's Shorts product lead) described it in 2023 as a useful metric; Buffer's coverage of that interview says a higher value increases the likelihood of a Short being served. YouTube has not said this exact number is a direct ranking input, and Search Engine Journal reports YouTube does not share thresholds to avoid gaming.
- **How it works:** It counts the share of feed impressions where the viewer did not immediately swipe. It mostly reflects the first frame and first moments (plus topic/packaging fit to that viewer).
- **Why it matters:** It separates the *stop* decision from the *stay* decision (HOOK-R-02, HOOK-R-11).
- **When to use:** Compare against **your own channel's history**, not internet "good ranges". Compare Shorts on similar topics and lengths.
- **When NOT to use:** Do not treat third-party "you need 70%+" claims as official; they are creator reports. Do not compare values reported before and after view-counting changes without noting the change (HOOK-R-09).
- **Example:** Two Shorts on the same topic: A has 78% viewed, B 61%. Their bodies are near-identical; A opens on the result, B on the creator saying "So…". The opening is the likely cause; test it again before concluding.
- **Evidence:** [V] (definition) · [O]/[M] (interpretation as ranking input, contested) · **Confidence:** High (definition); Medium (interpretation)
- **Sources:** [Understand your YouTube content performance](https://support.google.com/youtube/answer/12220281), YouTube Help, n.d., accessed 2026-12-20 (via search summary); [Understand your YouTube video reach](https://support.google.com/youtube/answer/9314355), YouTube Help, n.d., accessed 2026-12-20 (via search summary); [How the YouTube Shorts Algorithm Works, According to YouTube](https://buffer.com/resources/youtube-shorts-algorithm/), Buffer, n.d. (covers a 2023 interview), accessed 2026-12-20 (via search summary); [YouTube explains how Shorts algorithm works](https://searchenginejournal.com/youtube-explains-how-shorts-algorithm-works/494953), Search Engine Journal, 2023, accessed 2026-12-20 (via search summary); [YouTube Shorts analytics guide](https://contentstudio.io/blog/youtube-shorts-analytics-guide), ContentStudio (vendor), n.d., accessed 2026-12-20 (via search summary).

### HOOK-R-09: "Views" no longer measure the hook (YouTube definitions changed in 2025 and 2026)
- **What:** From **31 March 2025**, a YouTube Shorts view counts **each time a Short starts to play or replay, with no minimum watch time**. The previous definition (which required some watching) was kept as **"engaged views"**, available in YouTube Analytics (Advanced Mode). YouTube Partner Program eligibility and Shorts revenue sharing stayed on engaged views. A YouTube blog post dated **19 August 2026** (per search summary) extended first-frame view counting across formats and said most analytics remain anchored on engaged views.
- **How it works:** A "view" is now essentially an impression that started playing. The gap between views and engaged views is roughly the number of plays that were abandoned early.
- **Why it matters:** View totals rose without any change in content quality. To judge a hook, use *viewed vs swiped away* and the *engaged views ÷ views* ratio, not raw views.
- **When to use:** When comparing Shorts across time, record which definition was in force. When reporting performance to clients, report engaged views alongside views.
- **When NOT to use:** Do not compare pre-April-2025 Shorts view counts with later ones as if they measured the same thing.
- **Example:** A creator's Shorts views jumped 40% in April 2025 while engaged views were flat. Nothing about the hooks improved; the counter changed.
- **Evidence:** [V] (dated 2025-03 and 2026-08) · **Confidence:** High (2025 change); Medium (2026 details — seen only in a search summary; verify on the Help Centre)
- **Sources:** [YouTube is changing how YouTube Shorts views are counted](https://techcrunch.com/2025/03/26/youtube-is-changing-how-youtube-shorts-views-are-counted), TechCrunch, 2025-03-26, accessed 2026-12-20 (via search summary); [YouTube is making Shorts views go up](https://www.tubefilter.com/2025/03/26/youtube-shorts-views-counting-stats/), Tubefilter, 2025-03-26, accessed 2026-12-20 (via search summary); [How engagement metrics are counted](https://support.google.com/youtubecreatorstudio/answer/2991785), YouTube Creator Studio Help, n.d., accessed 2026-12-20 (via search summary); [Engaged views explained](https://blog.youtube/inside-youtube/engaged-views-youtube-explained/), YouTube Official Blog, 2026-08-19 (per search summary), accessed 2026-12-20 (via search summary).

### HOOK-R-10: Instagram — skip rate measures the hook; watch time, likes per reach and sends per reach measure what follows
- **What:** In January 2025, Instagram head Adam Mosseri named **watch time, likes and sends** as the three most important ranking signals and told creators to watch **average watch time, likes per reach and sends per reach**. He said the *rate* matters more than the count, and that sends per reach correlates with reach more than anything else in his experience; reports of his comments say likes matter somewhat more for reaching followers and sends for reaching non-followers. In a later conversation he said Instagram weighs watch time **less than competitors do**, while still caring about it. Instagram also exposes a direct hook metric: **Reels skip rate**, the percentage of Reel views where the viewer skipped within the **first 3 seconds**. It replaced the older "view rate" metric in Insights (reported 2025, alongside a per-second Reels retention chart) and was added to the Instagram Insights API in December 2025, aligned with Ads Manager reporting.
- **How it works:** Skip rate measures the stop decision directly. A weak opening also reduces average watch time directly, and reduces likes/sends per reach indirectly because fewer people see the part worth liking or sending.
- **Why it matters:** On Instagram, a hook that holds attention but produces nothing worth *sending* is less valuable than on a watch-time-driven feed. Hooks that set up something shareable ("send this to the friend who…" moments, useful reveals) fit Instagram's stated signals.
- **When to use:** Evaluate Reels hooks on skip rate (stop), the retention chart and average watch time (stay) *and* sends per reach — not on views, which since 2025 count plays and replays.
- **When NOT to use:** Do not assume TikTok or YouTube weigh signals the same way; Mosseri's statement contrasts Instagram with rivals.
- **Example:** A Reel listing "three airport security mistakes" opens with "The one that got my bag searched is #2" — it holds viewers and the useful payoff is the kind of thing people send to travel companions.
- **Evidence:** [V] (dated 2025-01 for signals; 2025 / 2025-12 for skip rate; reported by trade press and Meta's developer blog) · **Confidence:** Medium-High
- **Sources:** [Instagram API updates](https://developers.facebook.com/blog/post/2025/12/03/instragram-api-updates/), Meta for Developers blog, 2025-12-03, accessed 2026-12-20 (via search summary); [Instagram adds retention insights for Reels](https://www.socialmediatoday.com/news/instagram-adds-retention-insights-reels/758464/), Social Media Today, 2025, accessed 2026-12-20 (via search summary); [Instagram shares algorithm insights for 2025](https://www.socialmediatoday.com/news/instagram-shares-algorithm-2025/738034/), Social Media Today, 2025-01, accessed 2026-12-20 (via search summary); [Instagram algorithm shift: why sends matter more than ever](https://www.searchenginejournal.com/instagram-algorithm-shift-why-sends-matter-more-than-ever/521389/), Search Engine Journal, 2024, accessed 2026-12-20 (via search summary); [Instagram weighs watch time less than rivals; shares key to reaching non-followers: Mosseri](https://www.buzzincontent.com/news/instagram-weighs-watch-time-less-than-rivals-shares-key-to-reaching-non-followers-mosseri-12759750), BuzzInContent, 2025, accessed 2026-12-20 (via search summary).

### HOOK-R-11: Measure the hook in two stages — stop rate and hold rate
- **What:** A practical measurement model for every platform: **stop rate** (did they not swipe? — YouTube's viewed vs swiped away; Instagram's skip rate inverted; on TikTok approximated by the first seconds of the retention curve) and **hold rate** (of those who stopped, how many are still watching at ~3–5 s and at the first payoff?).
- **How it works:** Read the retention graph at three points: the first-second drop (stop failure), the drop between ~1 and ~5 s (promise failure / mismatch), and the slope afterwards (body problem — see [retention](./retention.md)).
- **Why it works:** It turns "my hook is bad" into a specific diagnosis: frame-1 problem, promise problem or delivery problem. TikTok states that whether a viewer finishes a longer video is a strong signal of interest (see [RET-01](./retention.md)), so a hook that wins the stop but loses the hold does not help distribution.
- **When to use:** Every post-mortem; every A/B test of hooks (change only the first 3 seconds, keep the body).
- **When NOT to use:** On very small samples (a few hundred plays): differences of a few points are noise.
- **Example:** Stop rate fine, steep loss at 2–4 s: the first frame works but the spoken line is slow ("Hey guys, so today…"). Cut the line and start mid-sentence on the point.
- **Evidence:** [H] (our method, built on [V] metric definitions) · **Confidence:** Medium
- **Sources:** [Understand your YouTube content performance](https://support.google.com/youtube/answer/12220281), YouTube Help, n.d., accessed 2026-12-20 (via search summary); [How TikTok recommends videos #ForYou](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you), TikTok Newsroom, 2020-06-18, accessed 2026-12-20 (via search summary).

---

## C. Hook modalities (visual, spoken, text, audio, movement)

### HOOK-R-12: Visual hooks — motion onset, faces and salience capture attention first
- **What:** Lab research on attention shows that the **onset of motion** captures attention automatically (Abrams & Christ 2003), that attention is drawn to regions of high visual salience such as contrast, colour and orientation differences (Itti & Koch 2001), and in print advertising that the **pictorial element** captures attention best regardless of size while text captures attention in proportion to its size (Pieters & Wedel 2004). Practitioner Kallaway claims visual hooks are far stronger than spoken ones (a "100×" figure circulates in summaries) **(unverified stat)**.
- **How it works:** Something starting to move, a face looking at the camera, a high-contrast object or an unusual image is processed before the viewer decides anything.
- **Why it works:** Bottom-up (stimulus-driven) attention evolved to notice change and faces. In a feed, it buys the fraction of a second the content then has to use.
- **When to use:** Make second 0 visually specific: the object, action or result itself, close enough to read on a phone.
- **When NOT to use:** Salience is not interest. A flash, shake or random zoom unrelated to the topic captures attention once and then creates a mismatch (HOOK-R-02). The lab studies use static scenes or simple displays; their transfer to feeds is plausible but untested here.
- **Example:** A cleaning short opens with the sponge already moving through a thick layer of grime (motion + contrast + visible result), not with the creator holding up the product.
- **Evidence:** [S] for the attention mechanisms (lab) · [O] for the feed application · **Confidence:** Medium
- **Sources:** Abrams & Christ (2003), "Motion onset captures attention", Psychological Science (not retrieved this session); Itti & Koch (2001), "Computational modelling of visual attention", Nature Reviews Neuroscience (not retrieved this session); Pieters & Wedel (2004), "Attention capture and transfer in advertising: Brand, pictorial, and text-size effects", Journal of Marketing (not retrieved this session); [How to Create a Killer Hook (Impossible to Skip) — digest](https://recapio.com/digest/how-to-create-a-killer-hook-impossible-to-skip-by-kallaway), Recapio (summary of a Kallaway video), n.d., accessed 2026-12-20 (via search summary).

### HOOK-R-13: More cuts in the first seconds is not automatically better (contested)
- **What:** Practitioner advice often says to open with fast cuts and constant movement. Evidence is mixed: an Advertising Week analysis of Snapchat campaign data found that **financial-services ads with zero scene changes in the first three seconds had a 17% higher viewing rate**. Television research is itself nuanced: cuts trigger orienting responses; a faster rate of edits *within the same scene* increased arousal and memory without a significant rise in cognitive load (Lang et al. 2000); but cuts to *unrelated* scenes demanded more processing capacity and produced poorer memory than related cuts (Lang, Geiger, Strickwerda & Sumner 1993); and fast pacing plus arousing content demands more resources, which can interfere with processing of the verbal message (Lang, Potter & Bolls 1999). See [retention RET-12 to RET-14](./retention.md).
- **How it works:** A cut resets the viewer's scene model. Cuts that stay within one scene (new angle, closer shot) refresh attention cheaply; many cuts to unrelated scenes before the viewer knows what the video is about force repeated re-orientation with no anchor.
- **Why it works:** Limited capacity: the viewer must first understand *what this is*; scene changes before that point compete with comprehension.
- **When to use:** Let the opening shot hold long enough to be understood (often 1–2 s) when the hook depends on understanding (a claim, a problem, a demonstration). Use rapid cuts when the hook *is* energy or spectacle (sports, montage teasers).
- **When NOT to use:** Do not apply the Snap figure across categories; it is one category, from an industry analysis whose method was not reviewed.
- **Example:** A budgeting tip opens on one steady shot of a phone banking screen with the overspent amount circled for 2 s, then cuts. A skateboard compilation opens on four 0.4-second tricks.
- **Evidence:** [M] (contested): one industry analysis + lab pacing research vs [O] practitioner advice · **Confidence:** Medium
- **Sources:** [Getting Savvy on Snap: Creative Components for Successful Ad Campaigns](https://advertisingweek.com/getting-savvy-on-snap-creative-components-for-successful-ad-campaigns/), Advertising Week, n.d., accessed 2026-12-20 (via search summary); [The effects of edits on arousal, attention, and memory for television messages (record)](https://scholars.cityu.edu.hk/en/publications/the-effects-of-edits-on-arousal-attention-and-memory-for-televisi/), Lang, Zhou, Schwartz, Bolls & Potter, Journal of Broadcasting & Electronic Media 44(1), 2000, accessed 2026-12-20 (via search summary); [The effects of related and unrelated cuts on television viewers' attention, processing capacity, and memory (record)](https://scilit.com/publications/9e903f69b2eb53c627dfcd43c49c48f2), Lang, Geiger, Strickwerda & Sumner, Communication Research 20(1), 1993, accessed 2026-12-20 (via search summary); [Something for nothing: Is visual encoding automatic? (record)](https://ibl.kb.nl/article/0000000121451//2/46), Lang, Potter & Bolls, Media Psychology, 1999, accessed 2026-12-20 (via search summary).

### HOOK-R-14: Text hooks — design for sound-off, size for the phone
- **What:** Meta's guidance says to prepare for **sound-off viewing with captions and on-screen text**, while still using audio or voiceover for people who listen. A review of more than 100 studies concluded that captions improve comprehension of, attention to and memory for video, not only for deaf or hard-of-hearing viewers (Gernsbacher 2015); a critic notes that much of that evidence comes from second-language viewers, college students or self-report, so "benefits everyone" may overstate it for native-language viewers. Two widely repeated numbers are **not traceable** to an original source here: "85% of Facebook videos are watched without sound" **(unverified stat)** and "sound-off-designed ads perform 4.8× better" **(unverified stat)**.
- **How it works:** A short text line on frame 1 states the promise for viewers who have not yet turned on sound or who never will. In advertising, text attracts attention in proportion to its size (Pieters & Wedel 2004).
- **Why it works:** It removes dependence on a single channel; the viewer can decide to stay in the time it takes to read 3–8 words.
- **When to use:** Almost always on Reels/Facebook; usually on TikTok and Shorts too. Keep it to one idea, large, high-contrast, away from the platform interface.
- **When NOT to use:** Do not put a full sentence on screen that duplicates the narration word-for-word *and* competes with a busy visual: multimedia research finds redundant on-screen text can hurt comprehension when visuals also need attention (see HOOK-R-17 and [retention RET-22](./retention.md)). Do not cover the subject's face or the key action.
- **Example:** Frame 1 text: "Your oven light is lying to you" over a close-up of an oven thermometer reading 30° lower than the dial.
- **Evidence:** [V] (Meta guidance, via trade press) · [S] (captions research) · **Confidence:** High for "include text"; the stats above are unverified.
- **Sources:** [Meta shares key video ad tips](https://www.socialmediatoday.com/news/Meta-Shares-Key-Video-Ad-Tips/638814/), Social Media Today, n.d., accessed 2026-12-20 (via search summary); [Facebook's 11 tips for better video ads](https://www.searchenginejournal.com/facebooks-11-tips-for-better-video-ads/416559/), Search Engine Journal, 2021, accessed 2026-12-20 (via search summary); Gernsbacher (2015), "Video captions benefit everyone", Policy Insights from the Behavioral and Brain Sciences (not retrieved this session); Pieters & Wedel (2004), Journal of Marketing (not retrieved this session).

### HOOK-R-15: Spoken hooks — the first line carries the promise on sound-on platforms
- **What:** TikTok and Snapchat position themselves as **sound-on** environments (Snap's best-practice list includes "Design for sound on"; TikTok's creative guidance pairs the hook with sound and captions), while Meta tells advertisers to plan for sound-off. The practical resolution is to make the spoken first line and the on-screen text carry the same promise. Jenny Hoyos reportedly writes the **hook and the final line first** and fills the middle afterwards (via third-party summaries of her interviews).
- **How it works:** The first spoken words are processed alongside the first frame. A line that starts with the point ("This is the cheapest way to…") gives sound-on viewers a reason to stay; filler ("Hey guys, so…") spends the most valuable second on nothing.
- **Why it works:** Conversational, direct address improves engagement and learning in multimedia research (personalization principle — see [retention RET-23](./retention.md)). Writing hook and ending together keeps promise and payoff matched (HOOK-R-01).
- **When to use:** Open mid-thought, on the claim, question or stakes. Keep the first sentence short enough to finish within ~2 seconds.
- **When NOT to use:** Do not rely on the voice alone when the platform's audience often watches muted (Reels, Facebook).
- **Example:** Instead of "Today I'm going to show you how I organise my fridge", open with "Your fridge door is the worst place for milk."
- **Evidence:** [V] (platform sound guidance, via search summaries) · [O] (Hoyos process) · **Confidence:** Medium
- **Sources:** [Snapchat provides new tips on how to create effective Snap ad campaigns](https://www.socialmediatoday.com/news/snapchat-provides-new-tips-on-how-to-create-effective-snap-ad-campaigns/647661), Social Media Today, n.d., accessed 2026-12-20 (via search summary); [Video advertising guide](https://ads.tiktok.com/business/en/guides/video-advertising-guide), TikTok for Business, n.d., accessed 2026-12-20 (via search summary); [Jenny Hoyos episode](https://podcast.creatorscience.com/jenny-hoyos/), Creator Science podcast, n.d., accessed 2026-12-20 (via search summary).

### HOOK-R-16: Audio hooks — recognisable sound helps; sudden loudness backfires
- **What:** Facebook internal research (c. 2016) found that when feed video ads **unexpectedly got loud, 80% of people reacted negatively toward both the platform and the brand**. Practitioners use recognisable trending sounds, a distinctive first sound effect, or a beat drop timed to the visual reveal as audio hooks.
- **How it works:** A familiar sound signals a known format and sets expectations; a distinctive sound at second 0 (a crack, a pour, a click) can draw attention to the visual. Startling loudness creates a negative association.
- **Why it works:** Sudden sound onsets trigger orienting responses (see [retention RET-12](./retention.md)), but an aversive startle attaches negative feeling to whatever caused it.
- **When to use:** Diegetic sound that *is* the hook (the sizzle, the snap, the crowd reaction); trending audio when the format genuinely fits the content.
- **When NOT to use:** No jump-scare volume spikes, no loud stingers on frame 1 to "wake people up". Do not choose a trending sound whose meaning conflicts with the video.
- **Example:** A knife-sharpening short opens on the clean "ting" of the blade leaving the stone, mixed at normal level, at the moment the edge catches the light.
- **Evidence:** [M] (platform internal research, dated, method not reviewed) for loudness · [O] for trending/diegetic audio · **Confidence:** Medium
- **Sources:** [Facebook releases new guide to help advertisers maximize video ad performance](https://www.socialmediatoday.com/news/facebook-releases-new-guide-to-help-advertisers-maximize-video-ad-performan/450818), Social Media Today, c. 2017, accessed 2026-12-20 (via search summary).

### HOOK-R-17: All hook channels must say the same thing
- **What:** Kallaway's framework treats the hook as three aligned layers — **visual hook** (what is on screen), **spoken hook** (what is said) and **text hook** (on-screen words) — with some summaries adding an **audio** layer; all must express the same idea. Multimedia-learning research supports the alignment idea with an important nuance: words and pictures that support each other help (multimedia, signaling principles), extraneous material hurts (coherence principle), and on-screen text that duplicates narration word-for-word can hurt when visuals also need attention (redundancy principle) (Mayer 2021).
- **How it works:** Aligned channels reduce the work needed to understand the promise; misaligned channels split attention and create mismatch.
- **Why it works:** Limited working memory and limited capacity for mediated messages (see [retention RET-11](./retention.md)).
- **When to use:** Script hooks as a row: visual | spoken | text | audio. Make the text a *compressed* version of the spoken line (keyword or claim), not a transcript.
- **When NOT to use:** Do not add a fourth idea in the text ("Follow for more!") while the voice states the hook.
- **Example:** Visual: a melted phone case on a car dashboard. Spoken: "This is what 20 minutes in a parked car does." Text: "20 MIN IN A HOT CAR". Audio: low ambient hum, no music yet.
- **Evidence:** [O] (practitioner framework) + [S] (multimedia learning principles, education context) · **Confidence:** Medium-High
- **Sources:** [How to Create a Killer Hook (Impossible to Skip) — digest](https://recapio.com/digest/how-to-create-a-killer-hook-impossible-to-skip-by-kallaway), Recapio, n.d., accessed 2026-12-20 (via search summary); [How to create hooks better than 99% of people — transcript](https://sozai.app/transcript/create-hooks-better-than-99-percent-people/), SozAI, n.d., accessed 2026-12-20 (via search summary); Mayer (2021), *Multimedia Learning* (3rd ed.), Cambridge University Press (not retrieved this session).

---

## D. Practitioner frameworks (all [O] — record exactly what is claimed)

### HOOK-R-18: MrBeast's production guide — the opening confirms the packaging
- **What:** A 36-page internal document, "How to succeed in MrBeast production", circulated in September 2024 (reportedly leaked; no official confirmation was found). It prioritises **click-through rate, average view duration and average view percentage**. It treats the **first minute** as the biggest loss point ("We lost 21 million viewers in the first minute of the video," while noting that retention was still above platform average) and as the place where **the expectations set by the thumbnail are confirmed**. It then structures attention by stages (minute 1–3, minute 3–6, and so on).
- **How it works:** Packaging (title + thumbnail) creates an expectation; the opening must show immediately that the video is that thing, then escalate.
- **Why it works (claimed):** Viewers who feel the packaging was honest keep watching; those who do not leave early and the drop is visible in analytics.
- **When to use:** The principle "the first seconds confirm the packaging" transfers to Shorts, where the "packaging" is the first frame and first line.
- **When NOT to use:** The guide is written for long-form, high-budget YouTube. Its time scales (minutes) do not apply literally to a 30-second Short, and its budget-driven tactics do not transfer.
- **Example:** A Short whose first frame shows "1 vs 100 kids" must show the 100 kids in the first second, not an explanation of the rules.
- **Evidence:** [O] (leaked internal guide; provenance unconfirmed) · **Confidence:** Medium
- **Sources:** [How to succeed in MrBeast production (PDF)](https://gwern.net/doc/economics/advertising/2024-mrbeast-howtosucceedinmrbeastproduction.pdf), gwern.net mirror, 2024, accessed 2026-12-20 (via search summary); [MrBeast's leaked production guide…](https://www.tubefilter.com/2024/09/17/mrbeast-internal-production-guide-leaked-key-points/), Tubefilter, 2024-09-17, accessed 2026-12-20 (via search summary); [How to succeed in MrBeast production](https://simonwillison.net/2024/Sep/15/how-to-succeed-in-mrbeast-production/), Simon Willison's Weblog, 2024-09-15, accessed 2026-12-20 (via search summary).

### HOOK-R-19: Jenny Hoyos — one second, promise then deliver, story with a twist
- **What:** Shorts creator Jenny Hoyos, in a conversation published on YouTube's official blog with Shorts product lead Todd Sherman, said: "I really do think you have one second to hook someone, especially on Shorts." She has said thumbnails matter less for Shorts because nearly all views come from the feed. On the Creator Science podcast she argued that retention matters less than people assume and that a story with a twist can make almost any topic work. Third-party summaries say she writes the hook and the last line first and that her Shorts are typically around 34 seconds; a "90% retention" target attributed to her by summary sites conflicts with her own statements and is **not** attributed here.
- **How it works:** A hook that opens a promise in the first second, fast delivery, and an ending planned from the start.
- **Why it works (claimed):** The feed gives no time; viewers stay for the twist the opening implies.
- **When to use:** Narrative and challenge-style Shorts.
- **When NOT to use:** Do not cite third-party AI summaries of her interviews as her words; check transcripts.
- **Example:** Opening line "I tried to make a cake using only gas-station ingredients" (promise: will it work?) with the ending ("…and it won the bake sale") written before shooting.
- **Evidence:** [O] · **Confidence:** Medium
- **Sources:** [YouTube Shorts deep dive](https://blog.youtube/creator-and-artist-stories/youtube-shorts-deep-dive/), YouTube Official Blog, n.d., accessed 2026-12-20 (via search summary); [Jenny Hoyos episode](https://podcast.creatorscience.com/jenny-hoyos/), Creator Science podcast, n.d., accessed 2026-12-20 (via search summary).

### HOOK-R-20: Paddy Galloway — "Shorts as intros"; don't overreact to micro-dips
- **What:** YouTube strategist Paddy Galloway, in an April 2023 interview with Jon Youshaei, said: "I almost think Shorts as intros" — i.e., a Short is built like the intro of a long video: an immediate, compelling statement or question, then fast delivery. Summaries of his talks also report that he cautions against overreacting to small retention dips, says narrative quality should not be sacrificed to retention metrics, and suggests predicting a video's expected performance before upload to judge it fairly.
- **How it works:** Treat the whole Short with the intensity of a long-form intro: no warm-up, constant forward motion.
- **When to use:** As a writing mindset for Shorts.
- **When NOT to use:** Specific numbers attributed to "Galloway" in vendor summaries (e.g., "retain 60% beyond the first seconds", "3–5 second hooks") could not be traced to him and are not used.
- **Example:** A 40-second history Short skips "In 1912…" and opens on "This ship was declared unsinkable — by its insurance company."
- **Evidence:** [O] (interview, seen via summaries) · **Confidence:** Medium
- **Sources:** [Meet MrBeast's Secret YouTube Consultant (Paddy Galloway Interview) — digest](https://recapio.com/digest/meet-mrbeast-s-secret-youtube-consultant-paddy-galloway-interview-by-jon-youshaei), Recapio, interview 2023-04, accessed 2026-12-20 (via search summary); [Shorts are like intros… secret content consultant of MrBeast shares the formula](https://www.essentiallysports.com/esports-news-shortz-are-like-intros-that-need-to-have-secret-content-consultant-of-mrbeast-shares-the-formula-of-making-perfect-youtube-shortz), EssentiallySports, 2023, accessed 2026-12-20 (via search summary); [The new rules of YouTube from Paddy Galloway](https://www.colinandsamir.com/resources/the-new-rules-of-youtube-from-paddy-galloway), Colin and Samir, n.d., accessed 2026-12-20 (via search summary).

### HOOK-R-21: Kallaway — aligned hook layers and ~4 seconds to show value
- **What:** Creator-educator Kallaway (via summaries of his videos): hooks have a visual, a spoken and a text component that must be aligned; short-form has about **four seconds** to demonstrate initial value (long-form YouTube about one to two minutes); visual hooks are much stronger than spoken ones ("100×" — **unverified stat**). His process as summarised: pick the question the viewer should be asking, sketch the visual, write the spoken hook, then build the visual and add a text hook aligned with the spoken one.
- **How it works / why (claimed):** Alignment removes confusion; the visual earns the stop, words earn the stay.
- **When to use:** Hook scripting and review (see HOOK-R-17).
- **When NOT to use:** Do not quote the 100× figure.
- **Example:** Question to plant: "How is that bridge still standing?" Visual: a footbridge sagging under a crowd. Spoken: "This bridge was built to sway." Text: "IT'S SUPPOSED TO DO THIS".
- **Evidence:** [O] (via third-party summaries) · **Confidence:** Medium
- **Sources:** [How to Create a Killer Hook (Impossible to Skip) — digest](https://recapio.com/digest/how-to-create-a-killer-hook-impossible-to-skip-by-kallaway), Recapio, n.d., accessed 2026-12-20 (via search summary); [How to create hooks better than 99% of people — transcript](https://sozai.app/transcript/create-hooks-better-than-99-percent-people/), SozAI, n.d., accessed 2026-12-20 (via search summary).

### HOOK-R-22: Alex Hormozi — the hook is most of the ad; test many
- **What:** Entrepreneur Alex Hormozi has said in his podcast that he looks at hooks first and that the hook is "by far" around 80% of an ad, echoing David Ogilvy's line that the headline is 80 cents of the advertising dollar. Summaries of his teaching describe testing **many hook variants** per piece (one summary says 50+ per campaign) and studying the first three seconds visually and verbally. A summary of *$100M Leads* lists hook ingredients: **recency, relevance, celebrity, proximity, conflict and unusualness**.
- **How it works (claimed):** Keep the body, swap the first 3 seconds, let the data pick the winner.
- **When to use:** Ads and high-volume organic accounts where the same body can be re-cut with different openings.
- **When NOT to use:** "80%" is a heuristic about effort, not a measured share of performance. Hook-swapping does not rescue a weak body (HOOK-R-02).
- **Example:** One 30-second explainer about a savings app, re-cut with five openings: a result ("$1,140 saved without trying"), a conflict ("My bank hated this"), a question, a demonstration, and a relevance hook ("If you get paid on Fridays…").
- **Evidence:** [O] (podcast; exact episode of the quote not confirmed — seen via summaries) · **Confidence:** Medium
- **Sources:** [The Game with Alex Hormozi — The Funnel We Use to Make $250M+ (Ep 866) transcript](https://podscripts.co/podcasts/the-game-with-alex-hormozi/the-funnel-we-use-to-make-250m-ep-866), Podscripts, n.d., accessed 2026-12-20 (via search summary).

### HOOK-R-23: Brendan Kane (*Hook Point*, 2020) — clarity, substance, testing
- **What:** Digital strategist Brendan Kane's book *Hook Point: How to Stand Out in a 3-Second World* (2020) defines a hook point as the opening element that grabs attention and signals value. Summaries stress that good hooks are **clear, concise and instantly understandable**; that the difference between a hook point and **clickbait is that a hook point delivers substance**; that hooks should be found through data and audience testing; and that a hook is one part of a wider brand strategy.
- **When to use:** As the ethical and practical test for any hook: could a stranger understand it instantly, and does the video deliver it?
- **When NOT to use:** The "3-second world" title is a metaphor, not a measured attention span (see the attention-span myth in [attention](./attention.md)).
- **Example:** "I paid off $38k on a teacher's salary" is clear and checkable; "You won't believe what happened" is neither.
- **Evidence:** [O] (book, via summaries) · **Confidence:** Medium
- **Sources:** [Hook Point summary](https://www.blinkist.com/en/books/hook-point-en), Blinkist, n.d., accessed 2026-12-20 (via search summary); [Hook Point: a 5-minute overview](https://www.summaries.com/blog/hook-point), Summaries.com, n.d., accessed 2026-12-20 (via search summary); [How do you stand out in a three-second world?](https://websummit.com/blog/marketing/brendan-kane-content-creation), Web Summit blog, n.d., accessed 2026-12-20 (via search summary).

---

## E. Hook categories and the research on text hooks

### HOOK-R-24: Curiosity hooks need partial knowledge — the gap must look closable
- **What:** Information-gap theory (Loewenstein 1994) holds that curiosity arises when attention is drawn to a specific gap in one's knowledge. In a trivia-question fMRI study, curiosity was highest when people were moderately confident they knew the answer (an inverted-U), curiosity was associated with activity in reward-related brain regions, and answers that surprised people were better remembered when curiosity was high (Kang et al. 2009). Curiosity states also improved memory for unrelated material shown while people waited for the answer (Gruber, Gelman & Ranganath 2014).
- **How it works:** The hook names a specific unknown that the viewer feels close to knowing ("Which of these three is safe?"), not a vague one ("Something crazy happened").
- **Why it works:** A specific, near-solvable gap feels worth a few seconds; a vague gap feels like effort with uncertain reward.
- **When to use:** Mystery, reveal, ranking and "guess" formats; educational content (curiosity also helps the viewer remember the answer).
- **When NOT to use:** When the viewer has no context at all (the gap is invisible) or already knows the answer (no gap). Never open a gap the video does not close.
- **Example:** Text: "One of these three plugs is a fire hazard" over three plugs side by side — the viewer can already start guessing.
- **Evidence:** [S] for the mechanism (theory + multiple studies) · **Confidence:** Medium for short-form application (lab trivia ≠ feed)
- **Sources:** Loewenstein (1994), "The psychology of curiosity: A review and reinterpretation", Psychological Bulletin (not retrieved this session); Kang, Hsu, Krajbich, Loewenstein, McClure, Wang & Camerer (2009), "The wick in the candle of learning", Psychological Science (not retrieved this session); Gruber, Gelman & Ranganath (2014), "States of curiosity modulate hippocampus-dependent learning via the dopaminergic circuit", Neuron (not retrieved this session). See also [psychology](./psychology.md).

### HOOK-R-25: Question hooks — modest evidence, best when self-relevant and not answerable instantly
- **What:** A field study of online headlines (Lai & Farbrot 2014) found that headlines phrased as **questions drew more clicks** than statements, with self-referencing questions (addressing the reader) performing best. This is a single study on text headlines, not video.
- **How it works:** A question invites the viewer to answer internally, which creates a small gap and a sense of personal relevance.
- **Why it works:** Self-relevance and information gap.
- **When to use:** Questions the viewer cannot answer instantly but cares about ("Is your phone charger slowly killing the battery?").
- **When NOT to use:** Closed questions the viewer can answer "no" to in a second ("Do you like coffee?") give them a reason to leave. Rhetorical questions that the video answers vaguely damage trust. Do not over-generalise one study.
- **Example:** "Why do airplane windows have a tiny hole?" — specific, visual, and the viewer has a half-formed guess.
- **Evidence:** [M] (single peer-reviewed field study; text headlines) · **Confidence:** Low-Medium for short-form video
- **Sources:** Lai & Farbrot (2014), "What makes you click? The effect of question headlines on readership in computer-mediated communication", Social Influence (not retrieved this session).

### HOOK-R-26: Negativity raises clicks on headlines — with an ethical cost
- **What:** An analysis of more than 100,000 headline variants from A/B tests run by the news site Upworthy found that **negative words increased click-through rates and positive words slightly decreased them** (Robertson et al. 2023, Nature Human Behaviour). The per-word effect was small (the paper reports roughly a two-percent relative increase per negative word — figure from prior knowledge, verify before quoting).
- **How it works:** Negative information signals threat or loss, which attracts attention (negativity bias).
- **Why it works:** Loss aversion and threat monitoring are strong, general attention drivers.
- **When to use:** Honest problem- or mistake-framing ("The mistake that ruins most sourdough") when the video truly solves that problem.
- **When NOT to use:** Manufactured outrage, fear about non-risks, or negativity the video does not justify. Clicks are not satisfaction; negativity that is not paid off is bait (HOOK-R-30). Effects on text headlines may not transfer to video openings.
- **Example:** "Stop rinsing raw chicken" (negative, specific, backed by a food-safety explanation in the body) rather than "Your kitchen is poisoning your family".
- **Evidence:** [M] (one large-scale peer-reviewed analysis of real A/B tests; news headlines) · **Confidence:** Medium for the direction; Low for transfer to video
- **Sources:** Robertson, Pröllochs, Schwarzenegger, Pärnamets, Van Bavel & Feuerriegel (2023), "Negativity drives online news consumption", Nature Human Behaviour (not retrieved this session).

### HOOK-R-27: Specificity and concreteness — strong consensus, thin direct evidence
- **What:** Practitioners (Kane's "clear, concise and instantly understandable"; Hormozi's relevance/proximity) consistently favour specific numbers, named objects and concrete situations over vague claims. Direct experimental evidence on specificity in *video hooks* was not found in this pass. Related research shows concrete material is easier to picture and remember, which plausibly helps fast comprehension.
- **How it works:** "Saved $1,140 in 6 months" can be pictured and checked; "saved a lot of money" cannot.
- **Why it works (hypothesised):** Faster comprehension within the feed's time budget, higher credibility, and a clearer promise for the body to keep.
- **When to use:** Results, tutorials, reviews, finance, fitness — anywhere a number or object is true and checkable.
- **When NOT to use:** False precision (invented numbers) is deception. Long strings of numbers slow reading.
- **Example:** "3 lamp positions that make a $20 webcam look expensive" instead of "Lighting tips for better video".
- **Evidence:** [O] (practitioner consensus) + [H] (transfer from memory research) · **Confidence:** Medium
- **Sources:** [Hook Point summary](https://www.blinkist.com/en/books/hook-point-en), Blinkist, n.d., accessed 2026-12-20 (via search summary); [The Game with Alex Hormozi — Ep 866 transcript](https://podscripts.co/podcasts/the-game-with-alex-hormozi/the-funnel-we-use-to-make-250m-ep-866), Podscripts, n.d., accessed 2026-12-20 (via search summary).

### HOOK-R-28: Results-first hooks and spoilers (contested)
- **What:** Showing the outcome first ("Here's the finished room — here's how") is common practice. Research on spoilers is mixed: Leavitt & Christenfeld (2011) found that readers enjoyed short stories **more** when the ending was spoiled; Johnson & Rosenbaum (2015) found spoilers **reduced** enjoyment and transportation for some stories. Neither studied short-form video.
- **How it works:** A results-first hook replaces outcome curiosity ("what happens?") with process curiosity ("how?") and credibility ("it really works"). The viewer stays for the method, the transformation or the reaction.
- **Why it works:** Proof up front reduces the risk of wasting time; processing fluency can make a known story easier to enjoy.
- **When to use:** Tutorials, transformations, DIY, cooking, makeovers, "how I did X" — where the *how* is the value.
- **When NOT to use:** Twist-driven stories, pranks, competitions and suspense narratives, where the outcome *is* the payoff. If you show the result first, the body must add something (method, surprise detail, reaction) or viewers will leave once satisfied.
- **Example:** Results-first: the restored 1970s bike gleaming, then the rust-to-chrome process. Outcome-withheld: "We let a 10-year-old negotiate our car price" — showing the final price first would kill the video.
- **Evidence:** [M] (contested; two studies with conflicting results, neither on video) + [O] · **Confidence:** Medium
- **Sources:** Leavitt & Christenfeld (2011), "Story spoilers don't spoil stories", Psychological Science (not retrieved this session); Johnson & Rosenbaum (2015), "Spoiler alert: Consequences of narrative spoilers for dimensions of enjoyment, appreciation, and transportation", Communication Research (not retrieved this session).

### HOOK-R-29: Emotional and humorous openings — joy and surprise hold viewers; arousal drives sharing
- **What:** An eye-tracking and facial-expression study of internet video ads (58 adults, 28 ads) found that **surprise and joy** were effective at concentrating attention and retaining viewers: the *level* of surprise mattered most for concentrating attention, and the *velocity* (rate of increase) of joy mattered most for keeping viewers from zapping (Teixeira, Wedel & Pieters 2012). A study of New York Times articles found that content evoking **high-arousal emotions** (awe, anger, anxiety) was more likely to be widely shared than low-arousal content (sadness), and practically useful and surprising content was also shared more (Berger & Milkman 2012). A meta-analysis of humour in advertising found that humour increases attention and liking of the ad (Eisend 2009).
- **How it works:** An emotional or funny first moment gives an immediate reward; arousal increases the urge to act (share, comment).
- **Why it works:** Emotion and arousal increase attention and memory; immediate reward lowers the perceived cost of staying.
- **When to use:** Comedy, reactions, animals, wholesome moments, surprising outcomes; utility content where the emotion is relief or "aha".
- **When NOT to use:** Do not fake emotion (staged crying, fake shock faces unrelated to the content). Humour that has nothing to do with the topic creates a mismatch; meta-analytic evidence suggests humour helps attention more than it helps message credibility.
- **Example:** A dog-training short opens on the dog proudly carrying the TV remote to its owner (joy + surprise), then shows how it was taught.
- **Evidence:** [M] (single peer-reviewed studies; ads/news context) + [S] for humour→attention (meta-analysis) · **Confidence:** Medium
- **Sources:** Teixeira, Wedel & Pieters (2012), "Emotion-induced engagement in internet video advertisements", Journal of Marketing Research (not retrieved this session); Berger & Milkman (2012), "What makes online content viral?", Journal of Marketing Research (not retrieved this session); Eisend (2009), "A meta-analysis of humor in advertising", Journal of the Academy of Marketing Science (not retrieved this session).

### HOOK-R-30: Story openings — choose suspense, curiosity or surprise deliberately
- **What:** Structural-affect theory (Brewer & Lichtenstein 1982) describes three discourse structures that make stories enjoyable: **suspense** (the reader sees an initiating event and worries about the outcome), **curiosity** (key information is withheld and the reader wants to know what led here) and **surprise** (information is revealed unexpectedly). Each maps to a different short-form opening.
- **How it works:** Suspense opening: show the risky situation ("I have 10 seconds before this candle hits the string"). Curiosity opening: show the strange end state first ("Why is there a car on this roof?"). Surprise: start ordinary, reveal the unexpected — but this needs a stop-worthy first frame for other reasons, because the surprise comes later.
- **Why it works:** Each creates a different reason to keep watching: worry about the outcome, need to explain, or reward of the unexpected.
- **When to use:** Suspense for challenges, experiments, sports, cooking-under-pressure. Curiosity for mysteries, history, "how did this happen". Surprise for comedy and twist endings.
- **When NOT to use:** Surprise-only structures are risky in feeds: if the first seconds look ordinary, people swipe before the surprise. Combine with a visual hook or a hint ("Wait for the last plate").
- **Example:** Curiosity: open on a kitchen covered floor-to-ceiling in flour, voice: "This was supposed to be pancakes." Then rewind to explain.
- **Evidence:** [M] (established theory with experimental support, text stories) + [O] · **Confidence:** Medium
- **Sources:** Brewer & Lichtenstein (1982), "Stories are to entertain: A structural-affect theory of stories", Journal of Pragmatics (not retrieved this session). See also [storytelling](./storytelling.md) if present.

### Hook categories: what evidence exists for each

| Category | Main mechanism(s) | Best available evidence | Level | Notes / risks |
|---|---|---|---|---|
| Question | information-gap, self-relevance | Lai & Farbrot 2014 (text headlines) | [M] | Avoid closed questions answerable with "no" (HOOK-R-25) |
| Results-first / proof | concreteness, credibility, process curiosity | Spoiler studies (contested); practitioner consensus | [M]/[O] | Body must add the "how" (HOOK-R-28) |
| Before/after | contrast, anticipation | No direct study found; practitioner consensus | [O] | Must be honest — no staged "before" |
| Mystery / curiosity gap | information-gap | Loewenstein 1994; Kang 2009; Gruber 2014 | [S] (mechanism) | Gap must be specific and closed (HOOK-R-24) |
| Contrarian / myth-busting | expectation-violation | No direct study found; negativity research partly relevant | [O]/[H] | Must be true; contrarian for its own sake erodes trust |
| Demonstration | visual-salience, concreteness, utility | Attention research (motion, pictorial); platform guidance to show the product/point early | [S]/[V] (indirect) | Show the action, not the setup (HOOK-R-12) |
| Story opening | narrative-transportation, suspense, curiosity | Brewer & Lichtenstein 1982 | [M] | Pick the structure deliberately (HOOK-R-30) |
| Challenge / stakes | stakes, anticipation | Practitioner consensus (MrBeast guide, Hoyos) | [O] | Outcome must be withheld until the end |
| Humour | humor, emotional-arousal | Eisend 2009 meta-analysis (ads); Teixeira 2012 | [S]/[M] | Humour must relate to the topic (HOOK-R-29) |
| Emotional | emotional-arousal | Teixeira 2012; Berger & Milkman 2012 | [M] | No fake emotion |
| Educational / utility | utility, self-relevance | Berger & Milkman 2012 (practical utility shared more) | [M] | State the benefit, not the topic |
| Negative / mistake framing | loss-aversion | Robertson et al. 2023 (headlines) | [M] | Ethical cost if not justified (HOOK-R-26) |

---

## F. Ethical limits: curiosity vs bait

### HOOK-R-31: Platforms penalise misleading packaging; the line is whether the video pays off the promise
- **What:** All major platforms have rules or ranking policies against misleading openings and packaging. From the established policy record (not re-retrieved this session — verify the current wording before relying on details):
  - **YouTube**'s spam and deceptive-practices policy covers misleading metadata and thumbnails (title, thumbnail or description that trick viewers into believing the content is something it is not). In December 2024 YouTube announced stricter enforcement against "egregious clickbait" in India (titles/thumbnails promising something the video does not deliver).
  - **Facebook** has demoted clickbait headlines that withhold information or exaggerate since its 2014–2017 feed updates, and demotes "engagement bait" (posts that ask for likes, comments or shares as a tactic) since late 2017.
  - **Meta and TikTok** both publish recommendation/eligibility guidelines that limit distribution of misleading or low-quality content.
  - Practitioner definition: Brendan Kane separates a hook point from clickbait by whether it delivers substance (HOOK-R-23).
- **How it works:** Bait wins the stop and loses the stay; platforms detect this through early abandonment, negative feedback, surveys and policy enforcement.
- **Why it matters:** Bait damages the specific signals platforms say they use (watch time, satisfaction, sends) and creates policy risk.
- **When to use (the test):** A hook is legitimate if (1) every claim in it is true, (2) the video delivers the promised thing, (3) it arrives before the viewer would reasonably give up, and (4) a viewer who watched to the end would not feel tricked.
- **When NOT to use:** Fake results, fake urgency, fabricated quotes, misleading "part 2" bait, thumbnails or first frames showing events that do not occur in the video, or emotion manipulation about real tragedies.
- **Example:** Legitimate: "I wore the same shoes for 1,000 km — here's what's left of them" (and the video shows them). Bait: the same opening showing a different, destroyed shoe for shock.
- **Evidence:** [V] (platform policies — cited from prior knowledge, not retrieved this session) + [O] · **Confidence:** High that platforms prohibit misleading packaging; Medium on current enforcement details
- **Sources:** YouTube Community Guidelines — Spam, deceptive practices and scams policy, YouTube Help (not retrieved this session); YouTube India announcement on egregious clickbait, December 2024 (not retrieved this session); Facebook Newsroom posts on reducing clickbait (2014–2017) and fighting engagement bait (December 2017) (not retrieved this session); [Hook Point summary](https://www.blinkist.com/en/books/hook-point-en), Blinkist, n.d., accessed 2026-12-20 (via search summary).

---

## Practical checklist

- [ ] Write the payoff first, then the hook that promises exactly that payoff; write the final line at the same time (HOOK-R-01, HOOK-R-19).
- [ ] Make frame 1 a standalone image: one subject, close, high contrast, no logo slate, no fade from black (HOOK-R-03, HOOK-R-12).
- [ ] By ~1 s the viewer should know *what this is*; by ~3 s *what they will get*; by ~6 s delivery should have visibly started — a design target, not a platform rule (HOOK-R-04).
- [ ] Script the hook as a row — visual | spoken | text | audio — and check that all four say the same thing (HOOK-R-17).
- [ ] Put a 3–8 word text hook on screen for sound-off viewers; keep it a compressed version of the spoken line, not a transcript (HOOK-R-14).
- [ ] Start the voice on the point: no greetings, no "so today" (HOOK-R-15).
- [ ] Let the opening shot hold long enough to be understood if the hook needs comprehension; use rapid cuts only when energy *is* the hook (HOOK-R-13).
- [ ] No sudden loud sounds on frame 1; use diegetic sound that is part of the hook (HOOK-R-16).
- [ ] For branded content: product-as-content can appear at second 0; logos and sponsor lines brief and later, disclosure always (HOOK-R-06).
- [ ] Choose the category on purpose: results-first for "how" content, outcome-withheld for stories/challenges (HOOK-R-28, HOOK-R-30).
- [ ] Prefer specific, checkable claims; never invent numbers (HOOK-R-27).
- [ ] Measure stop rate (YouTube: viewed vs swiped away) separately from hold rate (retention at ~3–5 s); compare against your own history (HOOK-R-08, HOOK-R-11).
- [ ] Use engaged views, not views, when judging YouTube Shorts after March 2025 (HOOK-R-09).
- [ ] A/B test hooks by changing only the first 3 seconds and keeping the body (HOOK-R-22).
- [ ] Run the bait test before publishing: true, delivered, delivered in time, no one feels tricked (HOOK-R-31).

## Sources

All web sources were seen as search-result summaries on 2026-12-20 (direct fetching was blocked); "n.d." = no date visible in the summary. Academic and policy items marked "not retrieved" are cited from the established literature without URLs; verify before quoting figures.

**Platform documentation and platform-commissioned research**
1. YouTube Help — [Understand your YouTube content performance](https://support.google.com/youtube/answer/12220281). Google, n.d. Accessed 2026-12-20 (via search summary).
2. YouTube Help — [Understand your YouTube video reach](https://support.google.com/youtube/answer/9314355). Google, n.d. Accessed 2026-12-20 (via search summary).
3. YouTube Creator Studio Help — [How engagement metrics are counted](https://support.google.com/youtubecreatorstudio/answer/2991785). Google, n.d. Accessed 2026-12-20 (via search summary).
4. YouTube Official Blog — [Engaged views explained](https://blog.youtube/inside-youtube/engaged-views-youtube-explained/). YouTube, 2026-08-19 (date per search summary). Accessed 2026-12-20 (via search summary).
5. YouTube Official Blog — [YouTube Shorts deep dive (Jenny Hoyos and Todd Sherman)](https://blog.youtube/creator-and-artist-stories/youtube-shorts-deep-dive/). YouTube, n.d. Accessed 2026-12-20 (via search summary).
6. TikTok Ads Help Centre — [Creative best practices for performance ads](https://ads.tiktok.com/help/article/creative-best-practices). TikTok, n.d. Accessed 2026-12-20 (via search summary).
7. TikTok for Business — [SMB Creative Playbook (PDF)](https://ads.tiktok.com/business/library/SMB_Creative_Playbook.pdf). TikTok, n.d. Accessed 2026-12-20 (via search summary).
8. TikTok for Business — [Creative Codes (PDF)](https://www.tiktok.com/business/library/Creative_Codes_May_2023.pdf). TikTok, 2023-05. Accessed 2026-12-20 (via search summary).
9. TikTok for Business — [The power of TikTok Pulse: How content adjacency drives impact](https://www.tiktok.com/business/en/blog/power-of-tiktok-pulse). TikTok, n.d. Accessed 2026-12-20 (via search summary).
10. TikTok for Business — [Video advertising guide](https://ads.tiktok.com/business/en/guides/video-advertising-guide). TikTok, n.d. Accessed 2026-12-20 (via search summary).
11. TikTok Newsroom — [How TikTok recommends videos #ForYou](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you). TikTok, 2020-06-18. Accessed 2026-12-20 (via search summary).
12. Google Ads Help — [About the ABCDs of effective video ads](https://support.google.com/google-ads/answer/14783551). Google, n.d. Accessed 2026-12-20 (via search summary).
13. YouTube Ads — [The ABCDs of effective video ads](https://www.youtube.com/intl/en_ae/ads/abcds-of-effective-video-ads). Google, n.d. Accessed 2026-12-20 (via search summary).
14. Think with Google — [ABCDs PDF Playbook](https://thinkwithgoogle.com/_qs/documents/15987/ABCDs_PDFPlaybook_April2022_Final.pdf). Google, 2022-04. Accessed 2026-12-20 (via search summary).
15. Kantar — [Validating Google's ABCD framework with the power of artificial intelligence](https://www.kantar.com/north-america/industries/technology-and-telecoms/validating-googles-abcd-framework-with-the-power-of-artificial-intelligence). Kantar (Google-commissioned case study), n.d. Accessed 2026-12-20 (via search summary).
16. IAB Europe — [Facebook IQ video one-sheeter, UK (PDF)](https://iabeurope.eu/wp-content/uploads/facebookiq_video_one_sheeter_uk.pdf). Facebook IQ, n.d. Accessed 2026-12-20 (via search summary).

**Trade press reporting platform statements**
17. Marketing Dive — [Facebook: Why mobile video ads must work fast](https://www.marketingdive.com/news/facebook-why-mobile-video-ads-must-work-fast/446217/). c. 2016–2017. Accessed 2026-12-20 (via search summary).
18. MediaPost — [Brands have split second to connect with mobile users](https://www.mediapost.com/publications/article/268748/brands-have-split-second-to-connect-with-mobile-us.html). 2016. Accessed 2026-12-20 (via search summary).
19. Social Media Today — [Facebook releases new guide to help advertisers maximize video ad performance](https://www.socialmediatoday.com/news/facebook-releases-new-guide-to-help-advertisers-maximize-video-ad-performan/450818). c. 2017. Accessed 2026-12-20 (via search summary).
20. Social Media Today — [Meta shares key video ad tips](https://www.socialmediatoday.com/news/Meta-Shares-Key-Video-Ad-Tips/638814/). n.d. Accessed 2026-12-20 (via search summary).
21. Search Engine Journal — [Facebook's 11 tips for better video ads](https://www.searchenginejournal.com/facebooks-11-tips-for-better-video-ads/416559/). 2021. Accessed 2026-12-20 (via search summary).
22. Advertising Week — [Getting Savvy on Snap: Creative Components for Successful Ad Campaigns](https://advertisingweek.com/getting-savvy-on-snap-creative-components-for-successful-ad-campaigns/). n.d. Accessed 2026-12-20 (via search summary).
23. Social Media Today — [Snapchat provides new tips on how to create effective Snap ad campaigns](https://www.socialmediatoday.com/news/snapchat-provides-new-tips-on-how-to-create-effective-snap-ad-campaigns/647661). n.d. Accessed 2026-12-20 (via search summary).
24. Social Media Today — [Instagram shares algorithm insights for 2025](https://www.socialmediatoday.com/news/instagram-shares-algorithm-2025/738034/). 2025-01. Accessed 2026-12-20 (via search summary).
25. Search Engine Journal — [Instagram algorithm shift: why sends matter more than ever](https://www.searchenginejournal.com/instagram-algorithm-shift-why-sends-matter-more-than-ever/521389/). 2024. Accessed 2026-12-20 (via search summary).
26. BuzzInContent — [Instagram weighs watch time less than rivals; shares key to reaching non-followers: Mosseri](https://www.buzzincontent.com/news/instagram-weighs-watch-time-less-than-rivals-shares-key-to-reaching-non-followers-mosseri-12759750). 2025. Accessed 2026-12-20 (via search summary).
27. TechCrunch — [YouTube is changing how YouTube Shorts views are counted](https://techcrunch.com/2025/03/26/youtube-is-changing-how-youtube-shorts-views-are-counted). 2025-03-26. Accessed 2026-12-20 (via search summary).
28. Tubefilter — [YouTube is making Shorts views go up](https://www.tubefilter.com/2025/03/26/youtube-shorts-views-counting-stats/). 2025-03-26. Accessed 2026-12-20 (via search summary).
29. Buffer — [How the YouTube Shorts Algorithm Works, According to YouTube](https://buffer.com/resources/youtube-shorts-algorithm/). n.d. (covers 2023 interview). Accessed 2026-12-20 (via search summary).
30. Search Engine Journal — [YouTube explains how Shorts algorithm works](https://searchenginejournal.com/youtube-explains-how-shorts-algorithm-works/494953). 2023. Accessed 2026-12-20 (via search summary).
31. ContentStudio — [YouTube Shorts analytics: Diagnose retention, swipes, and subscriber gains](https://contentstudio.io/blog/youtube-shorts-analytics-guide). Vendor blog, n.d. Accessed 2026-12-20 (via search summary).
31a. Meta for Developers — [Instagram API updates](https://developers.facebook.com/blog/post/2025/12/03/instragram-api-updates/). Meta, 2025-12-03. Accessed 2026-12-20 (via search summary).
31b. Social Media Today — [Instagram adds retention insights for Reels](https://www.socialmediatoday.com/news/instagram-adds-retention-insights-reels/758464/). 2025. Accessed 2026-12-20 (via search summary).
31c. [The effects of edits on arousal, attention, and memory for television messages (publication record)](https://scholars.cityu.edu.hk/en/publications/the-effects-of-edits-on-arousal-attention-and-memory-for-televisi/). Lang, Zhou, Schwartz, Bolls & Potter, *Journal of Broadcasting & Electronic Media* 44(1), 2000. Accessed 2026-12-20 (via search summary).
31d. [The effects of related and unrelated cuts on television viewers' attention, processing capacity, and memory (publication record)](https://scilit.com/publications/9e903f69b2eb53c627dfcd43c49c48f2). Lang, Geiger, Strickwerda & Sumner, *Communication Research* 20(1), 1993. Accessed 2026-12-20 (via search summary).
31e. [Something for nothing: Is visual encoding automatic? (record)](https://ibl.kb.nl/article/0000000121451//2/46). Lang, Potter & Bolls, *Media Psychology*, 1999. Accessed 2026-12-20 (via search summary).
31f. [Video Captions Benefit Everyone (PDF)](https://successforkidswithhearingloss.com/wp-content/uploads/2020/04/Video-Captions-Benefit-Everyone_2015.pdf). Gernsbacher, *Policy Insights from the Behavioral and Brain Sciences* 2(1), 2015. Accessed 2026-12-20 (via search summary); critique: [“Video Captions Benefit Everyone”: An Investigation](https://www.learningandthebrain.com/blog/video-captions-benefit-everyone-an-investigation/), Learning and the Brain blog, n.d. Accessed 2026-12-20 (via search summary).
31g. [Emotion-induced engagement in internet video ads (record)](https://research.tilburguniversity.edu/en/publications/emotion-induced-engagement-in-internet-video-ads/). Teixeira, Wedel & Pieters, *Journal of Marketing Research* 49, 2012. Accessed 2026-12-20 (via search summary).
31h. [Why do consumers stop viewing television commercials? (repository record)](https://repository.tilburguniversity.edu/items/9f75311c-1b8e-42a9-acc3-19674f6768e1). Woltman Elpers, Wedel & Pieters, *Journal of Marketing Research* 40(4), 2003. Accessed 2026-12-20 (via search summary).

**Practitioner sources ([O])**
32. [How to succeed in MrBeast production (leaked PDF)](https://gwern.net/doc/economics/advertising/2024-mrbeast-howtosucceedinmrbeastproduction.pdf). gwern.net mirror, 2024. Accessed 2026-12-20 (via search summary).
33. Tubefilter — [MrBeast's leaked production guide is a reminder that YouTube's top creator does things his own way](https://www.tubefilter.com/2024/09/17/mrbeast-internal-production-guide-leaked-key-points/). 2024-09-17. Accessed 2026-12-20 (via search summary).
34. Simon Willison's Weblog — [How to succeed in MrBeast production](https://simonwillison.net/2024/Sep/15/how-to-succeed-in-mrbeast-production/). 2024-09-15. Accessed 2026-12-20 (via search summary).
35. Creator Science podcast — [Jenny Hoyos](https://podcast.creatorscience.com/jenny-hoyos/). n.d. Accessed 2026-12-20 (via search summary).
36. Recapio — [Meet MrBeast's Secret YouTube Consultant (Paddy Galloway Interview) by Jon Youshaei — digest](https://recapio.com/digest/meet-mrbeast-s-secret-youtube-consultant-paddy-galloway-interview-by-jon-youshaei). Interview 2023-04. Accessed 2026-12-20 (via search summary).
37. EssentiallySports — [Shorts are like intros… MrBeast's secret content consultant shares the formula](https://www.essentiallysports.com/esports-news-shortz-are-like-intros-that-need-to-have-secret-content-consultant-of-mrbeast-shares-the-formula-of-making-perfect-youtube-shortz). 2023. Accessed 2026-12-20 (via search summary).
38. Colin and Samir — [The new rules of YouTube from Paddy Galloway](https://www.colinandsamir.com/resources/the-new-rules-of-youtube-from-paddy-galloway). n.d. Accessed 2026-12-20 (via search summary).
39. Recapio — [How to Create a Killer Hook (Impossible to Skip) by Kallaway — digest](https://recapio.com/digest/how-to-create-a-killer-hook-impossible-to-skip-by-kallaway). n.d. Accessed 2026-12-20 (via search summary).
40. SozAI — [How to create hooks better than 99% of people — transcript](https://sozai.app/transcript/create-hooks-better-than-99-percent-people/). n.d. Accessed 2026-12-20 (via search summary).
41. Podscripts — [The Game with Alex Hormozi: The Funnel We Use to Make $250M+ (Ep 866)](https://podscripts.co/podcasts/the-game-with-alex-hormozi/the-funnel-we-use-to-make-250m-ep-866). n.d. Accessed 2026-12-20 (via search summary).
42. Blinkist — [Hook Point summary](https://www.blinkist.com/en/books/hook-point-en). n.d. Accessed 2026-12-20 (via search summary).
43. Summaries.com — [Hook Point overview](https://www.summaries.com/blog/hook-point). n.d. Accessed 2026-12-20 (via search summary).
44. Web Summit — [How do you stand out in a three-second world?](https://websummit.com/blog/marketing/brendan-kane-content-creation). n.d. Accessed 2026-12-20 (via search summary).

**Peer-reviewed research and books (not retrieved this session — cited from the established literature)**
45. Loewenstein, G. (1994). The psychology of curiosity: A review and reinterpretation. *Psychological Bulletin*, 116(1).
46. Kang, M. J., Hsu, M., Krajbich, I. M., Loewenstein, G., McClure, S. M., Wang, J. T., & Camerer, C. F. (2009). The wick in the candle of learning: Epistemic curiosity activates reward circuitry and enhances memory. *Psychological Science*, 20(8).
47. Gruber, M. J., Gelman, B. D., & Ranganath, C. (2014). States of curiosity modulate hippocampus-dependent learning via the dopaminergic circuit. *Neuron*, 84(2).
48. Lai, L., & Farbrot, A. (2014). What makes you click? The effect of question headlines on readership in computer-mediated communication. *Social Influence*, 9(4).
49. Robertson, C. E., Pröllochs, N., Schwarzenegger, K., Pärnamets, P., Van Bavel, J. J., & Feuerriegel, S. (2023). Negativity drives online news consumption. *Nature Human Behaviour*, 7.
50. Leavitt, J. D., & Christenfeld, N. J. S. (2011). Story spoilers don't spoil stories. *Psychological Science*, 22(9).
51. Johnson, B. K., & Rosenbaum, J. E. (2015). Spoiler alert: Consequences of narrative spoilers for dimensions of enjoyment, appreciation, and transportation. *Communication Research*.
52. Teixeira, T., Wedel, M., & Pieters, R. (2010). Moment-to-moment optimal branding in TV commercials: Preventing avoidance by pulsing. *Marketing Science*, 29(5).
53. Teixeira, T., Wedel, M., & Pieters, R. (2012). Emotion-induced engagement in internet video advertisements. *Journal of Marketing Research*, 49(2).
54. Woltman Elpers, J. L. C. M., Wedel, M., & Pieters, R. G. M. (2003). Why do consumers stop viewing television commercials? Two experiments on the influence of moment-to-moment entertainment and information value. *Journal of Marketing Research*, 40(4).
55. Abrams, R. A., & Christ, S. E. (2003). Motion onset captures attention. *Psychological Science*, 14(5).
56. Itti, L., & Koch, C. (2001). Computational modelling of visual attention. *Nature Reviews Neuroscience*, 2(3).
57. Pieters, R., & Wedel, M. (2004). Attention capture and transfer in advertising: Brand, pictorial, and text-size effects. *Journal of Marketing*, 68(2).
58. Lang, A., Bolls, P., Potter, R. F., & Kawahara, K. (1999). The effects of production pacing and arousing content on the information processing of television messages. *Journal of Broadcasting & Electronic Media*, 43(4).
59. Brewer, W. F., & Lichtenstein, E. H. (1982). Stories are to entertain: A structural-affect theory of stories. *Journal of Pragmatics*, 6(5–6).
60. Berger, J., & Milkman, K. L. (2012). What makes online content viral? *Journal of Marketing Research*, 49(2).
61. Eisend, M. (2009). A meta-analysis of humor in advertising. *Journal of the Academy of Marketing Science*, 37(2).
62. Gernsbacher, M. A. (2015). Video captions benefit everyone. *Policy Insights from the Behavioral and Brain Sciences*, 2(1).
63. Mayer, R. E. (2021). *Multimedia Learning* (3rd ed.). Cambridge University Press.

**Platform policies (not retrieved this session — verify current wording)**
64. YouTube Community Guidelines — Spam, deceptive practices and scams policy (misleading metadata/thumbnails). YouTube Help.
65. YouTube — announcement on enforcement against egregious clickbait in India, December 2024.
66. Facebook Newsroom — posts on reducing clickbait headlines (2014–2017) and on fighting engagement bait (December 2017).

## Open questions / gaps

- **Primary pages not read.** All platform sources were seen only as search summaries; fetch and quote the originals (TikTok Ads Help creative best practices, TikTok Creative Codes, Google ABCD help page, Kantar case study, YouTube Help pages) when network access allows. The exact 2026 wording of YouTube's view/engaged-view definitions needs checking on the Help Centre.
- **No official hook metric on TikTok was verified.** Instagram's Reels skip rate (left within 3 s) was confirmed in a later search (HOOK-R-10); TikTok Studio's Creator Academy overview lists average watch time and "watched full video" but no first-seconds metric was found (see [retention RET-01](./retention.md)).
- **No platform publishes organic hook benchmarks.** Any "good viewed-vs-swiped" range is creator lore. A cross-account dataset of our own would be the only reliable benchmark — candidate for `experiments/`.
- **Ad research ≠ organic research.** Most quantitative front-loading evidence (TikTok, Facebook, Google/Kantar, Snap) is about ads and brand recall. No peer-reviewed study of hook type vs organic retention on TikTok/Shorts/Reels was found in this pass.
- **Academic citations need DOIs and re-checking.** Peer-reviewed items were cited from the established literature without retrieval; confirm details (especially the Robertson et al. per-word effect size and the Lai & Farbrot sub-findings) before quoting numbers.
- **Platform policy text** on clickbait/misleading content (YouTube, Meta, TikTok, Snap) should be fetched and dated; TikTok's and Snapchat's specific rules were not checked at all.
- **Category evidence is thin** for before/after, contrarian and challenge hooks — no direct studies found. These are good candidates for controlled A/B tests (same body, different first 3 seconds).
- **Modality weighting is unknown.** Claims such as "visual hooks are 100× stronger" are untraced. How much of the stop decision is visual vs text vs audio on each platform is an open, testable question.
- **Snapchat Spotlight** organic hook guidance was not found; only Snap ad guidance (sound on, get to the point, one category's scene-change data).
- An unverified report says YouTube changed Shorts recommendations to favour original content from 1 Oct 2026; not verified — check before use.
