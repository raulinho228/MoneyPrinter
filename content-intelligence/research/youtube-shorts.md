# YouTube Shorts: Platform Guide (Recommendation, Rules, Monetisation, Specs)
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: How YouTube distributes Shorts, what YouTube officially documents, what creators observe, and the policies, programmes and specs that constrain production. · Related: [platform algorithms](./platform-algorithms.md), [TikTok](./tiktok.md), [Instagram Reels](./instagram-reels.md), [analytics](./analytics.md), [platform adaptation framework](../frameworks/platform-adaptation.md)

**How to read this file**

- Each section separates **Officially documented** material (YouTube Help Centre, YouTube Official Blog, YouTube product leads and the YouTube Creator Liaison speaking on the record) from **Creator observations** (practitioner advice, vendor blogs, our own inference).
- Evidence tags follow [CONVENTIONS.md](../CONVENTIONS.md). Statements by named YouTube employees in interviews are tagged [V] (dated), because they are on-the-record platform statements. They are not policy text, though, and they age.
- **Research limits for this edition.** The shared search budget limited this pass to about 20 searches. YouTube Help Centre pages were read through search-result summaries, not fetched directly, so they are marked "via search summary". Items marked **‡** come from prior knowledge of official YouTube pages that could **not** be re-retrieved in this session; verify them before relying on them.
- **Time-sensitive alert:** several monetisation rules change on **2027-02-01** (YTS-22, YTS-23). Both the current rule and the announced rule are recorded below.

---

## 1. Recommendation system and ranking signals

### Officially documented

