# Content Performance Analytics
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: what each platform's short-form metrics actually measure, how to read retention curves, which ratios to compute, how to compare videos without fooling yourself, a symptom-to-fix diagnostic framework, measurement time windows, and a learning loop that turns analytics into experiments. Platforms: tiktok, youtube-shorts, instagram-reels, facebook-reels, snapchat-spotlight.
> Related: [retention](./retention.md) · [hooks](./hooks.md) · [TikTok](./tiktok.md) · [YouTube Shorts](./youtube-shorts.md) · [Instagram Reels](./instagram-reels.md) · [analytics diagnostics framework](../frameworks/analytics-diagnostics.md) · [experiments](../experiments/experiments.md)

**Research note for this session (read before relying on this file).** All sources below were
seen through web-search result summaries. Direct fetching of `support.google.com` and
`blog.youtube` was blocked by this session's network settings, and the session's web-search
budget ran out after about 25 searches. Every citation is therefore marked "(via search
summary)". Academic sources on heavy-tailed popularity and controlled experiments were *not*
retrieved; the statistics section is written from standard statistical reasoning and tagged
accordingly (see "Open questions / gaps"). No number in this file was invented; where a number
appears it is either a platform rule or a worked example that is labelled as such.

---

## 0. How to use this file

1. Start with the **metric dictionary** (section 1) so you know what a number means on the
   platform you are reading. The same word ("views") means different things on different
   platforms and changed meaning in 2024–2026.
2. Read retention curves with section 3.
3. Turn raw counts into **rates per view / per reach** (section 4) and compare each video
   against **your own recent median**, not a blog's "industry average" (sections 4–5).
4. When something looks wrong, use the **diagnostic table** (section 7): symptom → hypotheses →
   what to check → what to change. Almost every cause listed there is a hypothesis to test.
5. Feed what you learn into the **learning loop** (section 8) and the
   [experiments](../experiments/experiments.md) files.

---

## 1. Metric dictionary

Short keys in square brackets (e.g. [YT-PERF]) point to the full **Sources** list at the end.
"Not retrieved" means this session could not confirm an official definition; do not treat the
cell as authoritative. In-app menu paths change often and were not verified; look for the
named metric in each platform's per-video analytics screen.

| Metric | Official name and definition by platform (dated where known) | Where to find | Caveats |
|---|---|---|---|
| **Views** | **YouTube Shorts:** since 2025-03-31 a view is counted each time a Short *starts to play or replay*, with no minimum watch time [TC-2025][YT-ENG]. From 2026-08-24 the same first-frame rule applies to all YouTube formats (long-form, Shorts, Live) [YT-THREAD][NS-2026]. **Instagram & Facebook:** "Views" = "the number of times a reel or video was played or the number of times photo or text posts were on screen", calculated the same way on both apps [META-VIEWS]; Instagram switched in Aug 2024 [TF-IGV], Facebook announced 2024-11-14 [META-VIEWS], the API retired Plays/Impressions on 2025-04-21 [AGP]. **TikTok:** "total views" listed in analytics [TT-CA]; organic counting rule not retrieved. **Snapchat:** third-party glossary describes Spotlight Views as times viewers started watching [SIR-SNAP]; official wording not retrieved. | Per-video analytics on every platform; public counter on the post. | Views now include replays on YouTube Shorts, Instagram and Facebook, so a loopable 7-second video can rack up views faster than unique people. Never compare raw views across platforms. |
| **Engaged views** (YouTube) | The *old* view count kept under a new name: views that met YouTube's former watch-time threshold [YT-ENG][TC-2025]. Shorts monetization (YPP) is based on engaged views [TC-2025]. After 2026-08-24, coverage says engaged views sit in YouTube Analytics' Advanced Mode and become the primary monetization metric across formats [NS-2026][SMT-2026]. | YouTube Studio analytics (Advanced Mode per coverage). | YouTube has not published the exact threshold in the sources seen. Engaged views ÷ views is a useful "first-seconds survival" ratio. |
| **Impressions / shown in feed** | **YouTube Shorts:** "Shown in feed — the number of times your Short is shown in the Shorts feed" [YT-PERF]. **Instagram/Facebook:** Impressions retired in favour of Views (2024–2025) [META-VIEWS][AGP]. **TikTok/Snapchat:** not retrieved. | YouTube Studio, Shorts reach data. | Covers the Shorts feed only, not other surfaces [YT-PERF via third-party note]. |
| **Reach / unique viewers** | **Instagram:** "Accounts reached" = the number of unique accounts that saw your reel on screen at least once, *whether or not it was played*; the metric is estimated and "in development" [IG-REACH]. **Facebook:** Graph API reach-style counts are described as estimated [FB-GRAPH]. **Snapchat:** third-party glossary lists Spotlight Viewers as unique viewers [SIR-SNAP]. **YouTube/TikTok:** unique-viewer definitions for Shorts not retrieved. | Per-reel insights. | Reach is estimated. On Instagram reach > plays is possible because reach counts on-screen exposure. Best denominator for "per person" rates. |
| **Viewed vs swiped away / skip rate / view rate** | **YouTube Shorts:** "Viewed (vs. swiped away)" / "How many chose to view" = the percentage of times viewers viewed your Short versus swiped away [YT-PERF][YT-1715072][YT-REACH]. **Instagram Reels:** "Skip rate" = the percentage of views where viewers skip within the first 3 seconds [META-DEV-2025-12]; introduced with the retention chart (reported Aug 2025) and replaced "view rate", which was the share who watched past 3 seconds [SMT-IGRET][SAMOSA]. **TikTok/Facebook/Snapchat:** no equivalent retrieved. | YouTube: Shorts reach card; Instagram: reel insights. | YouTube does not publish how swipe-away is calculated in detail, nor benchmarks [YT-PERF via summary]. Instagram publishes no target skip rate; numbers like "under 30%" come from third-party tools [METRICOOL-IG via summary]. |
| **Average watch time / average view duration** | **TikTok:** "Average watch time" in analytics [TT-CA]; in TikTok's ads reporting, average watch time is the average time played per single view *including replay time* [TT-ADS-VP], and average view time = total play time ÷ views [TT-ONE]. **Facebook (and Meta generally):** "Average Minutes Viewed" replaced "Average Watch Time" (2024-11) [META-VIEWS]. **Instagram:** third-party docs describe average watch time as watch time ÷ initial plays, which can exceed the video length because replays add time [SPR-IG][SUPERM]. **Snapchat:** "Spotlight Average View Time" = the average time Snapchatters spend watching a creator's Spotlight posts (2025-06-12) [SNAP-2025]. **YouTube:** average view duration (help-page wording not retrieved this session). | Per-video analytics. | Depends heavily on video length. Since denominators (views) now include replays on several platforms, compare only within one platform and one counting era. |
| **Average percentage viewed / average view rate** | **YouTube:** average percentage viewed (definition not re-retrieved); can exceed 100% on Shorts because replays count [COS via summary — third-party]. **Snapchat:** "Spotlight Average View Rate" = "the average percent of a creator's Spotlight posts that Snapchatters completed watching" (2025-06-12) [SNAP-2025]. | YouTube Studio; Snapchat Insights. | Above 100% does not mean everyone finished: an average hides a mix of early leavers and heavy re-watchers [CS via summary]. |
| **Completion / watched full video** | **TikTok:** "Watched full video" = percentage of viewers who watched the entire video [TT-CA]. **Others:** derive from the retention curve's last point (not a separately retrieved metric). | TikTok post analytics. | Mechanically lower for longer videos; compare only similar lengths [SIR-TT][SOC]. |
| **Retention curve** | **YouTube:** audience retention report with "key moments" (intro, top moments, spikes, dips) [YT-KEYM][YT-RET]. **Instagram:** per-reel "Retention" chart showing the share of views still watching at each moment (reported Aug 2025) [SMT-IGRET][SAMOSA]. **Facebook:** retention = percentage of plays at each timestamp segment out of total plays; if someone skipped the start, their curve starts where playback started [FB-GRAPH]. **TikTok:** retention graph in post analytics (third-party description) [SIR-TT]. **Snapchat:** not retrieved. | Per-video analytics. | YouTube's labelled key moments need videos ≥60 s and ≥100 views [YT-KEYM], so most Shorts get the curve without the labels. |
| **Rewatches / loops / replays** | **Instagram & Facebook:** the separate "replays" metric was removed in the 2024 Views change; replays are folded into Views [META-VIEWS][AGP]. **YouTube Shorts:** replays count as views since 2025-03-31 [TC-2025]. **TikTok:** replay time is included in average watch time (ads definition) [TT-ADS-VP]. | Not directly reported anywhere seen; infer. | Infer loops from average watch time > length, average percentage viewed > 100%, or views ÷ reach well above 1. |
| **Total watch time** | **TikTok:** "total play time" = cumulative time users spend watching (ads/One reporting) [TT-ONE]. **Facebook:** "Minutes Viewed" replaced "Watch Time" [META-VIEWS]; API defines total play time in ms including replays [FB-GRAPH]. **Snapchat:** "Total View Time" across Spotlight, Public Stories and Profile Stories [SNAP-2025]; Spotlight rewards eligibility shows total Spotlight view time for the last 28 days [SNAP-2025 via third-party summary]. | Per-video and account analytics. | Rewards long and loopable videos alike; always pair with length. |
| **Shares / sends** | **TikTok:** shares listed in analytics [TT-CA]. **Instagram:** "sends" (DM shares) named by Adam Mosseri as a top ranking signal, especially for reaching non-followers [SMT-ALG-2025][SMT-SENDS]; a "share rate" metric was reported as added in 2026 [OMD-2026]. **Others:** count shown; official definitions not retrieved. | Per-video analytics. | Raw count scales with reach; use shares per 1,000 views or per reach. |
| **Saves** | Count shown on TikTok, Instagram; definitions not retrieved. | Per-video analytics. | Signals "useful later"; compare per 1,000 views. |
| **Comments** | Count shown everywhere [TT-CA]; definitions not retrieved. | Per-video analytics and comment section. | Volume says nothing about sentiment (see symptom S8). |
| **Likes** | Count shown everywhere [TT-CA]; Mosseri names likes per reach as one of three key numbers to watch (Jan 2025) [SMT-ALG-2025]. | Per-video analytics. | Mosseri: likes weigh slightly more for content shown to followers ("connected") [SMT-ALG-2025]. |
| **Profile visits** | Shown in TikTok and Instagram analytics (third-party descriptions); official definitions not retrieved. | Per-video analytics. | Best middle step between "watched" and "followed". |
| **Follows / subscribers gained** | TikTok "new followers" per post (third-party) [SOC]; YouTube subscribers gained per video (definition not retrieved); Instagram follows from a reel (not retrieved). | Per-video analytics. | Attribution windows are not documented in sources seen. |
| **Engagement rate (variants)** | No platform-wide official formula retrieved. Instagram engagement rates computed on Views come out lower than those computed on impressions because Views include replays [AGP]. | Calculated by you or third-party tools. | Always state the formula: per view, per reach, or per follower. Tools differ. |
| **Traffic sources** | **TikTok:** "traffic source type" (e.g. For You, search, profile, following) [TT-CA][SPROUT-TT via summary]. **YouTube:** traffic-source reports exist (Shorts feed, search, etc.); Shorts-specific wording not retrieved [YT-REACH]. **Instagram/Facebook/Snapchat:** not retrieved for organic reels. | Per-video analytics. | Third-party Snapchat guides list traffic sources that Snap's own glossary does not define [SIR-SNAP]. |
| **Search terms** | **TikTok:** the analytics overview shows search queries that led viewers to posts [SOC]. **YouTube:** search-term reports exist for videos (Shorts coverage not confirmed this session). | Per-video analytics. | Small numbers; treat as idea leads, not proof of demand. |
| **Monetization-qualified views** | **TikTok Creator Rewards:** third-party guides report "qualified views" = unique For You feed views watched > 5 s, excluding paid/promoted/artificial views, with search views needing ≥30 s [MANY][IMH] (via search summary; TikTok page not retrieved). TikTok's official eligibility: 18+, ≥10K followers, ≥100K views in the last 30 days, videos ≥1 minute [TT-CRP]. **YouTube:** engaged views [TC-2025]. | Monetization dashboards. | These are stricter than public views; useful as a quality filter on views. |

