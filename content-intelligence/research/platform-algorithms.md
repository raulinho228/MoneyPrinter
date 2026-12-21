# Short-Form Platform Algorithms: Cross-Platform Synthesis
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: what TikTok, YouTube Shorts, Instagram Reels, Facebook Reels and Snapchat Spotlight officially say about ranking, originality, eligibility, specs and pay; what holds across all of them; how to adapt one video per platform; emerging short-form surfaces; U.S. and non-U.S. audience data; and what no platform has confirmed. · Related: [tiktok](./tiktok.md), [youtube-shorts](./youtube-shorts.md), [instagram-reels](./instagram-reels.md), [facebook-reels](./facebook-reels.md), [snapchat-spotlight](./snapchat-spotlight.md), [analytics](./analytics.md), [retention](./retention.md), [hooks](./hooks.md), [platform adaptation](../frameworks/platform-adaptation.md)

**How to read this file.** This is a synthesis. Platform-level detail and full source lists live
in the five platform files; finding IDs from those files (TT-, YTS-, IGR-, FBR-, SNP-) are cited
so each claim can be traced. Sources listed here are the ones checked for this file.
All web evidence for this session came through search-result summaries (direct page fetches
were blocked by network policy), marked "(via search summary)".

---

## 1. Officially documented ranking signals: comparison table

"Named" means the platform itself (help centre, newsroom, transparency page, or its product
lead on the record) lists it. Blank does not mean "not used"; it means "not officially named
in our research".

| Signal / mechanism | TikTok | YouTube Shorts | Instagram Reels | Facebook Reels | Snapchat Spotlight |
|---|---|---|---|---|---|
| Watch time / time spent | Named: finishing a longer video is a strong signal (TT-02) | Named: viewing habits; "viewed vs swiped away" reported (YTS-01, YTS-04) | Named: watch time is a top-3 signal (2025); "watch all the way through" (IGR-02, IGR-03) | Named on system card: how long you'll watch, watch vs skip, finish (FBR-02) | Named: time spent watching (SNP-01) |
| Completion | Named (TT-02) | Creator-read metric; not named as a ranking rule (YTS-07) | Named 2023 (IGR-02) | Named (FBR-02) | Not named (blogs claim it; SNP-03) |
| Skip / swipe-away | Not named as such | Viewed vs swiped away is the official opening metric (YTS-04) | Skip rate in Insights (first 3 s) (IGR-08) | "Watch rather than skip" prediction (FBR-02) | Not named |
| Likes | Named interaction (TT-01) | Named (likes/dislikes) (YTS-01) | Named top-3; matters more for followers (IGR-03) | Reported on cards (secondary) (FBR-04) | Not named |
| Shares / sends | Named ("videos shared") (TT-01) | Not named in our sources | Named: sends per reach; matters more for non-followers (IGR-04) | Sharing to WhatsApp/Messenger reported (secondary) (FBR-04) | Named: shared with friends (SNP-01) |
| Saves / favourites | Not separately named in sources | Not named | Named for Explore (IGR-09) | Not named | Named: favourited (SNP-01) |
| Comments | Named (TT-01) | Not named | Activity signal (IGR-09) | Not named | Not named |
| Follows | "Accounts followed" is an input; follower count is "not a direct factor" (TT-03) | Subscriptions are an input (YTS-01) | Interaction history with the poster (IGR-02) | Author is a signal (FBR-02) | Not named |
| Audio / creation intent | Sounds are video information (TT-01) | — | "Go to the audio page" prediction (IGR-02) | — | Challenges reward Lens/Sound use (SNP-09) |
| Topic match | Captions, hashtags, sounds (TT-01) | — | Info about the reel; viewer-editable topics (IGR-12) | Topic match with what you usually watch (FBR-02) | — |
| Explicit negative feedback | Not interested, hide, refresh (TT-06) | Not interested, Don't recommend channel (YTS-01) | Topic removal in "Your Algorithm" (IGR-12) | Hide reported (secondary) (FBR-04) | User feedback named in eligibility rules (SNP-02) |
| Satisfaction surveys | — | Named (YTS-01) | — | Used in Meta's friend-bubble study; survey model reported (FBR-03, FBR-04) | — |
| Viewer topic controls | Manage Topics, keyword filters (TT-06) | — | "Your Algorithm" (Dec 2025; Feed/Explore 2026) (IGR-12) | — | — |
| Originality in ranking | Unoriginal/reproduced content FYF-ineligible (TT-10) | Oct 2026 Shorts recs reduce re-uploaders (YTS-06) | Originals replace copies; aggregators ineligible (IGR-13, IGR-14) | Copies' distribution reduced; repeat offenders non-recommendable (FBR-06, FBR-07) | Promotion of other platforms ineligible (SNP-04) |
| Recency | — | — | Named 2026 principle (IGR-05) | — | — |
| Fraud / fake engagement filtered | Spam excluded (TT-04) | — | — | 500k accounts actioned H1 2025 (FBR-06) | Named (SNP-01) |
| Published weights | None | None | None | None (cards list top predictions) | None |

---

## 2. Specs comparison table

Values come from the platform files; check the source column there before production use.
"n/v" = not verified from an official source in this research cycle.

| Spec | TikTok | YouTube Shorts | Instagram Reels | Facebook Reels | Snapchat Spotlight |
|---|---|---|---|---|---|
| Max length | 10 min in-app (2022, ‡ n/v); longer uploads tested (TT-18) | 3 min, uploads from 2024-10-15 (YTS-13) | 3 min since Jan 2025 (IGR-19); longer reported, n/v | No limit since June 2025 (FBR-05) | Record 3 min; upload 5 min (Mar 2024) (SNP-06) |
| Aspect ratio | 9:16 native (n/v) | Square or vertical; wider is not a Short (YTS-13) | 9:16 native; vertical grid previews (IGR-19) | Vertical full-screen; any format accepted (FBR-05) | Portrait (third-party) |
| Monetisation length rule | Over 1 min for Creator Rewards (TT-21/22) | Engaged views; no min length found | — | Qualified views (FBR-13) | Spotlight over 1 min (SNP-07) |
| Hashtag limit | No official count found (TT specs) | >60 hashtags → all ignored (YTS-16) | 5 per caption (Dec 2025 rollout; contested) (IGR-21) | n/v | #Topics; limit n/v |
| Caption length | 4,000 chars (‡ n/v) | Title 100 / description 5,000 (third-party) | 2,200 commonly published (n/v) | n/v | n/v |
| Links in video post | — | Not clickable in Shorts (YTS-15) | — | — | Not allowed; ineligible (SNP-04, SNP-05) |
| Custom cover | Frame + text (‡) | Custom Shorts thumbnails since Jul 2026 (YTS-17) | Vertical grid crop adjustable (IGR-19) | n/v | n/v |
| Official organic safe zones | Not located | Not located | Ads guidance only (n/v) | Ads guidance only (n/v) | n/v |
| Music caution | Business accounts: Commercial Music Library (‡) | Over 1 min + Content ID claim → blocked worldwide (YTS-14) | Licensed audio in Edits (IGR-20b) | n/v | In-app Sounds (n/v) |

---

## 3. Findings