### YTS-01: Recommendations come from viewing habits compared with similar viewers, plus explicit feedback and satisfaction surveys
- **What:** YouTube's help article "How YouTube recommendations work" says recommendations are based on a viewer's habits compared with those of similar viewers, from a system that learns from "over 80 billion" signals. Listed signals include subscriptions, likes, dislikes, "Not interested" (used to decide what not to recommend), "Don't recommend channel" (treated as a sign that the channel's content is not wanted), and **satisfaction surveys** that ask viewers to rate videos, so the system can measure satisfaction rather than watch time alone. The **Shorts feed** is personalised to "what we think you want to see next". YouTube's recommendation team blog says there is no fixed formula; the system changes as viewing habits change.
- **How it works:** Behaviour (watching, skipping, liking) plus explicit feedback (surveys, Not interested, Don't recommend) trains a per-viewer prediction of what they will value next.
- **Why it works:** Watch time alone rewards clickbait; surveys and negative feedback correct for videos people watch but regret.
- **When to use:** Optimise for *satisfied* viewing: deliver what the opening promises. A Short that holds viewers but leaves them feeling tricked collects Not interested and poor survey ratings.
- **When NOT to use:** Do not try to reverse-engineer exact weights; YouTube publishes none, and says the system has no fixed formula.
- **Example:** A Short opening "This is why your houseplant's leaves turn yellow" that names the cause in the first 10 seconds and then shows the fix satisfies; one that teases for 50 seconds and ends with "follow for part 2" risks negative feedback.
- **Evidence:** [V] · **Confidence:** High
- **Sources:** [How YouTube recommendations work](https://support.google.com/youtube/answer/16089387?hl=en), YouTube Help, undated (current), accessed 2026-12-20 (via search summary); [On YouTube's recommendation system](https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/), YouTube Official Blog, 2021 (date ‡), accessed 2026-12-20 (via search summary).

### YTS-02: Shorts recommendations are a separate system from long-form
- **What:** Todd Sherman, YouTube's Shorts product lead, said in 2023 that the Shorts algorithm is separate from long-form recommendations because the format and consumption behaviour differ; engagement with one does not directly boost the other.
- **How it works:** Viewers swipe through the Shorts feed without choosing what comes next, whereas in long-form a tap on a thumbnail is a deliberate choice. The systems are tuned to those different behaviours.
- **Why it works:** A swipe and a click are different signals; mixing them would misread intent.
- **When to use:** Evaluate a channel's Shorts and long-form performance separately. Do not expect a viral Short to lift long-form views automatically; use the related-video link (YTS-15) to bridge deliberately.
- **When NOT to use:** Do not conclude Shorts "hurt" long-form; YouTube's statement is that they are separate, not that one penalises the other.
- **Example:** A woodworking channel uses Shorts for 40-second technique clips, each linking to the full 20-minute build, and reads the two analytics views separately.
- **Evidence:** [V] (dated 2023-08, interview statements) · **Confidence:** Medium
- **Sources:** [YouTube demystifies the Shorts algorithm, views and answers other creator questions](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/), TechCrunch, 2023-08-25, accessed 2026-12-20 (via search summary); [YouTube explains how the Shorts algorithm works](https://www.searchenginejournal.com/youtube-explains-how-shorts-algorithm-works/494953/), Search Engine Journal, 2023, accessed 2026-12-20 (via search summary).

### YTS-03: "The audience is the algorithm": distribution searches for the right viewers
- **What:** Sherman described Shorts distribution as the system looking for an audience: a Short may get a few hundred or a few thousand views and then drop off while the system tries to find who wants it. He framed it as "the audience is the algorithm".
- **How it works:** A Short is shown to viewers predicted to like it; their responses (view vs swipe, watch, like, share, subscribe, feedback) decide whether it travels further.
- **Why it works:** Each Short is matched to viewers, not pushed to a fixed follower list.
- **When to use:** Read an early plateau as "the audience match is weak", then improve the first seconds and topic clarity rather than reposting.
- **When NOT to use:** Do not read the numbers ("a few hundred or thousand") as a published test-batch size.
- **Example:** A Short about a niche synthesiser stalls at 1,500 views; rewriting the first line from "Look at this" to "This $90 synth sounds like a $2,000 one" names the audience.
- **Evidence:** [V] (dated 2023-08) · **Confidence:** Medium
- **Sources:** [Search Engine Journal](https://www.searchenginejournal.com/youtube-explains-how-shorts-algorithm-works/494953/), 2023 (via search summary); [How the YouTube Shorts Algorithm Works, According to YouTube](https://buffer.com/resources/youtube-shorts-algorithm/), Buffer (summarising a Rene Ritchie–Todd Sherman conversation), accessed 2026-12-20 (via search summary).

### YTS-04: "Viewed vs swiped away" is the official measure of the opening's pull
- **What:** YouTube Studio reports **Viewed (vs swiped away)**: "the percentage of times that viewers viewed your Shorts versus swiping away". The Content tab labels it "How many chose to view". It is in the Reach and Overview reports and per video.
- **How it works:** In the feed a Short starts playing on its own; the decision that matters is whether the viewer stays or swipes in the first moments.
- **Why it works:** Swiping is the feed's equivalent of not clicking a thumbnail; it is the earliest satisfaction signal available.
- **When to use:** Use it as the main hook diagnostic. Compare it across Shorts on the same topic to test openings. Pair with retention to separate "good hook, weak body" from "weak hook".
- **When NOT to use:** It is a share, not a count, and it does not say *why* people left. A low figure on a broad-audience Short can reflect targeting, not the hook alone.
- **Example:** Two versions of the same tip: version A opens on the presenter saying "So..."; version B opens on the finished result with on-screen text. If B's viewed share is clearly higher on similar traffic, adopt B's opening pattern.
- **Evidence:** [V] · **Confidence:** High
- **Sources:** [Understand your YouTube video reach](https://support.google.com/youtube/answer/9314355?hl=en), YouTube Help, accessed 2026-12-20 (via search summary); [Understand your YouTube content performance](https://support.google.com/youtube/answer/12220281), YouTube Help, accessed 2026-12-20 (via search summary); [Content tab analytics tips](https://support.google.com/youtube/answer/12942217?hl=en), YouTube Help, accessed 2026-12-20 (via search summary).

### YTS-05: Posting time, volume and reuploading: what YouTube's Shorts lead said
- **What:** Sherman said (2023) that, apart from breaking news, creators should worry less about *when* they post than about *what* they post; that there is no magic number of posts that guarantees success, and creators should invest in better Shorts rather than many low-quality ones; and that deleting and re-uploading to "re-trigger" distribution is "not a great strategy".
- **How it works:** Per-Short audience matching (YTS-03) does not reset in a way that rewards reposting.
- **When to use:** Set cadence by what you can make well; schedule only time-sensitive topics.
- **When NOT to use:** For news and trend-reactive content, speed does matter.
- **Example:** A cooking channel moves from daily rushed Shorts to three well-edited ones a week and tracks viewed-vs-swiped and subscribers per 1,000 views.
- **Evidence:** [V] (dated 2023-08) · **Confidence:** Medium
- **Sources:** [TechCrunch](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/), 2023-08-25 (via search summary); [YouTube Shorts Product Lead Offers Insights For Creators And Brands](https://www.mediapost.com/publications/article/388588/youtube-shorts-product-lead-offers-insights-for-cr.html), MediaPost, 2023, accessed 2026-12-20 (via search summary); [YouTube shares advice for Shorts creators, including notes on hashtags](https://www.socialmediatoday.com/news/youtube-shares-advice-for-shorts-creators-including-notes-on-hashtags-the/691835/), Social Media Today, 2023, accessed 2026-12-20 (via search summary).

### YTS-06: October 2026: Shorts recommendations now reduce reach for re-uploaded, unoriginal content
- **What:** On 2026-10-01 YouTube announced a change to Shorts recommendations to favour original content and reduce the reach of channels "identified as primarily aggregating or re-uploading other creators' videos without significant changes". Reused clips can still surface when the creator adds meaningful commentary, editing, storytelling or another original angle. Channels that shift to original work have their reach re-evaluated, with no stated timeline. This is a **recommendation** change, separate from the monetisation policies (YTS-24 to YTS-27) and from copyright.
- **How it works:** Channel-level identification of aggregators, then reduced recommendation.
- **Why it works:** Rewards the original creator rather than the clipper; matches similar moves by Instagram (May 2026, reported) and X.
- **When to use:** Any clip, compilation or "best moments" format must add a clear original layer (analysis, narration, new structure, own footage).
- **When NOT to use:** YouTube has not precisely defined "significant changes"; do not assume minor edits (crop, speed change, template overlay) qualify. Reports note that technical and template edits are described as not enough.
- **Example:** A podcast-clips channel adds its own on-camera setup, an explanation of why the moment matters, and a follow-up fact-check, instead of posting raw 60-second cuts.
- **Evidence:** [V] (dated 2026-10, via reporting of YouTube's announcement) · **Confidence:** High for the direction, Medium for enforcement details
- **Sources:** [YouTube original Shorts vs reposted clips reach](https://searchenginejournal.com/youtube-original-shorts-reposted-clips-reach/591774/), Search Engine Journal, 2026-10, accessed 2026-12-20 (via search summary); [YouTube Shorts promoting original content over reposts](https://www.androidauthority.com/youtube-shorts-promoting-original-content-reposts-3718668/), Android Authority, 2026-10 (via search summary); [YouTube cuts reach of re-uploaded Shorts](https://www.androidheadlines.com/2026/10/youtube-cuts-reach-reuploaded-shorts-originality-push.html), Android Headlines, 2026-10 (via search summary).

### Creator observations (recommendation)

### YTS-07: Length, loops and "average percentage viewed" are read differently by creators
- **What:** Vendor blogs report that Shorts recommendations normalise for length, so a 15-second Short is not automatically beaten by a 60-second one, and creators commonly aim for loops that push "average percentage viewed" above 100%. Neither claim was traced to an official YouTube statement this session (the length-normalisation claim came from a blog with inconsistent dates).
- **How it works (claimed):** Rewatches extend view duration relative to length.
- **When to use:** Make the length fit the idea; design seamless loops only when the ending naturally leads back to the opening.
- **When NOT to use:** Do not cut the payoff to force a loop; a confusing ending lowers satisfaction (YTS-01). Since 2025-03-31 every replay also counts as a view (YTS-09), so loops inflate *views* more than *engaged views*.
- **Evidence:** [O] · **Confidence:** Low
- **Sources:** [YouTube Shorts algorithm](https://fliki.ai/blog/youtube-shorts-algorithm), fliki.ai (vendor blog, dates inconsistent), accessed 2026-12-20 (via search summary).

---

## 2. Views, engaged views and analytics

### YTS-08: (superseded) Pre-2025 Shorts views required a viewing decision
- **What:** Until 2025-03-30, a Shorts "view" was not counted at the moment a Short appeared; Sherman said in 2023 that not every flip counted and that views were aligned with actual viewer interest.
- **Evidence:** [V] (superseded by YTS-09 on 2025-03-31) · **Confidence:** High as history
- **Sources:** [Search Engine Journal](https://www.searchenginejournal.com/youtube-explains-how-shorts-algorithm-works/494953/), 2023 (via search summary).

### YTS-09: Since 2025-03-31 a Shorts view counts every play and replay; the old metric is "engaged views"
- **What:** From 2025-03-31 YouTube counts a view each time a Short starts to play or replays, with no minimum watch time, aligning with TikTok and Instagram. The previous metric is kept as **Engaged views** (shown in Advanced Mode in analytics). **YPP eligibility and Shorts revenue sharing are still based on engaged views.** YouTube advised using engaged views when comparing with content published before 2025-03-31.
- **How it works:** Two counters: "views" (every start/replay) and "engaged views" (the stricter, interest-based count).
- **Why it works:** Industry-comparable view counts for advertisers, while monetisation stays tied to genuine viewing.
- **When to use:** Use views for cross-platform reporting; use engaged views (and engaged-view ratio) for content quality, historical comparison and monetisation planning.
- **When NOT to use:** Do not compare 2024 view counts with 2026 view counts directly. Creators expected per-view RPM to fall as view counts rose; revenue itself was not changed by the counting rule.
- **Example:** A Short with 200,000 views and 90,000 engaged views had many quick swipes or loops; one with 120,000 views and 100,000 engaged views held people better.
- **Evidence:** [V] · **Confidence:** High
- **Sources:** [YouTube is changing how YouTube Shorts views are counted](https://techcrunch.com/2025/03/26/youtube-is-changing-how-youtube-shorts-views-are-counted), TechCrunch, 2025-03-26, accessed 2026-12-20 (via search summary); [YouTube is making Shorts views go up](https://www.tubefilter.com/2025/03/26/youtube-shorts-views-counting-stats/), Tubefilter, 2025-03-26 (via search summary); [YouTube changes Shorts view counts, no change to monetization](https://www.searchenginejournal.com/youtube-changes-shorts-view-counts-no-change-to-monetization/543005/), Search Engine Journal, 2025-03 (via search summary); [YouTube Shorts view count update wins over brands, but creators aren't sold](https://digiday.com/media/youtube-shorts-view-count-update-wins-over-brands-but-creators-arent-sold/), Digiday, 2025 (via search summary).

### YTS-10: Shorts analytics available in YouTube Studio
- **What:** Officially documented (via search summaries): **Viewed (vs swiped away)** / "How many chose to view" (YTS-04), **Views** and **Engaged views** (YTS-09), and reach and engagement reports for Shorts. ‡ From prior knowledge of Studio (not re-verified): average view duration, average percentage viewed, an audience retention graph, likes, shares, comments, subscribers gained, traffic sources (Shorts feed, YouTube search, channel pages, browse features, external), "remixes" of your content, and audience demographics.
- **How it works:** Hook (viewed vs swiped) → hold (retention, average percentage viewed) → action (likes, shares, subscribers) → source (Shorts feed vs search).
- **When to use:** For each Short record viewed-vs-swiped, engaged-view ratio, average percentage viewed, subscribers per 1,000 engaged views and search share of traffic (see [analytics](./analytics.md)).
- **When NOT to use:** Do not optimise for raw views after 2025-03-31; loops and autoplay inflate them.
- **Example:** A Short with strong viewed-vs-swiped but a retention cliff at 20 seconds needs a mid-video re-hook, not a new opening.
- **Evidence:** [V] for named metrics; ‡ for the fuller list · **Confidence:** Medium
- **Sources:** [Understand your YouTube content performance](https://support.google.com/youtube/answer/12220281), YouTube Help (via search summary); [Understand your YouTube video reach](https://support.google.com/youtube/answer/9314355?hl=en), YouTube Help (via search summary); [YouTube adds more Shorts performance insights](https://www.socialmediatoday.com/news/youtube-adds-more-shorts-performance-insights-updated-chat-moderation-role/643311), Social Media Today, accessed 2026-12-20 (via search summary).

### YTS-11: Likes, comments, shares and subscriptions: official status vs creator belief
- **What (official):** Likes, dislikes, subscriptions, Not interested and satisfaction surveys are named recommendation signals (YTS-01). In June 2026 YouTube replaced the Shorts thumbs-up with a heart and removed the Shorts dislike button (YTS-20). YouTube has not published relative weights for likes, comments, shares or subscriptions on Shorts.
- **What (creator observation):** Practitioners treat shares and subscriptions from a Short as strong signals and comments as useful when substantive; not confirmed.
- **When to use:** Give viewers a genuine reason to share (useful, surprising, identity-relevant) and to subscribe (series, recurring format).
- **When NOT to use:** Do not buy or trade engagement or use engagement-bait schemes; YouTube's fake engagement policy prohibits artificially increasing views, likes, comments or other metrics (‡ wording).
- **Evidence:** [V] for named signals; [O] for relative weights · **Confidence:** Medium
- **Sources:** [How YouTube recommendations work](https://support.google.com/youtube/answer/16089387?hl=en), YouTube Help (via search summary); [Fake engagement policy](https://support.google.com/youtube/answer/3399767?hl=en), YouTube Help, accessed 2026-12-20 (title via search results).

### YTS-12: Follower (subscriber) conversion from Shorts
- **What:** YouTube documents subscriptions as a recommendation signal but publishes no Shorts subscribe-conversion mechanism. Creators observe that series, recurring hosts and a clear channel promise convert viewers into subscribers; YouTube itself launched **Shorts series** (seasons and episodes, back-to-back playback) on 2026-09-23 (YTS-18), which formalises the "come back for the next one" pattern.
- **When to use:** Use numbered series and consistent formats; organise them into a Shorts series where available.
- **When NOT to use:** Do not split a complete idea into parts purely to farm subscribers.
- **Evidence:** [O] for conversion tactics; [V] for the series feature · **Confidence:** Medium
- **Sources:** See YTS-18.

---

## 3. Length, format and music

### YTS-13: Shorts can be up to 3 minutes; square or vertical
- **What:** YouTube's help page "Understand three-minute YouTube Shorts" says new vertical videos of one to three minutes are categorised as Shorts. ‡ The three-minute limit applies to Shorts uploaded from 2024-10-15, and both square and vertical (taller-than-wide) aspect ratios qualify. A note on the same help page (via search summary) says that on Official Artist Channels and channels linked to a music content owner, square-or-taller videos over one minute uploaded **before 2025-12-08** continue to be treated as long-form, which implies a classification change on that date for those channels (details not retrieved).
- **How it works:** Classification is automatic by length and aspect ratio; no hashtag is needed (see Myths).
- **When to use:** Choose 1–3 minutes when the idea needs it (multi-step tutorial, story with a real arc); keep single-beat ideas short.
- **When NOT to use:** Avoid 1–3-minute Shorts with any third-party audio or footage that could carry a Content ID claim (YTS-14).
- **Example:** A 2-minute "assemble a flat-pack chair without the manual" Short uses original audio only.
- **Evidence:** [V] (help page via search summary; 2024-10-15 date ‡) · **Confidence:** High for 3 minutes, Medium for the date and music-channel nuance
- **Sources:** [Understand three-minute YouTube Shorts](https://support.google.com/youtube/answer/15424877?hl=en), YouTube Help, accessed 2026-12-20 (via search summary).

### YTS-14: Shorts over one minute with an active Content ID claim are blocked worldwide
- **What:** A Short longer than one minute with an **active Content ID claim** is blocked globally. This applies to any claim type, including manual claims, regardless of the claimant's chosen policy. The block is not a copyright strike. To fix it, remove the claimed audio or dispute an incorrect claim; once resolved, the Short becomes viewable again. On artist channels, blocks can come from "first-party" claims created by the linked label, which the label must release.
- **How it works:** Content ID matches audio/video against rights-holder references; for >1-minute Shorts the outcome is a block rather than monetisation sharing.
- **Why it works:** Licensing for longer Shorts differs from licensing for sub-minute Shorts.
- **When to use:** For any Short over 60 seconds, use original audio, properly licensed tracks, or YouTube's own Shorts audio options where eligible (‡ music eligibility is documented separately).
- **When NOT to use:** Do not extend a Short past 60 seconds if it uses a popular song from the library without checking eligibility.
- **Example:** A 75-second travel montage with a chart song is blocked worldwide; the same montage cut to 55 seconds, or re-scored with licensed music, is not.
- **Evidence:** [V] · **Confidence:** High
- **Sources:** [Understand three-minute YouTube Shorts](https://support.google.com/youtube/answer/15424877?hl=en), YouTube Help (via search summary); [Learn about Content ID claims](https://support.google.com/youtube/answer/6013276?hl=en), YouTube Help, accessed 2026-12-20 (via search summary); [Manage Shorts as a rights holder](https://support.google.com/youtube/answer/13053317), YouTube Help (title via search results); [Music eligibility for YouTube Shorts](https://support.google.com/youtube/answer/13486873?hl=en), YouTube Help (title via search results).

---

## 4. Discovery surfaces: search, links, thumbnails, series, remix

### YTS-15: Links: clickable links in Shorts were removed in 2023; related-video links replaced them
- **What:** From 2023-08-31 links in Shorts comments, Shorts descriptions and the vertical live feed stopped being clickable, because they were being used for malware, phishing and scams. Prominent clickable links were added to channel profiles near the Subscribe button (from 2023-08-23), and YouTube promised a safer way to link from Shorts to other YouTube content, delivered as the **related video** link (reports said it could point to a video of any length or privacy setting; timing differed across sources).
- **When to use:** Use the related-video link to send Short viewers to the full long-form video; put external links on the channel profile.
- **When NOT to use:** Do not paste URLs into Shorts descriptions expecting clicks.
- **Example:** A Short showing the final reveal of a restoration links to the 25-minute full restoration video.
- **Evidence:** [V] (dated 2023-08) · **Confidence:** High
- **Sources:** [Some Updates to Links on YouTube](https://yt.be/help/links), YouTube Help, 2023-08, accessed 2026-12-20 (via search summary); [YouTube is disabling links on Shorts to cut down on spam](https://techcrunch.com/2023/08/10/youtube-is-disabling-links-on-shorts-to-cut-down-on-spam), TechCrunch, 2023-08-10 (via search summary).

### YTS-16: Search, titles, descriptions and hashtags on Shorts
- **What (official):** YouTube's hashtag help page says that if a video has **more than 60 hashtags, YouTube ignores all of them** (contested: a 2026-12-20 re-check found third-party guides consistently citing **more than 15** as the threshold, and the official excerpt seen then did not show a number; plan for ≤ 15 and use 1–3), and misleading or unrelated hashtags may lead to removal. Sherman (2023) said hashtags are not required on Shorts but can help in some cases. Shorts appear on search, hashtag and channel pages, where custom Shorts thumbnails are shown (YTS-17), and Shorts series can appear in Search (YTS-18).
- **What (creator observation):** Creators find a descriptive, keyword-bearing title matters for search and suggested surfaces even though the Shorts feed mostly shows the video itself; ‡ the title is shown as an overlay in the feed.
- **When to use:** Write the title as the phrase people search ("How to fold a fitted sheet in 30 seconds"); add one to three relevant hashtags; use the description for context and keywords.
- **When NOT to use:** Do not stack dozens of hashtags or trending tags unrelated to the video.
- **Evidence:** [V] for hashtag rules and Sherman's statement; [O] for title-search advice · **Confidence:** Medium
- **Sources:** [Hashtags on YouTube](https://support.google.com/youtube/answer/6390658), YouTube Help, accessed 2026-12-20 (via search summary); [Social Media Today](https://www.socialmediatoday.com/news/youtube-shares-advice-for-shorts-creators-including-notes-on-hashtags-the/691835/), 2023 (via search summary).

### YTS-17: Custom Shorts thumbnails (July 2026)
- **What:** On 2026-07-24 YouTube CEO Neal Mohan announced custom thumbnails for Shorts, starting with YPP channels and reported later as available to all creators. Creators can add one during upload (mobile or desktop) and change it later; desktop offers three suggested frames. Custom thumbnails require a verified account; YouTube recommends a 9:16 aspect ratio for Shorts thumbnails. Reports say custom Shorts thumbnails appear in search, hashtag and channel pages but **not in the main Shorts feed**, that a vertical video with a 16:9 custom thumbnail may be shown with an auto-generated 4:5 thumbnail on Home, Explore and Subscriptions, and that thumbnail A/B testing is not available for Shorts.
- **When to use:** Make a 9:16 thumbnail with a legible subject and few words for Shorts that will be found by search or browsed on the channel page.
- **When NOT to use:** Do not rely on thumbnails for feed performance; in the feed, the first frames are the thumbnail.
- **Evidence:** [V] (dated 2026-07, via reporting) · **Confidence:** Medium
- **Sources:** [YouTube Shorts custom thumbnails](https://www.tubefilter.com/2026/07/24/youtube-shorts-custom-thumbnails-neal-mohan-feature-update/), Tubefilter, 2026-07-24, accessed 2026-12-20 (via search summary); [YouTube enables custom Shorts thumbnails](https://www.socialmediatoday.com/news/youtube-enables-custom-shorts-thumbnails/), Social Media Today, 2026 (via search summary); [YouTube ends 2-year wait for Shorts thumbnails but blocks A/B testing](https://ppc.land/youtube-ends-2-year-wait-for-shorts-thumbnails-but-blocks-a-b-testing/), PPC Land, 2026 (via search summary); [Add custom thumbnails on YouTube](https://support.google.com/youtube/answer/72431), YouTube Help (via search summary).

### YTS-18: Shorts series (seasons and episodes), September 2026
- **What:** At Made on YouTube on 2026-09-23 YouTube launched **Shorts series**: creators in YPP can organise Shorts into seasons and episodes with custom thumbnails and back-to-back playback, on web, mobile and TV. Series can appear in Search, Recommended Shows and Continue Watching. YouTube tied the launch to microdramas, saying they passed 6.5 billion views in the first half of 2026 with watch time up over 50% year on year (YouTube-reported figures).
- **When to use:** Episodic stories, multi-part tutorials, recurring formats. Plan episode 1 as a complete unit that also makes episode 2 wanted.
- **When NOT to use:** Non-YPP channels (at launch); one-off ideas.
- **Example:** A five-episode "Building a pond from scratch" season, each episode 90 seconds and self-contained.
- **Evidence:** [V] (dated 2026-09) · **Confidence:** High for the feature, Medium for format rules (third-party guides say series playlists must contain only Shorts)
- **Sources:** [Made on YouTube: Shorts series and TV features](https://blog.youtube/news-and-events/made-on-youtube-creators-shorts-series-tv-features/), YouTube Official Blog, 2026-09-23, accessed 2026-12-20 (via search summary); [YouTube's new Shorts series feature brings episodic viewing to Shorts](https://techcrunch.com/2026/09/23/youtubes-new-short-series-feature-brings-episodic-viewing-to-shorts/), TechCrunch, 2026-09-23 (via search summary); [Made on YouTube: Shorts series and microdramas](https://www.tubefilter.com/2026/09/24/made-on-youtube-shorts-series-microdramas/amp/), Tubefilter, 2026-09-24 (via search summary).

### YTS-19: Remix tools
- **What:** ‡ Shorts offers remix tools that let creators reuse a sound, cut a segment, use a video as a green-screen background, or make a side-by-side collab with eligible videos; channels can control whether their content can be remixed. Not re-verified this session.
- **When to use:** Trend participation and response formats; enable remixing of your own content if reach through others is wanted.
- **When NOT to use:** Do not build a channel mainly on remixes of others' Shorts; see YTS-06 and YTS-27 on originality.
- **Evidence:** [V] ‡ · **Confidence:** Low
- **Sources:** No official URL retrieved this session.

### YTS-20: June 2026 Shorts player changes: 2× speed, "Clear screen", heart instead of thumbs-up
- **What:** From 2026-06-25 YouTube added 2× playback (pull down on the screen), a **Clear screen** mode that temporarily hides overlay icons and text, and replaced the Shorts thumbs-up with a heart; the Shorts dislike button was removed.
- **How it works:** Viewers control pace and can hide UI overlays.
- **Why it matters for production:** Some viewers will watch at double speed, so speech must stay intelligible fast; burned-in captions and key text are what remain visible when overlays are hidden.
- **When to use:** Keep narration clear and not overly fast; keep essential text inside a central safe area.
- **When NOT to use:** Do not assume dislikes are still a viewer signal on Shorts.
- **Evidence:** [V] (dated 2026-06, via reporting) · **Confidence:** Medium
- **Sources:** [YouTube Shorts are getting even shorter with an update that lets you double the playback speed](https://techcrunch.com/2026/06/25/youtube-shorts-are-getting-even-shorter-with-an-update-that-lets-you-double-the-playback-speed/), TechCrunch, 2026-06-25, accessed 2026-12-20 (via search summary).

---

## 5. Monetisation

### YTS-21: YPP eligibility via Shorts (rules in force until 2027-01-31)
- **What:** Standard YPP (ad revenue): **1,000 subscribers** plus either **4,000 valid public watch hours in the last 12 months** or **10 million valid public Shorts views in the last 90 days**. Expanded YPP (fan funding, Shopping, etc., only in available countries): **500 subscribers, 3 valid public uploads in the last 90 days**, and either 3,000 watch hours in 12 months or **3 million Shorts views in 90 days**. Shorts views from private, unlisted or deleted Shorts, ad campaigns, and image posts in the Shorts feed do not count. Meeting a threshold does not mean automatic acceptance (review applies).
- **How it works:** Shorts views count toward the Shorts route; thresholds are checked on application.
- **When to use:** Plan a Shorts-led channel against the 90-day window; it is rolling, so consistency matters.
- **When NOT to use:** Do not count promoted (ad-campaign) views toward thresholds.
- **Evidence:** [V] (superseded for new applicants from 2027-02-01, see YTS-22) · **Confidence:** High
- **Sources:** [YouTube Partner Program overview & eligibility](https://support.google.com/youtube/answer/72851?hl=en-GB), YouTube Help, accessed 2026-12-20 (via search summary); [Overview of the expanded YouTube Partner Program](https://support.google.com/youtube/answer/13429240?hl=en), YouTube Help (via search summary); [How to earn money on YouTube](https://support.google.com/youtube/answer/72857), YouTube Help (via search summary).

### YTS-22: Announced YPP changes from 2027-02-01
- **What:** Announced 2026-08-10 on the YouTube Official Blog. As reported: **new applicants** for ad revenue will need 1,000 subscribers plus **8,000** valid public watch hours in 365 days or **20 million** Shorts views in 90 days; existing members keep their status but must accept revised terms in YouTube Studio by **2027-01-31**; Search Engine Journal reports an ongoing channel-activity check (for example 1,000 qualified watch hours in a year, 1 million qualified Shorts views in 90 days, or a minimum number of uploads). Reports say there is no change to eligibility for fan funding, YouTube Creator Partnerships or YouTube Shopping. Outlets differ on some Shorts figures.
- **Re-check 2026-12-20:** a second round of searches found the same figures across further reports: new applicants need 1,000 subscribers plus 8,000 qualified public watch hours in 365 days or 20 million qualified public Shorts views in 90 days (previously 4,000 hours or 10 million); existing partners are grandfathered; the reported activity test is any one of 1,000 qualified watch hours in 365 days, 1 million qualified Shorts views in 90 days, or a minimum upload count (reported as two long-form uploads or five Shorts per 90 days), with a 90-day recovery period; the lower fan-funding tier (500 subscribers plus 3,000 watch hours or 3 million Shorts views) is reported unchanged. One report describes a monthly rolling Shorts gate for existing partners; that is the 10M Creator Pool threshold in YTS-23 and does not remove YPP status.
- **When to use:** Channels not yet in YPP should plan for the higher bar; existing members must accept the new terms in time.
- **When NOT to use:** Do not quote the exact activity-check numbers to clients until confirmed on the official help page.
- **Evidence:** [V] (announced; via reporting) (contested on some figures) · **Confidence:** Medium
- **Sources:** [YouTube Partner Program updates for 2027: new opportunities to earn](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/), YouTube Official Blog, 2026-08-10, accessed 2026-12-20 (title via search results); [YouTube updates Partner Program terms with Shorts payout rules](https://www.searchenginejournal.com/youtube-updates-partner-program-terms-shorts-payout-rules/585331/), Search Engine Journal, 2026-08 (via search summary); [YouTube just doubled the price of admission to its Partner Program](https://thenextweb.com/news/youtube-partner-program-doubles-entry-requirements-2027), The Next Web, 2026-08 (via search summary); [YouTube Partner Program monetization change](https://kotaku.com/youtube-partner-program-monetization-change-youtube-shorts-ad-revenue-2000723397), Kotaku, 2026-08 (via search summary); [Android Headlines](https://www.androidheadlines.com/?p=1299479), 2026-08 (via search summary); [9to5Google](https://9to5google.com/2026/08/10/youtube-premium-lite-expansion-monetization-changes/), 2026-08-10 (via search summary). Re-check sources: [YouTube Partner Program changes 2027](https://www.switcherstudio.com/whats-new/youtube-partner-program-changes-2027), Switcher Studio (third-party), 2026 (via search summary); [YouTube Partner Program doubles entry bar, adds monthly Shorts earnings gate](https://www.techtimes.com/articles/323954/20260811/youtube-partner-program-doubles-entry-bar-adds-monthly-shorts-earnings-gate.htm), Tech Times, 2026-08-11 (via search summary); [YouTube clarifies Partner Program eligibility metrics for watch hours](https://ppc.land/youtube-clarifies-partner-program-eligibility-metrics-for-watch-hours/), PPC Land (via search summary).

### YTS-23: Shorts revenue sharing: the Creator Pool, the 45% share, and the 2027 threshold
- **What:** Each month, revenue from ads shown **between videos in the Shorts feed** is pooled and used both to reward creators and to cover music licensing. Monetising creators are allocated a share of the Creator Pool based on their **engaged views** and keep **45%** of their allocated revenue, whether or not they used music; using music does not lower a creator's allocation or revenue-share rate. Shorts revenue sharing began 2023-02-01. **From 2027-02-01**, a channel must have at least **10 million qualified Shorts views in the last 90 days** to earn a monthly share of Shorts ad revenue from the Creator Pool and of YouTube Premium revenue. Per reporting of Creator Liaison Rene Ritchie, missing that threshold stops Shorts pool earnings but does not remove a channel from YPP or stop long-form revenue. Reports add that ads targeted at five or fewer channels will pay eligible creators a direct 45% share.
- **How it works:** Pool revenue → allocated by engaged-view share → 45% kept by creator.
- **Why it matters:** From 2027 Shorts income concentrates on channels above 10M qualified views per 90 days; critics say mid-size Shorts creators (about 1–10M views a quarter) lose pool income entirely.
- **When to use:** Model Shorts revenue on engaged views, not views; for channels under the 2027 threshold, treat Shorts as audience-building feeding long-form, brand deals, Shopping or memberships.
- **When NOT to use:** Do not promise per-view Shorts revenue; YouTube publishes no Shorts RPM, and revenue varies by month and country.
- **Example:** A channel averaging 4M qualified Shorts views per 90 days earns pool revenue in January 2027 but not from February 2027, unless it grows past 10M.
- **Evidence:** [V] (policy page via search summary; 2027 details partly via reporting) · **Confidence:** High for the mechanism, Medium for 2027 details
- **Sources:** [YouTube Shorts monetization policies](https://support.google.com/youtube/answer/12504220?hl=en), YouTube Help, accessed 2026-12-20 (via search summary); [YouTube new Partner Program terms: Shorts revenue sharing from February 1](https://techcrunch.com/2023/01/09/youtube-new-partner-program-terms-shorts-revenue-sharing-february-1/), TechCrunch, 2023-01-09 (via search summary); [Search Engine Journal](https://www.searchenginejournal.com/youtube-updates-partner-program-terms-shorts-payout-rules/585331/), 2026-08 (via search summary); [YouTube YPP requirements 2027](https://www.creatipi.com/blog/youtube-ypp-2027-changes-what-creators-should-do-now/), Creatipi (third-party), 2026 (via search summary); [YouTube puts a 10 million view floor under Shorts earnings](https://www.elev8or.io/blog/bio/youtube-shorts-creator-pool-2027), Elev8or (critic), 2026 (via search summary); [Share revenue using Creator Music](https://support.google.com/youtube/answer/12657860), YouTube Help (title via search results).

### YTS-24: "Inauthentic content" (July 2025): mass-produced and repetitive content cannot be monetised
- **What:** On 2025-07-15 YouTube renamed its "repetitious content" monetisation policy **"inauthentic content"** and clarified that it covers **mass-produced or repetitive** content, including content that looks made from a template with little variation across videos. YouTube said this content has always been ineligible for monetisation. Examples given include channels uploading narrated stories or slideshows with only superficial differences and the same narration, image slideshows or scrolling text with minimal or no narrative, commentary or educational value, and similar or repetitive videos with minimal variation. The list is not exhaustive. Content stays on YouTube; the consequence is monetisation, and **it can be removed from the whole channel**, including when YouTube "cannot clearly tell that you made the content". YouTube said the reused content policy (commentary, clips, compilations, reactions) was unchanged; reaction and commentary channels were not targeted.
- **How it works:** Channel-level YPP review of patterns, not single videos.
- **Why it works:** Ad buyers and viewers do not want templated filler; AI tools made it cheap.
- **When to use:** Audit any automated or template-driven channel against these examples before applying to YPP.
- **When NOT to use:** Do not read it as a ban on AI, stock footage or voiceover; the test is mass production and lack of variation or value (YTS-26).
- **Evidence:** [V] (dated 2025-07) · **Confidence:** High
- **Sources:** [YouTube channel monetization policies](https://support.google.com/youtube/answer/1311392?hl=en), YouTube Help, accessed 2026-12-20 (via search summary); [YouTube prepares crackdown on mass-produced and repetitive videos](https://techcrunch.com/2025/07/09/youtube-prepares-crackdown-on-mass-produced-and-repetitive-videos-as-concern-over-ai-slop-grows), TechCrunch, 2025-07-09 (via search summary); [YouTube clarifies monetization update on inauthentic, repeated content](https://www.socialmediatoday.com/news/youtube-clarifies-monetization-update-inauthentic-repeated-content/752892/), Social Media Today, 2025-07 (via search summary); [YouTube clarifies monetization update targeting spam, not reaction channels](https://www.searchenginejournal.com/youtube-clarifies-monetization-update-targeting-spam-not-reaction-channels/550123/), Search Engine Journal, 2025-07 (via search summary); [YouTube Targets "Inauthentic" Content](https://www.plagiarismtoday.com/2025/07/08/youtube-targets-inauthentic-content/), Plagiarism Today, 2025-07-08 (via search summary); [Reaction videos are still allowed under YouTube's new inauthentic content policy](https://www.engadget.com/entertainment/youtube/never-fear-reaction-videos-are-still-allowed-under-youtubes-new-inauthentic-content-policy-222401009.html), Engadget, 2025-07 (via search summary).

### YTS-25: July 2026 clarification: three kinds of inauthentic content
- **What:** In mid-July 2026 (TechCrunch: rolled out 2026-07-16 for all YPP members) YouTube clarified that three types of video under "inauthentic content" cannot be monetised: **generic or repetitive content**, **unsatisfying or off-putting content** (the only new category, per Tubefilter), and **AI personas tied to sensitive topics**. A channel with "too much" of any type cannot monetise. YouTube says using AI does not automatically affect monetisation eligibility. One outlet (Engadget) described these as removals, but most reports describe the effect as revenue-only.
- **Re-check 2026-12-20:** third-party policy summaries agree on the three groups (generic or template-based; unsatisfying or off-putting; AI personas on sensitive topics such as finance, legal or health), describe enforcement as channel-level removal from YPP whether or not AI made the content, and stress that the policy judges output, not tools. Wording of the AI-persona group differs between summaries (personas of real people vs any AI persona), so its exact scope is unconfirmed.
- **When to use:** Add "is this unsatisfying or off-putting?" and "does an AI persona discuss sensitive topics (health, finance, news)?" to pre-publication checks.
- **When NOT to use:** Do not assume a single video triggers channel demonetisation; the policy speaks of channels with too much such content. The exact threshold is not published.
- **Evidence:** [V] (dated 2026-07, via reporting) (contested on removal vs monetisation) · **Confidence:** Medium
- **Sources:** [YouTube clarifies policies around AI slop and upsetting videos](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/), TechCrunch, 2026-07-20, accessed 2026-12-20 (via search summary); [YouTube inauthentic content monetization policy update](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/), Tubefilter, 2026-07-13 (via search summary); [YouTube explains its AI slop policy](https://engadget.com/2226445/youtube-explains-ai-slop-policy-why-some-creators-wont-get-paid/), Engadget, 2026-07 (via search summary); [YouTube explains what can stop a channel getting paid](https://www.searchenginejournal.com/youtube-explains-what-can-stop-a-channel-getting-paid), Search Engine Journal, 2026-07 (via search summary). Re-check: [Reused vs inauthentic content: YouTube's 2025–2026 rules](https://keepmonetized.com/guides/reused-vs-inauthentic-content/), third-party guide (via search summary); [YouTube's inauthentic content policy (July 2025 / July 2026)](https://milesinsights.com/youtube-inauthentic-content-policy/), third-party guide (via search summary).

### YTS-26: What these policies mean for automated "stock footage + AI voice + template" Shorts
- **What:** Applying YTS-06, YTS-24, YTS-25 and YTS-27 to automated pipelines (such as this repository's MoneyPrinter, which assembles stock clips, TTS narration and burned-in subtitles): the tools are not the problem; **sameness and lack of added value are**. A channel whose Shorts share one template, one voice, interchangeable stock clips and scripts with little variation matches YouTube's own description of mass-produced content, risks channel-level demonetisation, and (if the footage is other creators' work) reduced Shorts reach after the October 2026 change.
- **How it works:** Policy review looks at the channel pattern and at whether it is clear the creator made the content.
- **When to use (mitigations):** Original scripts with a real point of view or research; varied structures per topic (see [frameworks](../frameworks/platform-adaptation.md)); self-shot or custom-designed visuals mixed with licensed stock; a consistent human or clearly-disclosed host; on-screen sourcing for facts; editorial review before publishing; GenAI disclosure where realistic (YTS-28).
- **When NOT to use:** Do not assume a mitigation list guarantees YPP approval; YouTube reviews manually and publishes no checklist.
- **Example:** Instead of 30 daily "5 facts about [animal]" Shorts with the same voice and stock B-roll, publish three researched Shorts a week, each with a distinct question, an on-screen source and one self-made visual.
- **Evidence:** [H] built on [V] policies · **Confidence:** Medium
- **Sources:** Derived from YTS-06, YTS-24, YTS-25, YTS-27.

### YTS-27: Reused content policy (separate from copyright)
- **What:** YouTube's reused content rule is not based on copyright, permission or fair use; content can be reused content even with permission. Allowed examples include using clips for critical review, and reused material where the creator is visible or explains what they added. Commentary, clips, compilations and reactions are reviewed under this policy.
- **When to use:** For commentary formats, make the creator's contribution unmistakable (on-camera presence, voice, analysis).
- **When NOT to use:** "I had permission" or "I credited them" does not satisfy it.
- **Evidence:** [V] · **Confidence:** High
- **Sources:** [YouTube channel monetization policies](https://support.google.com/youtube/answer/1311392?hl=en), YouTube Help, accessed 2026-12-20 (via search summary); [Search Engine Journal](https://searchenginejournal.com/youtube-original-shorts-reposted-clips-reach/591774/), 2026-10 (via search summary).

---

## 6. AI-generated content: disclosure and tools

### YTS-28: Altered or synthetic (GenAI) content must be disclosed when it looks realistic
- **What:** Since March 2024 creators must disclose content that is meaningfully altered or synthetically generated **when it seems realistic** (the help page is now titled "Disclosing use of GenAI content"). Clearly unrealistic or animated content and minor edits (e.g. colour correction, beauty filters ‡) do not need disclosure. YouTube applies labels itself for content made with **YouTube's own GenAI tools** (e.g. Dream Screen), content carrying **C2PA** metadata, and content its systems detect as AI-generated or altered. Labels appear in the expanded description ("How this content was made"); for **Shorts the label can appear as an overlay on the video**; sensitive topics get a more prominent label ‡. YouTube says disclosure does not limit a video's audience or monetisation eligibility; repeated failure to disclose can lead to YouTube adding labels and to penalties.
- **How it works:** A checkbox in the upload flow plus automatic labelling.
- **Why it works:** Viewer trust and regulatory pressure on realistic synthetic media.
- **When to use:** Disclose cloned or synthetic voices of real people, realistic AI scenes presented as real places or events, and altered footage of real events.
- **When NOT to use:** Do not label obviously stylised animation or AI help with scripts, captions or brainstorming; those are not "realistic" synthetic content.
- **Example:** A Short using an AI-generated photoreal street scene in 1920s Paris is disclosed; a cartoon explainer is not.
- **Evidence:** [V] · **Confidence:** High
- **Sources:** [Disclosing use of altered or synthetic content](https://support.google.com/youtube/answer/14328491?hl=en), YouTube Help, accessed 2026-12-20 (via search summary); [Understanding "How this content was made" disclosures](https://support.google.com/youtube/answer/15447836?hl=en), YouTube Help (via search summary); [How we're helping creators disclose altered or synthetic content](https://blog.youtube/news-and-events/disclosing-ai-generated-content), YouTube Official Blog, 2024-03-18 (via search summary); [YouTube altered content disclosure](https://9to5google.com/2024/03/18/youtube-altered-content-disclosure/?extended-comments=1), 9to5Google, 2024-03-18 (via search summary); [Improving AI labels for viewers and creators](https://blog.google/intl/en-in/products/platforms/improving-ai-labels-for-viewers-and-creators/), Google blog, undated (via search summary).

### YTS-29: YouTube's own AI tools in Shorts (Veo 3 Fast, Edit with AI, Speech to Song)
- **What:** At Made on YouTube on 2025-09-16 YouTube announced a custom **Veo 3 Fast** model in Shorts (free; 480p output; clips with sound; first in the US, UK, Canada, Australia and New Zealand; reports describe 8-second clips), building on **Dream Screen** (AI backgrounds). It also announced **Edit with AI** (a rough first draft from captured footage) and **Speech to Song** (turning dialogue into a soundtrack using Google DeepMind's Lyria 2), initially in testing. At Made on YouTube 2026 (2026-09-23) YouTube described an AI editing tool where creators describe the edits they want.
- **When to use:** Short inserts, backgrounds and transitions; output made with these tools is labelled automatically (YTS-28).
- **When NOT to use:** 480p output looks soft next to 1080p footage; do not use it for hero shots. Do not build whole channels from generated clips with little variation (YTS-24, YTS-25).
- **Evidence:** [V] (dated 2025-09) · **Confidence:** Medium (availability varies by country and changes quickly)
- **Sources:** [Made on YouTube 2025: generative AI creation tools](https://blog.youtube/news-and-events/generative-ai-creation-tools-made-on-youtube-2025/), YouTube Official Blog, 2025-09-16, accessed 2026-12-20 (via search summary); [YouTube announces new generative AI tools for Shorts creators](https://techcrunch.com/2025/09/16/youtube-announces-new-generative-ai-tools-for-shorts-creators), TechCrunch, 2025-09-16 (via search summary); [YouTube Shorts now lets you turn text into 8-second videos using Veo 3](https://www.techradar.com/ai-platforms-assistants/youtube-shorts-now-lets-you-turn-text-into-8-second-videos-using-veo-3s-ai-magic), TechRadar, 2025-09 (via search summary).

---

## 7. Community guidelines, recommendation eligibility and copyright

### YTS-30: Shorts follow the same Community Guidelines, monetisation and copyright systems as all YouTube content
- **What:** Shorts are subject to YouTube's Community Guidelines, the channel monetisation policies (YTS-24 to YTS-27), the fake engagement policy (YTS-11), hashtag rules (YTS-16) and Content ID (YTS-14). ‡ YouTube's recommendation system also limits recommendations of "borderline" content that comes close to violating guidelines without breaking them, and favours authoritative sources for news and information topics (described in the YouTube recommendation-system blog; not re-verified this session).
- **When to use:** For news, health, finance and elections topics, cite authoritative sources on screen and avoid sensational framing.
- **When NOT to use:** Do not assume that a video that is not removed is fully eligible for recommendation.
- **Evidence:** [V] for policy coverage; ‡ for borderline-content handling · **Confidence:** Medium
- **Sources:** [On YouTube's recommendation system](https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/), YouTube Official Blog, 2021 ‡ (via search summary); [Fake engagement policy](https://support.google.com/youtube/answer/3399767?hl=en), YouTube Help (title via search results).

### YTS-31: Audience behaviour on Shorts
- **What (official):** Shorts viewers swipe without choosing what comes next (YTS-02); they can now watch at 2× and hide overlays (YTS-20); Shorts series play on TV (YTS-18); and YouTube says microdramas grew strongly in 2026 (YTS-18, YouTube-reported). Satisfaction surveys and Not interested let viewers push back on content (YTS-01).
- **What (creator observation):** A share of viewers watches muted; captions and on-screen text carry the message. Shorts reached through search behave more like intent-led views (higher patience) than feed views.
- **When to use:** Burned-in captions; clear speech that survives 2×; separate analysis of feed vs search traffic.
- **Evidence:** [V] for platform behaviours; [O] for muted viewing and search patience · **Confidence:** Medium
- **Sources:** See YTS-01, YTS-02, YTS-18, YTS-20.

---

## 8. Specs table

| Spec | Value | Status | Source |
|------|-------|--------|--------|
| Max Shorts length | 3 minutes (for uploads from 2024-10-15 ‡) | [V] | [Understand three-minute YouTube Shorts](https://support.google.com/youtube/answer/15424877?hl=en) (via search summary) |
| Aspect ratio | Square or vertical (taller than wide) | [V] / ‡ for "square" wording | [Understand three-minute YouTube Shorts](https://support.google.com/youtube/answer/15424877?hl=en) (via search summary) |
| Content ID + over 1 minute | Blocked globally while a claim is active (any claim type) | [V] | [Understand three-minute YouTube Shorts](https://support.google.com/youtube/answer/15424877?hl=en) (via search summary) |
| Recommended resolution | 1080 × 1920 | ‡ not re-verified | YouTube Help upload encoding settings (URL not retrieved) |
| Upload file size / duration (all uploads) | 256 GB or 12 hours, whichever is less; 15 minutes until account verified | [V] | [Upload videos longer than 15 minutes](https://support.google.com/youtube/answer/71673?hl=en) (via search summary) |
| Title | 100 characters (displays truncated well before; aim ~60) | [V] (re-checked 2026-12-20) | [Edit video settings](https://support.google.com/youtube/answer/57404), YouTube Help (via search summary) |
| Description | 5,000 characters | [V] (re-checked 2026-12-20) | [Edit video details](https://support.google.com/youtube/answer/187594), YouTube Help (via search summary) |
| Hashtags | More than 60 → all ignored (official page opened 2026-12-21; the "15" figure in third-party guides is outdated); up to 3 shown by the title; misleading/unrelated tags may cause removal; not required on Shorts | [V] | [Hashtags help](https://support.google.com/youtube/answer/6390658) (via search summary); [TechCrunch 2023](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/) |
| Thumbnail | Custom Shorts thumbnails since 2026-07 (YPP first, then wider); verified account required; 9:16 recommended; not shown in the main Shorts feed (reported) | [V] (via reporting) | [Tubefilter 2026-07-24](https://www.tubefilter.com/2026/07/24/youtube-shorts-custom-thumbnails-neal-mohan-feature-update/); [Add custom thumbnails](https://support.google.com/youtube/answer/72431) |
| Links | Not clickable in Shorts descriptions/comments since 2023-08-31; use related-video link | [V] | [Some Updates to Links on YouTube](https://yt.be/help/links) (via search summary) |
| View definition | Every play/replay (since 2025-03-31); engaged views used for YPP and revenue | [V] | [TechCrunch 2025-03-26](https://techcrunch.com/2025/03/26/youtube-is-changing-how-youtube-shorts-views-are-counted) (via search summary) |
| YouTube Veo 3 Fast output | 480p, with sound; ~8 s clips (reported) | [V] (via reporting) | [YouTube Blog 2025-09-16](https://blog.youtube/news-and-events/generative-ai-creation-tools-made-on-youtube-2025/) (via search summary) |
| Safe zones | No official organic Shorts safe-zone spec located; keep key content away from bottom (title/channel) and right-side (actions) overlays | ‡ / [O] | Not retrieved |
| GenAI disclosure | Required for realistic altered/synthetic content; auto-label for YouTube GenAI tools and C2PA | [V] | [Disclosing use of GenAI content](https://support.google.com/youtube/answer/14328491?hl=en) (via search summary) |

---

## 9. Adapting a video for YouTube Shorts

What to change compared with other platforms (see [platform adaptation framework](../frameworks/platform-adaptation.md), [TikTok](./tiktok.md), [Instagram Reels](./instagram-reels.md)):

1. **Audio check for anything over 60 seconds.** A TikTok or Reels cut longer than a minute with a trending label track will be **blocked worldwide** on Shorts if Content ID claims it (YTS-14). Re-score with original or licensed audio, or trim under 60 seconds.
2. **Remove other platforms' watermarks.** Reposted, aggregated content loses Shorts reach since October 2026 (YTS-06) and risks the reused/inauthentic content policies (YTS-24, YTS-27).
3. **Write a real title.** Shorts titles are searchable and shown on search, channel and hashtag pages; write a 100-character-max descriptive title (‡ limit) instead of reusing a TikTok caption full of hashtags. Keep hashtags to a few relevant ones; never more than 60 (YTS-16).
4. **Plan the bridge to long-form.** Add a related-video link to the matching long-form video (YTS-15); Shorts and long-form are recommended separately (YTS-02).
5. **Thumbnail for search and channel pages.** Make a 9:16 custom thumbnail if the channel is eligible (YTS-17); in the feed, the opening frames still do the work.
6. **Opening for "viewed vs swiped".** The first frames must earn the choice to view (YTS-04). The same hook as TikTok usually works, but check the YouTube-specific metric.
7. **Make speech survive 2× playback and on-screen text survive "Clear screen"** (YTS-20).
8. **Disclosure.** Tick the GenAI disclosure for realistic synthetic content (YTS-28); YouTube's mechanism differs from TikTok's label toggle.
9. **Monetisation framing.** Shorts revenue depends on engaged views and, from 2027-02-01, on reaching 10M qualified Shorts views per 90 days (YTS-23); TikTok pays only for videos over one minute. Do not lengthen a Short for YouTube monetisation; length is not a Shorts revenue criterion.
10. **Series.** For multi-part content on YPP channels, use Shorts series (YTS-18) instead of "part 2 on my profile" captions.

---

## 10. Myths and unverified claims

| Claim | Status | What YouTube has actually said |
|-------|--------|--------------------------------|
| "You must add #Shorts for a video to count as a Short" | Unverified / likely outdated | Classification is by length (≤3 min) and square/vertical aspect ratio (YTS-13). Hashtags are not required on Shorts (Sherman, 2023). |
| "Hashtags don't matter" | Partly true | Not required, can help in some cases; >60 hashtags means all are ignored; misleading tags can lead to removal (YTS-16). |
| "Post X Shorts per day" | Not supported | No magic number; invest in better Shorts rather than many low-quality ones (YTS-05). |
| "Post at the best time of day" | Mostly not supported | Apart from breaking news, focus on what you post more than when (YTS-05). |
| "Delete and re-upload a flop to re-trigger the algorithm" | Contradicted | "Not a great strategy" (Sherman, 2023); re-uploads of others' content lose reach since 2026-10 (YTS-06). |
| "Shorts kill your long-form channel" | Not supported | Shorts and long-form use separate recommendation systems (YTS-02); YouTube has not said Shorts penalise long-form. |
| "Shadowbans" | No official acknowledgement found this session | Documented restrictions do exist and are visible: Content ID blocks (YTS-14), monetisation removal (YTS-24), reduced reach for aggregators (YTS-06), Community Guidelines actions. Low reach without a notice is not evidence of a hidden ban. |
| "AI content is demonetised" | Contradicted | Using AI does not automatically affect monetisation; mass-produced, repetitive, unsatisfying content and AI personas on sensitive topics are the targets (YTS-24, YTS-25). |
| "Longer Shorts (1–3 min) get pushed more" | Unverified | No official statement found; >1-minute Shorts carry a Content ID block risk (YTS-14). |
| "The view-count change cut my earnings" | Misread | Counting changed on 2025-03-31, but YPP and revenue still use engaged views; per-view RPM looks lower because views went up (YTS-09). |
| "Every Short gets a fixed test batch" | Unverified | Sherman described the system searching for an audience over a few hundred or thousand views, not a fixed batch (YTS-03). |

---

---

## Verified on the official pages (2026-12-21, pages opened directly)

### YTS-32: Official text confirms the key Shorts, hashtag, monetisation and 2027 rules
- **What (quoted or closely paraphrased from YouTube Help, opened 2026-12-21):**
  - **Hashtags:** "If a video or playlist has more than 60 hashtags, we'll ignore each hashtag on that content. Over-tagging may result in the removal of your video from your uploads or from search." Up to three of the most engaging hashtags from the description appear by the title; misleading or unrelated hashtags may lead to removal. This **supersedes** the "more than 15" figure repeated by third-party guides.
  - **Three-minute Shorts:** square or vertical uploads up to three minutes (from 2024-10-15; Official Artist Channels from 2025-12-08) are Shorts and can be monetised through Shorts revenue sharing. "Any Short that is over one minute in duration with an active copyright claim of any type, including manual claims," is blocked. Most songs from YouTube's library can be used for up to 90 seconds in a 3-minute Short; some tracks are limited to 60 or 30 seconds; YouTube Audio Library music receives no Content ID claim.
  - **Titles/descriptions:** "Video titles have a character limit of 100 characters"; "Video descriptions have a character limit of 5,000 characters"; neither can include invalid characters.
  - **Inauthentic content (channel monetisation policies):** renamed from "repetitious content" on 2025-07-15. Reviewers may focus on a channel's main theme, most viewed and newest videos, biggest share of watch time, metadata and About section. The policy now has three parts: *Generic or repetitive content* — examples include "similar or repetitive content with low educational value, commentary, narratives, or minimal variation across videos", "image slideshows, templated storylines, or scrolling text with minimal or no narrative, commentary, or educational value" and **"AI-generated content made with generic or unoriginal templates giving the impression of mass production without adding the creator's original, authentic insights or perspective"**; *Unsatisfying or off-putting content* — "relies heavily on emotionally manipulative formulas, mimics existing formats or stories to a degree that the videos feel interchangeable, or appears designed to shock or surprise viewers for the sole purpose of getting views" (allowed examples include putting your own spin on a trend and "using AI to visualize a unique character and narrative you invented"); *AI personas related to sensitive topics* — "an AI 'doctor' providing medical diagnoses", "AI-generated podcast hosts offering financial guidance", "AI personas giving legal advice".
  - **2027 YPP changes (Changes to the YouTube Partner Program):** from 2027-02-01 new applicants need 1,000 subscribers plus 8,000 qualified watch hours in 365 days or 20M qualified Shorts views in 90 days; existing members are not affected; the fan-funding tier stays at 500 subscribers plus 3,000 hours or 3M Shorts views; "To earn each month from the Shorts Creator Pool, creators will now need to maintain 10M qualified Shorts views over the last 90 days" (missing it does not remove a channel from YPP or affect long-form earnings); activity = 1,000 hours in 365 days, or 1M Shorts views in 90 days, or 2 long-form videos or 5 Shorts every 90 days, with a 90-day recovery window; updated terms must be accepted by 2027-01-31 or the associated earnings stop (YPP status is unaffected). Current entry thresholds until then: 1,000 subscribers plus 4,000 watch hours in 12 months or 10M Shorts views in 90 days.
- **Why it matters here:** MoneyPrinter's default output (templated stock footage + AI voice) is a near-literal match for the AI-template example in the generic/repetitive group. Use the `develop` pipeline to add original research, perspective and own assets per video.
- **Evidence:** [V] (official pages opened 2026-12-21) · **Confidence:** High
- **Sources:** [Find playlists & videos using hashtags](https://support.google.com/youtube/answer/6390658); [Understand three-minute YouTube Shorts](https://support.google.com/youtube/answer/15424877); [Edit video settings](https://support.google.com/youtube/answer/57404); [YouTube channel monetization policies](https://support.google.com/youtube/answer/1311392); [Changes to the YouTube Partner Program](https://support.google.com/youtube/answer/12843009); [YouTube Partner Program overview & eligibility](https://support.google.com/youtube/answer/72851). All YouTube Help, accessed 2026-12-21.

## Practical checklist

- [ ] For any Short over 60 seconds, confirm no third-party audio or footage that could carry a Content ID claim.
- [ ] Upload a clean, watermark-free master; never repost other creators' clips without a substantial original layer.
- [ ] Before applying to YPP, audit the channel for template sameness against the inauthentic-content examples (narrated slideshows, scrolling text, minimal variation).
- [ ] Tick the GenAI disclosure for any realistic synthetic visuals or voices.
- [ ] Write a descriptive, searchable title; use only a few relevant hashtags.
- [ ] Add a related-video link to the matching long-form video.
- [ ] Judge the opening by "viewed vs swiped away", the middle by the retention graph, and monetisation by engaged views.
- [ ] Use engaged views when comparing with anything published before 2025-03-31.
- [ ] Keep narration intelligible at 2× and burn in captions; keep key text clear of bottom and right-side overlays.
- [ ] Add a 9:16 custom thumbnail where available for search and channel-page discovery.
- [ ] For multi-part content on YPP channels, organise episodes as a Shorts series.
- [ ] Existing YPP members: accept the revised terms in YouTube Studio by 2027-01-31; model Shorts income against the 10M-qualified-views-per-90-days threshold from 2027-02-01.
- [ ] Log each Short's metrics in [analytics](./analytics.md) and turn creator beliefs into experiments, not rules.

---

## Sources

1. [How YouTube recommendations work](https://support.google.com/youtube/answer/16089387?hl=en), YouTube Help, undated (current), accessed 2026-12-20 (via search summary).
2. [On YouTube's recommendation system](https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/), YouTube Official Blog, 2021 (date ‡), accessed 2026-12-20 (via search summary).
3. [YouTube demystifies the Shorts algorithm, views and answers other creator questions](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/), TechCrunch, 2023-08-25, accessed 2026-12-20 (via search summary).
4. [YouTube explains how the Shorts algorithm works](https://www.searchenginejournal.com/youtube-explains-how-shorts-algorithm-works/494953/), Search Engine Journal, 2023, accessed 2026-12-20 (via search summary).
5. [YouTube shares advice for Shorts creators, including notes on hashtags](https://www.socialmediatoday.com/news/youtube-shares-advice-for-shorts-creators-including-notes-on-hashtags-the/691835/), Social Media Today, 2023, accessed 2026-12-20 (via search summary).
6. [YouTube Shorts Product Lead Offers Insights For Creators And Brands](https://www.mediapost.com/publications/article/388588/youtube-shorts-product-lead-offers-insights-for-cr.html), MediaPost, 2023, accessed 2026-12-20 (via search summary).
7. [How the YouTube Shorts Algorithm Works, According to YouTube](https://buffer.com/resources/youtube-shorts-algorithm/), Buffer (vendor blog), accessed 2026-12-20 (via search summary).
8. [YouTube Shorts algorithm](https://fliki.ai/blog/youtube-shorts-algorithm), fliki.ai (vendor blog; dates inconsistent), accessed 2026-12-20 (via search summary).
9. [Understand your YouTube video reach](https://support.google.com/youtube/answer/9314355?hl=en), YouTube Help, accessed 2026-12-20 (via search summary).
10. [Understand your YouTube content performance](https://support.google.com/youtube/answer/12220281), YouTube Help, accessed 2026-12-20 (via search summary).
11. [Content tab analytics tips](https://support.google.com/youtube/answer/12942217?hl=en), YouTube Help, accessed 2026-12-20 (via search summary).
12. [YouTube adds more Shorts performance insights](https://www.socialmediatoday.com/news/youtube-adds-more-shorts-performance-insights-updated-chat-moderation-role/643311), Social Media Today, accessed 2026-12-20 (via search summary).
13. [YouTube is changing how YouTube Shorts views are counted](https://techcrunch.com/2025/03/26/youtube-is-changing-how-youtube-shorts-views-are-counted), TechCrunch, 2025-03-26, accessed 2026-12-20 (via search summary).
14. [YouTube is making Shorts views go up](https://www.tubefilter.com/2025/03/26/youtube-shorts-views-counting-stats/), Tubefilter, 2025-03-26, accessed 2026-12-20 (via search summary).
15. [YouTube changes Shorts view counts, no change to monetization](https://www.searchenginejournal.com/youtube-changes-shorts-view-counts-no-change-to-monetization/543005/), Search Engine Journal, 2025-03, accessed 2026-12-20 (via search summary).
16. [YouTube Shorts view count update wins over brands, but creators aren't sold](https://digiday.com/media/youtube-shorts-view-count-update-wins-over-brands-but-creators-arent-sold/), Digiday, 2025, accessed 2026-12-20 (via search summary).
17. [Understand three-minute YouTube Shorts](https://support.google.com/youtube/answer/15424877?hl=en), YouTube Help, accessed 2026-12-20 (via search summary).
18. [Learn about Content ID claims](https://support.google.com/youtube/answer/6013276?hl=en), YouTube Help, accessed 2026-12-20 (via search summary).
19. [Manage Shorts as a rights holder](https://support.google.com/youtube/answer/13053317), YouTube Help, accessed 2026-12-20 (title via search results).
20. [Music eligibility for YouTube Shorts](https://support.google.com/youtube/answer/13486873?hl=en), YouTube Help, accessed 2026-12-20 (title via search results).
21. [Some Updates to Links on YouTube](https://yt.be/help/links), YouTube Help, 2023-08, accessed 2026-12-20 (via search summary).
22. [YouTube is disabling links on Shorts to cut down on spam](https://techcrunch.com/2023/08/10/youtube-is-disabling-links-on-shorts-to-cut-down-on-spam), TechCrunch, 2023-08-10, accessed 2026-12-20 (via search summary).
23. [Hashtags on YouTube](https://support.google.com/youtube/answer/6390658), YouTube Help, accessed 2026-12-20 (via search summary).
24. [Upload videos longer than 15 minutes](https://support.google.com/youtube/answer/71673?hl=en), YouTube Help, accessed 2026-12-20 (via search summary).
25. [Add custom thumbnails on YouTube](https://support.google.com/youtube/answer/72431), YouTube Help, accessed 2026-12-20 (via search summary).
26. [YouTube Shorts custom thumbnails](https://www.tubefilter.com/2026/07/24/youtube-shorts-custom-thumbnails-neal-mohan-feature-update/), Tubefilter, 2026-07-24, accessed 2026-12-20 (via search summary).
27. [YouTube enables custom Shorts thumbnails](https://www.socialmediatoday.com/news/youtube-enables-custom-shorts-thumbnails/), Social Media Today, 2026, accessed 2026-12-20 (via search summary).
28. [YouTube ends 2-year wait for Shorts thumbnails but blocks A/B testing](https://ppc.land/youtube-ends-2-year-wait-for-shorts-thumbnails-but-blocks-a-b-testing/), PPC Land, 2026, accessed 2026-12-20 (via search summary).
29. [Made on YouTube: Shorts series and TV features](https://blog.youtube/news-and-events/made-on-youtube-creators-shorts-series-tv-features/), YouTube Official Blog, 2026-09-23, accessed 2026-12-20 (via search summary).
30. [YouTube's new Shorts series feature brings episodic viewing to Shorts](https://techcrunch.com/2026/09/23/youtubes-new-short-series-feature-brings-episodic-viewing-to-shorts/), TechCrunch, 2026-09-23, accessed 2026-12-20 (via search summary).
31. [Made on YouTube: Shorts series and microdramas](https://www.tubefilter.com/2026/09/24/made-on-youtube-shorts-series-microdramas/amp/), Tubefilter, 2026-09-24, accessed 2026-12-20 (via search summary).
32. [YouTube Shorts are getting even shorter with an update that lets you double the playback speed](https://techcrunch.com/2026/06/25/youtube-shorts-are-getting-even-shorter-with-an-update-that-lets-you-double-the-playback-speed/), TechCrunch, 2026-06-25, accessed 2026-12-20 (via search summary).
33. [YouTube Partner Program overview & eligibility](https://support.google.com/youtube/answer/72851?hl=en-GB), YouTube Help, accessed 2026-12-20 (via search summary).
34. [Overview of the expanded YouTube Partner Program](https://support.google.com/youtube/answer/13429240?hl=en), YouTube Help, accessed 2026-12-20 (via search summary).
35. [How to earn money on YouTube](https://support.google.com/youtube/answer/72857), YouTube Help, accessed 2026-12-20 (via search summary).
36. [YouTube Partner Program updates for 2027: new opportunities to earn](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/), YouTube Official Blog, 2026-08-10, accessed 2026-12-20 (title via search results).
37. [YouTube updates Partner Program terms with Shorts payout rules](https://www.searchenginejournal.com/youtube-updates-partner-program-terms-shorts-payout-rules/585331/), Search Engine Journal, 2026-08, accessed 2026-12-20 (via search summary).
38. [YouTube just doubled the price of admission to its Partner Program](https://thenextweb.com/news/youtube-partner-program-doubles-entry-requirements-2027), The Next Web, 2026-08, accessed 2026-12-20 (via search summary).
39. [YouTube Partner Program monetization change, Shorts ad revenue](https://kotaku.com/youtube-partner-program-monetization-change-youtube-shorts-ad-revenue-2000723397), Kotaku, 2026-08, accessed 2026-12-20 (via search summary).
40. [YouTube Partner Program changes](https://www.androidheadlines.com/?p=1299479), Android Headlines, 2026-08, accessed 2026-12-20 (via search summary).
41. [YouTube Premium Lite expansion and monetization changes](https://9to5google.com/2026/08/10/youtube-premium-lite-expansion-monetization-changes/), 9to5Google, 2026-08-10, accessed 2026-12-20 (via search summary).
42. [YouTube YPP requirements 2027: what changes on February 1](https://www.creatipi.com/blog/youtube-ypp-2027-changes-what-creators-should-do-now/), Creatipi (third-party), 2026, accessed 2026-12-20 (via search summary).
43. [YouTube puts a 10 million view floor under Shorts earnings from February 2027](https://www.elev8or.io/blog/bio/youtube-shorts-creator-pool-2027), Elev8or (third-party, critical), 2026, accessed 2026-12-20 (via search summary).
44. [YouTube Shorts monetization policies](https://support.google.com/youtube/answer/12504220?hl=en), YouTube Help, accessed 2026-12-20 (via search summary).
45. [YouTube new Partner Program terms: Shorts revenue sharing from February 1](https://techcrunch.com/2023/01/09/youtube-new-partner-program-terms-shorts-revenue-sharing-february-1/), TechCrunch, 2023-01-09, accessed 2026-12-20 (via search summary).
46. [Share revenue using Creator Music](https://support.google.com/youtube/answer/12657860), YouTube Help, accessed 2026-12-20 (title via search results).
47. [YouTube channel monetization policies](https://support.google.com/youtube/answer/1311392?hl=en), YouTube Help, accessed 2026-12-20 (via search summary).
48. [YouTube prepares crackdown on mass-produced and repetitive videos as concern over AI slop grows](https://techcrunch.com/2025/07/09/youtube-prepares-crackdown-on-mass-produced-and-repetitive-videos-as-concern-over-ai-slop-grows), TechCrunch, 2025-07-09, accessed 2026-12-20 (via search summary).
49. [YouTube clarifies monetization update on inauthentic, repeated content](https://www.socialmediatoday.com/news/youtube-clarifies-monetization-update-inauthentic-repeated-content/752892/), Social Media Today, 2025-07, accessed 2026-12-20 (via search summary).
50. [YouTube clarifies monetization update targeting spam, not reaction channels](https://www.searchenginejournal.com/youtube-clarifies-monetization-update-targeting-spam-not-reaction-channels/550123/), Search Engine Journal, 2025-07, accessed 2026-12-20 (via search summary).
51. [YouTube Targets "Inauthentic" Content](https://www.plagiarismtoday.com/2025/07/08/youtube-targets-inauthentic-content/), Plagiarism Today, 2025-07-08, accessed 2026-12-20 (via search summary).
52. [Never fear, reaction videos are still allowed under YouTube's new "inauthentic content" policy](https://www.engadget.com/entertainment/youtube/never-fear-reaction-videos-are-still-allowed-under-youtubes-new-inauthentic-content-policy-222401009.html), Engadget, 2025-07, accessed 2026-12-20 (via search summary).
53. [YouTube clarifies policies around AI slop and upsetting videos](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/), TechCrunch, 2026-07-20, accessed 2026-12-20 (via search summary).
54. [YouTube inauthentic content monetization policy update](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/), Tubefilter, 2026-07-13, accessed 2026-12-20 (via search summary).
55. [YouTube explains its AI slop policy and why some creators won't get paid](https://engadget.com/2226445/youtube-explains-ai-slop-policy-why-some-creators-wont-get-paid/), Engadget, 2026-07, accessed 2026-12-20 (via search summary).
56. [YouTube explains what can stop a channel getting paid](https://www.searchenginejournal.com/youtube-explains-what-can-stop-a-channel-getting-paid), Search Engine Journal, 2026-07, accessed 2026-12-20 (via search summary).
57. [YouTube original Shorts vs reposted clips reach](https://searchenginejournal.com/youtube-original-shorts-reposted-clips-reach/591774/), Search Engine Journal, 2026-10, accessed 2026-12-20 (via search summary).
58. [YouTube Shorts promoting original content over reposts](https://www.androidauthority.com/youtube-shorts-promoting-original-content-reposts-3718668/), Android Authority, 2026-10, accessed 2026-12-20 (via search summary).
59. [YouTube cuts reach of re-uploaded Shorts in originality push](https://www.androidheadlines.com/2026/10/youtube-cuts-reach-reuploaded-shorts-originality-push.html), Android Headlines, 2026-10, accessed 2026-12-20 (via search summary).
60. [Disclosing use of altered or synthetic content / GenAI content](https://support.google.com/youtube/answer/14328491?hl=en), YouTube Help, accessed 2026-12-20 (via search summary).
61. [Understanding "How this content was made" disclosures on YouTube](https://support.google.com/youtube/answer/15447836?hl=en), YouTube Help, accessed 2026-12-20 (via search summary).
62. [How we're helping creators disclose altered or synthetic content](https://blog.youtube/news-and-events/disclosing-ai-generated-content), YouTube Official Blog, 2024-03-18, accessed 2026-12-20 (via search summary).
63. [YouTube altered content disclosure](https://9to5google.com/2024/03/18/youtube-altered-content-disclosure/?extended-comments=1), 9to5Google, 2024-03-18, accessed 2026-12-20 (via search summary).
64. [Improving AI labels for viewers and creators](https://blog.google/intl/en-in/products/platforms/improving-ai-labels-for-viewers-and-creators/), Google blog (India), undated, accessed 2026-12-20 (via search summary).
65. [Made on YouTube 2025: generative AI creation tools](https://blog.youtube/news-and-events/generative-ai-creation-tools-made-on-youtube-2025/), YouTube Official Blog, 2025-09-16, accessed 2026-12-20 (via search summary).
66. [YouTube announces new generative AI tools for Shorts creators](https://techcrunch.com/2025/09/16/youtube-announces-new-generative-ai-tools-for-shorts-creators), TechCrunch, 2025-09-16, accessed 2026-12-20 (via search summary).
67. [YouTube Shorts now lets you turn text into 8-second videos using Veo 3](https://www.techradar.com/ai-platforms-assistants/youtube-shorts-now-lets-you-turn-text-into-8-second-videos-using-veo-3s-ai-magic), TechRadar, 2025-09, accessed 2026-12-20 (via search summary).
68. [Fake engagement policy](https://support.google.com/youtube/answer/3399767?hl=en), YouTube Help, accessed 2026-12-20 (title via search results).

## Open questions / gaps

- **Direct page reads needed:** every YouTube Help citation here came through search summaries. Before these rules are built into templates or tools, fetch and quote: 15424877 (three-minute Shorts, including the 2025-12-08 music-channel note), 12504220 (Shorts monetisation, 2027 threshold wording), 1311392 (inauthentic/reused content, July 2026 three-category text), 14328491 (GenAI disclosure), 72851/13429240 (YPP thresholds before and after 2027-02-01).
- **2027 YPP numbers:** confirm 8,000 watch hours / 20M Shorts views for new applicants and the exact "activity check" criteria on the official blog post and help pages; outlets differ.
- **‡ items:** 2024-10-15 start date of 3-minute Shorts, "square" aspect wording, 1080×1920 recommendation, title (100) and description (5,000) limits, remix tools (YTS-19), borderline-content handling (YTS-30), the fuller analytics metric list (YTS-10).
- **Recommendation details not published:** relative weights of likes, shares, comments and subscriptions; whether the Shorts feed weights recency (claimed by a vendor blog); whether length is normalised (YTS-07).
- **Originality enforcement (Oct 2026):** what counts as "significant changes"; whether podcast-clip and AI-remix channels are covered; how long reach re-evaluation takes.
- **Hook testing:** one summary mentioned a test of up to three alternative openings announced at Made on YouTube 2026; no source confirmed it. Verify before recording as a feature.
- **Shadowban statements:** no on-record YouTube statement on "shadowbans" was retrieved this session; locate Creator Liaison statements.
- **Safe zones:** no official organic Shorts safe-zone specification was found.
- **Music:** current rules on which Shorts audio-library tracks can be used in 1–3-minute Shorts (13486873) were not read.