### Quick cross-platform equivalence (approximate, do not treat as identical)

| Question you are asking | YouTube Shorts | TikTok | Instagram Reels | Facebook Reels | Snapchat Spotlight |
|---|---|---|---|---|---|
| Did the opening stop the scroll? | Viewed vs swiped away; engaged views ÷ views | Retention at 1–3 s (curve) | Skip rate (3 s) | Retention curve start | Not available in sources seen |
| How long did they stay? | Average view duration, average % viewed | Average watch time | Average watch time | Average minutes viewed | Average view time |
| Did they finish? | Last point of retention curve | Watched full video | Last point of retention chart | Last point of retention | Average view rate |
| Would they pass it on? | Shares per view | Shares per view | Sends/shares per reach | Shares per view | Not retrieved |

---

## 2. What the counters actually count

### ANL-01: YouTube Shorts views count from the first frame; "engaged views" keeps the old count
- **What:** Since 2025-03-31 a Shorts view is counted every time a Short starts to play or replay, with no minimum watch time. The previous, stricter count is still available as "engaged views", and Shorts monetization and YPP eligibility are based on engaged views.
- **How it works:** Every autoplay start in the Shorts feed and every loop adds a view. Engaged views apply YouTube's former (undisclosed) watch threshold.
- **Why it works:** YouTube said the change aligns Shorts with how other platforms count and gives creators a fuller picture; it kept engaged views so that the quality-filtered number survives.
- **When to use:** Use views for reach/exposure; use engaged views ÷ views as an "opening survival" ratio; use engaged views when comparing with pre-April-2025 Shorts.
- **When NOT to use:** Do not compare Shorts views before and after 2025-03-31 as if they were the same metric. Do not compare YouTube Shorts views to TikTok views.
- **Example:** A Short shows 40,000 views and 24,000 engaged views. Its engaged ratio is 60%. A second Short with 30,000 views but 24,000 engaged views (80%) held its opening better despite fewer views.
- **Evidence:** [V] (dated 2025-03) · **Confidence:** High
- **Sources:** [Engaged views explained](https://blog.youtube/inside-youtube/engaged-views-youtube-explained/), YouTube Official Blog, 2025, accessed 2026-12-20 (via search summary); [YouTube is changing how YouTube Shorts views are counted](https://techcrunch.com/2025/03/26/youtube-is-changing-how-youtube-shorts-views-are-counted), TechCrunch, 2025-03-26, accessed 2026-12-20 (via search summary); [YouTube is making Shorts views go up](https://www.tubefilter.com/2025/03/26/youtube-shorts-views-counting-stats/), Tubefilter, 2025-03-26, accessed 2026-12-20 (via search summary).

### ANL-02: From 2026-08-24, all YouTube formats count views from the first frame
- **What:** YouTube announced (coverage dated 2026-08-17) that from 2026-08-24 views count the moment a video begins to play, with no minimum watch time, across VOD, Shorts and Live. Engaged views remain available (coverage places them in Analytics Advanced Mode) and are described as the primary monetization metric.
- **How it works:** Same mechanism as ANL-01, extended to long-form and Live.
- **Why it works:** Platform decision; YouTube had never disclosed its old long-form threshold.
- **When to use:** When a channel mixes Shorts and long-form, both now share the "starts" definition of a view, which makes the *public counters* more comparable within YouTube.
- **When NOT to use:** Do not compare long-form views before and after 2026-08-24 without switching to engaged views.
- **Example:** A channel's long-form median jumps after late August 2026 with no change in watch time. That is a counting change, not an audience change.
- **Evidence:** [V] (dated 2026-08) for the core change (official YouTube Community post seen in search results); details on Advanced Mode and monetization are from secondary coverage · **Confidence:** Medium-High
- **Sources:** [An update to how we count public views across YouTube](https://support.google.com/youtube/thread/433409976/an-update-to-how-we-count-public-views-across-youtube?hl=en), YouTube Community (official post), 2026-08, accessed 2026-12-20 (via search summary); [YouTube is moving to a system where views will count the moment a video begins to play](https://www.newsshooter.com/2026/08/17/youtube-is-moving-to-a-system-where-views-will-count-the-moment-a-video-begins-to-play-w-no-minimum-watch-time/), Newsshooter, 2026-08-17, accessed 2026-12-20 (via search summary); [YouTube is changing how it counts views](https://www.socialmediatoday.com/news/youtube-is-changing-how-it-counts-views/828093/), Social Media Today, 2026-08, accessed 2026-12-20 (via search summary).

### ANL-03: Meta unified "Views" across Instagram and Facebook; replays are folded in
- **What:** Views is the primary distribution metric on Instagram (from Aug 2024) and Facebook (announced 2024-11-14). It counts the number of times a reel or video was played, or a photo/text post was on screen, calculated the same way on both apps. The separate replays metric was removed; Minutes Viewed and Average Minutes Viewed replaced Watch Time and Average Watch Time on Facebook. The API retired Impressions and Plays on 2025-04-21.
- **How it works:** For reels, "Plays" was renamed "Views" with no calculation change (per Meta). For Stories and photos, Views replaced Impressions.
- **Why it works:** Meta wanted one cross-format, cross-app distribution metric.
- **When to use:** Comparing reels with carousels on one account; comparing a reel's Instagram and Facebook distribution.
- **When NOT to use:** Do not treat Views as unique people (use Accounts reached). Do not compare engagement rates computed on Views with older rates computed on Impressions: rates on Views are lower.
- **Example:** A 6-second reel with a satisfying loop shows 30,000 views but 12,000 accounts reached: roughly 2.5 views per person, a sign of rewatching.
- **Evidence:** [V] (dated 2024-11) · **Confidence:** High
- **Sources:** [Introducing Views to simplify content distribution metrics](https://creators.facebook.com/blog/introducing-views-to-simplify-content), Meta for Creators, 2024-11-14, accessed 2026-12-20 (via search summary); [Instagram views across reels and posts](https://www.tubefilter.com/2024/08/07/instagram-views-reels-posts-multi-format-adam-mosseri/amp/), Tubefilter, 2024-08-07, accessed 2026-12-20 (via search summary); [Instagram metrics deprecation, Apr 2025](https://support.agorapulse.com/en/articles/10749883-instagram-metrics-deprecation-apr-2025), Agorapulse help (vendor), 2025, accessed 2026-12-20 (via search summary); [Making it easier to build integrations across the Instagram API and Marketing API](https://developers.facebook.com/blog/post/2025/01/21/making-it-easier-to-build-integrations-across-the-instagram-api-and-marketing-api/), Meta for Developers, 2025-01-21, accessed 2026-12-20 (via search summary).

### ANL-04: Instagram "Accounts reached" counts on-screen exposure, not plays, and is estimated
- **What:** For reels, accounts reached is the number of unique accounts that saw the reel on screen at least once, whether or not it played. Instagram labels these metrics estimated and in development.
- **How it works:** A reel that appears on screen but is scrolled past instantly can still add to reach.
- **Why it works:** Reach is an exposure measure; Views is a playback measure.
- **When to use:** As the denominator for "per person" rates (sends per reach, likes per reach), which is how Mosseri frames them (ANL-15).
- **When NOT to use:** Do not read small day-to-day reach changes as real; the number is estimated.
- **Example:** Sends per reach = 180 sends ÷ 12,000 accounts reached = 1.5%.
- **Evidence:** [V] · **Confidence:** High
- **Sources:** [Instagram Help: reel insights / accounts reached](https://help.instagram.com/iphone-app/788388387972460), Instagram Help Centre, undated, accessed 2026-12-20 (via search summary).

### ANL-05: TikTok's public views and its monetization "qualified views" are different numbers
- **What:** TikTok analytics lists total views, likes, comments, shares, average watch time, watched full video and traffic source type. For the Creator Rewards Program, third-party guides report that only "qualified views" count: unique For You feed views watched for more than 5 seconds, excluding paid, promoted and artificial views (search views reportedly need ≥30 s). TikTok's newsroom gives eligibility: 18+, at least 10K followers, at least 100K views in the last 30 days, videos at least one minute long.
- **How it works:** Qualified views apply a watch-time floor and a uniqueness rule on top of raw views.
- **Why it works:** Paying on filtered views discourages inflated or accidental views.
- **When to use:** If you are in the program, qualified views ÷ views is a quality ratio like YouTube's engaged views ÷ views.
- **When NOT to use:** Do not quote the 5-second or 30-second rules as TikTok policy until confirmed on TikTok's own page; they were seen only in third-party summaries.
- **Example:** A one-minute explainer with 100,000 views and 55,000 qualified views lost many viewers in the first five seconds; the opening is the first thing to test.
- **Evidence:** [V] (dated 2024-03) for eligibility and analytics metric names; [O] (unverified detail) for the qualified-view thresholds · **Confidence:** Medium
- **Sources:** [Introducing the new Creator Rewards Program](https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program), TikTok Newsroom, 2024-03-18, accessed 2026-12-20 (via search summary); [Analytics introduction](https://www.tiktok.com/creator-academy/en/article/tool-analytics-intro), TikTok Creator Academy, undated, accessed 2026-12-20 (via search summary); [TikTok Creator Rewards Program](https://manychat.com/blog/tiktok-creator-rewards-program/), ManyChat blog (vendor), accessed 2026-12-20 (via search summary); [TikTok Creator Rewards: RPM math](https://influencermarketinghub.com/tiktok-creator-rewards/), Influencer Marketing Hub (vendor), accessed 2026-12-20 (via search summary).

### ANL-06: Views are not comparable across platforms; compare rates and within-platform baselines
- **What:** "Views" starts at the first frame on YouTube (Shorts since 2025, all formats since 2026-08) and includes replays; Meta Views include replays; TikTok's organic counting rule was not confirmed this session; TikTok's ads "video play" counts starts but excludes replays (ads context only).
- **How it works:** Different counting rules produce different numbers for the same audience behaviour.
- **Why it works:** Each platform defines its own metric.
- **When to use:** When cross-posting one video, compare *within* each platform against that platform's own recent median, and compare *rates* (completion, shares per 1,000 views), not raw views.
- **When NOT to use:** Never claim "it did 3× better on TikTok than on Reels" from raw view counts alone.
- **Example:** Same video: 20K TikTok views (median 10K → 2.0× baseline) vs 15K Reels views (median 5K → 3.0× baseline). Relative to each baseline, Reels performed better.
- **Evidence:** [V] for the counting rules cited; [H] for the comparison method · **Confidence:** High
- **Sources:** see ANL-01 to ANL-03; [Video play metric](https://ads.tiktok.com/help/article/video-play?lang=en), TikTok Ads Help, accessed 2026-12-20 (via search summary).

### ANL-07: YouTube "Viewed vs swiped away" and "Shown in feed" are the Shorts opening metrics
- **What:** "Shown in feed" is the number of times a Short is shown in the Shorts feed; "Viewed (vs. swiped away)" / "How many chose to view" is the percentage of times viewers viewed the Short versus swiped away.
- **How it works:** Each feed appearance is an opportunity; the viewed percentage tells you how often the first moment won that opportunity. Studio shows the rate directly, so you do not need to compute views ÷ shown in feed.
- **Why it works:** In a swipe feed there is no thumbnail click; the first frame and first second act as the thumbnail.
- **When to use:** First check for any Short that underperforms; compare with your own recent Shorts.
- **When NOT to use:** It covers the Shorts feed only. YouTube publishes no calculation detail and no benchmark; third-party "good ranges" are creator-reported, not official.
- **Example:** Two Shorts on the same topic: 58% viewed vs 74% viewed. The 74% one opened on the finished result; the 58% one opened on a talking head saying "So today…".
- **Evidence:** [V] · **Confidence:** High
- **Sources:** [Understand your YouTube content performance](https://support.google.com/youtube/answer/12220281), YouTube Help, accessed 2026-12-20 (via search summary); [Understand your YouTube video reach](https://support.google.com/youtube/answer/9314355?hl=en), YouTube Help, accessed 2026-12-20 (via search summary); [YouTube Analytics basics](https://support.google.com/youtube/answer/1715072?hl=en-GB), YouTube Help, accessed 2026-12-20 (via search summary).

### ANL-08: Instagram "Skip rate" (first 3 seconds) replaced "view rate"
- **What:** Skip rate is the percentage of views where viewers skip a reel within the first 3 seconds. It arrived with a per-reel Retention chart (reported Aug 2025) and replaced view rate (the share who watched past 3 seconds). It is reel-only, and also exposed in the Instagram API (Meta developer update, 2025-12-03). A "share rate" metric was reported as added in 2026.
- **How it works:** Lower is better. It isolates the opening from the rest of the video.
- **Why it works:** Instagram framed it as a way to see how engaging the beginning of a reel is.
- **When to use:** Diagnose hooks; compare opening variants (especially with Trial Reels, ANL-22).
- **When NOT to use:** Instagram publishes no benchmark; "under X%" targets come from third-party tools. Do not compare skip rate with the old view rate without inverting it, and remember it is per view (views include replays).
- **Example:** Skip rate falls from 52% to 38% after moving the reveal from second 4 to second 0.5, while average watch time is flat: the hook improved, the body did not.
- **Evidence:** [V] (dated 2025-08 rollout; 2025-12 API) · **Confidence:** High for definition, Medium for rollout date (one source says early 2026)
- **Sources:** [Instagram adds retention insights for Reels](https://www.socialmediatoday.com/news/instagram-adds-retention-insights-reels/758464/), Social Media Today, 2025-08, accessed 2026-12-20 (via search summary); [Instagram adds Retention chart & Skip Rate](https://www.socialsamosa.com/news-2/instagram-retention-chart-skip-rate-new-performance-metrics-reels-9730992), Social Samosa, 2025, accessed 2026-12-20 (via search summary); [Instagram API updates](https://developers.facebook.com/blog/post/2025/12/03/instragram-api-updates/), Meta for Developers, 2025-12-03, accessed 2026-12-20 (via search summary); [Instagram: neue Metriken Skip Rate & Share Rate](https://onlinemarketing.de/social-media-marketing/instagram-neue-metriken-skiprate-sharerate-insights-reels), OnlineMarketing.de, 2026-04, accessed 2026-12-20 (via search summary); [Sprout Social help: Reels Skip Rate](https://support.sproutsocial.com/hc/en-us/articles/44454470746253), Sprout Social (vendor), 2026-03, accessed 2026-12-20 (via search summary).

### ANL-09: Completion and average-percentage metrics are length-dependent
- **What:** TikTok's "watched full video" is the share of viewers who watched the entire video; Snapchat's "Spotlight Average View Rate" is the average percent of Spotlight posts completed. Longer videos mechanically show lower completion.
- **How it works:** Each extra second is another chance to leave, so completion falls with length even when quality is constant.
- **Why it works:** Arithmetic of survival curves.
- **When to use:** Compare completion only among videos in the same length band (e.g. 0–15 s, 15–30 s, 30–60 s, 60 s+).
- **When NOT to use:** Do not shorten every video just to lift completion; total watch time and shares may fall. Do not treat a third-party "aim for 50% average watch time" rule as a platform target.
- **Example:** A 9-second clip at 48% completion and a 55-second explainer at 22% completion cannot be ranked by completion alone.
- **Evidence:** [V] for definitions; [O] for the length-band practice · **Confidence:** High
- **Sources:** [Analytics introduction](https://www.tiktok.com/creator-academy/en/article/tool-analytics-intro), TikTok Creator Academy, accessed 2026-12-20 (via search summary); [Empowering content creation with new tools](https://newsroom.snap.com/empowering-content-creation-with-new-tools), Snap Newsroom, 2025-06-12, accessed 2026-12-20 (via search summary); [TikTok analytics explained](https://www.sirency.com/blog/tiktok-analytics-explained), Sirency (practitioner blog), accessed 2026-12-20 (via search summary); [TikTok analytics for newbies](https://sociality.io/blog/tiktok-analytics/), Sociality.io (vendor), accessed 2026-12-20 (via search summary).

### ANL-10: Average watch time above the video's length, or average % viewed above 100%, signals loops, not universal completion
- **What:** Several platforms include replay time in watch time (TikTok's ads definition; Facebook's API total play time; Instagram average watch time per third-party docs), and YouTube Shorts replays count. So averages can exceed 100% of length.
- **How it works:** A minority of heavy re-watchers can lift the average above the length while many others left early.
- **Why it works:** An average does not show the distribution of individual behaviour.
- **When to use:** Read >100% together with the retention curve's early drop and with views ÷ reach (Instagram) to see whether the loop is broad or concentrated.
- **When NOT to use:** Do not report ">100% retention" as "everyone watched it twice".
- **Example:** An 8-second reel: average watch time 9.6 s (120%), skip rate 45%. Nearly half skipped; those who stayed looped. The ending-to-start loop works; the opening does not.
- **Evidence:** [V] for replay inclusion (TikTok ads, Meta API); [O] for the third-party explanation of >100% on YouTube · **Confidence:** Medium-High
- **Sources:** [Video play metric](https://ads.tiktok.com/help/article/video-play?lang=en), TikTok Ads Help, accessed 2026-12-20 (via search summary); [Video insights reference](https://developers.facebook.com/docs/graph-api/reference/video/video_insights/), Meta for Developers, accessed 2026-12-20 (via search summary); [YouTube metrics](https://coschedule.com/social-media-marketing/youtube-metrics), CoSchedule (vendor), accessed 2026-12-20 (via search summary); [YouTube Shorts analytics guide](https://contentstudio.io/blog/youtube-shorts-analytics-guide), ContentStudio (vendor), accessed 2026-12-20 (via search summary); [Instagram insights fields](https://docs.supermetrics.com/docs/en/instagram-insights-fields), Supermetrics docs (vendor), accessed 2026-12-20 (via search summary).

---

## 3. Reading a retention curve

### ANL-11: YouTube's official retention guidance — intro, top moments, spikes, dips
- **What:** YouTube's key-moments report labels the intro (share still watching after the first 30 seconds), top moments (stretches where almost no one dropped off), spikes (more viewers watching, rewatching or sharing that part) and dips (viewers abandoning or skipping). YouTube adds that a spike may mean a segment was interesting *or* unclear and needed rewatching, and suggests expanding on patterns found in top moments. It advises comparing a video with typical retention for videos of similar length. Data can take 1–2 days to process.
- **How it works:** Each point on the curve is the share of views still watching at that timestamp; labels highlight unusual changes.
- **Why it works:** Changes in slope locate the exact seconds where viewers decided to leave or rewind.
- **When to use:** For every video, look for the steepest drop, any sudden dip and any spike, then watch those seconds yourself.
- **When NOT to use:** The labelled key moments need videos of at least 60 seconds and 100 views, so most Shorts show only the raw curve. The 30-second "intro" definition was designed for long-form and does not fit a 20-second Short; use the first 1–3 seconds instead.
- **Example:** A 58-second Short has a dip at 0:21 where an on-screen chart appears with tiny text. Re-cut with a simpler visual and test against the original.
- **Evidence:** [V] · **Confidence:** High (for YouTube); Medium as a model for other platforms
- **Sources:** [Measure key moments for audience retention](https://support.google.com/youtube/answer/9314415?hl=en), YouTube Help, accessed 2026-12-20 (via search summary); [Audience retention](https://support.google.com/youtube/answer/1715160?hl=en), YouTube Help, accessed 2026-12-20 (via search summary); [YouTube Help 12942217 (key moments guidance)](https://support.google.com/youtube/answer/12942217), YouTube Help, accessed 2026-12-20 (via search summary).

### ANL-12: Meta's retention curve is per play and starts where playback started
- **What:** In Meta's video insights, retention is the percentage of times the reel was played at each timestamp segment out of total plays. If someone skipped the beginning, their curve starts where the reel started playing.
- **How it works:** The denominator is plays (now Views), so replays are part of the base.
- **Why it works:** Meta's definition.
- **When to use:** Reading Facebook (and by extension Instagram) retention charts.
- **When NOT to use:** Do not read the starting point as exactly 100% of people; it is a share of plays.
- **Example:** A Facebook reel whose curve falls to 40% by second 3 and then flattens: opening problem, not body problem.
- **Evidence:** [V] · **Confidence:** Medium-High (API wording; in-app chart may differ slightly)
- **Sources:** [Video insights reference](https://developers.facebook.com/docs/graph-api/reference/video/video_insights/), Meta for Developers, accessed 2026-12-20 (via search summary).

### ANL-13: Practitioner reading of short-form retention shapes
- **What:** A working vocabulary for curve shapes. Official sources (ANL-11) only define dips and spikes; the rest is practitioner reading plus our hypotheses.
- **How it works:**

| Shape | What it looks like | Most likely reading (hypothesis unless noted) | First thing to try |
|---|---|---|---|
| **Cliff at 0–3 s** | Steep fall in the first seconds | Opening did not stop the scroll or did not match the viewer (check skip rate / viewed vs swiped) | New first frame and first line; see [hooks](./hooks.md) |
| **Steady slope** | Constant decline, no features | No single bad moment; pacing or promise not strong enough to pull viewers forward | Add an open loop, cut filler, shorten |
| **Dip** | Sudden drop at a point | Viewers abandon or skip at that moment [V: YouTube] — e.g. a slow explanation, an ad read, a visual that is hard to read | Watch the 2 s before the dip; cut or re-order |
| **Spike** | Local rise | Rewatching or sharing that part [V: YouTube]; could be delight *or* confusion [V: YouTube] | Read comments at that timestamp; if confusing, clarify; if delightful, move it earlier or build on it |
| **Plateau** | Flat stretch | Viewers committed; content holding | Study what happens there; reuse the device |
| **End drop before the last beat** | Viewers leave just before the end | Viewers sense the payoff is over (e.g. sign-off, "follow for more") | End on the payoff; cut outros |
| **Tail above earlier points / >100%** | Curve or average exceeds 100% | Loops/replays (ANL-10) | Check whether loop is intentional; keep the seamless end-to-start cut |

- **Why it works:** Changes in slope correspond to decisions; flat regions correspond to commitment.
- **When to use:** Every post-mortem; pair each shape with the exact frames.
- **When NOT to use:** With very few views the curve is noisy; do not read small wiggles. Do not compare curve heights between videos of very different lengths.
- **Example:** A recipe Short: cliff to 62% by 2 s, plateau until 0:14, dip at 0:15 (ingredient list on screen), spike at 0:24 (the cut into the finished dish). Fix: open on the 0:24 shot, cut the list to a caption.
- **Evidence:** [O] (practitioner consensus) with [V] elements for dips and spikes; shape readings are [H] · **Confidence:** Medium
- **Sources:** [How to read your YouTube retention graph](https://air.io/en/youtube-hacks/how-to-read-youtube-retention-graph), AIR Media-Tech (practitioner), accessed 2026-12-20 (via search summary); [Instagram Retention Graph: How to Read It](https://creatorflow.so/blog/instagram-reels-retention-graph/), CreatorFlow (vendor), accessed 2026-12-20 (via search summary); YouTube sources in ANL-11. See also [retention](./retention.md).

### ANL-14: Benchmark the curve against your own similar-length videos
- **What:** YouTube recommends comparing a video's retention with typical retention for videos of similar length. Platforms publish no universal "good" retention, viewed-vs-swiped or skip-rate values.
- **How it works:** Keep a per-length-band median curve (or median of key points: 1 s, 3 s, 50% of length, end) for your account.
- **Why it works:** Removes the length effect (ANL-09) and the audience effect (your audience differs from everyone else's).
- **When to use:** Always, once you have about 10 videos in a length band.
- **When NOT to use:** For your first few videos, compare against nothing and focus on obvious dips.
- **Example:** Your 20–30 s band median: 71% at 3 s, 41% at end. A new 25 s video: 78% / 39%. Better opening, similar finish.
- **Evidence:** [V] (YouTube guidance) + [H] for the per-band median method · **Confidence:** High
- **Sources:** [Audience retention](https://support.google.com/youtube/answer/1715160?hl=en), YouTube Help, accessed 2026-12-20 (via search summary); [Instagram Reel Analytics: Retention & Skip Rate Explained](https://metricool.com/instagram-reel-analytics/), Metricool (vendor), accessed 2026-12-20 (via search summary).

---

## 4. Engagement relative to reach

### ANL-15: Instagram's head says rates per reach matter more than counts; watch time, likes and sends are the top signals
- **What:** In January 2025 Adam Mosseri named watch time, likes and sends as the three most important ranking signals, and told creators to watch average watch time, likes per reach and sends per reach. He said likes are slightly more important for content shown to followers ("connected") and sends slightly more important for content shown to non-followers ("unconnected"). In 2024 he said the rate matters more than the count and that sends per reach correlated most with overall reach in his experience. German-language coverage reports he warned that raw views and reach say little about whether a reel succeeded.
- **How it works:** Per-reach rates normalise for distribution size, so a small reel and a large reel can be compared.
- **Why it works:** Ranking systems predict actions per exposure; counts are inflated by exposure itself.
- **When to use:** Instagram (and as a general method elsewhere).
- **When NOT to use:** Do not invent weights or multipliers ("a send is worth 5 likes"); Instagram has not published weights, and Mosseri's words were "slightly more important". These are a platform executive's statements, not a full algorithm specification.
- **Example:** Reel A: 50,000 reach, 250 sends (0.5%). Reel B: 8,000 reach, 120 sends (1.5%). B has the stronger sharing signal despite fewer sends.
- **Evidence:** [V] (dated 2025-01; platform executive statement reported by press) · **Confidence:** Medium-High
- **Sources:** [Instagram shares algorithm insights for 2025](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/), Social Media Today, 2025-01, accessed 2026-12-20 (via search summary); [Instagram chief: post share rates key driver of reach](https://www.socialmediatoday.com/news/instagram-chief-post-share-rates-key-driver-reach/), Social Media Today, 2024, accessed 2026-12-20 (via search summary); [How the Instagram algorithm works (2026 guide)](https://buffer.com/resources//instagram-algorithms/), Buffer (vendor), 2026, accessed 2026-12-20 (via search summary); [Instagram Ranking Explained](https://about.instagram.com/blog/announcements/instagram-ranking-explained), Instagram, 2023, accessed 2026-12-20 (via search summary); [Mosseri: warum viele Reels-Views kein Zeichen für Erfolg sind](https://t3n.de/news/instagram-chef-mosseri-warum-viele-reels-views-kein-zeichen-fuer-erfolg-sind-1744320/), t3n, accessed 2026-12-20 (via search summary).

### ANL-16: The ratio set to compute for every video
- **What:** A standard set of rates. Use per-reach (unique) denominators where the platform gives them, otherwise per view; express small rates per 1,000.
- **How it works:**

| Ratio | Formula | Reads as | Notes |
|---|---|---|---|
| Opening survival | YouTube: viewed % (given); engaged views ÷ views. Instagram: 1 − skip rate. Others: retention at 3 s | Did the first moment work? | See ANL-07, ANL-08 |
| Hold | Average watch time ÷ length (or average % viewed) | How much of it did they watch? | Length-band only (ANL-09) |
| Completion | Watched full video, or last point of curve | Did they reach the payoff? | Length-band only |
| Loop index | Views ÷ reach (IG/FB), or average % viewed − 100% when positive | How much rewatching? | ANL-10 |
| Share rate | Shares (sends) ÷ reach × 1,000 | Would they pass it on? | Mosseri's key rate for non-follower reach (ANL-15) |
| Save rate | Saves ÷ reach × 1,000 | Useful later? | |
| Comment rate | Comments ÷ reach × 1,000 | Did it provoke a response? | Read sentiment (S8) |
| Like rate | Likes ÷ reach × 1,000 | Approval | Weighs more with followers (ANL-15) |
| Profile-visit rate | Profile visits ÷ reach × 1,000 | Curiosity about the creator | |
| Follow rate | Follows ÷ reach × 1,000 | Conversion to audience | |
| Profile-to-follow | Follows ÷ profile visits | Does the profile confirm the promise? | |
| Non-follower share | Views from non-followers ÷ views (where shown) | Is it travelling beyond the base? | Not available everywhere |

- **Why it works:** Raw counts mostly measure how widely a video was distributed; rates measure what each exposed viewer did. Rates are also what Instagram's head recommends (ANL-15).
- **When to use:** Every video, logged in a sheet or database.
- **When NOT to use:** Rates from tiny denominators (a few hundred reach) are unstable; one extra share swings them. Denominators changed (Views include replays), so per-view rates are deflated for loopable videos and cannot be compared with pre-2024 Instagram data.
- **Example:** 18,000 reach, 90 sends (5.0 per 1K), 40 saves (2.2 per 1K), 210 profile visits (11.7 per 1K), 54 follows (3.0 per 1K), profile-to-follow 26%.
- **Evidence:** [H] for the specific set and formulas (built from [V] metric definitions and ANL-15) · **Confidence:** Medium
- **Sources:** ANL-03, ANL-04, ANL-08, ANL-15 sources; [Instagram metrics deprecation, Apr 2025](https://support.agorapulse.com/en/articles/10749883-instagram-metrics-deprecation-apr-2025), Agorapulse (vendor), accessed 2026-12-20 (via search summary).

### ANL-17: Compare against your own baseline (median of recent videos), not industry averages
- **What:** Judge each video by its ratio to your account's recent median for the same platform and length band (e.g. "1.8× median views, 0.9× median share rate"). Platforms publish no official benchmarks for skip rate, viewed vs swiped or retention, and vendor benchmarks rarely disclose sample and method.
- **How it works:** Compute the median of the last 10–20 comparable videos for each metric; express each new video as a multiple of that median or as a percentile within the recent set.
- **Why it works:** Your audience size, niche, length, posting cadence and follower mix shape every number; generic averages mix accounts that share none of these. Medians resist the occasional viral outlier (ANL-18).
- **When to use:** Weekly reviews; deciding which videos to study.
- **When NOT to use:** After a big change (new niche, new format, a counting change like ANL-01/02), start a new baseline. Use a vendor benchmark only as loose context, quoting its sample and method.
- **Example:** Account median share rate 2.1 per 1K over the last 15 Shorts; a new Short at 6.3 per 1K is 3× baseline — a strong signal even if a blog says the "average" is higher.
- **Evidence:** [O] (practitioner and statistical practice) + [V] (no official benchmarks published) · **Confidence:** High
- **Sources:** [Understand your YouTube content performance](https://support.google.com/youtube/answer/12220281), YouTube Help, accessed 2026-12-20 (via search summary); [Instagram Reel Analytics: Retention & Skip Rate Explained](https://metricool.com/instagram-reel-analytics/), Metricool (vendor), accessed 2026-12-20 (via search summary); [YouTube Shorts analytics guide](https://contentstudio.io/blog/youtube-shorts-analytics-guide), ContentStudio (vendor), accessed 2026-12-20 (via search summary).

---

## 5. Statistics for creators

> These findings rest on standard statistical reasoning. The academic sources that would
> normally be cited (popularity-distribution and online-experiment literature) were not
> retrieved this session and are listed in "Open questions / gaps" for verification.

### ANL-18: View counts are heavily skewed — use medians and percentiles, not means
- **What:** On most accounts a few videos get far more views than the rest. The mean is pulled up by those few; the median (middle value) and percentiles describe a "typical" video better.
- **How it works:** Worked example (illustrative numbers, not data): ten videos with views 0.8K, 0.9K, 1.0K, 1.1K, 1.2K, 1.3K, 1.4K, 1.5K, 2.0K, 45K. Mean = 5.62K; median = 1.25K. Nine of ten videos are below the mean.
- **Why it works:** Recommendation feeds compound early success into more distribution, which produces long right tails (mechanism is a hypothesis for each platform; the arithmetic is not).
- **When to use:** Baselines (ANL-17), reporting, goal setting. Report the median, the 25th–75th percentile range (interquartile range) and the max separately. For averages of skewed data, compare on a log scale (e.g. ratio of medians).
- **When NOT to use:** Totals (e.g. monthly views for monetization) are sums, where the mean × count is what matters.
- **Example:** "Our median Short gets 1.25K views (IQR 1.0K–1.5K); one outlier hit 45K" is honest. "We average 5.6K views per Short" misleads.
- **Evidence:** [O] (statistical practice; the arithmetic is directly checkable) · **Confidence:** High
- **Sources:** No external source retrieved this session; see Open questions (popularity-distribution literature to verify).

### ANL-19: Small samples are noisy; expect regression to the mean after a hit
- **What:** A single video's performance mixes content quality with luck (who was shown it first, what else was in the feed). After an unusually good or bad video, the next one will usually be closer to your median even if nothing changed.
- **How it works:** Extreme results are partly extreme luck; luck does not repeat on demand.
- **Why it works:** Basic property of noisy measurements (regression to the mean).
- **When to use:** Before concluding "the new format works" after one hit, or "the account is dying" after one flop. Wait for several videos.
- **When NOT to use:** Do not use noise as an excuse to ignore a consistent pattern across many videos.
- **Example:** A 20× hit is followed by three videos at 1.5×, 0.8×, 1.1×. That is normal regression, not a "shadowban".
- **Evidence:** [O] (statistical principle) · **Confidence:** High
- **Sources:** No external source retrieved this session; see Open questions.

### ANL-20: Confounders that masquerade as content effects
- **What:** Differences between two videos can come from things other than the change you made.
- **How it works:** Common confounders:
  - **Topic and trend timing** (a topic peaking that week).
  - **Posting time and day**, and what your audience was doing.
  - **Seasonality and events** (holidays, school terms, news cycles).
  - **Audience mix**: the platform chooses who sees each video, so two videos are measured on different audiences.
  - **Length**: lowers completion mechanically (ANL-09).
  - **Counting changes** (ANL-01, ANL-02, ANL-03) and new metrics (ANL-08).
  - **Platform tests and product changes** that you cannot see.
  - **Off-platform pushes** (a share from a big account, a newsletter, paid promotion).
  - **Account momentum**: a recent hit can lift the next few videos' early distribution (hypothesis).
- **Why it works:** Observational comparisons are not randomised.
- **When to use:** Every time you attribute a result to a change. Write down the likely confounders next to the result.
- **When NOT to use:** Do not become paralysed: you will never remove all confounders; aim to keep the big ones equal.
- **Example:** "Captions doubled our views" — but the captioned video was posted on a holiday about a trending topic. The test is inconclusive.
- **Evidence:** [O] (standard experimental-design reasoning) + [H] for platform-specific items · **Confidence:** High
- **Sources:** No external source retrieved this session; counting changes per ANL-01 to ANL-03.

### ANL-21: A fair-comparison protocol for creators (and its minimum sample)
- **What:** A lightweight way to test one change without a platform-run A/B tool.
- **How it works:**
  1. **One variable.** Change only the hook, or only the length, or only the caption style.
  2. **Pre-register.** Before posting, write the hypothesis, the primary metric (e.g. skip rate or share rate per 1K) and the decision rule.
  3. **Pairs.** Make pairs of videos on comparable topics; post A and B in alternating order at similar times, so neither variant always gets the better slot.
  4. **Enough pairs.** No platform publishes a minimum; as a working rule (hypothesis), use at least 5 pairs, and treat a difference as real only if B beats A in most pairs *and* the median difference is larger than your baseline's typical spread (IQR).
  5. **Same window.** Compare all videos at the same age (e.g. 7 days).
  6. **Prefer rate metrics** (opening survival, hold, share rate) over views: they are measured on many viewers per video and move less with distribution luck — but remember the audiences still differ.
  7. **Replicate surprises.** A dramatic result is more often a mistake or luck than a breakthrough; repeat before adopting.
- **Why it works:** Alternation and pairing spread confounders across both arms; pre-registration prevents choosing the flattering metric after the fact.
- **When to use:** Format, hook-style, length and caption decisions.
- **When NOT to use:** When a platform offers a true randomised test (ANL-23 for long-form YouTube) or a cleaner audience (ANL-22), use it. Do not run many changes at once and credit one.
- **Example:** Hypothesis "opening on the result lowers skip rate". Five topic pairs, A = chronological, B = result-first, alternated. B wins 5/5 pairs; median skip rate 47% → 36%, larger than the baseline IQR of 6 points. Adopt and log as an internal [M]-level lesson.
- **Evidence:** [H] (protocol designed for this knowledge base from standard experimental practice) · **Confidence:** Medium
- **Sources:** No external source retrieved this session; links to [experiments](../experiments/experiments.md).

### ANL-22: Instagram Trial Reels — a built-in way to test on non-followers
- **What:** Trial Reels (tested from May 2024, launched 2024-12-10, opened to more creators in July 2025) are shown first to non-followers. They do not appear on your grid or Reels tab and are not shown to followers in feed or Reels tab unless you later share them. Performance (views, likes, comments, shares) is visible after about 24 hours; a trial that performs well can optionally be shared automatically to followers after 72 hours. Some followers may still see it via DMs or pages for the same audio, location or filter.
- **How it works:** Gives each variant an exposure to a non-follower audience without spending your followers' attention.
- **Why it works:** Lets creators test ideas without affecting their main grid, per Instagram.
- **When to use:** Testing two or more openings or formats of the same idea; testing a topic outside your usual niche.
- **When NOT to use:** It is not a randomised split of one audience between variants: each trial gets its own non-follower distribution, so use paired, repeated trials (ANL-21). Do not assume non-follower response predicts follower response.
- **Example:** Post the same 20-second explainer as two trials with different first seconds; compare skip rate and shares per 1K at 24 h; auto-share the winner.
- **Evidence:** [V] (dated 2024-12) · **Confidence:** High
- **Sources:** [Trial reels: Try content with non-followers first](https://creators.instagram.com/blog/instagram-trial-reels), Instagram for Creators, 2024-12, accessed 2026-12-20 (via search summary); [Test Content With Non-Followers Using Trial Reels](https://about.fb.com/news/2024/12/trial-reels-try-content-non-followers-first-see-what-perfo/), Meta Newsroom, 2024-12, accessed 2026-12-20 (via search summary); [Instagram rolls out trial reels](https://techcrunch.com/2024/12/10/instagram-rolls-out-trial-reels-that-arent-shown-to-a-creators-followers), TechCrunch, 2024-12-10, accessed 2026-12-20 (via search summary); [Instagram opens up trial reels to more creators](https://betanews.com/2025/07/14/instagram-opens-up-trial-reels-feature-to-more-creators/), BetaNews, 2025-07-14, accessed 2026-12-20 (via search summary).

### ANL-23: YouTube Test & Compare does not apply to Shorts
- **What:** YouTube's thumbnail Test & Compare and its title/thumbnail A/B testing are not available for Shorts; a video that converts to a Short loses its tests. For eligible long-form videos, the variant with the highest watch time (reported as watch-time share) is shown to all viewers. Title testing was added after thumbnail testing (expansion reported July 2025). Testing is a desktop Studio feature for channels with advanced features.
- **How it works:** A randomised split of impressions between variants within one video, judged on watch time rather than click-through rate.
- **Why it works:** Randomisation removes the confounders in ANL-20; watch time rewards packaging that delivers on its promise.
- **When to use:** Long-form companions to your Shorts.
- **When NOT to use:** Shorts. For Shorts use the paired protocol (ANL-21) and cross-post tests.
- **Example:** A Shorts creator's 8-minute deep-dive tests three titles; the winner's framing can inform the next Short's opening line (as a hypothesis to test, not a proven transfer).
- **Evidence:** [V] · **Confidence:** High
- **Sources:** [Test & compare thumbnails](https://support.google.com/youtube/answer/13861714), YouTube Help, accessed 2026-12-20 (via search summary); [A/B test titles & thumbnails](https://support.google.com/youtube/answer/16391400?hl=en), YouTube Help, accessed 2026-12-20 (via search summary); [YouTube is expanding "test and compare" to titles](https://www.tubefilter.com/2025/07/16/youtube-feature-test-and-compare-titles-thumbnails/), Tubefilter, 2025-07-16, accessed 2026-12-20 (via search summary).

### ANL-24: No verified built-in content-testing tool found for TikTok, Facebook Reels or Snapchat Spotlight
- **What:** This session found no official organic A/B or trial feature for TikTok, Facebook Reels or Snapchat Spotlight. That does not prove none exists; searches ran out before these were checked.
- **How it works:** n/a.
- **Why it works:** n/a.
- **When to use:** Until verified, use the paired protocol (ANL-21) on these platforms.
- **When NOT to use:** Do not tell a creator a feature exists (or does not) on these platforms based on this entry; re-check first.
- **Example:** n/a.
- **Evidence:** [H] (gap) · **Confidence:** Low
- **Sources:** None; listed in Open questions.

---

## 6. Time windows and late resurgence

### ANL-25: Read metrics at fixed ages, and know each platform's built-in windows
- **What:** Known platform windows: YouTube retention/key-moments data can take 1–2 days to process; Instagram Trial Reels show results after about 24 h and can auto-share after 72 h; Snapchat's rewards view shows Spotlight view time for the last 28 days; TikTok's Creator Rewards eligibility uses views in the last 30 days.
- **How it works:** Suggested reading schedule (our design, a hypothesis): **~1 h** (sanity check only: is it being distributed at all, any upload problem?), **24 h** (opening metrics: skip rate / viewed vs swiped, early retention), **72 h** (rates stabilise for most accounts), **7 days** (primary comparison point), **28 days** (long-tail and search contribution).
- **Why it works:** Comparing a 2-day-old video with a 30-day-old video conflates age with quality; early numbers are partly processing lag.
- **When to use:** Logging and every comparison (always "at the same age").
- **When NOT to use:** Do not decide anything at 1 h except to fix an error (wrong audio, typo in the first frame). First-hour numbers are the noisiest.
- **Example:** Log columns: views_24h, views_7d, views_28d, skip_rate_24h, share_rate_7d.
- **Evidence:** [V] for the platform windows; [H] for the schedule · **Confidence:** Medium
- **Sources:** [Measure key moments for audience retention](https://support.google.com/youtube/answer/9314415?hl=en), YouTube Help, accessed 2026-12-20 (via search summary); [Instagram rolls out trial reels](https://techcrunch.com/2024/12/10/instagram-rolls-out-trial-reels-that-arent-shown-to-a-creators-followers), TechCrunch, 2024-12-10, accessed 2026-12-20 (via search summary); [Empowering content creation with new tools](https://newsroom.snap.com/empowering-content-creation-with-new-tools), Snap Newsroom, 2025-06-12, accessed 2026-12-20 (via search summary); [Introducing the new Creator Rewards Program](https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program), TikTok Newsroom, 2024-03-18, accessed 2026-12-20 (via search summary).

### ANL-26: Distribution can resurge later — do not delete "failures" quickly
- **What:** Creators commonly report videos picking up days or weeks after posting (e.g. when a topic trends, when a later video sends viewers back, when search demand appears). This session did not retrieve an official platform statement about late resurgence.
- **How it works:** Hypotheses: recommendation systems keep testing older videos with new audiences; search and "same audio/topic" pages surface old videos; a later hit sends profile visitors to back-catalogue videos.
- **Why it works:** Not confirmed.
- **When to use:** Keep underperformers up unless they are wrong or harmful; look at 28-day and 90-day numbers when judging evergreen content.
- **When NOT to use:** Do not rely on resurgence as a strategy; most videos' distribution is front-loaded (practitioner observation, unverified).
- **Example:** A how-to Short with weak week-one views that keeps gaining from search: evidence that it serves search intent (see symptom S7).
- **Evidence:** [H] (gap; practitioner reports not retrieved this session) · **Confidence:** Low
- **Sources:** None retrieved; listed in Open questions.

---

## 7. Diagnostic framework: symptom → hypotheses → checks → changes

### ANL-27: Diagnose with the account's own baseline and treat each cause as a hypothesis
- **What:** A repeatable way to go from "this video underperformed" to a testable change. Detailed version: [analytics diagnostics framework](../frameworks/analytics-diagnostics.md).
- **How it works:** (1) Name the symptom with numbers vs baseline. (2) List possible causes (hypotheses). (3) Check the specific data that separates the causes. (4) Change one thing and test it (ANL-21).
- **Why it works:** Separates observation from explanation (Conventions rule 6) and forces a test.
- **When to use:** Any video more than ~1.5× above or below your median on a key metric (threshold is a working hypothesis).
- **When NOT to use:** Don't diagnose every small wiggle; noise (ANL-19) will make you chase ghosts.
- **Example:** See table below.
- **Evidence:** [H] (framework), drawing on [V] metric definitions · **Confidence:** Medium
- **Sources:** Built from ANL-07, ANL-08, ANL-11, ANL-15 sources.

**Diagnostic table.** "(V)" marks a cause or reading backed by an official source; everything
else is a hypothesis.

| # | Symptom | Possible causes (hypotheses unless marked) | What to check | What to change |
|---|---|---|---|---|
| S1 | **Low initial retention** (high skip rate, low viewed-vs-swiped, cliff at 0–3 s) | First frame not readable or arresting at phone size; slow start (greeting, logo, setup); hook relies on audio but viewer has sound off; text hidden by UI; topic mismatched to the audience being shown; promise unclear. (V): Instagram defines skip rate on the first 3 s; YouTube defines viewed vs swiped away. | Skip rate / viewed % vs own median; retention at 1 s and 3 s; screenshot of frame 1 at phone size; traffic source (followers vs non-followers); engaged views ÷ views (YouTube). | Open on the most striking moment or the result; cut the first 0.5–2 s; add on-screen text that states the promise; test 2–3 openings via Trial Reels or paired posts. See [hooks](./hooks.md). |
| S2 | **Good initial retention, poor average watch time** | Hook pays off too early; middle sags; promise in hook not delivered; too long for the idea; a confusing segment. (V): dips mean viewers abandon or skip at that part (YouTube). | Curve shape: steady slope vs dips; timestamps of dips; compare with same-length median; is the payoff placed after the steepest drop? | Move the payoff later and add an open loop; cut or compress the dip segment; shorten; add pattern changes at the sag. See [retention](./retention.md). |
| S3 | **Good watch time, low sharing** | Enjoyable but not socially useful (no "this is so you" moment); low emotional intensity; no utility worth passing on; too niche to send. Mosseri: sends matter more for reaching non-followers (V, executive statement). | Shares per 1K vs baseline; saves vs shares (saving but not sharing = personal utility); comments tagging friends; non-follower share of views. | Add a specific "who this is for" frame, a relatable scenario, a surprising fact worth sending, or a takeaway; test share-oriented endings. |
| S4 | **High views, low follower conversion** | Topic not representative of the account; no reason to follow (no series, no clear identity); views came via a trend/sound audience; profile does not confirm the promise. | Follows per 1K, profile visits per 1K, profile-to-follow %; traffic source; whether the video looks like the rest of the account. | Series framing ("part 1 of…"), consistent niche, pinned videos and bio that match the hit; make the follow-up video quickly. |
| S5 | **Good engagement rate, low reach** | Engagement comes from existing followers but the video does not travel to non-followers; weak opening among strangers; small topic; possibly not eligible for recommendations (eligibility rules not covered here). Mosseri: likes matter more for connected content, sends for unconnected (V, executive statement). | % of views from non-followers; skip rate for non-followers (Trial Reels); reach ÷ follower count vs baseline; shares vs likes mix. | Broaden the hook for strangers (less insider context); aim for share-worthy moments; test on non-followers first with Trial Reels. |
| S6 | **Reach dies after initial burst** | Later audiences responded less well than the first; topic was time-bound; trend saturated; audience mismatch as distribution widened. | Daily views curve; whether skip rate / average watch time worsened as views grew; traffic-source shift over time. | Little to do for this video (don't delete, ANL-26); next time broaden the opening and remove insider references; make evergreen versions of time-bound topics. |
| S7 | **Strong in search, weak in feed** | Video answers a query well (intent) but lacks stopping power for feed viewers; title/caption keywords good, first frame weak. | Traffic sources (search vs feed); search terms (TikTok overview; YouTube search report); feed viewed-vs-swiped vs search retention. | Keep the searchable wording; rebuild the opening for feed; or accept the role: make dedicated search-intent videos and separate feed-first videos. |
| S8 | **High comments, negative sentiment** | Factual error; hook not paid off (bait); divisive framing; misunderstanding; off-target audience. High comment counts can come from disagreement. | Read and code 50–100 comments (positive / question / correction / hostile); timestamp mentions; like-to-comment ratio vs baseline; whether the hook's promise was kept. | Correct errors (pinned comment or follow-up); remove bait; clarify the confusing claim; do not chase outrage — it may lift a single video and damage trust (hypothesis). |
| S9 | **High rewatch, low completion** | A short striking or confusing segment is replayed; a minority loops heavily while most leave early (averages hide this); auto-replay of a short clip. (V): YouTube says spikes come from rewatching or sharing, and can mean a part was interesting or unclear. | Spike location on the curve; skip rate together with average watch time > length (ANL-10); views ÷ reach; comments at that timestamp. | If confusion: simplify that moment. If delight: move it into the hook or build the ending around it; keep seamless loops but fix the opening for everyone else. |
| S10 | **Good completion, low views** | Strong for those who saw it, but the opening fails for most (check S1); or tiny initial test audience; or niche topic. | Completion vs viewed %/skip rate; reach vs baseline; non-follower share. | Keep the body; test new openings; re-post a re-cut version as a new video (re-uploads may be treated as duplicates — verify per platform before doing it). |
| S11 | **Views up, rates down** | Distribution widened to less-matched audiences (common on breakouts); or a counting change (ANL-01/02/03). | Per-reach rates over time; traffic sources; dates of platform metric changes. | Normal on a breakout; don't "fix". If caused by a counting change, re-baseline. |

### ANL-28: "Strong in search, weak in feed" — traffic sources and search terms decide the video's job
- **What:** TikTok shows traffic source type and search queries that brought viewers; YouTube has traffic-source and search-term reports. A video's job (search answer vs feed entertainment) should be judged with its own traffic mix.
- **How it works:** Split performance by source: feed viewers decide in a second; search viewers arrived with intent and tolerate slower openings (hypothesis).
- **Why it works:** Different entry contexts produce different behaviour (hypothesis based on intent vs browsing).
- **When to use:** Educational, how-to and product content; any video with a long tail.
- **When NOT to use:** With very small search numbers, treat queries as idea leads, not demand estimates.
- **Example:** A "how to fold a fitted sheet" Short gets 60% of its 28-day views from search with weak feed numbers. Keep the title/caption wording; test a feed-first re-cut that opens on the finished fold.
- **Evidence:** [V] for the existence of the reports (TikTok via Creator Academy/third-party; YouTube via help page titles); [H] for the interpretation · **Confidence:** Medium
- **Sources:** [Analytics introduction](https://www.tiktok.com/creator-academy/en/article/tool-analytics-intro), TikTok Creator Academy, accessed 2026-12-20 (via search summary); [TikTok analytics for newbies](https://sociality.io/blog/tiktok-analytics/), Sociality.io (vendor), accessed 2026-12-20 (via search summary); [Understand your YouTube video reach](https://support.google.com/youtube/answer/9314355?hl=en), YouTube Help, accessed 2026-12-20 (via search summary).

### ANL-29: Comment volume is not comment quality — code sentiment before celebrating
- **What:** A comment count does not distinguish praise, questions, corrections and hostility. Code a sample before treating "high comments" as success.
- **How it works:** Read 50–100 comments (or all if fewer) and tag each: positive, question, correction, disagreement, hostile, tag-a-friend. Compute shares of each.
- **Why it works:** Different comment types imply different fixes (S8); tag-a-friend comments also indicate sharing intent (hypothesis).
- **When to use:** Any video with comment rate ≥2× baseline.
- **When NOT to use:** Very small comment counts (<20) — read them, don't compute percentages.
- **Example:** 400 comments, 45% corrections about one figure: fix with a pinned correction and log a lesson "verify numbers on screen".
- **Evidence:** [H] · **Confidence:** Medium
- **Sources:** No external source retrieved; consistent with Conventions ethics rule (hooks must be paid off).

### ANL-30: Third-party metric glossaries can describe metrics a platform does not define
- **What:** A practitioner audit of Snapchat guides notes that many describe tap-forwards, swipe-aways, completion rates, profile views or traffic sources as Snapchat metrics, while Snap's current creator glossary defines none of them. Similar drift exists across tools (e.g. different names and denominators for Instagram average watch time).
- **How it works:** Tools rename, re-compute or carry over deprecated metrics, and their numbers may not match native analytics (e.g. after the April 2025 Instagram change).
- **Why it works:** Tools normalise across platforms and lag platform changes.
- **When to use:** Whenever a number comes from a third-party dashboard: confirm the definition in native analytics.
- **When NOT to use:** n/a.
- **Example:** A dashboard shows "Snapchat completion rate 61%" — check whether Snap reports it; it may be the tool's own estimate.
- **Evidence:** [O] · **Confidence:** Medium
- **Sources:** [Snapchat insights explained](https://www.sirency.com/blog/snapchat-insights-explained), Sirency (practitioner), accessed 2026-12-20 (via search summary); [Instagram insights metrics deprecation April 2025](https://docs.emplifi.io/platform/latest/home/instagram-insights-metrics-deprecation-april-2025), Emplifi docs (vendor), accessed 2026-12-20 (via search summary).

---

## 8. The learning loop

### ANL-31: Turn analytics into experiments and lessons, not just reports
- **What:** A weekly loop that converts numbers into tested lessons with evidence levels.
- **How it works:**
  1. **Log** every video with the same fields at the same ages (ANL-25): platform, length band, category and hook modality/mechanism (Conventions vocabularies), views, reach, opening survival, hold, completion, loop index, share/save/comment/follow rates per 1K, traffic mix, notes on confounders (ANL-20).
  2. **Flag** videos beyond ±1.5× median on any key rate (working threshold).
  3. **Diagnose** with the table in section 7; write the top hypothesis.
  4. **Design** a test (ANL-21, or Trial Reels ANL-22); write it in [experiments](../experiments/experiments.md) with ID, hypothesis, primary metric, decision rule, sample size, window.
  5. **Run** and record results at the pre-set age.
  6. **Decide** by the pre-set rule; check for surprises (replicate dramatic wins before adopting).
  7. **Record the lesson** with an internal evidence level: one test = [H]; replicated across ≥2 tests or accounts = internal [M]; contradicted = mark superseded. Link to the research file it updates.
  8. **Re-baseline** when the format, niche or platform counting changes.
- **Why it works:** Pre-registration and replication limit self-deception; a lesson library compounds over time.
- **When to use:** From the first 10 videos onward.
- **When NOT to use:** Do not run more experiments than your posting volume can support; one active test per platform is usually enough (hypothesis).
- **Example:** Week 6 review: 3 of 4 flagged-low Shorts share a talking-head opening. Hypothesis: "visual-result-first opening lowers swipe-away". Five-pair test → adopted → lesson L-007 links to [hooks](./hooks.md).
- **Evidence:** [H] (process design) · **Confidence:** Medium
- **Sources:** Built from ANL-17 to ANL-23; see [experiments](../experiments/experiments.md).

### ANL-32: Separate the platform's success metric from yours
- **What:** Platforms optimise and pay on their own metrics (YouTube engaged views; TikTok qualified views; Snapchat Spotlight view time; Instagram signals of watch time, likes, sends). Your goal (followers, sales, sign-ups, authority) may need different metrics such as follow rate, profile-to-follow, link clicks.
- **How it works:** Choose one primary metric per video type before posting (e.g. share rate for reach videos, follow rate for series openers, saves for tutorials).
- **Why it works:** A video can win the platform's metric and lose yours (S4).
- **When to use:** Planning; experiment design.
- **When NOT to use:** Don't ignore the platform metrics: they control distribution.
- **Example:** A tutorial series: primary metric saves per 1K and follows per 1K; views are context.
- **Evidence:** [V] for platform metrics named; [H] for the planning rule · **Confidence:** Medium
- **Sources:** ANL-01, ANL-05, ANL-09, ANL-15 sources.

---

## Practical checklist

**Before reading any number**
- [ ] Which platform and which counting era? (YouTube Shorts views changed 2025-03-31; all YouTube 2026-08-24; Meta Views 2024–2025.)
- [ ] Is the number a count (exposure-driven) or a rate (behaviour per viewer)?
- [ ] Is it native analytics or a third-party tool's re-computation?

**For each video (at 24 h, 7 d, 28 d)**
- [ ] Opening: skip rate / viewed vs swiped / engaged ÷ views / retention at 3 s vs your median.
- [ ] Hold and completion vs your median *for the same length band*.
- [ ] Curve: locate the cliff, dips, spikes, plateau; watch those seconds.
- [ ] Rates per 1K reach (or views): shares, saves, comments, likes, profile visits, follows.
- [ ] Loop index (views ÷ reach; average % viewed > 100%).
- [ ] Traffic mix (feed vs search vs profile vs following) and search terms.
- [ ] Comment sentiment if comments ≥2× baseline.

**Comparing videos**
- [ ] Use medians and percentiles; never the mean of views.
- [ ] Same age, same length band, same platform.
- [ ] List confounders (topic timing, posting time, events, counting changes, off-platform pushes).
- [ ] One variable per test; pre-register metric and decision rule; ≥5 pairs (working rule); replicate surprises.
- [ ] Use Trial Reels on Instagram; YouTube Test & Compare only for long-form.

**After the review**
- [ ] Write one hypothesis and one experiment into [experiments](../experiments/experiments.md).
- [ ] Record lessons with evidence levels; re-baseline after big changes.
- [ ] Do not delete underperformers unless wrong or harmful.

---

## Sources

All accessed 2026-12-20. All were seen via search-result summaries only (direct fetching of
`support.google.com` and `blog.youtube` was blocked in this session); treat wording as
paraphrase until re-checked.

**Official platform sources**
- [YT-ENG] [Engaged views explained](https://blog.youtube/inside-youtube/engaged-views-youtube-explained/), YouTube Official Blog, 2025 (via search summary).
- [YT-THREAD] [An update to how we count public views across YouTube](https://support.google.com/youtube/thread/433409976/an-update-to-how-we-count-public-views-across-youtube?hl=en), YouTube Community, 2026-08 (via search summary).
- [YT-PERF] [Understand your YouTube content performance](https://support.google.com/youtube/answer/12220281), YouTube Help, undated (via search summary).
- [YT-REACH] [Understand your YouTube video reach](https://support.google.com/youtube/answer/9314355?hl=en), YouTube Help, undated (via search summary).
- [YT-1715072] [YouTube Help answer 1715072](https://support.google.com/youtube/answer/1715072?hl=en-GB), YouTube Help, undated (via search summary).
- [YT-ENGAGE] [Understand your YouTube engagement](https://support.google.com/youtube/answer/9313698?hl=en), YouTube Help, undated (via search summary).
- [YT-KEYM] [Measure key moments for audience retention](https://support.google.com/youtube/answer/9314415?hl=en), YouTube Help, undated (via search summary).
- [YT-RET] [Audience retention (answer 1715160)](https://support.google.com/youtube/answer/1715160?hl=en), YouTube Help, undated (via search summary).
- [YT-12942217] [YouTube Help answer 12942217](https://support.google.com/youtube/answer/12942217), YouTube Help, undated (via search summary).
- [YT-TC] [Test & compare thumbnails](https://support.google.com/youtube/answer/13861714), YouTube Help, undated (via search summary).
- [YT-AB] [A/B test titles & thumbnails](https://support.google.com/youtube/answer/16391400?hl=en), YouTube Help, undated (via search summary).
- [META-VIEWS] [Introducing Views to simplify content distribution metrics](https://creators.facebook.com/blog/introducing-views-to-simplify-content), Meta for Creators, 2024-11-14 (via search summary).
- [META-DEV-2025] [Making it easier to build integrations across the Instagram API and Marketing API](https://developers.facebook.com/blog/post/2025/01/21/making-it-easier-to-build-integrations-across-the-instagram-api-and-marketing-api/), Meta for Developers, 2025-01-21 (via search summary).
- [META-DEV-2025-12] [Instagram API updates](https://developers.facebook.com/blog/post/2025/12/03/instragram-api-updates/), Meta for Developers, 2025-12-03 (via search summary).
- [FB-GRAPH] [Video insights reference](https://developers.facebook.com/docs/graph-api/reference/video/video_insights/), Meta for Developers, undated (via search summary).
- [IG-REACH] [Instagram Help: reel insights](https://help.instagram.com/iphone-app/788388387972460), Instagram Help Centre, undated (via search summary).
- [IG-RANK] [Instagram Ranking Explained](https://about.instagram.com/blog/announcements/instagram-ranking-explained), Instagram, 2023 (via search summary).
- [IG-TRIAL] [Trial reels: Try content with non-followers first](https://creators.instagram.com/blog/instagram-trial-reels), Instagram for Creators, 2024-12 (via search summary).
- [FB-TRIAL] [Test Content With Non-Followers Using Trial Reels](https://about.fb.com/news/2024/12/trial-reels-try-content-non-followers-first-see-what-perfo/), Meta Newsroom, 2024-12 (via search summary).
- [TT-CA] [Analytics introduction](https://www.tiktok.com/creator-academy/en/article/tool-analytics-intro), TikTok Creator Academy, undated (via search summary).
- [TT-ADS-VP] [Video play](https://ads.tiktok.com/help/article/video-play?lang=en), TikTok Ads Help, undated (via search summary).
- [TT-ONE] [About TikTok One project reporting](https://ads.tiktok.com/help/article/about-tiktok-one-campaign-reporting), TikTok Ads Help, undated (via search summary).
- [TT-CRP] [Introducing the new Creator Rewards Program](https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program), TikTok Newsroom, 2024-03-18 (via search summary).
- [SNAP-2025] [Empowering content creation with new tools](https://newsroom.snap.com/empowering-content-creation-with-new-tools), Snap Newsroom, 2025-06-12 (via search summary).

**News coverage**
- [TC-2025] [YouTube is changing how YouTube Shorts views are counted](https://techcrunch.com/2025/03/26/youtube-is-changing-how-youtube-shorts-views-are-counted), TechCrunch, 2025-03-26 (via search summary).
- [TF-2025] [YouTube is making Shorts views go up](https://www.tubefilter.com/2025/03/26/youtube-shorts-views-counting-stats/), Tubefilter, 2025-03-26 (via search summary).
- [NS-2026] [YouTube is moving to a system where views will count the moment a video begins to play](https://www.newsshooter.com/2026/08/17/youtube-is-moving-to-a-system-where-views-will-count-the-moment-a-video-begins-to-play-w-no-minimum-watch-time/), Newsshooter, 2026-08-17 (via search summary).
- [SMT-2026] [YouTube is changing how it counts views](https://www.socialmediatoday.com/news/youtube-is-changing-how-it-counts-views/828093/), Social Media Today, 2026-08 (via search summary).
- [TF-TC-2025] [YouTube is expanding "test and compare" to titles](https://www.tubefilter.com/2025/07/16/youtube-feature-test-and-compare-titles-thumbnails/), Tubefilter, 2025-07-16 (via search summary).
- [TF-IGV] [Instagram views across reels and posts](https://www.tubefilter.com/2024/08/07/instagram-views-reels-posts-multi-format-adam-mosseri/amp/), Tubefilter, 2024-08-07 (via search summary).
- [SMT-IGRET] [Instagram adds retention insights for Reels](https://www.socialmediatoday.com/news/instagram-adds-retention-insights-reels/758464/), Social Media Today, 2025-08 (via search summary).
- [SAMOSA] [Instagram adds Retention chart & Skip Rate](https://www.socialsamosa.com/news-2/instagram-retention-chart-skip-rate-new-performance-metrics-reels-9730992), Social Samosa, 2025 (via search summary).
- [OMD-2026] [Instagram: neue Metriken Skip Rate & Share Rate](https://onlinemarketing.de/social-media-marketing/instagram-neue-metriken-skiprate-sharerate-insights-reels), OnlineMarketing.de, 2026-04 (via search summary).
- [SMT-ALG-2025] [Instagram shares algorithm insights for 2025](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/), Social Media Today, 2025-01 (via search summary).
- [SMT-SENDS] [Instagram chief: post share rates key driver of reach](https://www.socialmediatoday.com/news/instagram-chief-post-share-rates-key-driver-reach/), Social Media Today, 2024 (via search summary).
- [T3N] [Mosseri: warum viele Reels-Views kein Zeichen für Erfolg sind](https://t3n.de/news/instagram-chef-mosseri-warum-viele-reels-views-kein-zeichen-fuer-erfolg-sind-1744320/), t3n, undated (via search summary).
- [TC-TRIAL] [Instagram rolls out trial reels that aren't shown to a creator's followers](https://techcrunch.com/2024/12/10/instagram-rolls-out-trial-reels-that-arent-shown-to-a-creators-followers), TechCrunch, 2024-12-10 (via search summary).
- [BETA] [Instagram opens up trial reels feature to more creators](https://betanews.com/2025/07/14/instagram-opens-up-trial-reels-feature-to-more-creators/), BetaNews, 2025-07-14 (via search summary).
- [DIGIDAY] [Facebook's new views metric has little impact on social strategy, publishers say](https://digiday.com/media/facebooks-new-views-metric-has-little-impact-on-social-strategy-publishers-say), Digiday, 2024 (via search summary).

**Vendor and practitioner sources (at most [M]/[O]; vendors sell analytics)**
- [AGP] [Instagram metrics deprecation, Apr 2025](https://support.agorapulse.com/en/articles/10749883-instagram-metrics-deprecation-apr-2025), Agorapulse help, 2025 (via search summary).
- [EMPLIFI] [Instagram insights metrics deprecation April 2025](https://docs.emplifi.io/platform/latest/home/instagram-insights-metrics-deprecation-april-2025), Emplifi docs, 2025 (via search summary).
- [SPROUT-YT] [YouTube Shorts View Count Update, March 2025](https://support.sproutsocial.com/hc/en-us/articles/35874991211533-YouTube-Shorts-View-Count-Update-March-2025), Sprout Social help, 2025 (via search summary).
- [SPROUT-SKIP] [Sprout Social help article on Reels Skip Rate](https://support.sproutsocial.com/hc/en-us/articles/44454470746253), Sprout Social, 2026-03 (via search summary).
- [SPROUT-TT] [TikTok metrics](https://sproutsocial.com/insights/tiktok-metrics/), Sprout Social, undated (via search summary).
- [SPR-IG] [Instagram Reels Insights glossary](https://www.sprinklr.com/help/articles/reporting-glossary/instagram-reels-insights/63e48630a9d51179030175d9), Sprinklr help, undated (via search summary).
- [SPR-FB] [Facebook Reels glossary](https://www.sprinklr.com/help/articles/facebook-reporting-glossary/facebook-reels-glossary/6682bc63614893335bafea48), Sprinklr help, undated (via search summary).
- [SUPERM] [Instagram insights fields](https://docs.supermetrics.com/docs/en/instagram-insights-fields), Supermetrics docs, undated (via search summary).
- [METRICOOL-IG] [Instagram Reel Analytics: Retention & Skip Rate Explained](https://metricool.com/instagram-reel-analytics/), Metricool, undated (via search summary).
- [COS] [YouTube metrics](https://coschedule.com/social-media-marketing/youtube-metrics), CoSchedule, undated (via search summary).
- [CS] [YouTube Shorts analytics: Diagnose retention, swipes, and subscriber gains](https://contentstudio.io/blog/youtube-shorts-analytics-guide), ContentStudio, undated (via search summary).
- [AIR] [How to read your YouTube retention graph](https://air.io/en/youtube-hacks/how-to-read-youtube-retention-graph), AIR Media-Tech, undated (via search summary).
- [CF] [Instagram Retention Graph: How to Read It and Fix the Drop](https://creatorflow.so/blog/instagram-reels-retention-graph/), CreatorFlow, undated (via search summary).
- [BUF-IG] [How the Instagram algorithm works (2026 guide)](https://buffer.com/resources//instagram-algorithms/), Buffer, 2026 (via search summary).
- [SIR-TT] [TikTok analytics explained](https://www.sirency.com/blog/tiktok-analytics-explained), Sirency, undated (via search summary).
- [SIR-SNAP] [Snapchat insights explained](https://www.sirency.com/blog/snapchat-insights-explained), Sirency, undated (via search summary).
- [SOC] [TikTok analytics for newbies](https://sociality.io/blog/tiktok-analytics/), Sociality.io, undated (via search summary).
- [MANY] [TikTok Creator Rewards Program](https://manychat.com/blog/tiktok-creator-rewards-program/), ManyChat blog, undated (via search summary).
- [IMH] [TikTok Creator Rewards Program: RPM & Additional Reward Math](https://influencermarketinghub.com/tiktok-creator-rewards/), Influencer Marketing Hub, undated (via search summary).

---

## Open questions / gaps

**Blocked in this session**
- Official help pages on `support.google.com` and `blog.youtube` could not be fetched (network
  allowlist) and the web-search budget ran out after ~25 searches. Re-verify exact wording of
  every YouTube definition (average view duration, average percentage viewed, unique viewers,
  traffic sources and search terms for Shorts) once those hosts are allowed.

**Metric definitions still missing or unconfirmed**
- Since views count from the first frame (Shorts 2025, all formats 2026-08), are YouTube's
  Shorts average view duration and average percentage viewed computed per view or per engaged
  view? This changes how to compare pre- and post-2025 Shorts.
- The engaged-view threshold has never been published in sources seen.
- TikTok's organic view-counting rule (start vs seconds watched; replays) and its official
  definitions of "new viewers", retention and traffic sources (only third-party descriptions seen).
- TikTok Creator Rewards "qualified view" thresholds (>5 s For You, ≥30 s search) seen only in
  third-party summaries — confirm on TikTok's own page.
- Instagram official wording for average watch time (denominator: initial plays vs views),
  profile visits, follows and traffic sources; exact rollout date of the retention chart / skip
  rate (Aug 2025 vs early 2026 reports); official definition and date of "share rate".
- Facebook Professional Dashboard in-app definitions (3-second and 1-minute viewers, follows
  from reels) — only API/vendor wording seen.
- Snapchat Spotlight: official glossary of all Insights metrics; whether any opening/skip metric
  exists.

**Testing tools not yet verified**
- Any TikTok, Facebook Reels or Snapchat organic content-testing feature (ANL-24).
- Whether Instagram Trial Reels now expose skip rate / retention and whether eligibility changed
  after July 2025.

**Research not yet retrieved (to verify before upgrading ANL-18 to ANL-21 above [O]/[H])**
- Heavy-tailed distribution of online video popularity, e.g. Cha et al. (2007), "I Tube, You
  Tube, Everybody Tubes" (IMC) — candidate, not retrieved.
- Early popularity predicting later popularity, e.g. Szabo & Huberman (2010), "Predicting the
  popularity of online content" (Communications of the ACM) — candidate, not retrieved.
- Unpredictability and cumulative advantage, e.g. Salganik, Dodds & Watts (2006), Science —
  candidate, not retrieved.
- Online controlled experiments and their pitfalls (peeking, Twyman's law, sample-ratio
  mismatch), e.g. Kohavi, Tang & Xu (2020), *Trustworthy Online Controlled Experiments* —
  candidate, not retrieved.
- Any published data on how short-form distribution decays over time or resurges (ANL-26).

**Contradictions recorded**
- Instagram retention chart / skip rate rollout: Aug 2025 (Social Media Today, Social Samosa)
  vs "early 2026" (a vendor page). Kept Aug 2025 as primary, Medium confidence.
- Instagram Views switch: most sources say Aug 2024 (UI) and 2025-04-21 (API); one vendor
  article says April 2024 — treated as an error.
- Mosseri's emphasis: 2024 coverage puts sends first; Jan 2025 lists watch time, likes and
  sends together. Both recorded in ANL-15.
- Historical scope of Instagram's Views backfill differs between vendors (from 2025-01-01 vs
  unavailable after 2024-07-01) — unresolved.

**Next highest-priority tasks**
1. Re-fetch YouTube help pages and TikTok Creator Academy/Studio help pages to upgrade the
   "via search summary" citations.
2. Retrieve the statistics literature above and attach it to ANL-18 to ANL-21.
3. Verify testing features on TikTok, Facebook and Snapchat.
4. Turn ANL-21 and ANL-31 into experiment templates in `../experiments/`.