### PLT-01: Every platform ranks per viewer with predictions; none publishes weights
- **What:** All five platforms describe ranking as a per-viewer prediction of how that viewer will respond, combining viewer history, information about the video and information about the creator. None publishes signal weights. Meta's cards list only "top" predictions and say models change frequently; TikTok, Instagram and YouTube describe signals but not their weights.
- **How it works:** Candidate videos are scored for each viewer and ordered; diversity, safety and eligibility filters are applied (TT-01, TT-04, YTS-01, IGR-01, FBR-01, SNP-01).
- **Why it works:** Personalised prediction lets a small creator's video reach the right strangers; secrecy about weights limits gaming.
- **When to use:** Use the officially named signals as design targets; treat any "exact formula" as marketing.
- **When NOT to use:** Do not optimise for a single metric (for example, likes) because a blog ranked it first.
- **Example:** A creator's planning sheet lists for each idea: why someone would keep watching, why they would send it, and whether it is clearly original; not "how many likes".
- **Evidence:** [V] · **Confidence:** High
- **Sources:** [Facebook Reels system card](https://transparency.meta.com/features/explaining-ranking/fb-reels/), Meta Transparency Center, 2026-06-19 (via search summary); [Instagram Ranking Explained](https://about.instagram.com/blog/announcements/instagram-ranking-explained/), Instagram, 2023-05-31 (via search summary); [YouTube demystifies the Shorts algorithm](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/), TechCrunch, 2023-08-25 (via search summary); TikTok sources as cited in [TT-01](./tiktok.md). All accessed 2026-12-20.

### PLT-02: Watching is the one signal family every platform names
- **What:** Watch time, finishing, or not skipping is officially named by all five: TikTok (finishing a longer video), YouTube (viewing habits; viewed vs swiped away), Instagram (watch time top-3; watch to the end), Facebook (how long, watch vs skip, finish), Snapchat (time spent watching).
- **How it works:** Watching is the most frequent, least effortful behaviour on full-screen feeds, so every model learns most from it.
- **Why it works:** Time is a revealed preference; skips are an immediate negative.
- **When to use:** The universal priority order for editing: (1) the opening decision, (2) holding the middle, (3) a real ending. See [retention](./retention.md) and [hooks](./hooks.md).
- **When NOT to use:** Do not inflate watch time with bait endings, fake loops or withheld payoffs; finish and skip predictions are separate, and negative feedback (hide, Not interested) is also modelled.
- **Example:** The same explainer is cut so that the claim appears in the first second, each step adds new information, and the final frame resolves the question.
- **Evidence:** [V] · **Confidence:** High
- **Sources:** See section 1 table; [Rewarding creativity](https://newsroom.snap.com/rewarding-creativity), Snap Newsroom, 2020-11-23 (via search summary), accessed 2026-12-20.

### PLT-03: The opening decision now has an official metric on three platforms
- **What:** Instagram reports skip rate (share of views where people swipe away within the first 3 seconds); YouTube reports viewed vs swiped away; Facebook's card predicts whether you will watch rather than skip.
- **How it works:** Full-screen feeds autoplay, so the first moments convert an impression into a view.
- **Why it works:** Recommendation spends an impression on you; a fast swipe tells the system the match or the opening failed.
- **When to use:** Check the opening metric first on every video; fix the first second before the rest.
- **When NOT to use:** A high skip rate among the wrong audience is not always a creative failure (IGR-08); compare against your own baseline per format.
- **Example:** Two cuts of a recipe: logo intro vs finished dish in frame one; compare skip rate / viewed-vs-swiped.
- **Evidence:** [V] · **Confidence:** High
- **Sources:** [Instagram adds retention insights for Reels](https://www.socialmediatoday.com/news/instagram-adds-retention-insights-reels/758464/), Social Media Today, 2025 (via search summary); [YouTube demystifies the Shorts algorithm](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/), TechCrunch, 2023-08-25 (via search summary); [Facebook Reels system card](https://transparency.meta.com/features/explaining-ranking/fb-reels/), Meta (via search summary). Accessed 2026-12-20.

### PLT-04: Private sharing (sends) is the strongest officially named active signal where it is named
- **What:** Instagram calls sends per reach one of its most important signals and says sends matter more for reaching non-followers; Snapchat names shares with friends; TikTok lists shared videos as an interaction; Meta's Facebook cards are reported to predict sharing to WhatsApp/Messenger.
- **How it works:** A send is costly (you vouch for it to someone you know) and distributes the video directly.
- **Why it works:** Social endorsement plus direct distribution; see the psychology of sharing in [psychology](./psychology.md).
- **When to use:** Give each video an obvious recipient ("the friend who…", "your partner", "your group chat") through its content, not through a "send this" demand.
- **When NOT to use:** Do not add "share to 5 friends" prompts; that is engagement bait, listed as non-recommendable by Meta (FBR-09, IGR-25).
- **Example:** "The 3 texts that end any group-chat argument" is inherently sendable.
- **Evidence:** [V] (Instagram, Snap, TikTok); [O] (Facebook, secondary) · **Confidence:** Medium-High
- **Sources:** [Instagram shares algorithm insights for 2025](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/), Social Media Today, 2025-01 (via search summary); [Rewarding creativity](https://newsroom.snap.com/rewarding-creativity), Snap Newsroom, 2020-11-23 (via search summary). Accessed 2026-12-20.

### PLT-05: Interest graph vs social graph: TikTok and Shorts lean on interests; Meta and Snap mix in friends
- **What:** TikTok says follower count is not a direct factor (TT-03) and YouTube's Shorts lead said "the audience is the algorithm" (YTS-03): distribution is driven by interest matching. Instagram distinguishes connected (followed) from unconnected content, with likes mattering more for the first and sends for the second (IGR-03); Facebook adds friend bubbles showing what friends liked (FBR-03); Snapchat's core is messaging close friends (SNP-12).
- **How it works:** Interest-graph feeds find strangers with similar viewing histories; social-graph features use who you know as a signal and a channel.
- **Why it works:** Each company builds on its original network: TikTok and YouTube on content, Facebook and Snapchat on friends, Instagram on both.
- **When to use:** On TikTok and Shorts, make the topic unmistakable so the right strangers are found. On Instagram, Facebook and Snapchat, also design for "send to someone I know".
- **When NOT to use:** Do not assume follower count protects reach anywhere; all five evaluate videos individually.
- **Example:** A woodworking tip on TikTok opens with the precise problem ("router tear-out on oak"); the Facebook version opens with the relatable situation ("if your dad has a garage workshop, send him this").
- **Evidence:** [V] for platform statements; [H] for the creative rule · **Confidence:** Medium-High
- **Sources:** [YouTube demystifies the Shorts algorithm](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/), TechCrunch, 2023-08-25 (via search summary); [Friend bubbles](https://engineering.fb.com/2026/03/18/ml-applications/friend-bubbles-enhancing-social-discovery-on-facebook-reels/), Meta Engineering, 2026-03-18 (via search summary); TikTok as cited in [TT-03](./tiktok.md). Accessed 2026-12-20.

### PLT-06: Viewers now steer the feed explicitly; topic clarity matters more
- **What:** TikTok has Manage Topics and Smart Keyword Filters (global 2025-06-03) (TT-06); Instagram has "Your Algorithm" topic editing (Dec 2025; Feed and Explore in 2026) (IGR-12); YouTube uses Not interested, Don't recommend channel and satisfaction surveys (YTS-01); Facebook uses surveys in its research (FBR-03).
- **How it works:** Explicit choices and survey answers sit on top of behavioural prediction.
- **Why it works:** Behaviour alone over-rewards compulsive viewing; explicit feedback measures satisfaction.
- **When to use:** Make each video's topic legible in speech, on-screen text and caption; keep an account focused enough to be classified.
- **When NOT to use:** Do not mislabel a video's topic to catch a popular category; viewers who chose that topic will skip or mark it Not interested.
- **Example:** A "home workout" account keeps the phrase visible in each video rather than drifting into unrelated vlogs.
- **Evidence:** [V] for controls; [H] for the implication · **Confidence:** Medium
- **Sources:** [Introducing a new way to see and control your algorithm](https://about.instagram.com/blog/announcements/reels-algorithm-control), Instagram, 2025-12-10 (via search summary); TikTok and YouTube as cited in [TT-06](./tiktok.md) and [YTS-01](./youtube-shorts.md). Accessed 2026-12-20.

### PLT-07: A "view" means something different on every platform; never compare raw views
- **What:** Instagram's "views" (since Aug 2024) include repeat views (IGR-07). YouTube Shorts counts a view on every play or replay since 2025-03-31, with the old measure renamed "engaged views", which still drive YPP eligibility and revenue (YTS-09). TikTok pays on "qualified views" of 5 seconds or more (TT specs). Facebook pays on qualified views (FBR-13).
- **How it works:** Platforms converged on counting starts and replays for public counts, and keep stricter "qualified/engaged" counts for money.
- **Why it works:** Larger public counts flatter creators and advertisers; stricter counts protect payouts.
- **When to use:** Compare platforms with reach (unique viewers), average watch time, completion and shares per reach. See [analytics](./analytics.md).
- **When NOT to use:** Do not decide "which platform works best" from public view counts.
- **Example:** A Short with 100k views and 40k engaged views is not "doing better" than a Reel with 60k views and 30k accounts reached until watch time and sends are compared.
- **Evidence:** [V] · **Confidence:** High
- **Sources:** [YouTube is changing how YouTube Shorts views are counted](https://techcrunch.com/2025/03/26/youtube-is-changing-how-youtube-shorts-views-are-counted), TechCrunch, 2025-03-26 (via search summary); [YouTube changes Shorts view counts, no change to monetization](https://www.searchenginejournal.com/youtube-changes-shorts-view-counts-no-change-to-monetization/543005/), Search Engine Journal, 2025-03 (via search summary); [Instagram updates metrics to focus creators on views](https://socialmediatoday.com/news/instagram-updates-metrics-to-focus-creators-on-views/723645/), Social Media Today, 2024-08 (via search summary). Accessed 2026-12-20.

### PLT-08: All platforms now penalise unoriginal and reposted content, and define "original" the same way
- **What:** Between 2024 and 2026 every major platform tightened originality rules:

| Date | Platform | Rule |
|---|---|---|
| 2021-02 | Instagram | Reels with other apps' watermarks made less discoverable (IGR-16) |
| 2024-04 | Instagram | Originals replace copies in recommendations; aggregators ineligible (IGR-13) |
| 2024 (wording) | TikTok | Unoriginal or reproduced content without new or creative changes is FYF-ineligible; watermarked uploads given as an example (TT-10) |
| 2025-07-15 | YouTube | "Repetitious" renamed "inauthentic content"; mass-produced/repetitive content not monetisable (YTS-24) |
| 2025-07 | Facebook | Repeat reposters lose monetisation and distribution; copies down-ranked (FBR-06) |
| 2026-03 | Facebook | Minor edits/watch-along reacting = unoriginal; repeat offenders non-recommendable (FBR-07) |
| 2026-04-30 | Instagram | Rules extended to photos and carousels; 30-day rolling recovery (IGR-14) |
| 2026-10-01 | YouTube | Shorts recommendations reduce reach of re-uploaders (YTS-06) |
| 2024-05 | Snapchat | Promotion of other platforms ineligible for recommendation (SNP-04) |

- **How it works:** The shared test is *meaningful enhancement*: narration, analysis, new information, storyline or editing that changes the viewer's experience. Shared non-qualifiers: adding a border, a watermark (even your own), a caption credit, stitching clips, or reacting without adding information (IGR-15, FBR-06, FBR-07, YTS-25/26). YouTube said reaction and commentary channels are not specifically targeted (2025).
- **Why it works:** Recommendation systems that reward reposting push original creators away and fill feeds with duplicates.
- **When to use:** Make your contribution the majority of every video that uses third-party material; use built-in Remix/Collab/Duet/Stitch tools for raw sharing.
- **When NOT to use:** Template "stock footage + AI voice" channels with minimal variation are exposed on YouTube (YTS-26) and likely elsewhere.
- **Example:** Instead of reposting a viral clip, freeze it at the key moment and explain what happened in your own voice for 80% of the runtime.
- **Evidence:** [V] · **Confidence:** High
- **Sources:** [Rewarding original creators on Instagram](https://creators.instagram.com/blog/rewarding-original-creators-on-instagram), Instagram, 2024-04 (via search summary); [Combating unoriginal content](https://creators.facebook.com/blog/combating-unoriginal-content), Facebook Creators, 2025-07 (via search summary); [YouTube prepares crackdown on mass-produced and repetitive videos](https://techcrunch.com/2025/07/09/youtube-prepares-crackdown-on-mass-produced-and-repetitive-videos-as-concern-over-ai-slop-grows), TechCrunch, 2025-07-09 (via search summary); [YouTube clarifies monetization update on inauthentic, repeated content](https://www.socialmediatoday.com/news/youtube-clarifies-monetization-update-inauthentic-repeated-content/752892/), Social Media Today, 2025-07 (via search summary); [Instagram restricts reach of content aggregators](https://techcrunch.com/2026/04/30/instagram-restricts-reach-of-content-aggregators-in-new-crackdown/), TechCrunch, 2026-04-30 (via search summary); [Content Guidelines for Recommendation Eligibility](https://snap.com/content-recommendation-guidelines), Snap, 2024-05-13 (via search summary). Accessed 2026-12-20.

### PLT-09: Cross-posting your own video is not the same as reposting, but watermarks make it look like reposting
- **What:** No platform in our research penalises a creator for posting their own video on several platforms. The penalties target other creators' content (Meta, YouTube) or visible signs of another platform: Instagram reduces discovery of Reels with other apps' watermarks; TikTok gives "content uploaded with a watermark" as an example of unoriginal content; Snapchat makes promotion of other platforms ineligible for recommendation.
- **How it works:** Watermarks and end cards are the simplest automated signal of recycled content.
- **Why it works:** Platforms want native-feeling feeds and do not want to advertise competitors.
- **When to use:** Always export a clean master from the project file and upload natively to each platform.
- **When NOT to use:** Do not crop or blur watermarks out of a downloaded file; re-export instead.
- **Example:** One project → four exports (TikTok, Shorts, Reels/Facebook, Spotlight) with no app branding, each with platform-specific hook text and caption.
- **Evidence:** [V] for the watermark rules; [H] that cross-posting own content is unpenalised (no platform says it is penalised; none explicitly says it is safe) · **Confidence:** Medium-High
- **Sources:** [Instagram will begin making Reels including a TikTok watermark "less discoverable"](https://tubefilter.com/2021/02/10/instagram-reels-with-tiktok-watermark-less-discoverable/), Tubefilter, 2021-02-10 (via search summary); TikTok as cited in [TT-10](./tiktok.md); [Content Guidelines for Recommendation Eligibility](https://snap.com/content-recommendation-guidelines), Snap (via search summary). Accessed 2026-12-20.

### PLT-10: "Allowed" is not "recommended" on any platform
- **What:** All five platforms keep a recommendation-eligibility standard stricter than their community rules: TikTok's FYF eligibility standards (TT-10), YouTube's separate recommendation and monetisation policies (YTS-06, YTS-24), Instagram's and Facebook's Recommendation Guidelines (IGR-23, FBR-09), Snap's Content Guidelines for Recommendation Eligibility (SNP-04).
- **How it works:** Content stays visible to followers or via search but is not pushed to strangers. Common non-recommendable categories: engagement bait and giveaways, unoriginal content, sensitive health/finance claims, regulated products, misleading content, low-quality video, content unsuitable for minors.
- **Why it works:** Platforms take more responsibility for what they push than for what they host.
- **When to use:** Screen each script against these categories before production (a step in the evaluation checklist; see [platform adaptation](../frameworks/platform-adaptation.md)).
- **When NOT to use:** Do not assume a video that "wasn't removed" is eligible for discovery.
- **Example:** A finance tip rewritten without "guaranteed returns" language and without a giveaway.
- **Evidence:** [V] · **Confidence:** High
- **Sources:** [Recommendation Guidelines](https://about.fb.com/news/2020/08/recommendation-guidelines/), Meta, 2020-08 (via search summary); [Content Guidelines for Recommendation Eligibility](https://snap.com/content-recommendation-guidelines), Snap (via search summary); TikTok and YouTube as cited in [TT-10](./tiktok.md), [YTS-06](./youtube-shorts.md). Accessed 2026-12-20.

### PLT-11: Penalties increasingly apply to whole accounts, not just single videos
- **What:** Instagram makes mostly-unoriginal accounts ineligible until most posts in a rolling 30 days are original (IGR-14) and can remove recommendation eligibility from profiles that repeatedly post unlabelled realistic AI (IGR-26); Facebook can deem repeat offenders non-recommendable and demonetised (FBR-07); TikTok can make whole accounts FYF-ineligible after repeat violations (TT-11); Snapchat may reduce reach of accounts that repeatedly violate (SNP-02); YouTube identifies aggregator channels (YTS-06) and reviews monetisation at channel level (YTS-24).
- **How it works:** Pattern detection over an account's history.
- **Why it works:** Per-post penalties are easy to game with volume; account penalties remove the incentive.
- **When to use:** Treat every borderline post as a risk to the whole account; delete or fix flagged posts promptly; check status tools (Instagram Account Status, Facebook Professional Dashboard, TikTok account status).
- **When NOT to use:** Do not run "test" accounts full of reposts next to a main account under the same identity.
- **Example:** A creator deletes three old compilation posts after an Account Status warning.
- **Evidence:** [V] · **Confidence:** High
- **Sources:** As in the cited platform findings; [Account Status on Instagram](https://help.instagram.com/539126347315373), Instagram Help Centre (via search summary), accessed 2026-12-20.

### PLT-12: Realistic AI must be disclosed everywhere; Instagram now enforces it through reach
- **What:** YouTube (since March 2024, YTS-28), TikTok (TT-30) and Meta (IGR-26, FBR-10) all require creators to disclose realistic AI-generated or altered content and auto-label some content (C2PA metadata, own tools, detection). In December 2026 Instagram made unlabelled realistic AI content ineligible for recommendations. Snapchat's rule was not researched.
- **How it works:** Self-disclosure toggles plus automated labelling; stylised or clearly unreal content and minor edits are generally exempt.
- **Why it works:** Viewers need to know when footage that looks real is synthetic; detection is imperfect, so self-disclosure is required.
- **When to use:** Any realistic AI voice clone, AI person, AI b-roll that could pass as real footage.
- **When NOT to use:** Do not avoid labelling to protect reach; on Instagram the missing label is what costs reach, not the label (IGR-26).
- **Example:** An automated pipeline (see the MoneyPrinter project) that uses an AI voice and realistic AI b-roll sets the AI disclosure on every platform at upload.
- **Evidence:** [V] · **Confidence:** High
- **Sources:** [Instagram cracks down on undisclosed realistic AI-generated content](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/), TechCrunch, 2026-12-02 (via search summary); YouTube and TikTok as cited in [YTS-28](./youtube-shorts.md), [TT-30](./tiktok.md). Accessed 2026-12-20.

### PLT-13: Every platform lengthened its limit in 2024–2025; none says longer ranks better
- **What:** Snapchat Spotlight to 3 min record / 5 min upload (Mar 2024); YouTube Shorts to 3 min (Oct 2024); Instagram Reels to 3 min (Jan 2025); Facebook removed Reels length limits (Jun 2025); TikTok up to 10 min in-app since 2022 with longer uploads tested. Monetisation rules create length incentives: TikTok Creator Rewards and Snap's programme pay only for videos over one minute. YouTube warns that Shorts over one minute with an active Content ID claim are blocked worldwide (YTS-14).
- **How it works:** Platforms compete for watch time and ad inventory; ranking still predicts watch, skip and finish.
- **Why it works:** A longer video only earns more watch time if attention holds.
- **When to use:** Go over 60 seconds when the story needs it or when a payout rule requires it and you can hold attention.
- **When NOT to use:** Do not pad; do not use claimed music in Shorts over one minute.
- **Example:** A 75-second version for TikTok/Snap monetisation and a 40-second version for Reels/Shorts discovery, cut from the same footage.
- **Evidence:** [V] · **Confidence:** High
- **Sources:** [Understand three-minute YouTube Shorts](https://support.google.com/youtube/answer/15424877?hl=en), YouTube Help (via search summary); [Tall updates coming to Shorts](https://blog.youtube/news-and-events/tall-updates-coming-to-shorts/), YouTube Blog, 2024-10 (via search summary); [Instagram swoops in with 3-minute Reels](https://www.engadget.com/social-media/instagram-swoops-in-with-3-minute-reels-and-rectangular-profile-grids-as-the-tiktok-ban-gets-real-201316339.html), Engadget, 2025-01-19 (via search summary); [Making it easier to create videos on Facebook](https://about.fb.com/news/2025/06/making-it-easier-create-videos-facebook/), Meta, 2025-06-17 (via search summary); [More ways to create and personalize](https://newsroom.snap.com/new-creative-and-personalization-features), Snap, 2024-03-28 (via search summary). Accessed 2026-12-20.

### PLT-14: Monetisation models differ more than ranking does
- **What:**

| Platform | Main short-form payout | Basis | Notable rule |
|---|---|---|---|
| TikTok | Creator Rewards Program | Qualified views on videos over 1 min; play duration, originality, search value, engagement (TT-15, TT-21/22) | Original content only |
| YouTube Shorts | YPP Shorts revenue sharing (Creator Pool) | Engaged views (YTS-23) | Inauthentic content not monetisable (YTS-24); YPP changes announced for 2027-02-01 (YTS-22) |
| Instagram | Limited-time invite bonuses, Gifts, Subscriptions | Programme-specific (IGR-27) | No standing open per-view fund found |
| Facebook | Content Monetization (invite-only); Creator Fast Track | Qualified views (FBR-13, FBR-14) | Repeat reposters lose access (FBR-06) |
| Snapchat | Unified Monetization Program (Stories + Spotlight) | Ads in Spotlight videos over 1 min; 50k followers, 25 posts/month, 28-day view threshold (SNP-07) | Per-Snap Spotlight Rewards ended Jan 2025 (SNP-08) |

- **How it works:** Pay follows each platform's strategy: TikTok, Snap and Facebook reward longer videos; YouTube rewards engaged viewing; Instagram relies on brand deals and fan funding.
- **Why it matters:** The best platform for reach may not be the best for income; adapt length and volume per platform.
- **When to use:** Decide per platform whether the goal is reach, income or both, then choose length and cadence.
- **When NOT to use:** Do not quote RPMs or per-view rates as facts; none of the platforms publish them.
- **Example:** n/a (see platform files).
- **Evidence:** [V] · **Confidence:** Medium-High (thresholds change often)
- **Sources:** [Snapchat introduces new, unified monetization program for creators](https://newsroom.snap.com/snapchat-new-creator-monetization), Snap, 2024-12-16 (via search summary); [Monetize more content with Facebook's new streamlined program](https://about.fb.com/news/2024/10/monetize-content-facebook/), Meta, 2024-10 (via search summary); TikTok, YouTube, Instagram as cited in the platform files. Accessed 2026-12-20.

### PLT-15: Audiences differ sharply by age, which should change the hook and references
- **What:** Pew's 2025 U.S. survey (5,022 adults): YouTube 84% and Facebook 71% of adults, the only platforms used by a majority of every age group; Instagram used by half of adults but 80% of 18–29s vs 19% of 65+; TikTok used by 53% of Black and 57% of Hispanic adults vs 28% of White adults. Teens (Pew, 1,458 aged 13–17, autumn 2025): about six in ten or more use TikTok and Instagram; 55% use Snapchat. Snap claims reach of 90% of 13–24s and 75% of 13–34s in 25+ countries.
- **How it works:** Each platform's dominant audience shapes what gets watched and shared.
- **Why it matters:** The same idea needs different framing: young and fast on Snapchat/TikTok/Instagram; broader, more context on Facebook; very broad on YouTube.
- **When to use:** Rewrite the first line and on-screen text per platform audience.
- **When NOT to use:** Do not treat U.S. data as global; Snap's growth is outside North America and Europe (SNP-11). For non-U.S. data see PLT-21.
- **Example:** "Your landlord can't do this" (Instagram/TikTok) vs "If you rent, or your kids do, know this rule" (Facebook).
- **Evidence:** [M] (Pew, disclosed method); [V] for Snap's self-reported reach · **Confidence:** High (U.S.)
- **Sources:** [Americans' social media use 2025](https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/), Pew Research Center, 2025-11-20 (via search summary); [Snapchat Generation report](https://newsroom.snap.com/snapchat-generation-report), Snap, 2025-06-11 (via search summary). Accessed 2026-12-20.

### PLT-16: Hashtags are classification aids with platform-specific caps, not reach levers
- **What:** Instagram caps hashtags at 5 per caption (Dec 2025 rollout; contested on edge cases) (IGR-21); YouTube ignores all hashtags if there are more than 60, and says hashtags are not required on Shorts (YTS-16); TikTok lists hashtags with captions and sounds as video information (TT-01) with no official count limit found; Snapchat uses #Topics (SNP-09).
- **How it works:** Platforms classify videos mainly from the content and text; hashtags add a small, spam-prone signal.
- **Why it works:** Mass hashtags were abused, so platforms cap or discount them.
- **When to use:** 1–5 specific hashtags; put descriptive keywords in speech, on-screen text and caption.
- **When NOT to use:** Do not paste generic tags (#fyp, #viral) expecting reach; no platform says they help.
- **Example:** "#sourdough #breadbaking" plus a caption sentence naming the exact problem.
- **Evidence:** [V] · **Confidence:** Medium-High
- **Sources:** [Instagram implements new limits on hashtag use](https://www.socialmediatoday.com/news/instagram-implements-new-limits-on-hashtag-use/808309/), Social Media Today, 2025-12-18 (via search summary); YouTube and TikTok as cited in [YTS-16](./youtube-shorts.md), [TT-01](./tiktok.md). Accessed 2026-12-20.

### PLT-17: Adapt one video per platform; do not upload identical files everywhere
- **What:** Officially documented differences (audience, length incentives, sharing mechanics, watermark and link rules, music rules, hashtag caps, monetisation thresholds) mean an identical upload is rarely optimal anywhere.
- **How it works:** Keep one master edit; produce per-platform variants that change only what the platform's rules or audience require.
- **Why it works:** Native, clean, audience-fitted versions avoid the documented penalties and fit each ranking system's emphasis.
- **When to use:** Every multi-platform release. Use this matrix:

| Element | TikTok | YouTube Shorts | Instagram Reels | Facebook Reels | Snapchat Spotlight |
|---|---|---|---|---|---|
| Export | Clean master | Clean master | Clean master, no other-app watermark | Clean master, own footage | Clean master, no other-app handles/end cards |
| Hook text | Specific, searchable topic | Specific; title matters for search | Sendable framing | More context, broader age | Young, relatable |
| Length | Over 1 min if monetising | ≤3 min; under 1 min if music may be claimed | Shortest complete cut | Any; shortest complete cut | Over 1 min if monetising |
| Audio | Licensed/CML for business | Avoid Content ID claims over 1 min | Licensed audio; reusable original audio helps audio-page path | n/v | Snap Sounds |
| Caption | Keywords for search | Keyword title + description | ≤5 hashtags; keyword sentence | Full sentences, context | No links |
| CTA | Follow for part 2 | Related-video link (links not clickable) | Send to a friend via content, not bait | Send to someone you know | Subscribe on Snapchat |
| AI disclosure | Toggle | Toggle | Label (reach penalty if missing) | Label | Check rules |

- **When NOT to use:** Do not change the core idea or facts between platforms; adapt framing, not truth.
- **Example:** See [platform adaptation](../frameworks/platform-adaptation.md) for the worked workflow.
- **Evidence:** [V] for each rule; [H] that adapted versions outperform identical ones (needs testing) · **Confidence:** Medium
- **Sources:** Synthesis of the platform files; individual rules as cited there.

### PLT-18: General principles vs platform-specific differences
- **What:** What holds everywhere (officially supported on all or nearly all five) versus what differs.

| Holds across platforms | Differs by platform |
|---|---|
| Ranking is per-viewer prediction; no published weights (PLT-01) | Which active signal is emphasised: sends (Instagram, Snap), likes for followers (Instagram), satisfaction surveys (YouTube) |
| Watching/not skipping is the core signal (PLT-02) | How "views" are counted (PLT-07) |
| Each video is evaluated on its own; follower count is not a guarantee | Social-graph features (Facebook friend bubbles, Instagram DMs, Snap Chat) vs interest-only feeds (PLT-05) |
| Unoriginal/reposted content is down-ranked or demonetised (PLT-08) | Exact originality tests and recovery windows (30 days on Instagram) |
| Allowed ≠ recommended (PLT-10) | Political content handling (Snap: approved partners only) |
| Realistic AI must be disclosed (PLT-12) | Penalty for missing AI label (explicit reach loss on Instagram since Dec 2026) |
| Engagement bait is non-recommendable (Meta explicit; TikTok "trick or manipulate" rule) | Hashtag caps, link rules, music rules (PLT-16, specs table) |
| | Monetisation basis and thresholds (PLT-14); audience age (PLT-15) |

- **Evidence:** [V] (synthesis) · **Confidence:** High for left column; per-row for right column
- **Sources:** As cited in the referenced findings.

### PLT-19: Emerging short-form surfaces (brief, official or reputable sources only)
- **What:**
  - **LinkedIn:** a full-screen vertical video feed and video tab in the mobile app. LinkedIn's help centre says you cannot post directly into that feed; it features existing LinkedIn videos chosen for quality and relevance. LinkedIn expanded vertical-video tools for creators in February 2025 (TechCrunch reported video uploads rising 36%).
  - **X:** a dedicated video tab launched for U.S. users on 2025-01-19/20, later global; X said it would stop cropping vertical video. Reported upload limit for non-paying users: 2 min 20 s (longer for paid accounts).
  - **Bluesky:** video uploads raised from 1 to 3 minutes in March 2025; a later report says 10 minutes and 300 MB.
  - **Threads:** 2025 coverage reported uploads up to 5 minutes; no dedicated Threads video feed was confirmed in our research.
  - **Pinterest:** not researched this cycle.
- **How it works:** Each surface recommends vertical video inside an existing network; LinkedIn's feed is curated from ordinary posts rather than a separate upload.
- **Why it matters:** Professional and B2B topics may travel further on LinkedIn than on entertainment-first feeds; X and Bluesky suit news and commentary.
- **When to use:** Repurpose professional explainers to LinkedIn as native 9:16 uploads; news reactions to X/Threads/Bluesky.
- **When NOT to use:** Do not apply TikTok/Reels ranking assumptions; none of these platforms has published a short-video ranking explainer found in our research.
- **Example:** A 45-second "one Excel formula that saves an hour a week" posted natively on LinkedIn as well as TikTok.
- **Evidence:** [V] for LinkedIn help page and X announcement; reputable reporting for the rest · **Confidence:** Medium
- **Sources:** [LinkedIn help: vertical video feed](https://www.linkedin.com/help/linkedin/answer/a6290168), LinkedIn Help (via search summary); [LinkedIn amps up vertical video tools as uploads jump 36%](https://techcrunch.com/2025/02/04/linkedin-amps-up-vertical-video-tools-as-uploads-jump-36), TechCrunch, 2025-02-04 (via search summary); [A new era for the everything app: X launches video tab](https://business.x.com/en/blog/video-tab-launch), X Business, 2025-01 (via search summary); [X is rolling out a dedicated vertical video feed for US users](https://techcrunch.com/2025/01/20/x-is-rolling-out-a-dedicated-vertical-video-feed-for-us-users), TechCrunch, 2025-01-20 (via search summary); [Bluesky now lets users upload videos that are up to 3 minutes long](https://techcrunch.com/2025/03/10/bluesky-now-lets-users-upload-videos-that-are-up-to-3-minutes-long/), TechCrunch, 2025-03-10 (via search summary); [Bluesky adds 3-minute video uploads](https://www.engadget.com/social-media/bluesky-adds-3-minute-video-uploads-and-inbox-management-features-220317950.html), Engadget, 2025-03 (via search summary); [Bluesky now supports 10-minute videos](https://engadget.com/2244638/bluesky-now-supports-10-minute-videos-larger-file-sizes/), Engadget, undated (via search summary). Accessed 2026-12-20.

### PLT-20: The "seed batch then expand" model is a reasonable mental model, not a published rule
- **What:** YouTube's Shorts lead said distribution tries to find an audience, which can show as a few hundred or thousand views then a drop-off while the system searches; TikTok has a moderation gate before the pool (TT-05) and creators describe "test batches" (TT-08); Instagram's Trial Reels formalise testing on non-followers (IGR-10). Fixed batch sizes (for example "300 views") have no official source.
- **How it works:** Early viewer response informs whether a video is shown more widely.
- **Why it works:** Exploration-exploitation: systems test new items cheaply before spending more impressions.
- **When to use:** Judge a video after it has had time to find its audience; use Trial Reels or similar to test hooks.
- **When NOT to use:** Do not delete and re-upload videos that "stalled" at a round number; duplicates are excluded on TikTok (TT-04) and re-uploading can look unoriginal elsewhere.
- **Example:** n/a.
- **Evidence:** [V] for the platform statements; [O] for batch-size claims (unverified stat) · **Confidence:** Medium
- **Sources:** [YouTube demystifies the Shorts algorithm](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/), TechCrunch, 2023-08-25 (via search summary); [YouTube Shorts algorithm](https://fliki.ai/blog/youtube-shorts-algorithm), Fliki (vendor blog; notes batch sizes lack a YouTube source) (via search summary); [Trial reels](https://creators.instagram.com/blog/instagram-trial-reels), Instagram (via search summary). Accessed 2026-12-20.

### PLT-21: Outside the U.S., short video is a mainstream news habit: strongest in Southeast Asia, Africa and Latin America, weakest in Western Europe
- **What:** Cross-country survey data (news use) and platform-usage compilations, added 2026-12-20:
  - **Reuters Institute Digital News Report 2025** (48 markets, six continents; online survey by YouGov). Across all markets the share consuming social video for news rose from 52% in 2020 to 65% in 2025, and any news video from 67% to 75%. TikTok news use was highest in Thailand (49%), Malaysia (48%) and Kenya (40%); a secondary summary puts TikTok news use at about 17% across the whole sample. Six platforms reach 10% or more of people weekly for news: Facebook, YouTube, Instagram, WhatsApp, X and TikTok. A secondary summary says most news video is watched on third-party platforms (61%) rather than publisher sites (29%). In France one young news creator reached 22% of under-35s, mainly through YouTube and TikTok. In the U.S., social media overtook TV as the top news source for the first time.
  - **Reuters Institute Digital News Report 2026** (published 2026-06-16; almost 100,000 respondents in 48 markets, per coverage). Social and video platforms are now a bigger source of news globally than TV or news websites and apps (press release and coverage). Weekly use of online news video on any platform is above 80% in Thailand, Indonesia, Peru and South Africa and around 50% in Germany, the UK and the Netherlands. Around a third of every age group uses YouTube weekly for news video; in Asia 47% vs 24% in Europe. Almost four in ten 18–24s use TikTok weekly for news video (Instagram 36%) vs 12% of over-55s (Instagram 15%). Indian coverage of the report says 58% of the Indian sample get news from YouTube and 56% via WhatsApp (secondary; check). A fragment of the press release says roughly a quarter of audiences get some content from news-focused creators (check against the report). A Reuters Institute analysis (date unclear in the summary) found 23% of YouTube news-video watchers watch videos over 20 minutes long, vs 12% of Instagram and TikTok news-video watchers.
  - **DataReportal / We Are Social / Meltwater, Digital 2026 Global Overview** (published 2025-10, data to October 2025). Press-release headline: internet users passed 6 billion and social media users became a "supermajority". Similarweb data in the report: YouTube is the most-used app globally, with nearly 50% more active users than fifth-placed TikTok. On average 40.5% of YouTube's ad audience can be reached on connected TV: nearly 85% in the U.S., under 15% in Ghana and Nigeria. DataReportal's TikTok page reports TikTok ad reach up by 346 million (+17.4%) between October 2025 and October 2026 (the reporting period is inconsistent in the summary; verify). A widely repeated "2.21 billion" TikTok reach figure could not be traced to DataReportal (unverified stat).
- **Method caveats (read before using any number):**
  - DNR measures **news** use, not all short-video viewing. It is an online survey, so in markets with lower internet use it describes the online population, likely younger and more urban than the country as a whole [H; check DNR's methodology pages].
  - DataReportal warns that comparing its 2026 report with earlier editions will not give accurate year-on-year trends. Its ad-reach figures count accounts that advertisers can target, which may include duplicate, inauthentic and non-human accounts (brands, pets, places); they are not user counts or monthly active users. Similarweb figures are third-party panel estimates.
- **How it works:** Where people came online through mobile feed apps, short video is a main route to information; where strong broadcasters and news brands remain (the UK, Germany, the Netherlands), it is a supplement [H].
- **Why it matters:** Hook, pacing, references and platform priority should change by country, not only by age (PLT-15). YouTube reaches all ages for news video; TikTok and Instagram skew young. Where much of YouTube's audience is reachable on connected TV (the U.S.), some Shorts may be watched on a big screen [H].
- **When to use:** Planning a non-U.S. or multi-country channel; choosing platform priorities for news, explainer and commentary formats; deciding which markets get a localised version first.
- **When NOT to use:** Do not read DNR news-use figures as total platform use. Do not treat DataReportal ad reach as a count of people, and do not compare its editions year on year. Do not assume an online sample represents a whole country.
- **Example:** A one-minute local-prices explainer series launches Thai- and Indonesian-language versions first on TikTok and YouTube (weekly news-video use above 80% there in DNR 2026), with local currency and shop examples; the German version leads with YouTube and a longer, more heavily sourced cut.
- **Evidence:** [S] for figures read from Reuters Institute pages (large-scale survey with disclosed method; read via search summary); [O] for DNR figures seen only in secondary coverage; [M] for DataReportal (vendor compilation of platform ad tools and third-party panels) · **Confidence:** Medium (via search summaries; online samples; news-specific questions)
- **Sources:** [Overview and key findings of the 2025 Digital News Report](https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2025/overview-and-key-findings-2025-digital-news-report), Reuters Institute, 2025-06 (via search summary); [Digital News Report 2025](https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2025), Reuters Institute (via search summary); [DNR 2025 executive summary](https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2025/dnr-executive-summary), Reuters Institute (via search summary); [News trends 2025](https://pressgazette.co.uk/publishers/news-trends-2025-digital-news-report/), Press Gazette (via search summary); [Ten talking points from the DNR 2025](https://www.journalism.co.uk/ten-talking-points-from-the-reuters-institute-digital-news-report-2025/), Journalism.co.uk (via search summary); [For the first time, social media overtakes TV as Americans' top news source](https://www.niemanlab.org/2025/06/for-the-first-time-social-media-overtakes-tv-as-americans-top-news-source/), Nieman Lab, 2025-06 (via search summary); [DNR 2026 executive summary](https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2026/dnr-executive-summary), Reuters Institute, 2026-06 (via search summary); [Broadcast, streaming and platforms: the changing landscape of news video](https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2026/broadcast-streaming-platforms-changing-landscape-news-video), Reuters Institute, 2026-06 (via search summary); [DNR 2026 full report (PDF)](https://reutersinstitute.politics.ox.ac.uk/sites/default/files/2026-06/DNR%202026%20FINAL_2.pdf), Reuters Institute (not opened); [News sites are the new newspapers](https://www.niemanlab.org/2026/06/news-sites-are-the-new-newspapers-people-are-abandoning-them-for-social-media/), Nieman Lab, 2026-06 (via search summary); [India gets 58% news from YouTube, 56% on WhatsApp](https://www.thenewsminute.com/amp/story/news/india-gets-58-news-from-youtube-56-on-whatsapp-reuters-report-on-news-consumption-habits), The News Minute, 2026-06 (via search summary); [Digital 2026 Global Overview Report](https://datareportal.com/reports/digital-2026-global-overview-report), DataReportal, 2025-10 (via search summary); [Digital 2026 press release](https://www.meltwater.com/en/about/press-releases/digital-2026-internet-users-pass-6-billion-social-media-users-become-supermajority-and-ai-use-tops-1-billion), Meltwater (via search summary); [TikTok users, stats, data and trends](https://datareportal.com/essential-tiktok-stats), DataReportal (via search summary). Accessed 2026-12-20.

---

## 4. What no platform has confirmed (myths and unverified claims)

| Claim | Status | Where checked |
|---|---|---|
| Published weights or formulas ("1 send = 10 likes", "completion counts 40%") | No platform publishes weights | PLT-01, IGR-06 |
| Fixed "test batch" sizes (300 / 1,000 views) | No official source | PLT-20, YTS-03 |
| Posting at a specific hour or N times per day is required | No current official cadence rule found for TikTok, Instagram or Snap; Snap's 25/month is a monetisation rule | TT-26, SNP-07 |
| Longer videos rank better because limits went up | No platform says so | PLT-13 |
| Generic hashtags (#fyp, #viral, #foryou) boost reach | No platform says so | PLT-16 |
| Using a platform's own editor (Edits, CapCut) boosts reach | No platform says so | IGR-20b |
| Trending audio guarantees reach | Not stated by any platform; TikTok diversity rules space out same-sound videos (TT-04) | TT-04 |
| Deleting and re-uploading resets a stalled video | No official support; duplicates excluded on TikTok | PLT-20, TT-04 |
| Follower count is required before you can be recommended | Contradicted by TikTok (TT-03) and Instagram's small-creator update (IGR-11) | PLT-05 |
| "Shadowbans" are invisible | Partly false: Instagram Account Status, Facebook post-level insights and TikTok account status show eligibility | PLT-11 |
| Adding your own watermark or a credit makes a repost original | False on Meta; not enough on YouTube/TikTok | PLT-08 |
| AI labels reduce reach | False per Instagram; missing labels do | PLT-12 |
| Raw view counts are comparable across platforms | False; definitions differ | PLT-07 |

---

## Practical checklist

- Keep one master edit and export a clean, watermark-free file for each platform.
- Fix the first second first: check skip rate (Instagram) or viewed vs swiped away (YouTube) on every video.
- Design each video so a viewer knows exactly who they would send it to, without asking them to.
- Make your contribution the majority of any video that uses third-party material.
- Screen each script against recommendation-eligibility categories (bait, giveaways, health/finance claims, regulated products, misleading claims, unsuitable for minors).
- Disclose realistic AI on every platform at upload.
- Choose length per platform: shortest complete cut for discovery; over one minute only where pay rules require it and attention holds; avoid claimed music on Shorts over one minute.
- Rewrite the hook text, caption and references for each platform's audience age.
- Use 1–5 specific hashtags and put real keywords in speech, on-screen text and captions.
- Compare platforms on reach, watch time, completion and shares per reach, never on raw views.
- Check account-level status tools monthly (Instagram Account Status, Facebook Professional Dashboard, TikTok account status).
- Treat batch sizes, signal weights and posting-time rules as myths until a platform publishes them.
- Re-verify dated rules in the platform files every quarter.

---

## Sources

1. [Facebook Reels AI system (system card)](https://transparency.meta.com/features/explaining-ranking/fb-reels/), Meta Transparency Center, updated 2026-06-19, accessed 2026-12-20 (via search summary).
2. [Instagram Ranking Explained](https://about.instagram.com/blog/announcements/instagram-ranking-explained/), Instagram (Adam Mosseri), 2023-05-31, accessed 2026-12-20 (via search summary).
3. [YouTube demystifies the Shorts algorithm, views and answers other creator questions](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/), TechCrunch, 2023-08-25, accessed 2026-12-20 (via search summary).
4. [Rewarding creativity (Spotlight launch)](https://newsroom.snap.com/rewarding-creativity), Snap Newsroom, 2020-11-23, accessed 2026-12-20 (via search summary).
5. [Instagram adds retention insights for Reels](https://www.socialmediatoday.com/news/instagram-adds-retention-insights-reels/758464/), Social Media Today, 2025, accessed 2026-12-20 (via search summary).
6. [Instagram shares algorithm insights for 2025](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/), Social Media Today, 2025-01, accessed 2026-12-20 (via search summary).
7. [Friend bubbles: enhancing social discovery on Facebook Reels](https://engineering.fb.com/2026/03/18/ml-applications/friend-bubbles-enhancing-social-discovery-on-facebook-reels/), Meta Engineering, 2026-03-18, accessed 2026-12-20 (via search summary).
8. [Introducing a new way to see and control your algorithm](https://about.instagram.com/blog/announcements/reels-algorithm-control), Instagram, 2025-12-10, accessed 2026-12-20 (via search summary).
9. [YouTube is changing how YouTube Shorts views are counted](https://techcrunch.com/2025/03/26/youtube-is-changing-how-youtube-shorts-views-are-counted), TechCrunch, 2025-03-26, accessed 2026-12-20 (via search summary).
10. [YouTube changes Shorts view counts, no change to monetization](https://www.searchenginejournal.com/youtube-changes-shorts-view-counts-no-change-to-monetization/543005/), Search Engine Journal, 2025-03, accessed 2026-12-20 (via search summary).
11. [Instagram updates metrics to focus creators on views](https://socialmediatoday.com/news/instagram-updates-metrics-to-focus-creators-on-views/723645/), Social Media Today, 2024-08, accessed 2026-12-20 (via search summary).
12. [Rewarding original creators on Instagram](https://creators.instagram.com/blog/rewarding-original-creators-on-instagram), Instagram Creators blog, 2024-04, accessed 2026-12-20 (via search summary).
13. [Combating unoriginal content](https://creators.facebook.com/blog/combating-unoriginal-content), Facebook Creators blog, 2025-07, accessed 2026-12-20 (via search summary).
14. [YouTube prepares crackdown on mass-produced and repetitive videos](https://techcrunch.com/2025/07/09/youtube-prepares-crackdown-on-mass-produced-and-repetitive-videos-as-concern-over-ai-slop-grows), TechCrunch, 2025-07-09, accessed 2026-12-20 (via search summary).
15. [YouTube clarifies monetization update on inauthentic, repeated content](https://www.socialmediatoday.com/news/youtube-clarifies-monetization-update-inauthentic-repeated-content/752892/), Social Media Today, 2025-07, accessed 2026-12-20 (via search summary).
16. [Instagram restricts reach of content aggregators in new crackdown](https://techcrunch.com/2026/04/30/instagram-restricts-reach-of-content-aggregators-in-new-crackdown/), TechCrunch, 2026-04-30, accessed 2026-12-20 (via search summary).
17. [Content Guidelines for Recommendation Eligibility](https://snap.com/content-recommendation-guidelines), Snap, 2024-05-13, accessed 2026-12-20 (via search summary).
18. [Instagram will begin making Reels including a TikTok watermark "less discoverable"](https://tubefilter.com/2021/02/10/instagram-reels-with-tiktok-watermark-less-discoverable/), Tubefilter, 2021-02-10, accessed 2026-12-20 (via search summary).
19. [Recommendation Guidelines](https://about.fb.com/news/2020/08/recommendation-guidelines/), Meta Newsroom, 2020-08, accessed 2026-12-20 (via search summary).
20. [Account Status on Instagram](https://help.instagram.com/539126347315373), Instagram Help Centre, accessed 2026-12-20 (via search summary).
21. [Instagram cracks down on undisclosed realistic AI-generated content](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/), TechCrunch, 2026-12-02, accessed 2026-12-20 (via search summary).
22. [Understand three-minute YouTube Shorts](https://support.google.com/youtube/answer/15424877?hl=en), YouTube Help, accessed 2026-12-20 (via search summary).
23. [Tall updates coming to Shorts](https://blog.youtube/news-and-events/tall-updates-coming-to-shorts/), YouTube Official Blog, 2024-10, accessed 2026-12-20 (via search summary).
24. [Instagram swoops in with 3-minute Reels and rectangular profile grids](https://www.engadget.com/social-media/instagram-swoops-in-with-3-minute-reels-and-rectangular-profile-grids-as-the-tiktok-ban-gets-real-201316339.html), Engadget, 2025-01-19, accessed 2026-12-20 (via search summary).
25. [Making it easier to create videos on Facebook](https://about.fb.com/news/2025/06/making-it-easier-create-videos-facebook/), Meta Newsroom, 2025-06-17, accessed 2026-12-20 (via search summary).
26. [More ways to create and personalize with Snaps, Stories, Spotlight and Bitmoji](https://newsroom.snap.com/new-creative-and-personalization-features), Snap Newsroom, 2024-03-28, accessed 2026-12-20 (via search summary).
27. [Snapchat introduces new, unified monetization program for creators](https://newsroom.snap.com/snapchat-new-creator-monetization), Snap Newsroom, 2024-12-16, accessed 2026-12-20 (via search summary).
28. [Monetize more content with Facebook's new streamlined program](https://about.fb.com/news/2024/10/monetize-content-facebook/), Meta Newsroom, 2024-10, accessed 2026-12-20 (via search summary).
29. [Americans' social media use 2025](https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/), Pew Research Center, 2025-11-20, accessed 2026-12-20 (via search summary).
30. [Snapchat Generation report](https://newsroom.snap.com/snapchat-generation-report), Snap Newsroom, 2025-06-11, accessed 2026-12-20 (via search summary).
31. [Instagram implements new limits on hashtag use](https://www.socialmediatoday.com/news/instagram-implements-new-limits-on-hashtag-use/808309/), Social Media Today, 2025-12-18, accessed 2026-12-20 (via search summary).
32. [LinkedIn help: vertical video feed](https://www.linkedin.com/help/linkedin/answer/a6290168), LinkedIn Help, accessed 2026-12-20 (via search summary).
33. [LinkedIn amps up vertical video tools as uploads jump 36%](https://techcrunch.com/2025/02/04/linkedin-amps-up-vertical-video-tools-as-uploads-jump-36), TechCrunch, 2025-02-04, accessed 2026-12-20 (via search summary).
34. [A new era for the everything app: X launches video tab](https://business.x.com/en/blog/video-tab-launch), X Business, 2025-01, accessed 2026-12-20 (via search summary).
35. [X is rolling out a dedicated vertical video feed for US users](https://techcrunch.com/2025/01/20/x-is-rolling-out-a-dedicated-vertical-video-feed-for-us-users), TechCrunch, 2025-01-20, accessed 2026-12-20 (via search summary).
36. [Bluesky now lets users upload videos that are up to 3 minutes long](https://techcrunch.com/2025/03/10/bluesky-now-lets-users-upload-videos-that-are-up-to-3-minutes-long/), TechCrunch, 2025-03-10, accessed 2026-12-20 (via search summary).
37. [Bluesky adds 3-minute video uploads and inbox management features](https://www.engadget.com/social-media/bluesky-adds-3-minute-video-uploads-and-inbox-management-features-220317950.html), Engadget, 2025-03, accessed 2026-12-20 (via search summary).
38. [Bluesky now supports 10-minute videos](https://engadget.com/2244638/bluesky-now-supports-10-minute-videos-larger-file-sizes/), Engadget, undated, accessed 2026-12-20 (via search summary).
39. [YouTube Shorts algorithm](https://fliki.ai/blog/youtube-shorts-algorithm), Fliki (vendor blog), accessed 2026-12-20 (via search summary).
40. [Trial reels: try content with non-followers first](https://creators.instagram.com/blog/instagram-trial-reels), Instagram Creators blog, 2024-12, accessed 2026-12-20 (via search summary).
41. TikTok sources: see the Sources section of [tiktok.md](./tiktok.md) (findings TT-01 to TT-31).
42. YouTube Shorts sources: see the Sources section of [youtube-shorts.md](./youtube-shorts.md) (findings YTS-01 to YTS-31).
43. [Overview and key findings of the 2025 Digital News Report](https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2025/overview-and-key-findings-2025-digital-news-report), Reuters Institute, 2025-06, accessed 2026-12-20 (via search summary).
44. [Digital News Report 2025 (landing page)](https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2025), Reuters Institute, 2025-06, accessed 2026-12-20 (via search summary).
45. [DNR 2025 executive summary](https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2025/dnr-executive-summary), Reuters Institute, 2025-06, accessed 2026-12-20 (via search summary).
46. [News trends 2025: Digital News Report](https://pressgazette.co.uk/publishers/news-trends-2025-digital-news-report/), Press Gazette, 2025-06, accessed 2026-12-20 (via search summary).
47. [Ten talking points from the Reuters Institute Digital News Report 2025](https://www.journalism.co.uk/ten-talking-points-from-the-reuters-institute-digital-news-report-2025/), Journalism.co.uk, 2025-06, accessed 2026-12-20 (via search summary).
48. [For the first time, social media overtakes TV as Americans' top news source](https://www.niemanlab.org/2025/06/for-the-first-time-social-media-overtakes-tv-as-americans-top-news-source/), Nieman Lab, 2025-06, accessed 2026-12-20 (via search summary).
49. [DNR 2026 executive summary](https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2026/dnr-executive-summary), Reuters Institute, 2026-06-16, accessed 2026-12-20 (via search summary).
50. [Broadcast, streaming and platforms: the changing landscape of news video](https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2026/broadcast-streaming-platforms-changing-landscape-news-video), Reuters Institute (DNR 2026 chapter), 2026-06, accessed 2026-12-20 (via search summary).
51. [Digital News Report 2026 (PDF)](https://reutersinstitute.politics.ox.ac.uk/sites/default/files/2026-06/DNR%202026%20FINAL_2.pdf), Reuters Institute, 2026-06 (returned by search; not opened).
52. [News sites are the new newspapers: people are abandoning them for social media](https://www.niemanlab.org/2026/06/news-sites-are-the-new-newspapers-people-are-abandoning-them-for-social-media/), Nieman Lab, 2026-06, accessed 2026-12-20 (via search summary).
53. [India gets 58% news from YouTube, 56% on WhatsApp: Reuters report](https://www.thenewsminute.com/amp/story/news/india-gets-58-news-from-youtube-56-on-whatsapp-reuters-report-on-news-consumption-habits), The News Minute, 2026-06, accessed 2026-12-20 (via search summary).
54. [Digital 2026 Global Overview Report](https://datareportal.com/reports/digital-2026-global-overview-report), DataReportal (with We Are Social and Meltwater), 2025-10, accessed 2026-12-20 (via search summary).
55. [Digital 2026: internet users pass 6 billion, social media users become a "supermajority", and AI use tops 1 billion](https://www.meltwater.com/en/about/press-releases/digital-2026-internet-users-pass-6-billion-social-media-users-become-supermajority-and-ai-use-tops-1-billion), Meltwater press release, 2025-10, accessed 2026-12-20 (via search summary).
56. [TikTok users, stats, data and trends](https://datareportal.com/essential-tiktok-stats), DataReportal, accessed 2026-12-20 (via search summary; reporting period unclear).

---

## Open questions / gaps

- **Primary pages unopened.** Every claim was confirmed via search summaries; direct fetches of platform pages were blocked. Re-verify key rules by opening the primary pages.
- **Specs.** Official pixel resolution, frame rate, caption limits, cover specs and organic safe zones remain unverified for most platforms; the specs table has many n/v cells.
- **Snapchat** has the thinnest official documentation: no current ranking explainer, no originality or AI-label rule found.
- **Facebook system card** needs a full reading to complete the comparison table (likes, shares, hides).
- **Cross-posting** own content: no platform states it is safe or penalised; a controlled test belongs in `experiments/` (identical upload vs adapted variant, same creator, same week).
- **Adapted vs identical uploads** (PLT-17) is a hypothesis; design an experiment.
- **Pinterest** and **Threads** video surfaces were not researched; **X** and **Bluesky** limits may be out of date.
- **Political content** policies differ (Snap: approved partners only); Meta's current political-content defaults were not researched.
- **Non-U.S. audience data** is missing; Pew figures are U.S.-only. *Partly filled 2026-12-20 by PLT-21* (Reuters Institute DNR 2025 and 2026; DataReportal Digital 2026). Still missing: (1) the full DNR 2026 PDF, including country-level TikTok news figures for 2026 and the methodology notes on online samples; (2) non-vendor, country-level data on total (not news) use of TikTok, Shorts, Reels and Spotlight; (3) data for China (Douyin, Kuaishou), which DNR and most Western sources do not cover; (4) DataReportal's current TikTok ad-reach figure with a clear reporting period; (5) whether short-video habits differ by country for entertainment as they do for news.
