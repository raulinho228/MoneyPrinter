# Instagram Reels: Platform Intelligence
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: how Instagram ranks, recommends, measures, restricts and pays for Reels, and how to adapt a short video for it. Official statements are kept apart from creator observations. · Related: [platform-algorithms](./platform-algorithms.md), [facebook-reels](./facebook-reels.md), [tiktok](./tiktok.md), [youtube-shorts](./youtube-shorts.md), [snapchat-spotlight](./snapchat-spotlight.md), [analytics](./analytics.md), [platform adaptation](../frameworks/platform-adaptation.md)

**How to read this file.** Each finding follows the block format in [CONVENTIONS](../CONVENTIONS.md).
"Officially documented" means Instagram, Meta or Adam Mosseri (Head of Instagram) said it.
"Creator observations" means practitioners or vendors report it and Instagram has not confirmed it.

**Research limits for this session (read before relying on details).** The primary pages
(about.instagram.com, creators.instagram.com, help.instagram.com) could not be opened
directly: the session's network policy blocked them. Every official statement below was
confirmed through search-result summaries of those pages or of reputable reporting
(TechCrunch, Engadget, Social Media Today, PetaPixel). Those citations carry "(via search
summary)". Exact wording should be re-checked against the primary page before quoting.

---

## 1. Recommendation system and ranking signals

### Officially documented

### IGR-01: Instagram has no single algorithm; each surface ranks differently
- **What:** Instagram runs separate ranking systems for Feed, Stories, Explore and Reels, because people use each surface for a different purpose.
- **How it works:** Each surface gathers candidate content, scores it with predictions of how likely you are to take certain actions, and orders it. Reels and Explore are mostly recommendations from accounts you do not follow; Feed and Stories lean on accounts you follow.
- **Why it works:** People open Stories to catch up with friends and open Reels to be entertained. One scoring formula would serve both badly.
- **When to use:** When diagnosing reach. A Reel can do well in the Reels tab and poorly in Feed, or the reverse. Look at where views came from before changing the content.
- **When NOT to use:** Do not take tactics from Feed advice (for example, "post when followers are online") and assume they transfer to Reels discovery.
- **Example:** A cooking creator sees most views of a recipe Reel come from the Reels tab (non-followers) while a "behind the scenes" Reel gets most views from followers' Feeds. They judge the first by sends and watch time and the second by likes and comments.
- **Evidence:** [V] (dated 2023-05) · **Confidence:** High
- **Sources:** [Instagram Ranking Explained](https://about.instagram.com/blog/announcements/instagram-ranking-explained), Instagram (Adam Mosseri), 2023-05-31, accessed 2026-12-20 (via search summary). [Shedding More Light on How Instagram Works](https://about.instagram.com/blog/announcements/shedding-more-light-on-how-instagram-works), Instagram, 2021-06, accessed 2026-12-20 (via search summary).

### IGR-02: The four Reels predictions Instagram named in 2023
- **What:** Instagram said the most important predictions for Reels are how likely you are to (1) reshare the Reel, (2) watch it all the way through, (3) like it, and (4) go to the audio page.
- **How it works:** Instagram describes the audio-page tap as a proxy for whether the viewer might be inspired to make a Reel of their own. Inputs include your activity (Reels you liked, saved, reshared, commented on or engaged with recently), information about the Reel (audio, visuals, popularity), information about the person who posted, and your history of interacting with that person.
- **Why it works:** Sharing and completion are strong signs that a viewer valued the video; the audio-page tap feeds Instagram's creation loop.
- **When to use:** As a design checklist: give people a reason to send it, a reason to stay to the end, and, where it fits, a reusable sound or format.
- **When NOT to use:** Do not read the list as fixed weights. Instagram says it adds and removes signals and predictions over time, and the 2023 list predates the 2025 emphasis on watch time, likes and sends (IGR-03).
- **Example:** A 20-second "two-ingredient dessert" Reel ends on the finished dish (completion), uses an original voiceover others can reuse (audio page) and is captioned "send this to the friend who can't cook" only because the video truly suits that friend (reshare).
- **Evidence:** [V] (dated 2023-05) · **Confidence:** High that it was stated; Medium that the same weighting applies in 2026
- **Sources:** [Instagram Ranking Explained](https://about.instagram.com/blog/announcements/instagram-ranking-explained/), Instagram (Adam Mosseri), 2023-05-31, accessed 2026-12-20 (via search summary). [Instagram shares new explainer on how its feed, Reels and Stories algorithms work](https://www.socialmediatoday.com/news/instagram-shares-new-explainer-on-how-its-feed-reels-and-stories-algorithm/651705/), Social Media Today, 2023-05, accessed 2026-12-20 (via search summary).

### IGR-03: Watch time, likes and sends are the top three signals (2025)
- **What:** In an early-2025 video series, Mosseri said the three most important ranking signals are watch time, likes and sends, and told creators to watch average watch time, likes per reach and sends per reach.
- **How it works:** He added a nuance: "Likes are slightly more important for connected content, and sends are slightly more important for unconnected content." Connected content is from accounts you follow; unconnected content is a recommendation. So sends matter more when the goal is reaching new people and growing a following.
- **Why it works:** A like is a cheap signal from someone who already knows you. A DM send to a friend is a costly, social signal that the content is worth a stranger's time.
- **When to use:** Growth phase: optimise for sends and watch time. Community phase: likes and comments from followers matter more.
- **When NOT to use:** Do not chase likes with "like if you agree" calls; that is engagement bait (see IGR-21) and likes are the weaker signal for reaching non-followers.
- **Example:** A finance explainer that clears up one specific confusion ("why your paycheck tax looks wrong in January") is built to be forwarded to a partner or roommate, not just liked.
- **Evidence:** [V] (dated 2025-01) · **Confidence:** High (reported consistently by several outlets; primary video not checked)
- **Sources:** [Instagram shares algorithm insights for 2025](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/), Social Media Today, 2025-01, accessed 2026-12-20 (via search summary). [Instagram algorithm shift: why sends matter more than ever](https://www.searchenginejournal.com/instagram-algorithm-shift-why-sends-matter-more-than-ever/521389/), Search Engine Journal, 2025, accessed 2026-12-20 (via search summary). [Head of Instagram reveals secrets to social media success](https://www.inman.com/2025/03/07/head-of-instagram-reveals-secrets-to-social-media-success/), Inman, 2025-03-07, accessed 2026-12-20 (via search summary).

### IGR-04: "Sends per reach" is the metric Mosseri tells creators to watch
- **What:** Mosseri has repeatedly described sends per reach (of everyone who saw a post, how many sent it to a friend in a DM) as one of the most important ranking signals. In the 2024 metrics update he named Views and Sends per Reach as the two metrics creators should focus on.
- **How it works:** DM sharing has become a primary way people share content on Instagram, so a send is both a satisfaction signal and a distribution channel: the recipient sees the Reel even if the algorithm had not shown it to them.
- **Why it works:** Normalising by reach removes the advantage of a big account; a small account whose Reel is sent by 3% of viewers shows stronger value than a large account at 0.3%.
- **When to use:** As the main quality KPI for Reels aimed at non-followers. Compute it yourself: shares ÷ accounts reached.
- **When NOT to use:** Not every good Reel is "sendable" (for example, a personal update). Do not force a "send this to…" line where it does not fit; viewers notice.
- **Example:** Two versions of a travel tip: "10 things to do in Lisbon" (saved, rarely sent) vs "the one Lisbon tram mistake every tourist makes" (sent to travel companions). Track which gets the higher send rate.
- **Evidence:** [V] (dated 2024–2025) · **Confidence:** High that Instagram says this; exact weight unknown
- **Sources:** [Instagram chief: post share rates are a key driver of reach](https://www.socialmediatoday.com/news/instagram-chief-post-share-rates-key-driver-reach/), Social Media Today, accessed 2026-12-20 (via search summary). [Instagram updates metrics to focus creators on views](https://socialmediatoday.com/news/instagram-updates-metrics-to-focus-creators-on-views/723645/), Social Media Today, 2024-08, accessed 2026-12-20 (via search summary). [Instagram chief shares insights into its algorithms and creator monetization](https://www.socialmediatoday.com/news/instagram-chief-shares-insights-into-its-algorithms-creator-monetization/718540/), Social Media Today, 2024, accessed 2026-12-20 (via search summary).

### IGR-05: Ranking principles beyond engagement: originality, recency, breaking content, larger models (2026)
- **What:** In a 2026 video series Mosseri described four principles that sit on top of engagement: originality, recency, testing public posts with non-followers, and larger AI ranking models. He is reported as writing: "Beyond engagement, we also try to value originality, recency, breaking content, and we now have larger AI models to do better at ranking overall."
- **How it works:** Engagement predictions remain the base. Originality favours the account that made the content over accounts that repost it, and is judged partly from the account's posting history. Recency and "breaking" content favour timely posts.
- **Why it works:** Recommendations that reward reposting push original creators off the platform; timely content keeps the feed feeling current.
- **When to use:** Plan formats that are clearly yours, and react to news in your niche fast.
- **When NOT to use:** Do not read the four principles as four equally weighted signals; commentators who analysed the series warn against that.
- **Example:** A tech reviewer posts a 40-second first-hands-on Reel the day a phone launches (recency, original footage) instead of a week later.
- **Evidence:** [V] (dated 2026-09) · **Confidence:** Medium (reported by secondary outlets that disagree on the exact date, 9 or 24 September; primary video not checked)
- **Sources:** [Mosseri names four Instagram ranking principles for creators](https://www.parasocialmagazine.com/news/mosseri-names-four-instagram-ranking-principles-for-creators/), Parasocial Magazine, 2026-09, accessed 2026-12-20 (via search summary). [How the Instagram algorithm works in 2026: Mosseri's 4 videos](https://www.bazzaal.com/blog/instagram-algorithm-2026-mosseri), Bazzaal (blog), 2026, accessed 2026-12-20 (via search summary).

### Creator observations (not confirmed by Instagram)

### IGR-06: "A send is worth N likes" and other precise multipliers are unverified
- **What:** Blogs often state fixed ratios (for example, one send equals several likes). Instagram has not published weights for any signal.
- **How it works:** These numbers usually come from one account's correlation analysis or are invented for marketing.
- **Why it matters:** A false precision leads creators to over-engineer share prompts and ignore watch time.
- **When to use:** Never as a planning number.
- **When NOT to use:** n/a.
- **Example:** Treat "sends matter more for non-follower reach" (IGR-03) as the usable rule, not "1 send = 10 likes".
- **Evidence:** [O] (unverified stat) · **Confidence:** High that no official weights exist
- **Sources:** [How the Instagram algorithm works](https://www.ghacks.net/2023/06/01/offcial-current-instagram-algorithm/), gHacks, 2023-06-01, accessed 2026-12-20 (via search summary; summary notes no published weights).

---

## 2. Satisfaction, watch time, completion, rewatches, shares, likes, comments

### IGR-07: Completion and rewatches are counted, but the "views" number now includes repeats
- **What:** In August 2024 Instagram announced that "Views" would become the primary metric across Reels, photos, carousels and Stories, replacing Plays for Reels. Repeat views are counted, as plays and replays were for Reels.
- **How it works:** A view is counted each time the content is seen, so a looping Reel that people rewatch accumulates more views than unique viewers. "Accounts reached" is still available in Insights.
- **Why it matters:** Views overstate audience size; reach (unique accounts) and watch time are better for judging how many people you actually reached and how long they stayed.
- **When to use:** Compare views to reach to estimate rewatch behaviour. A views-to-reach ratio well above 1 suggests loops or rewatches.
- **When NOT to use:** Do not compare Instagram "views" directly with older "plays" or with another platform's view count without checking definitions.
- **Example:** A 7-second satisfying-loop Reel with 50,000 views and 20,000 accounts reached is being rewatched about 2.5 times per viewer on average.
- **Evidence:** [V] (dated 2024-08) · **Confidence:** High
- **Sources:** [Instagram updates metrics to focus creators on views](https://socialmediatoday.com/news/instagram-updates-metrics-to-focus-creators-on-views/723645/), Social Media Today, 2024-08, accessed 2026-12-20 (via search summary). [Instagram makes 'views' the primary metric](https://petapixel.com/2024/08/08/reels-stories-carousels-likes-followers-instagram-will-now-focus-on-views-in-metrics-for-photos), PetaPixel, 2024-08-08, accessed 2026-12-20 (via search summary). [Instagram views primary metric](https://www.androidheadlines.com/2024/08/instagram-views-primary-metric.html), Android Headlines, 2024-08, accessed 2026-12-20 (via search summary).

### IGR-08: Skip rate measures the first 3 seconds; the retention chart shows where people leave
- **What:** In 2025 Instagram added a Retention chart to Reels Insights and replaced the "view rate" metric with "skip rate". Instagram's wording: "With the addition of Retention, we're also replacing the view rate metric with skip rate in the coming weeks."
- **How it works:** Skip rate is the share of views in which the viewer swipes away within the first 3 seconds. The retention chart plots the share of views still watching at each moment of the Reel. Skip rate appears only for Reels. Meta's developer blog listed Reels skip rate among Instagram API metrics in December 2025.
- **Why it works:** The first seconds decide whether a recommendation turns into watch time. A high skip rate tells you the opening did not earn attention from the people it was shown to.
- **When to use:** Diagnose the hook first (skip rate), then the middle (drops on the retention curve), then the ending (completion). See [analytics](./analytics.md).
- **When NOT to use:** A skip is not always a failure; some videos are not for everyone and the system is still learning who to show them to. Do not rewrite a niche video because general viewers skip it.
- **Example:** A Reel with 55% skip rate opens on a slow logo. The re-cut opens on the result ("this $4 tool fixed my door"), and skip rate falls; the retention dip at 0:12 shows a second slow patch to trim.
- **Evidence:** [V] (dated 2025) · **Confidence:** High for the definition; Medium for the exact rollout date (secondary sources give August–November 2025)
- **Sources:** [Instagram adds retention insights for Reels](https://www.socialmediatoday.com/news/instagram-adds-retention-insights-reels/758464/), Social Media Today, 2025, accessed 2026-12-20 (via search summary). [Instagram API updates](https://developers.facebook.com/blog/post/2025/12/03/instragram-api-updates/), Meta for Developers, 2025-12-03, accessed 2026-12-20 (via search summary). [Instagram adds Retention chart & Skip Rate](https://www.socialsamosa.com/news-2/instagram-retention-chart-skip-rate-new-performance-metrics-reels-9730992), Social Samosa, 2025, accessed 2026-12-20 (via search summary).

### IGR-09: Comments, saves and likes feed ranking but are not the headline signals for Reels
- **What:** Instagram lists likes, saves, reshares and comments among the activity signals it uses. For Explore it named likes, saves and shares as the key predicted actions. For Reels the headline predictions are reshare, completion, like and audio-page visit (IGR-02), and in 2025 watch time, likes and sends (IGR-03).
- **How it works:** Your history of interactions with an account and with similar content shapes predictions for you.
- **Why it matters:** Saves suit reference content (recipes, tutorials) and help Explore; comments signal conversation, but comment-bait is penalised (IGR-21).
- **When to use:** Reference-type Reels: design for saves (lists, steps, settings shown on screen). Discussion Reels: ask a real question you will answer.
- **When NOT to use:** Do not prompt "comment YES for the link" style bait for ranking alone.
- **Example:** A camera-settings Reel shows the exact settings card on screen for 2 seconds at the end so viewers save it.
- **Evidence:** [V] (dated 2023-05) · **Confidence:** Medium
- **Sources:** [Instagram Ranking Explained](https://about.instagram.com/blog/announcements/instagram-ranking-explained/), Instagram, 2023-05-31, accessed 2026-12-20 (via search summary).

---

## 3. Follower conversion and reaching non-followers

### IGR-10: Trial Reels test content on non-followers first
- **What:** Announced 2024-12-10, Trial Reels lets professional accounts post a Reel that is shown to non-followers first and does not appear on the profile grid or Reels tab.
- **How it works:** Toggle "Trial" when posting. After 24 hours you see views, likes, comments and shares. You can then archive it or share it to your profile. An automatic option shares it to followers if Instagram judges it is performing well on views within the first 72 hours. It had been in testing since May 2024; reporting in 2026 says Trial Reels can also be scheduled (not confirmed from an official source in this session).
- **Why it works:** It separates the "will strangers watch this?" test from the risk of annoying your existing audience with an experimental format.
- **When to use:** New formats, new hooks, new niches, A/B testing two openings of the same idea.
- **When NOT to use:** Content that depends on followers' context (series episodes, community updates). Followers can still see a trial Reel if a non-follower sends it to them, so do not use it for anything you would not post publicly.
- **Example:** Post two trial versions of the same tip, one opening on the result and one opening on a question; promote the winner to your profile after 24–72 hours.
- **Evidence:** [V] (dated 2024-12) · **Confidence:** High
- **Sources:** [Test content with non-followers using Trial Reels](https://about.fb.com/news/2024/12/trial-reels-try-content-non-followers-first-see-what-perfo/), Meta Newsroom, 2024-12-10, accessed 2026-12-20 (via search summary). [Trial reels](https://creators.instagram.com/blog/instagram-trial-reels), Instagram Creators blog, 2024-12, accessed 2026-12-20 (via search summary). [Instagram rolls out trial Reels that aren't shown to a creator's followers](https://techcrunch.com/2024/12/10/instagram-rolls-out-trial-reels-that-arent-shown-to-a-creators-followers), TechCrunch, 2024-12-10, accessed 2026-12-20 (via search summary).

### IGR-11: Instagram adjusted ranking in 2024 to surface more smaller, original creators
- **What:** In April 2024 Instagram said it was updating ranking so that smaller creators get a fairer chance in recommendations, alongside the originality changes (IGR-13).
- **How it works:** Reported coverage describes recommendation surfaces giving original and emerging creators more opportunity rather than defaulting to the largest accounts.
- **Why it works:** A recommendation system that only rewards existing reach stops new supply from appearing.
- **When to use:** Small accounts should post for non-follower discovery from day one (Reels, Trial Reels) rather than waiting to "build followers first".
- **When NOT to use:** This is not a promise of reach for any individual post.
- **Example:** A new account posts consistently original Reels in one niche; follower count is not a gate to being recommended.
- **Evidence:** [V] (dated 2024-04) · **Confidence:** Medium (details of the change were reported, not seen in primary text)
- **Sources:** [Instagram is updating its ranking systems to surface more content from smaller, original creators](https://techcrunch.com/2024/04/30/instagram-is-updating-its-ranking-systems-to-surface-more-content-from-smaller-original-creators), TechCrunch, 2024-04-30, accessed 2026-12-20 (via search summary). [Instagram updates feed algorithm to prioritize original and emerging creators](https://www.socialmediatoday.com/news/instagram-updates-feed-algorithm-to-prioritize-original-and-emerging-creato/714777/), Social Media Today, 2024-04, accessed 2026-12-20 (via search summary).

### IGR-12: Viewers can now edit the topics that drive their Reels ("Your Algorithm")
- **What:** On 2025-12-10 Instagram launched a "Your Algorithm" control that shows a viewer the topics Instagram thinks they like and lets them add or remove topics, including typing a topic that is not listed. It started in the US in English, then reached all English-speaking users; Instagram's blog says it was later extended so that topic changes update Feed, Reels and Explore together (reported as June 2026).
- **How it works:** Topics are an explicit input layered over behavioural signals. Removing a topic should reduce recommendations of content Instagram classifies under it.
- **Why it matters for creators:** Being clearly classifiable into a topic matters more when viewers choose topics. Mixed-topic accounts may be harder to match.
- **When to use:** Keep each Reel's subject obvious from the first seconds, the on-screen text and the caption.
- **When NOT to use:** Do not stuff unrelated topic keywords into captions to appear in more topics; it confuses classification.
- **Example:** A home-workout account keeps "home workout" visible in on-screen text and captions instead of mixing in unrelated lifestyle vlogs.
- **Evidence:** [V] (dated 2025-12; expansion 2026-06) · **Confidence:** High for the feature; [H] for the creator implication
- **Sources:** [Introducing a new way to see and control your algorithm](https://about.instagram.com/blog/announcements/reels-algorithm-control), Instagram, 2025-12-10 (page reported as updated 2026-06-10), accessed 2026-12-20 (via search summary). [Instagram's new 'Your Algorithm' tool](https://techcrunch.com/2025/12/10/instagrams-new-your-algorithm-tool-gives-you-more-control-over-the-reels-you-see), TechCrunch, 2025-12-10, accessed 2026-12-20 (via search summary). [Instagram rolls out algorithm control option to all English-speaking users](https://socialmediatoday.com/news/instagram-rolls-out-algorithm-control-option-to-all-english-speaking-users/809524/), Social Media Today, 2025-12, accessed 2026-12-20 (via search summary). [Instagram 'Your Algorithm' expands to main feed](https://searchengineland.com/instagram-your-algorithm-expands-main-feed-479922), Search Engine Land, 2026, accessed 2026-12-20 (via search summary).

---

## 4. Originality, reposts and watermarks

### IGR-13: Originals replace copies in recommendations; aggregators lose eligibility (2024)
- **What:** In April 2024 Instagram said that when it finds a copy of original content, it will replace the copy with the original in recommendations, add a label on the copy linking to the original creator, and make accounts that mostly repost others' content (aggregators) ineligible for recommendations. Creators are notified when their content is substituted.
- **How it works:** Reported coverage adds that replacement applies when the original is relatively new and the match is confident. Ineligible accounts can regain eligibility once their recent posts are original for 30 days (see IGR-14).
- **Why it works:** Mosseri said as early as 2022 that as Instagram leans into recommendations it must not overvalue aggregators, because that is bad for creators.
- **When to use:** Always post your own footage, voice and editing as the core of the Reel.
- **When NOT to use:** Do not run "theme pages" built on downloaded clips and expect recommendation reach.
- **Example:** Instead of reposting a viral cooking clip, a creator films their own attempt and narrates what went wrong.
- **Evidence:** [V] (dated 2024-04) · **Confidence:** High
- **Sources:** [Rewarding original creators on Instagram](https://creators.instagram.com/blog/rewarding-original-creators-on-instagram), Instagram Creators blog, 2024-04, accessed 2026-12-20 (via search summary). [Instagram's algorithm overhaul will reward 'original content' and penalize aggregators](https://www.engadget.com/instagrams-algorithm-overhaul-will-reward-original-content-and-penalize-aggregators-130018977.html), Engadget, 2024-04-30, accessed 2026-12-20 (via search summary).

### IGR-14: Originality rules extended to photos and carousels; 30-day rolling recovery (2026)
- **What:** On 2026-04-30 Instagram extended the originality rules from Reels to photos and carousels. Accounts that mostly post unoriginal content in any format are excluded from recommendation surfaces. Instagram said 75% of U.S. recommendations now come from original posts.
- **How it works:** Eligibility returns once most of an account's recent posts count as original over a rolling 30-day window. Content from accounts you follow is not affected. Publishers with licensing agreements or explicit permission are not covered by the policy.
- **Why it matters:** Unoriginal posting in any format can now remove a whole account from recommendations, which also removes Reels reach.
- **When to use:** Audit the last 30 days of all posts, not just Reels, if recommendation reach collapses. Check Account Status (IGR-20).
- **When NOT to use:** Do not assume a licensing deal is visible to Instagram's systems; keep proof and use official collaboration tools.
- **Example:** A meme account that switches to original commentary on memes (own voice, new context) and stops raw reposts for 30 days to regain eligibility.
- **Evidence:** [V] (dated 2026-04) · **Confidence:** High (75% figure is Instagram's own, reported; method not disclosed)
- **Sources:** [Instagram restricts reach of content aggregators in new crackdown](https://techcrunch.com/2026/04/30/instagram-restricts-reach-of-content-aggregators-in-new-crackdown/), TechCrunch, 2026-04-30, accessed 2026-12-20 (via search summary). [New Instagram policies target reposted content](https://petapixel.com/2026/04/30/new-instagram-policies-target-reposted-content/), PetaPixel, 2026-04-30, accessed 2026-12-20 (via search summary). [Instagram expands originality reach penalties](https://www.socialmediatoday.com/news/instagram-expands-originality-reach-penalties/819016/), Social Media Today, 2026-04, accessed 2026-12-20 (via search summary). [Instagram removes recommendations for repost content aggregators](https://tubefilter.com/2026/04/30/instagram-removes-algorithm-recommendations-repost-content-aggregator), Tubefilter, 2026-04-30, accessed 2026-12-20 (via search summary).

### IGR-15: What Instagram counts as "original": meaningful enhancement, not borders or credits
- **What:** Instagram's Original Content Guidelines say third-party material can count as original if you meaningfully enhance it. Examples given: overlaid text that goes beyond describing what is visible; narration, a storyline or graphics that re-contextualise or add information. Not enough: adding a border, overlaying a watermark, or crediting the original creator in the caption.
- **How it works:** A practical test reported from the guidance: if removing your contribution leaves the content largely unchanged, it may not meet the standard. Instagram admits it tries to separate enhancement from re-uploads but "may not always get it right", and says the rules are especially complex for meme, fan and commentary accounts. The guidelines are separate from intellectual-property rules: a post can pass originality and still infringe copyright.
- **Why it works:** The test rewards added value (explanation, perspective, story), which is also what makes reaction and commentary content worth watching.
- **When to use:** Commentary, reaction, education about others' clips: make your contribution the majority of the experience.
- **When NOT to use:** Do not rely on "credit in caption" or "no copyright intended" as protection; neither counts.
- **Example:** A sports-analysis creator freezes a 4-second clip, draws the defensive shape and explains the mistake for 25 seconds; the clip is evidence, not the content.
- **Evidence:** [V] · **Confidence:** High
- **Sources:** [Original content guidelines](https://creators.instagram.com/original-content-guidelines/), Instagram Creators, accessed 2026-12-20 (via search summary). [Instagram algorithm update discourages reposted content](https://www.mediapost.com/publications/article/414773/instagram-algorithm-update-deprioritizes-unorigina.html), MediaPost, 2026-04, accessed 2026-12-20 (via search summary).

### IGR-16: Other apps' watermarks reduce Reels discovery; your own logo is fine
- **What:** In February 2021 Instagram said it would make Reels with other apps' logos or watermarks (for example, TikTok's) less discoverable in places like the Reels tab, because visibly recycled content makes Reels less satisfying. Mosseri later clarified that a creator's own logo does not hurt reach.
- **How it works:** Watermarked Reels still reach followers but are less likely to be recommended.
- **Why it works:** Recommendations are meant to feel native; a competitor's watermark signals recycling.
- **When to use:** Export a clean master (no platform watermark) and upload that to each platform.
- **When NOT to use:** Do not crop or blur a watermark off a downloaded file; it still looks recycled and is usually lower quality. Re-export from the edit project.
- **Example:** Keep the project file in your editor; export once for TikTok and once, clean, for Reels.
- **Evidence:** [V] (dated 2021-02; reaffirmed in later Mosseri answers) · **Confidence:** High
- **Sources:** [Instagram will begin making Reels including a TikTok watermark "less discoverable"](https://tubefilter.com/2021/02/10/instagram-reels-with-tiktok-watermark-less-discoverable/), Tubefilter, 2021-02-10, accessed 2026-12-20 (via search summary). [Instagram clarifies including your own logo on a Reel is OK](https://www.socialmediatoday.com/news/instagram-clarifies-including-your-own-logo-on-a-reel-is-ok/730852/), Social Media Today, 2024, accessed 2026-12-20 (via search summary).

### IGR-17: Reported 2026 tools against stolen content and new formats (unconfirmed)
- **What:** Trade trackers report that in November 2026 Instagram added a tool that finds copies of your Reels, including AI-edited copies, and lets you block them or add credit; and that Instagram is testing "Early Access" Reels (followers-only for the first 24 hours, from January 2026), "Series" (grouped Reels with a Watch Next button) and "Features" (videos up to 90 minutes, select creators in Brazil and the US).
- **How it works:** Not confirmed from an official source in this session.
- **Why it matters:** If confirmed, these change how originals are protected and how longer content sits next to Reels.
- **When to use:** Check the Instagram Creators blog before planning around any of them.
- **When NOT to use:** Do not cite these as fact.
- **Example:** n/a until confirmed.
- **Evidence:** [O] (reported by blog trackers) · **Confidence:** Low
- **Sources:** [Instagram updates & news 2026](https://metricool.com/instagram-news/), Metricool (vendor blog), 2026, accessed 2026-12-20 (via search summary). [New Instagram features 2026](https://geekout.mattnavarra.com/instagram-updates), Geekout newsletter (Matt Navarra), 2026, accessed 2026-12-20 (via search summary).

---

## 5. Video quality and format

### IGR-18: Low-resolution, watermarked, muted, bordered or mostly-text Reels are down-ranked
- **What:** Instagram has said it tries to avoid recommending Reels that are low-resolution or watermarked, and that muted Reels, Reels with borders, and Reels that are mostly text get less distribution.
- **How it works:** These are treated as signs of low effort or recycled content and of a poor viewing experience.
- **Why it works:** Recommended content has to hold a stranger's attention with sound on and full-screen video.
- **When to use:** Upload the highest-quality vertical master; use sound (voice, music or ambient); fill the 9:16 frame.
- **When NOT to use:** Mostly-text "quote card" Reels and letterboxed landscape clips are poor choices for discovery even if they suit followers.
- **Example:** A landscape podcast clip is reframed to 9:16 around the speaker with captions in the safe area, rather than placed in the middle with black bars.
- **Evidence:** [V] (dated 2021–2023) · **Confidence:** Medium (original wording not checked; reported consistently in summaries of Instagram's explainers)
- **Sources:** [Shedding More Light on How Instagram Works](https://about.instagram.com/blog/announcements/shedding-more-light-on-how-instagram-works), Instagram, 2021-06, accessed 2026-12-20 (via search summary). [How the Instagram algorithm works: Instagram's official ranking explanation](https://www.ghacks.net/2023/06/01/offcial-current-instagram-algorithm/), gHacks, 2023-06-01, accessed 2026-12-20 (via search summary).

### IGR-19: Reels can be up to 3 minutes (since January 2025); the profile grid is now rectangular
- **What:** Mosseri announced on 2025-01-19/20: "Starting today, you can upload Reels to Instagram that are up to three minutes long," raising the limit from 90 seconds, because "this is just too short for those who want to share longer stories." At the same time the profile grid changed from square to a rectangular (vertical) layout so vertical posts are not "aggressively cropped". Creators can adjust each grid preview.
- **How it works:** Longer Reels are allowed; nothing official says they are ranked better. Watch time and completion still apply (IGR-03).
- **Why it matters:** Length is a creative choice, not a ranking lever. The vertical grid means your Reel cover is shown at a vertical crop on the profile.
- **When to use:** Stories, tutorials and explainers that truly need 90–180 seconds.
- **When NOT to use:** Do not pad a 30-second idea to 3 minutes; completion and retention will fall.
- **Example:** A woodworking build condensed to 2:30 with chapters marked by on-screen text, versus a 25-second "final reveal" cut for discovery.
- **Evidence:** [V] (dated 2025-01) · **Confidence:** High. Some 2026 trackers report a longer limit (up to 20 minutes); not confirmed from an official source in this session.
- **Sources:** [Instagram swoops in with 3-minute Reels and rectangular profile grids](https://www.engadget.com/social-media/instagram-swoops-in-with-3-minute-reels-and-rectangular-profile-grids-as-the-tiktok-ban-gets-real-201316339.html), Engadget, 2025-01-19, accessed 2026-12-20 (via search summary). [Instagram now lets users upload 3-minute Reels](https://www.businesstoday.in/technology/news/story/instagram-now-lets-users-upload-3-minute-reels-new-grid-layout-coming-soon-461527-2025-01-21), Business Today, 2025-01-21, accessed 2026-12-20 (via search summary).

### IGR-20b: Edits app: Instagram's own editor publishes in "enhanced quality"
- **What:** Instagram launched Edits, a free mobile video editor, on 2025-04-22 (iOS and Android). It offers a frame-accurate timeline, green screen, transitions, auto captions, AI image-to-video animation, licensed and trending audio, in-app analytics, capture up to 10 minutes, watermark-free export, and publishing to Instagram in "enhanced quality".
- **How it works:** Exports carry no third-party watermark (avoids IGR-16) and publish directly to Instagram.
- **Why it matters:** The cleanest path to a high-quality, watermark-free Reel with licensed audio.
- **When to use:** Creators who edit on phone, especially those moving from CapCut.
- **When NOT to use:** Nothing official says using Edits boosts ranking. Professional desktop workflows do not need to switch.
- **Example:** Film in Edits' camera, auto-caption, check captions for errors, then publish.
- **Evidence:** [V] (dated 2025-04) · **Confidence:** High for features; [H] that it improves reach
- **Sources:** [Introducing Edits](https://creators.instagram.com/blog/edits-video-creation-app), Instagram Creators blog, 2025-04, accessed 2026-12-20 (via search summary). [Introducing Edits: a streamlined video creation app](https://about.fb.com/news/2025/04/introducing-edits-streamlined-video-creation-app/amp/), Meta Newsroom, 2025-04 (updated 2025-12-17), accessed 2026-12-20 (via search summary). [Instagram's CapCut competitor, Edits, is now available](https://petapixel.com/2025/04/22/instagrams-capcut-competitor-edits-is-now-available/), PetaPixel, 2025-04-22, accessed 2026-12-20 (via search summary).

---

## 6. Search discovery, hashtags and categorisation

### IGR-21: Hashtags capped at five per post and Reel (announced December 2025)
- **What:** On 2025-12-18 Instagram said it would "gradually update the number of hashtags that you can include in a caption for a reel or post to five", down from 30. Instagram tested a three-hashtag limit earlier in late 2025.
- **How it works:** Rollout was gradual, so some accounts got the cap later. Reports disagree on whether hashtags in comments count; Meta's developer reference reportedly still listed 30 for a time, so scheduling tools may not enforce five.
- **Why it works:** Mass hashtags were used as spam and add little classification value now that Instagram reads the video, audio and caption text.
- **When to use:** Use up to 3–5 specific, relevant hashtags; put the descriptive keywords in natural caption text and on-screen text.
- **When NOT to use:** Do not paste 30-tag blocks into the first comment to dodge the limit.
- **Example:** "#sourdough #breadbaking #homebaker" plus a caption sentence "Sourdough starter not rising? Check the water temperature first."
- **Evidence:** [V] (dated 2025-12) (contested: one 2026 source still cites a 30 limit from an older help page) · **Confidence:** Medium-High
- **Sources:** [Instagram implements new limits on hashtag use](https://www.socialmediatoday.com/news/instagram-implements-new-limits-on-hashtag-use/808309/), Social Media Today, 2025-12-18, accessed 2026-12-20 (via search summary). [Instagram limits hashtag usage to just 5 per reel and post](https://www.businesstoday.in/technology/news/story/no-more-hashtag-stuffing-instagram-limits-hashtag-usage-to-just-5-per-reel-and-post-507444-2025-12-19), Business Today, 2025-12-19, accessed 2026-12-20 (via search summary). [How many hashtags should you use on Instagram in 2026](https://circleboom.com/blog/how-many-hashtags-should-you-use-on-instagram-in-2026/), Circleboom (vendor blog), 2026, accessed 2026-12-20 (via search summary; the dissenting source).

### IGR-22: Classification comes from the content itself; make the topic obvious
- **What:** Instagram uses information about the Reel itself (audio, visuals, popularity) in ranking, and since December 2025 lets viewers pick topics (IGR-12).
- **How it works:** Topic understanding is derived from what is in and around the video. Instagram has not published how topics are assigned.
- **Why it matters:** Clear on-screen text, spoken keywords and a descriptive caption help both search and topic matching.
- **When to use:** Say the subject in the first sentence; show it in on-screen text; repeat key nouns in the caption.
- **When NOT to use:** Do not rely on hashtags alone (now capped at five).
- **Example:** Spoken: "Here's how to repot a monstera without killing it." Caption: "Repotting a monstera: soil mix, pot size, aftercare."
- **Evidence:** [V] for the inputs; [H] for how much text and speech are used · **Confidence:** Medium
- **Sources:** [Instagram Ranking Explained](https://about.instagram.com/blog/announcements/instagram-ranking-explained/), Instagram, 2023-05-31, accessed 2026-12-20 (via search summary). [Introducing a new way to see and control your algorithm](https://about.instagram.com/blog/announcements/reels-algorithm-control), Instagram, 2025-12-10, accessed 2026-12-20 (via search summary).

---

## 7. Restrictions, recommendation eligibility and Account Status

### IGR-23: Recommendations Guidelines are stricter than Community Guidelines
- **What:** Instagram says its Recommendations Guidelines hold a higher standard than its Community Guidelines, because recommended content comes from accounts the viewer has not chosen to follow. Content can be allowed on Instagram but not recommended.
- **How it works:** Help-centre categories reported in search results include: content about self-harm, suicide and eating disorders (allowed when discussing one's own struggles, but not recommended); sensitive or low-quality health or finance content (example given: content that promotes a contest or giveaway); content associated with low-quality publishing (example: unoriginal content largely repurposed from another source without adding material value); content promoting certain regulated products (tobacco, vaping, adult products and services, pharmaceutical drugs); and false or misleading content (claims found false by independent fact-checkers or certain expert organisations). Only public accounts are recommended; private accounts are not.
- **Why it matters:** A creator can follow every community rule and still get no non-follower reach.
- **When to use:** Before publishing in health, finance, giveaways or regulated-product niches, check the guidelines.
- **When NOT to use:** Do not expect discovery for giveaways ("follow, like and tag 3 friends to win").
- **Example:** A supplement brand's educational Reel cites sources and avoids cure claims; a giveaway Reel is posted for followers only, with no expectation of recommendation.
- **Evidence:** [V] · **Confidence:** Medium-High (category list assembled from search excerpts of the help page; full current list not seen)
- **Sources:** [Recommendations Guidelines (help centre)](https://help.instagram.com/313829416281232), Instagram Help Centre, accessed 2026-12-20 (via search summary). [Recommendation Guidelines](https://about.fb.com/news/2020/08/recommendation-guidelines/), Meta Newsroom, 2020-08, accessed 2026-12-20 (via search summary). [What creators need to know about Instagram recommendations](https://creators.instagram.com/blog/instagram-recommendations-eligibility-tips-creators), Instagram Creators blog, accessed 2026-12-20 (via search summary).

### IGR-24: Account Status shows whether your content can be recommended
- **What:** Professional accounts can see in Account Status (Settings → Account → Account Status) whether their content may be eligible for recommendation to non-followers. Launched December 2022.
- **How it works:** If not eligible, none of the account's content is recommended, but posts still reach followers. Account Status shows a sample of the content or profile elements (profile photo, bio) that go against the Recommendations Guidelines. You can edit or remove the content or request a review. Eligible does not guarantee recommendation.
- **Why it matters:** It is the only official answer to "am I shadowbanned?" for recommendations.
- **When to use:** Whenever non-follower reach drops sharply; after any warning; monthly as hygiene.
- **When NOT to use:** Do not assume an eligible status means content quality is fine; it only means you are not excluded.
- **Example:** A creator sees one flagged giveaway post in Account Status, deletes it and requests review.
- **Evidence:** [V] (dated 2022-12) · **Confidence:** High
- **Sources:** [Account Status on Instagram](https://help.instagram.com/539126347315373), Instagram Help Centre, accessed 2026-12-20 (via search summary). [Instagram's new transparency tools will tell you if your content is ineligible to be recommended](https://techcrunch.com/2022/12/07/instagrams-new-transparency-tools-will-tell-you-if-your-content-is-ineligible-to-be-recommended/), TechCrunch, 2022-12-07, accessed 2026-12-20 (via search summary). [Instagram is telling creators when and why their posts are 'shadowbanned'](https://www.engadget.com/instagram-account-status-recommendations-shadowbans-180937137.html), Engadget, 2022-12, accessed 2026-12-20 (via search summary).

### IGR-25: Engagement bait is a recommendation problem, not a growth hack
- **What:** Meta's recommendation guidelines list content users broadly dislike (clickbait, engagement bait, giveaways) as low-quality for recommendations; Instagram's help-centre list includes contests and giveaways.
- **How it works:** Prompts that exist only to inflate interactions ("comment 1 if…", "tag 5 friends") are treated as low-quality signals.
- **Why it matters:** Bait can cost recommendation eligibility, and the likes it brings are the weaker signal for discovery (IGR-03).
- **When to use:** Ask for comments only when you will use the answers (a poll for the next video, a genuine question).
- **When NOT to use:** "Like for part 2", "comment YES".
- **Example:** "Which city should I test next: Porto or Seville?" (you then make the video) instead of "comment 🔥 if you agree".
- **Evidence:** [V] (Facebook-side guideline, applied across Meta) · **Confidence:** Medium
- **Sources:** [Facebook provides an overview of content that it looks to exclude from its recommendations](https://www.socialmediatoday.com/news/facebook-provides-an-overview-of-content-that-it-looks-to-exclude-from-its/584442), Social Media Today, 2020, accessed 2026-12-20 (via search summary). [Recommendations Guidelines (help centre)](https://help.instagram.com/313829416281232), Instagram Help Centre, accessed 2026-12-20 (via search summary).

---

## 8. AI-content labelling

### IGR-26: Realistic AI content must be labelled; unlabelled realistic AI loses recommendation eligibility (December 2026)
- **What:** Meta may require an AI label when content has photorealistic video or realistic-sounding audio that was digitally created or altered. On 2026-12-02 Instagram said unlabelled realistic AI content (now including photos, as well as video and audio) is ineligible for recommendations until labelled, and profiles that repeatedly post it can lose recommendation eligibility for the whole account.
- **How it works:** The test is whether content could reasonably be mistaken for a real photo, video or audio recording. When detection flags likely undisclosed AI, Instagram first notifies the creator; the creator can add the label or request review; a mistaken flag returns the post to recommendations without a label. Instagram has begun warning creators before publishing when it detects AI signals. Obviously stylised art, cartoons and minor AI-assisted edits are exempt. Instagram says the labels themselves are informational and do not affect distribution; the penalty is for missing a required label. Restricted posts still reach followers.
- **History:** "Made with AI" (May 2024) became "AI info" (July 2024) after photographers complained real photos were mislabelled; in September 2024 the label for AI-edited (not fully generated) content moved into the post menu.
- **Why it works:** Viewers need to know when realistic footage is synthetic; Meta also admits detection makes mistakes and misses some content, so self-disclosure is required.
- **When to use:** Label any realistic AI voice clone, AI-generated person, AI b-roll that looks like real footage, or realistic AI images.
- **When NOT to use:** No label needed for colour correction, noise reduction or clearly cartoon-style animation (check the current help page for edge cases).
- **Example:** A history explainer using AI-generated "photorealistic" street scenes of 1920s Paris toggles the AI label; a cartoon map animation does not need it.
- **Evidence:** [V] (dated 2026-12) · **Confidence:** High
- **Sources:** [Instagram cracks down on undisclosed realistic AI-generated content](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/), TechCrunch, 2026-12-02, accessed 2026-12-20 (via search summary). [Instagram bans 'unlabeled realistic AI content' from recommendations](https://variety.com/2026/digital/news/instagram-bans-unlabeled-realistic-ai-recommendations-1236963227/), Variety, 2026-12, accessed 2026-12-20 (via search summary). [AI labels help page](https://help.instagram.com/761121959519495), Instagram Help Centre, accessed 2026-12-20 (via search summary). [Meta is making its 'AI info' label less visible on content edited by AI tools](https://techcrunch.com/2024/09/12/meta-is-making-its-ai-info-label-less-visible-on-content-edited-or-modified-by-ai-tools), TechCrunch, 2024-09-12, accessed 2026-12-20 (via search summary).

---

## 9. Monetisation

### IGR-27: Instagram pays mainly through limited-time bonuses, Gifts and Subscriptions, not a standing per-view fund
- **What:** Instagram's bonuses page describes bonuses that reward performance across Reels and photo posts, but they are limited-time and invite-only. Gifts let viewers buy Stars and send them on Reels. Subscriptions let creators charge followers for exclusive content.
- **How it works:** Eligibility (follower thresholds, age 18+, partner monetisation policies, country) varies; secondary sources disagree on thresholds (for example 500 vs 5,000 followers for Gifts). The earlier Reels Play bonus ended (sources disagree whether in 2023 or 2025). Coverage in January 2025 reported performance bonuses aimed at creators arriving from TikTok. Trackers report Amazon product tagging in Reels for eligible US creators from November 2026 (unconfirmed here).
- **Why it matters:** Unlike YouTube's Shorts revenue share, Instagram has no permanent, open, per-view payout for Reels documented in this session. Brand deals and products remain the main Instagram income.
- **When to use:** Check the Professional Dashboard for invitations; treat bonuses as temporary.
- **When NOT to use:** Do not plan a business on bonus rates; they change and are not public.
- **Example:** A creator uses Reels for reach, Subscriptions for a weekly bonus tutorial, and brand deals as the main revenue.
- **Evidence:** [V] for programme existence; thresholds [O] · **Confidence:** Medium
- **Sources:** [Bonuses](https://creators.instagram.com/bonuses), Instagram Creators, accessed 2026-12-20 (via search summary). [Giving more creators around the world ways to earn money](https://creators.instagram.com/blog/giving-more-creators-around-the-world-ways-to-earn-money), Instagram Creators blog, accessed 2026-12-20 (via search summary). [Instagram performance bonus for Reels and TikTokers](https://www.tubefilter.com/2025/01/22/instagram-performance-bonus-reels-tiktokers/amp/), Tubefilter, 2025-01-22, accessed 2026-12-20 (via search summary). [Instagram Reels monetization after "bonuses"](https://influencermarketinghub.com/instagram-reels-monetization/), Influencer Marketing Hub, accessed 2026-12-20 (via search summary).

---

## 10. Audience behaviour

### IGR-28: Instagram's sharing happens in DMs, and Reels are consumed alongside friends' content
- **What:** Instagram says DM sharing has become a primary way people share content on the app, which is why sends per reach is a headline metric.
- **How it works:** Reels often travel friend-to-friend in DMs; the recipient's reaction (watching, replying) is itself activity Instagram can observe.
- **Why it works:** Instagram's audience is built around a social graph (friends, people you follow), unlike a purely interest-based feed. See [platform-algorithms](./platform-algorithms.md).
- **When to use:** Make Reels that are useful or funny *to send to a specific person* ("this is so you", "we need to try this").
- **When NOT to use:** Do not assume TikTok-style anonymous virality is the only route; relationship-driven sharing works here.
- **Example:** A Reel on "the 3 phrases that end any group-chat argument" is designed to be dropped into group chats.
- **Evidence:** [V] for the DM claim; [H] for the creative implication · **Confidence:** Medium
- **Sources:** [Instagram updates metrics to focus creators on views](https://socialmediatoday.com/news/instagram-updates-metrics-to-focus-creators-on-views/723645/), Social Media Today, 2024-08, accessed 2026-12-20 (via search summary).

### IGR-29: Authenticity as a response to AI abundance (Mosseri's view)
- **What:** Mosseri has argued that as AI makes realistic content easy, authenticity is becoming "infinitely reproducible" and that creators will need to lean into rawness and imperfection as proof of being real. Critics say this treats authenticity as an aesthetic.
- **How it works:** This is a view from the head of the platform, not a ranking rule.
- **Why it matters:** Combined with the AI-labelling penalty (IGR-26) and originality rules (IGR-13–15), it indicates Instagram's direction: proof of a real person and original capture.
- **When to use:** Show your face, real process and real places when it fits.
- **When NOT to use:** Do not fake "rawness" (staged mistakes) – that is the deception the knowledge base rules out.
- **Example:** A baker shows the failed loaf before the good one, filmed in their real kitchen.
- **Evidence:** [O] (platform executive opinion; date of thread not confirmed) · **Confidence:** Low-Medium
- **Sources:** [What Mosseri doesn't understand about authenticity](https://ditchthetemplates.substack.com/p/what-mosseri-doesnt-understand-about), Ditch the Templates (Substack commentary), accessed 2026-12-20 (via search summary).

---

## 11. Topics with little or no official guidance found this session

| Topic | What we found | Status |
|-------|---------------|--------|
| Posting frequency | No current official Instagram frequency guidance located in this session. | Gap: do not cite blog frequencies as official. |
| Copyright and music | The Original Content Guidelines say originality is separate from IP rules (IGR-15). Edits offers licensed audio (IGR-20b). Music rules for business accounts were not researched this session. | Gap |
| Community Guidelines (full) | Only the recommendation layer was researched (IGR-23). | Gap |
| Political content defaults | Not researched this session. | Gap |
| Search / Google indexing of Reels | Not researched this session. | Gap |

---

## Specs table

Values below are those confirmed in this session. Rows marked "not verified this session"
are commonly published values that we could not confirm from an official source; treat them
as defaults to check, not facts.

| Spec | Value | Source |
|------|-------|--------|
| Max Reel length (in app) | 3 minutes (raised from 90 s in Jan 2025) | Engadget 2025-01-19; Business Today 2025-01-21 (via search summary) |
| Max length reported in 2026 trackers | Uploads up to 20 minutes, per several 2026 guides citing Instagram's Help Center; Reels over 3 minutes reportedly are not recommended to non-followers (re-checked 2026-12-20) | [Instapect](https://instapect.com/blog/instagram-reel-length), [Ordinal](https://www.tryordinal.com/blog/how-long-can-an-instagram-reel-be) (third-party, via search summary); help.instagram.com not opened — [O]/reported, Medium |
| Edits in-app camera capture | Up to 10 minutes | PetaPixel 2025-04-22; Instagram Creators blog (via search summary) |
| Aspect ratio | Vertical 9:16 is the native full-screen format; grid now shows vertical (rectangular) previews | Engadget 2025-01-19 (grid change, via search summary); exact recommended upload spec not verified this session |
| Resolution | Upload the highest-quality master; low-resolution Reels are down-ranked | IGR-18 sources (via search summary); exact pixel spec (commonly 1080×1920) not verified this session |
| Hashtags per caption | 5 (gradual rollout from Dec 2025; was 30) | Social Media Today 2025-12-18 (via search summary); (contested) |
| Caption length | Commonly published as 2,200 characters | Not verified this session |
| Cover image | Grid shows a vertical crop; creators can adjust preview ("Fit"/"Fill" reported) | Engadget / news coverage 2025-01 (via search summary) |
| Safe zones | Meta publishes Reels safe-zone guidance for ads; exact percentages not verified this session | Not verified this session |
| Trial Reels results window | First metrics at 24 h; auto-share decision within 72 h | Meta Newsroom 2024-12-10 (via search summary) |
| Originality recovery window | Rolling 30 days of mostly original posts | TechCrunch 2026-04-30 (via search summary) |

---

## Adapting a video for Instagram Reels

1. **Export a clean master.** No TikTok/CapCut/Shorts watermark (IGR-16). Re-export from the project file, do not crop a downloaded file.
2. **Open for strangers.** Reels discovery is mostly non-followers; the first 3 seconds drive skip rate (IGR-08). Open on the result, the tension or the person, not on a logo.
3. **Design for the send.** Ask "who would someone send this to?" and make that obvious (IGR-03, IGR-04). Write the caption to frame the send naturally, not as bait.
4. **Keep it native and full-frame.** Sound on, 9:16, no borders, not mostly text (IGR-18).
5. **Choose length by story.** Up to 3 minutes is allowed (IGR-19); default to the shortest cut that completes the idea.
6. **Make your contribution dominant** if you use others' material: narration, analysis, new context (IGR-15). Use Collabs/Remix/Reposts for unedited sharing.
7. **Make the topic legible.** Spoken keyword in the first line, on-screen text, specific caption, 3–5 hashtags (IGR-21, IGR-22).
8. **Label realistic AI** before posting (IGR-26).
9. **Test with Trial Reels** when trying a new hook or format (IGR-10).
10. **Check the cover** at the vertical grid crop.
11. **Review Insights** for skip rate, retention, sends per reach, watch time; compare with your other platforms using [analytics](./analytics.md). Cross-platform rules: [platform adaptation](../frameworks/platform-adaptation.md).

---

## Myths and unverified claims

| Claim | Status | Notes |
|-------|--------|-------|
| "Instagram has one algorithm." | False | Separate systems per surface (IGR-01). |
| "One send is worth X likes." | Unverified | No weights published (IGR-06). |
| "Posting with a TikTok watermark is fine now." | False per last official statement | Other apps' watermarks reduce discovery (IGR-16). |
| "Adding a border or crediting the creator makes a repost original." | False | Instagram says these do not count (IGR-15). |
| "30 hashtags maximises reach." | Outdated / false | Cap is 5 since Dec 2025 rollout (IGR-21). |
| "Longer Reels (now allowed) rank better." | Unverified | Length limit increased; no official ranking advantage stated (IGR-19). |
| "Using the Edits app boosts reach." | Unverified | Edits publishes in enhanced quality; no ranking boost stated (IGR-20b). |
| "Shadowbans are secret and undetectable." | Partly false | Recommendation eligibility is shown in Account Status (IGR-24). |
| "AI labels kill reach." | False per Instagram | Labels are informational; missing a required label is what removes recommendation eligibility (IGR-26). |
| "Instagram pays a fixed rate per Reel view." | No evidence found | Bonuses are invite-only and limited-time (IGR-27). |
| "You must post at fixed times / N times a day." | Unverified | No current official frequency guidance found this session. |

---

---

## Additions (re-check 2026-12-20)

### IGR-30: Public posts from professional accounts are indexed by Google and Bing (since 2025-07-10)
- **What:** From 2025-07-10, public photos, videos, Reels and carousels from professional (business or creator) accounts held by adults can appear in Google and Bing results; it is on by default and can be turned off (Settings & Privacy → Privacy → Searchability, as reported). Reported eligibility applies to posts from 2020 onwards; ads are not indexed.
- **How it works:** Captions, on-screen keywords and alt text become discoverable outside Instagram.
- **When to use:** Write captions with the words people search for (see [copywriting](./copywriting.md)); this makes evergreen Reels findable for longer.
- **When NOT to use:** Turn it off for content you don't want surfaced outside Instagram.
- **Evidence:** [V] (announcement reported widely, via search summary) · **Confidence:** Medium-High
- **Sources:** [Instagram content becomes searchable on Google starting July 10](https://ppc.land/instagram-content-becomes-searchable-on-google-starting-july-10/), PPC Land (via search summary); [Instagram posts indexed on Google](https://www.wordstream.com/blog/instagram-posts-indexed-on-google), WordStream (via search summary); [Instagram content now appears in Google search](https://metricool.com/instagram-indexing-on-google/), Metricool (vendor, via search summary). Accessed 2026-12-20.

### IGR-31: Political content: off by default in 2024, back in recommendations from January 2025
- **What:** In February 2024 Meta stopped proactively recommending political content from accounts people don't follow on Instagram (Reels, Explore, in-feed recommendations) and Threads, with an opt-in control. In January 2025 Adam Mosseri announced political content would again be recommended, with a three-level control (less, standard — the default — and more); TechCrunch reported Meta phasing political content back in across Facebook, Instagram and Threads. No later reversal was found.
- **When to use:** News and commentary creators: expect non-follower reach for political topics to depend on each viewer's setting.
- **When NOT to use:** Do not read the 2024 limits as current.
- **Evidence:** [V] (Meta/Mosseri statements via reporting) (dated 2025-01) · **Confidence:** Medium
- **Sources:** [Meta to phase back in political content on Facebook, Instagram and Threads](https://techcrunch.com/2025/01/07/meta-to-phase-back-in-political-content-on-facebook-instagram-and-threads), TechCrunch, 2025-01-07 (via search summary); [Threads and Instagram will recommend political content after all](https://www.engadget.com/social-media/threads-and-instagram-will-recommend-political-content-after-all-232343107.html), Engadget (via search summary); [Meta is limiting how much political content users see](https://www.npr.org/2024/03/25/1240737627/meta-limit-political-content-instagram-opt-out), NPR, 2024-03-25 (superseded context, via search summary). Accessed 2026-12-20.

### IGR-32: The Instagram Reels Chaining system card's named predictions (opened 2026-12-21)
- **What:** Meta's Transparency Center card "Instagram Reels Chaining" (rendered and read 2026-12-21) says a lightweight model selects approximately **100** of the most relevant reels before scoring. Named predictions include: how likely you are to **watch less than three seconds** of a reel; to **watch more of a reel than 95% of users who watched reels of the same length**; to comment; to reshare; to **share a reel off Instagram**; to follow the author; to use the reel's audio in your own reel; to click a tall reel in Explore to view it full screen; and to tap "Interested" when the Interested/Not interested options appear.
- **Implications:** (1) The skip prediction (< 3 s) matches the skip-rate metric (IGR-08): the first three seconds are explicitly modelled. (2) Watch time is judged **relative to reels of the same length** — official support for comparing videos only within length bands ([RET-06](./retention.md)). (3) Sharing (in and off the app), following and audio reuse are named outcomes.
- **Evidence:** [V] (official card opened 2026-12-21) · **Confidence:** High
- **Sources:** [Instagram Reels Chaining](https://transparency.meta.com/features/explaining-ranking/ig-reels-chaining/), Meta Transparency Center, accessed 2026-12-21.

### IGR-33: Instagram Help: Reels up to 20 minutes; Reels over 3 minutes are not recommended to new audiences
- **What:** Instagram's Help Center (official page content via search restricted to help.instagram.com, 2026-12-21; the page could not be rendered from this environment) says "You can record and edit videos up to 20 minutes with Instagram Reels" and "Reels over 3 minutes won't be recommended to new audiences." Instagram's hashtag help page still says up to 30 tags per post; it appears to predate the five-hashtag cap announced by Adam Mosseri on 2025-12-19 (IGR-21), which is rolling out gradually.
- **Evidence:** [V] (official help text via search summary) · **Confidence:** Medium-High
- **Sources:** [Record a reel on Instagram](https://help.instagram.com/2720958398006062/); [How do I use hashtags?](https://help.instagram.com/351460621611097) — Instagram Help Center (via search summary), accessed 2026-12-21.

## Practical checklist

- Export every Reel from the edit project without any other platform's watermark.
- Open with the payoff, tension or a person in frame within the first second; check skip rate on every Reel.
- Before posting, name the specific person a viewer would send this to; if you cannot, rework the angle.
- Track sends per reach (shares ÷ accounts reached) and average watch time as primary KPIs; treat views as including rewatches.
- Keep sound on, fill the 9:16 frame, avoid borders and mostly-text Reels.
- Cut to the shortest length that completes the story, even though 3 minutes is allowed.
- When using others' footage, make your narration/analysis the majority of the Reel; use Collabs or Reposts for raw sharing.
- Audit the last 30 days of all posts (photos and carousels included) if recommendation reach drops; check Account Status.
- Use at most 5 specific hashtags; put descriptive keywords in speech, on-screen text and caption.
- Label realistic AI visuals or voices before posting.
- Use Trial Reels to A/B test hooks or new formats on non-followers.
- Avoid giveaway and engagement-bait prompts on content you want recommended.
- Re-check this file's dated findings against the Instagram Creators blog each quarter.

---

## Sources

1. [Instagram Ranking Explained](https://about.instagram.com/blog/announcements/instagram-ranking-explained), Instagram (Adam Mosseri), 2023-05-31, accessed 2026-12-20 (via search summary).
2. [Shedding More Light on How Instagram Works](https://about.instagram.com/blog/announcements/shedding-more-light-on-how-instagram-works), Instagram, 2021-06, accessed 2026-12-20 (via search summary).
3. [Instagram shares new explainer on how its feed, Reels and Stories algorithms work](https://www.socialmediatoday.com/news/instagram-shares-new-explainer-on-how-its-feed-reels-and-stories-algorithm/651705/), Social Media Today, 2023-05, accessed 2026-12-20 (via search summary).
4. [How the Instagram algorithm works: Instagram's official ranking explanation](https://www.ghacks.net/2023/06/01/offcial-current-instagram-algorithm/), gHacks, 2023-06-01, accessed 2026-12-20 (via search summary).
5. [Instagram shares algorithm insights for 2025](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/), Social Media Today, 2025-01, accessed 2026-12-20 (via search summary).
6. [Instagram algorithm shift: why sends matter more than ever](https://www.searchenginejournal.com/instagram-algorithm-shift-why-sends-matter-more-than-ever/521389/), Search Engine Journal, 2025, accessed 2026-12-20 (via search summary).
7. [Head of Instagram reveals secrets to social media success](https://www.inman.com/2025/03/07/head-of-instagram-reveals-secrets-to-social-media-success/), Inman, 2025-03-07, accessed 2026-12-20 (via search summary).
8. [Instagram chief: post share rates key driver of reach](https://www.socialmediatoday.com/news/instagram-chief-post-share-rates-key-driver-reach/), Social Media Today, accessed 2026-12-20 (via search summary).
9. [Instagram updates metrics to focus creators on views](https://socialmediatoday.com/news/instagram-updates-metrics-to-focus-creators-on-views/723645/), Social Media Today, 2024-08, accessed 2026-12-20 (via search summary).
10. [Instagram chief shares insights into its algorithms and creator monetization](https://www.socialmediatoday.com/news/instagram-chief-shares-insights-into-its-algorithms-creator-monetization/718540/), Social Media Today, 2024, accessed 2026-12-20 (via search summary).
11. [Mosseri names four Instagram ranking principles for creators](https://www.parasocialmagazine.com/news/mosseri-names-four-instagram-ranking-principles-for-creators/), Parasocial Magazine, 2026-09, accessed 2026-12-20 (via search summary).
12. [How the Instagram algorithm works in 2026: Mosseri's 4 videos](https://www.bazzaal.com/blog/instagram-algorithm-2026-mosseri), Bazzaal (blog), 2026, accessed 2026-12-20 (via search summary).
13. [Instagram makes 'views' the primary metric for photos](https://petapixel.com/2024/08/08/reels-stories-carousels-likes-followers-instagram-will-now-focus-on-views-in-metrics-for-photos), PetaPixel, 2024-08-08, accessed 2026-12-20 (via search summary).
14. [Instagram views primary metric](https://www.androidheadlines.com/2024/08/instagram-views-primary-metric.html), Android Headlines, 2024-08, accessed 2026-12-20 (via search summary).
15. [Instagram adds retention insights for Reels](https://www.socialmediatoday.com/news/instagram-adds-retention-insights-reels/758464/), Social Media Today, 2025, accessed 2026-12-20 (via search summary).
16. [Instagram API updates](https://developers.facebook.com/blog/post/2025/12/03/instragram-api-updates/), Meta for Developers, 2025-12-03, accessed 2026-12-20 (via search summary).
17. [Instagram adds Retention chart & Skip Rate as new performance metrics for reels](https://www.socialsamosa.com/news-2/instagram-retention-chart-skip-rate-new-performance-metrics-reels-9730992), Social Samosa, 2025, accessed 2026-12-20 (via search summary).
18. [Test content with non-followers using Trial Reels](https://about.fb.com/news/2024/12/trial-reels-try-content-non-followers-first-see-what-perfo/), Meta Newsroom, 2024-12-10, accessed 2026-12-20 (via search summary).
19. [Trial reels: try content with non-followers first](https://creators.instagram.com/blog/instagram-trial-reels), Instagram Creators blog, 2024-12, accessed 2026-12-20 (via search summary).
20. [Instagram rolls out trial Reels that aren't shown to a creator's followers](https://techcrunch.com/2024/12/10/instagram-rolls-out-trial-reels-that-arent-shown-to-a-creators-followers), TechCrunch, 2024-12-10, accessed 2026-12-20 (via search summary).
21. [Instagram is updating its ranking systems to surface more content from smaller, original creators](https://techcrunch.com/2024/04/30/instagram-is-updating-its-ranking-systems-to-surface-more-content-from-smaller-original-creators), TechCrunch, 2024-04-30, accessed 2026-12-20 (via search summary).
22. [Instagram updates feed algorithm to prioritize original and emerging creators](https://www.socialmediatoday.com/news/instagram-updates-feed-algorithm-to-prioritize-original-and-emerging-creato/714777/), Social Media Today, 2024-04, accessed 2026-12-20 (via search summary).
23. [Introducing a new way to see and control your algorithm](https://about.instagram.com/blog/announcements/reels-algorithm-control), Instagram, 2025-12-10 (reported updated 2026-06-10), accessed 2026-12-20 (via search summary).
24. [Instagram's new 'Your Algorithm' tool gives you more control over the Reels you see](https://techcrunch.com/2025/12/10/instagrams-new-your-algorithm-tool-gives-you-more-control-over-the-reels-you-see), TechCrunch, 2025-12-10, accessed 2026-12-20 (via search summary).
25. [Instagram rolls out algorithm control option to all English-speaking users](https://socialmediatoday.com/news/instagram-rolls-out-algorithm-control-option-to-all-english-speaking-users/809524/), Social Media Today, 2025-12, accessed 2026-12-20 (via search summary).
26. [Instagram 'Your Algorithm' expands to main feed](https://searchengineland.com/instagram-your-algorithm-expands-main-feed-479922), Search Engine Land, 2026, accessed 2026-12-20 (via search summary).
27. [Rewarding original creators on Instagram](https://creators.instagram.com/blog/rewarding-original-creators-on-instagram), Instagram Creators blog, 2024-04, accessed 2026-12-20 (via search summary).
28. [Instagram's algorithm overhaul will reward 'original content' and penalize aggregators](https://www.engadget.com/instagrams-algorithm-overhaul-will-reward-original-content-and-penalize-aggregators-130018977.html), Engadget, 2024-04-30, accessed 2026-12-20 (via search summary).
29. [Instagram restricts reach of content aggregators in new crackdown](https://techcrunch.com/2026/04/30/instagram-restricts-reach-of-content-aggregators-in-new-crackdown/), TechCrunch, 2026-04-30, accessed 2026-12-20 (via search summary).
30. [New Instagram policies target reposted content](https://petapixel.com/2026/04/30/new-instagram-policies-target-reposted-content/), PetaPixel, 2026-04-30, accessed 2026-12-20 (via search summary).
31. [Instagram expands originality reach penalties](https://www.socialmediatoday.com/news/instagram-expands-originality-reach-penalties/819016/), Social Media Today, 2026-04, accessed 2026-12-20 (via search summary).
32. [Instagram has a new penalty for unoriginal content aggregators](https://tubefilter.com/2026/04/30/instagram-removes-algorithm-recommendations-repost-content-aggregator), Tubefilter, 2026-04-30, accessed 2026-12-20 (via search summary).
33. [Original content guidelines](https://creators.instagram.com/original-content-guidelines/), Instagram Creators, accessed 2026-12-20 (via search summary).
34. [Instagram algorithm update discourages reposted content](https://www.mediapost.com/publications/article/414773/instagram-algorithm-update-deprioritizes-unorigina.html), MediaPost, 2026-04, accessed 2026-12-20 (via search summary).
35. [Instagram will begin making Reels including a TikTok watermark "less discoverable"](https://tubefilter.com/2021/02/10/instagram-reels-with-tiktok-watermark-less-discoverable/), Tubefilter, 2021-02-10, accessed 2026-12-20 (via search summary).
36. [Instagram clarifies including your own logo on a Reel is OK](https://www.socialmediatoday.com/news/instagram-clarifies-including-your-own-logo-on-a-reel-is-ok/730852/), Social Media Today, 2024, accessed 2026-12-20 (via search summary).
37. [Instagram updates & news 2026](https://metricool.com/instagram-news/), Metricool (vendor blog), 2026, accessed 2026-12-20 (via search summary).
38. [New Instagram features 2026](https://geekout.mattnavarra.com/instagram-updates), Geekout (Matt Navarra), 2026, accessed 2026-12-20 (via search summary).
39. [Instagram swoops in with 3-minute Reels and rectangular profile grids](https://www.engadget.com/social-media/instagram-swoops-in-with-3-minute-reels-and-rectangular-profile-grids-as-the-tiktok-ban-gets-real-201316339.html), Engadget, 2025-01-19, accessed 2026-12-20 (via search summary).
40. [Instagram now lets users upload 3-minute Reels](https://www.businesstoday.in/technology/news/story/instagram-now-lets-users-upload-3-minute-reels-new-grid-layout-coming-soon-461527-2025-01-21), Business Today, 2025-01-21, accessed 2026-12-20 (via search summary).
41. [Introducing Edits: make great videos on your phone](https://creators.instagram.com/blog/edits-video-creation-app), Instagram Creators blog, 2025-04, accessed 2026-12-20 (via search summary).
42. [Introducing Edits, a streamlined video creation app](https://about.fb.com/news/2025/04/introducing-edits-streamlined-video-creation-app/amp/), Meta Newsroom, 2025-04 (updated 2025-12-17), accessed 2026-12-20 (via search summary).
43. [Instagram's CapCut competitor, Edits, is now available](https://petapixel.com/2025/04/22/instagrams-capcut-competitor-edits-is-now-available/), PetaPixel, 2025-04-22, accessed 2026-12-20 (via search summary).
44. [Instagram implements new limits on hashtag use](https://www.socialmediatoday.com/news/instagram-implements-new-limits-on-hashtag-use/808309/), Social Media Today, 2025-12-18, accessed 2026-12-20 (via search summary).
45. [Instagram limits hashtag usage to just 5 per reel and post](https://www.businesstoday.in/technology/news/story/no-more-hashtag-stuffing-instagram-limits-hashtag-usage-to-just-5-per-reel-and-post-507444-2025-12-19), Business Today, 2025-12-19, accessed 2026-12-20 (via search summary).
46. [How many hashtags should you use on Instagram in 2026](https://circleboom.com/blog/how-many-hashtags-should-you-use-on-instagram-in-2026/), Circleboom (vendor blog), 2026, accessed 2026-12-20 (via search summary).
47. [Recommendations Guidelines (help centre)](https://help.instagram.com/313829416281232), Instagram Help Centre, accessed 2026-12-20 (via search summary).
48. [Recommendation Guidelines](https://about.fb.com/news/2020/08/recommendation-guidelines/), Meta Newsroom, 2020-08, accessed 2026-12-20 (via search summary).
49. [What creators need to know about Instagram recommendations](https://creators.instagram.com/blog/instagram-recommendations-eligibility-tips-creators), Instagram Creators blog, accessed 2026-12-20 (via search summary).
50. [Account Status on Instagram](https://help.instagram.com/539126347315373), Instagram Help Centre, accessed 2026-12-20 (via search summary).
51. [Instagram's new transparency tools will tell you if your content is ineligible to be recommended](https://techcrunch.com/2022/12/07/instagrams-new-transparency-tools-will-tell-you-if-your-content-is-ineligible-to-be-recommended/), TechCrunch, 2022-12-07, accessed 2026-12-20 (via search summary).
52. [Instagram is telling creators when and why their posts are 'shadowbanned'](https://www.engadget.com/instagram-account-status-recommendations-shadowbans-180937137.html), Engadget, 2022-12, accessed 2026-12-20 (via search summary).
53. [Facebook provides an overview of content that it looks to exclude from its recommendations](https://www.socialmediatoday.com/news/facebook-provides-an-overview-of-content-that-it-looks-to-exclude-from-its/584442), Social Media Today, 2020, accessed 2026-12-20 (via search summary).
54. [Instagram cracks down on undisclosed realistic AI-generated content](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/), TechCrunch, 2026-12-02, accessed 2026-12-20 (via search summary).
55. [Instagram bans 'unlabeled realistic AI content' from recommendations](https://variety.com/2026/digital/news/instagram-bans-unlabeled-realistic-ai-recommendations-1236963227/), Variety, 2026-12, accessed 2026-12-20 (via search summary).
56. [AI labels (help centre)](https://help.instagram.com/761121959519495), Instagram Help Centre, accessed 2026-12-20 (via search summary).
57. [Meta is making its 'AI info' label less visible on content edited or modified by AI tools](https://techcrunch.com/2024/09/12/meta-is-making-its-ai-info-label-less-visible-on-content-edited-or-modified-by-ai-tools), TechCrunch, 2024-09-12, accessed 2026-12-20 (via search summary).
58. [Bonuses](https://creators.instagram.com/bonuses), Instagram Creators, accessed 2026-12-20 (via search summary).
59. [Giving more creators around the world ways to earn money](https://creators.instagram.com/blog/giving-more-creators-around-the-world-ways-to-earn-money), Instagram Creators blog, accessed 2026-12-20 (via search summary).
60. [Instagram performance bonus for Reels and TikTokers](https://www.tubefilter.com/2025/01/22/instagram-performance-bonus-reels-tiktokers/amp/), Tubefilter, 2025-01-22, accessed 2026-12-20 (via search summary).
61. [Instagram Reels monetization after "bonuses"](https://influencermarketinghub.com/instagram-reels-monetization/), Influencer Marketing Hub, accessed 2026-12-20 (via search summary).
62. [What Mosseri doesn't understand about authenticity](https://ditchthetemplates.substack.com/p/what-mosseri-doesnt-understand-about), Ditch the Templates (Substack), accessed 2026-12-20 (via search summary).

---

## Open questions / gaps

- **Primary pages not opened.** about.instagram.com, creators.instagram.com, help.instagram.com and techcrunch.com were blocked by the session's network policy. Every official claim here should be re-verified by opening the primary page (allow those hosts, then re-run).
- **Current Reels length.** 3 minutes is confirmed (Jan 2025); a 2026 tracker reports up to 20 minutes and a 90-minute "Features" test. Needs an official source.
- **Official specs.** Recommended resolution, frame rate, file size, caption length, cover size and safe-zone percentages were not confirmed from an official Meta page this session.
- **Hashtag cap.** Whether hashtags in comments count toward the five; whether the API now enforces five.
- **Posting frequency.** No current official guidance found.
- **Music and copyright.** Business-account music library limits, Rights Manager, muting behaviour for unlicensed audio: not researched.
- **Political content.** Resolved: see IGR-31 (back in recommendations with a three-level control since 2025-01).
- **Search/SEO.** Resolved: see IGR-30 (Google/Bing indexing of professional accounts since 2025-07-10).
- **Mosseri's 2026 four principles.** Exact date and wording need the primary video.
- **Reported 2026 features** (stolen-content tool, Early Access Reels, Series, Features, scheduled Trial Reels, Amazon tagging): unconfirmed.
- **Monetisation thresholds.** Current eligibility thresholds for Gifts and Subscriptions, and whether any Reels ad-revenue share exists, are unconfirmed.
- **Weights.** Instagram has never published signal weights; any experiment here should go to `experiments/` as a hypothesis (for example, testing whether send-oriented framing raises sends per reach without lowering watch time).
