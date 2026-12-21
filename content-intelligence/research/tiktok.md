# TikTok: Platform Guide (Recommendation, Rules, Monetisation, Specs)
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: How TikTok distributes short-form video, what it officially documents, what creators observe, and the rules, programmes and specs that constrain production. · Related: [platform algorithms](./platform-algorithms.md), [YouTube Shorts](./youtube-shorts.md), [Instagram Reels](./instagram-reels.md), [analytics](./analytics.md), [platform adaptation framework](../frameworks/platform-adaptation.md)

**How to read this file**

- Every finding is split into **Officially documented** (TikTok newsroom, support centre, Community Guidelines, transparency centre, programme terms) and **Creator observations** (practitioner advice, vendor blogs, our own inference).
- Evidence tags follow [CONVENTIONS.md](../CONVENTIONS.md): [V] verified/official, [S] strong research, [M] moderate, [O] professional opinion, [H] hypothesis.
- **Research limits for this edition (important).** During this session `support.tiktok.com` and `www.tiktok.com` could not be fetched directly (network allowlist), and the shared web-search budget ran out part-way through. Findings therefore rely on search-result summaries of official pages (marked "via search summary"). Items marked **‡** come from prior knowledge of official TikTok pages that could **not** be re-retrieved in this session. They are kept because they are useful, but they carry lower confidence and must be checked against the live page before anyone relies on them. They are listed in "Open questions / gaps".

---

## 1. Recommendation system and ranking signals

### Officially documented

### TT-01: The For You feed ranks videos by predicted interest from three families of signals
- **What:** TikTok's June 2020 explainer says the For You feed is built by ranking videos on a combination of factors: user interactions (videos liked or shared, accounts followed, comments posted, content created), video information (details such as captions, sounds and hashtags), and device/account settings (language preference, country setting, device type). Device/account settings get lower weight because users do not actively express them as preferences.
- **How it works:** Each candidate video is scored for how likely the viewer is to interact with it. The feed is made from top-ranked videos that then pass a similarity (diversity) check (see TT-04).
- **Why it works:** Behaviour the viewer actually performs is a better predictor of future interest than passive settings, so the system weights it more.
- **When to use:** As the baseline mental model: your video competes per viewer, not per follower list. What the viewer does with your video (watch, finish, like, share, comment, follow) is what the system learns from.
- **When NOT to use:** Do not treat the 2020 description as a complete or current specification. TikTok has not published weights, and the model has been retrained since (including on US-only data after the 2026 joint venture; see TT-30).
- **Example:** A cooking video with a clear caption ("3-ingredient miso butter for any steak") and an on-trend sound gives the system both content signals (caption, sound) and an early audience who can show interest by finishing and saving it.
- **Evidence:** [V] (dated 2020-06) · **Confidence:** Medium (old document; principles reconfirmed by later transparency pages, weights unknown)
- **Sources:** [How TikTok recommends videos #ForYou](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you/), TikTok Newsroom, 2020-06-18, accessed 2026-12-20 (via search summary); [TikTok explains how the recommendation system behind its For You feed works](https://techcrunch.com/2020/06/18/tiktok-explains-how-the-recommendation-system-behind-its-for-you-feed-works), TechCrunch, 2020-06-18, accessed 2026-12-20 (via search summary); [Introduction to the TikTok recommendation system](https://www.tiktok.com/transparency/recommendation-system/?lang=hi), TikTok Transparency Center, undated, accessed 2026-12-20 (via search summary).

### TT-02: Strong interest signals outweigh weak ones; finishing a longer video is TikTok's own example of a strong signal
- **What:** TikTok said each signal's importance is weighted by how strongly it indicates interest. Its example: whether a user finishes watching a longer video from beginning to end receives greater weight than a weak indicator such as whether viewer and creator are in the same country.
- **How it works:** Completion of a longer video is costly for the viewer (time), so it is treated as stronger evidence of interest than incidental attributes.
- **Why it works:** Time spent is a revealed preference; geography is only a correlate.
- **When to use:** Design for completion: cut dead air, front-load the payoff promise, and pay it off at the end. For videos over a minute, completion is both harder and (by TikTok's example) more meaningful.
- **When NOT to use:** Do not pad a video to make it "longer" if that lowers completion. The example is about a viewer *finishing* a longer video, not about length alone.
- **Example:** A 75-second "how this lock is picked" video that keeps a visible progress cue (pins set: 1/5, 2/5...) gives the viewer a reason to stay to the final click.
- **Evidence:** [V] (dated 2020-06) · **Confidence:** Medium
- **Sources:** [TikTok lifts veil on ForYou page algorithm](https://www.tubefilter.com/2020/06/19/tiktok-lifts-veil-foryou-page-algorithm/amp/), Tubefilter, 2020-06-19, accessed 2026-12-20 (via search summary), reporting the TikTok Newsroom post above.

### TT-03: Follower count and past hits are "not direct factors"
- **What:** TikTok states that neither a creator's follower count nor whether the account has had high-performing videos before is a direct factor in For You recommendations.
- **How it works:** Each video is evaluated on how viewers respond to it. Followers still matter *indirectly*: the Following feed, profile visits and notifications create early views, and early viewer behaviour feeds the ranking.
- **Why it works:** Video-level evaluation lets new creators reach large audiences and stops large accounts from coasting.
- **When to use:** New accounts can and should publish their best ideas immediately; there is no officially documented "warm-up" requirement.
- **When NOT to use:** Do not read this as "followers are worthless". Follower-only surfaces (Following feed, LIVE notifications) and Creator Rewards eligibility (TT-15) still depend on followers.
- **Example:** A first-ever upload from a new account that is very watchable can be shown well beyond the account's zero followers.
- **Evidence:** [V] (dated 2020-06) · **Confidence:** Medium
- **Sources:** [How TikTok recommends videos #ForYou](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you/), TikTok Newsroom, 2020-06-18, accessed 2026-12-20 (via search summary); [Tubefilter](https://www.tubefilter.com/2020/06/19/tiktok-lifts-veil-foryou-page-algorithm/amp/), 2020-06-19 (via search summary).

### TT-04: Diversity rules: no back-to-back creator or sound, no duplicates, no already-seen content, no spam
- **What:** TikTok says the For You feed generally will not show two videos in a row made with the same sound or by the same creator, and it does not recommend duplicated content, content the viewer has already seen, or content considered spam.
- **How it works:** After ranking, a similarity check spaces out near-identical items so the feed stays varied.
- **Why it works:** Repetition causes fatigue and filter bubbles; variety supports exploration and wellbeing goals TikTok has stated publicly.
- **When to use:** Expect that riding a trending sound puts you in competition with every other video on that sound; a distinct angle matters more than the sound itself. Re-uploading the same clip is explicitly excluded ("duplicated content").
- **When NOT to use:** Do not mass-post near-identical variants hoping one breaks out; the stated rule is that duplicates are not recommended.
- **Example:** Instead of five nearly identical clips of the same dance, post one strong take and a later video with a different concept.
- **Evidence:** [V] · **Confidence:** High (stated in 2020 and repeated on support pages)
- **Sources:** [How TikTok recommends videos #ForYou](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you/), TikTok Newsroom, 2020-06-18 (via search summary); [How TikTok recommends content](https://support.tiktok.com/he_IL/using-tiktok/exploring-videos/how-tiktok-recommends-content), TikTok Support (localized copy of the help article), undated, accessed 2026-12-20 (via search summary).

### TT-05: Moderation gate and cold start: only reviewed, policy-compliant videos enter the pool
- **What:** Only videos that pass moderation enter the pool that can be recommended; spam and recently uploaded videos still under review may be ineligible for recommendation. New users who do not pick interest categories start with a generalized feed of popular videos.
- **How it works:** Uploads are screened (automatically and, where flagged, by people) before broad distribution. Viewer signals then personalise the feed.
- **Why it works:** Safety screening before amplification; popularity priors when nothing is known about a viewer.
- **When to use:** A slow start in the first minutes can simply be review time. Avoid elements that trigger review delays (see TT-08) if timing matters.
- **When NOT to use:** Do not assume a slow start means a "shadowban" (see Myths).
- **Example:** A video that briefly shows a knife in a cooking context might take longer in review than one without; frame the context clearly.
- **Evidence:** [V] · **Confidence:** High
- **Sources:** [How TikTok recommends videos #ForYou](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you/), TikTok Newsroom, 2020-06-18 (via search summary).

### TT-06: Viewer satisfaction and negative-feedback controls: "Not interested", hide, refresh, Manage Topics, keyword filters
- **What:** Viewers can mark "Not interested" (and skip future videos from a creator or with a sound), report videos, refresh their For You feed, set topic sliders (Manage Topics) and filter keywords/hashtags. TikTok says these signals shape future recommendations. Refresh was introduced in 2023; Manage Topics was piloted in the US from August 2024 and made global on 2025-06-03, together with AI-powered "Smart Keyword Filters" that also catch related terms.
- **How it works:** "Not interested" and hides are explicit negative signals. Refresh resets recommendations as if newly signed up without overriding settings already chosen or changing follows. Manage Topics changes how often around ten topic categories appear but does not eliminate topics entirely. Smart Keyword Filters extend a filtered word to similar words (TechCrunch's example: "remodeling" also filters "renovation").
- **Why it works:** Explicit dissatisfaction is a cleaner signal than skips; giving viewers control is also a regulatory and wellbeing response.
- **When to use:** Treat clickbait as a real risk: a hook that over-promises invites "Not interested", which is an explicit negative signal and also disqualifies that view from Creator Rewards (TT-16). Expect topic-level throttling for viewers who turn a category down.
- **When NOT to use:** TikTok does not publish how heavily "Not interested" counts against a creator; do not invent penalty thresholds.
- **Example:** A video titled "The one tax trick accountants hide" that delivers generic advice is the profile most likely to collect "Not interested" taps; "Three deductions freelancers often miss (US, 2026 rules)" sets an honest expectation.
- **Evidence:** [V] · **Confidence:** High
- **Sources:** [Introducing a way to refresh your For You feed on TikTok](https://newsroom.tiktok.com/introducing-a-way-to-refresh-your-for-you-feed-on-tiktok?lang=en-150), TikTok Newsroom, 2023, accessed 2026-12-20 (via search summary); [TechCrunch on the refresh feature](https://techcrunch.com/?p=2501043), TechCrunch, 2023 (via search summary); [TikTok's new features to help you control your scroll](https://newsroom.tiktok.com/tiktoks-new-features-to-help-you-control-your-scroll), TikTok Newsroom, 2025-06-03, accessed 2026-12-20 (via search summary); [More ways to discover new content and creators you love](https://newsroom.tiktok.com/more-ways-to-discover-new-content-and-creators-you-love), TikTok Newsroom, 2025-06-03 (via search summary); [TikTok rolls out AI-powered smart keyword filters](https://techcrunch.com/2025/06/03/tiktok-rolls-out-ai-powered-smart-keyword-filters-to-limit-content-you-dont-want-to-see), TechCrunch, 2025-06-03 (via search summary); [TikTok is making it easier to control what is (and isn't) in your For You feed](https://www.engadget.com/social-media/tiktok-is-making-it-easier-to-control-what-is-and-isnt-in-your-for-you-feed-175301931.html), Engadget, 2025-06 (via search summary); [For You (support)](https://support.tiktok.com/en/getting-started/for-you/t), TikTok Support, undated (via search summary).

### TT-07: "Why this video" shows the signal families TikTok uses
- **What:** Since 2022-12-20 viewers can open Share > "Why this video" on a For You post. Explanations cite interactions (content watched, liked or shared, comments posted, searches) and location popularity ("content posted recently in your region", "popular content in your region"). Early reviewers found explanations thin, and the option was missing on some videos.
- **How it works:** A post-hoc summary of the main signal categories that led to the recommendation.
- **Why it works:** Transparency requirement; it also confirms that searches are a personalisation input.
- **When to use:** Use the feature on your own feed to study why competitors' videos reached you (interest match vs regional popularity).
- **When NOT to use:** It is not a ranking-weights disclosure; do not infer exact weights from it.
- **Example:** If competitor videos reach you with "popular in your region", local relevance (city names, local slang) may be part of their reach.
- **Evidence:** [V] (dated 2022-12) · **Confidence:** Medium
- **Sources:** [Learn why a video is recommended For You](https://newsroom.tiktok.com/learn-why-a-video-is-recommended-for-you?lang=en), TikTok Newsroom, 2022-12-20, accessed 2026-12-20 (via search summary); [TikTok will tell you why a particular video appeared in your For You feed](https://techcrunch.com/2022/12/20/tiktoks-tell-you-why-a-particular-video-appeared-in-for-you-feed), TechCrunch, 2022-12-20 (via search summary).

### Creator observations (recommendation)

### TT-08: "Test batch then expand" and the primacy of watch time are creator models, not official rules
- **What:** Creators and vendor blogs widely describe distribution as waves: a video is shown to a small group, and strong early watch time, completion, rewatches and shares unlock larger groups. They also commonly rank watch time and completion first.
- **How it works (claimed):** Early cohort response is used as evidence for wider audiences.
- **Why it works (claimed):** Consistent with TT-01/TT-02 (predicted interest learned from viewer behaviour), but TikTok has not published batch sizes, thresholds or timings.
- **When to use:** As a working hypothesis for reading analytics: if a video stalls after a first spike, look at first-seconds retention and completion.
- **When NOT to use:** Do not quote specific "batch of 300–500 viewers" or "70% completion threshold" numbers as facts; none were traced to TikTok.
- **Example:** A video whose retention graph drops by half in the first two seconds is a better candidate for a re-cut hook than for reposting.
- **Evidence:** [O] (unverified stat for any numeric thresholds) · **Confidence:** Medium
- **Sources:** [How the TikTok algorithm works in 2026](https://blog.hootsuite.com/tiktok-algorithm/), Hootsuite (vendor blog), 2026, accessed 2026-12-20 (via search summary; notes weighting is proprietary).

### TT-09: Unconfirmed "2026 algorithm updates" (search intent, creator quality score) should be treated as speculation
- **What:** Blogs in 2026 describe a "March 2026" shift toward search-intent matching and longer content, a "creator quality score" and an "April 2026" originality push. One of those roundups itself notes the most detailed official explanation remains the 2020 newsroom post and that the 2026 "shifts" were reconstructed from creator analytics rather than announced.
- **How it works:** Pattern-reading from creators' own dashboards.
- **Why it works:** Not established.
- **When to use:** Only as hypotheses to test (feed into `experiments/`).
- **When NOT to use:** Do not cite as TikTok policy. Some of these pages list dates in the future relative to their publication, which undermines them.
- **Example:** Test "keyword in first spoken sentence vs not" on matched pairs rather than assuming a search-intent update.
- **Evidence:** [H] (contested) · **Confidence:** Low
- **Sources:** [2026 TikTok algorithm roundup](https://ttcalculator.net/blog/tiktok-algorithm-changes-2026-roundup/), ttcalculator.net (blog), 2026, accessed 2026-12-20 (via search summary).

---

## 2. For You feed eligibility, originality and content restrictions

### Officially documented

### TT-10: For You feed (FYF) eligibility standards: allowed on TikTok is not the same as recommended
- **What:** TikTok's Community Guidelines separate content that is removed from content that stays up but is **ineligible for the For You feed**. Recommendation is "not guaranteed". The 2024 version listed, among others: content not appropriate for a broad audience; content created by anyone under 16; content that tries to trick or manipulate people to increase gifts, followers, likes, views or other engagement; misinformation that may cause moderate harm; and **unoriginal or reproduced content without any new or creative changes** (examples given: content uploaded with a watermark, a simple GIF).
- **How it works:** Ineligible videos remain on the creator's profile and can be found through search or by followers, but are not pushed to new viewers in the FYF.
- **Why it works:** TikTok applies a higher bar to content it actively amplifies than to content it merely hosts.
- **When to use:** Run every concept against these categories before production. Especially relevant for automated pipelines: reposting clips with another platform's watermark, or posting barely edited third-party footage, is the documented definition of unoriginal content.
- **When NOT to use:** The August 2025 rewrite simplified this section and no longer carries the long list (see TT-12). Treat the 2024 list as the best available description of the categories, not the current wording.
- **Example:** A compilation of other creators' clips with a watermark and no commentary is FYF-ineligible by the 2024 definition; a reaction that adds analysis, new footage and narration is the "new or creative changes" case.
- **Evidence:** [V] (dated 2024-04; list superseded in wording by 2025-09 guidelines) · **Confidence:** High for the principle, Medium for the exact list
- **Sources:** [Integrity and Authenticity](https://www.tiktok.com/community-guidelines/en/integrity-authenticity/), TikTok Community Guidelines, released 2024-04-17, accessed 2026-12-20 (via search summary); [Community Guidelines update](https://newsroom.tiktok.com/en-us/cgupdate), TikTok Newsroom, 2024-04-22 (via search summary); [TikTok is cleaning up the For You Page](https://www.tubefilter.com/2024/04/18/tiktok-moderation-problematic-content-accounts-on-for-you-page/), Tubefilter, 2024-04-18 (via search summary); [TikTok is trying to clean up its For You recommendations](https://www.engadget.com/tiktok-is-trying-to-clean-up-its-for-you-recommendations-210057825.html), Engadget, 2024-04 (via search summary).

### TT-11: Repeat FYF violations can make a whole account ineligible; status and appeals are in-app
- **What:** Since the April 2024 update, creators who repeatedly post content against the FYF standards can have their **entire account** made temporarily ineligible for recommendation. The strike system starts with a warning. In-app status tools (Account Check / Account status and TikTok Analytics) show whether a video was removed or restricted from the FYF, and appeals can be filed there. In July 2025 TikTok announced a pre-posting check ("Content Check Lite") that flags videos likely to be FYF-ineligible before they are published; TikTok said a similar test for TikTok Shop sellers had reduced "low-quality uploads" by 27%.
- **How it works:** Account-level penalties for patterns; per-video restriction notices; pre-flight checks.
- **Why it works:** Deters creators who repeatedly test the limits.
- **When to use:** Check the status page whenever reach drops sharply, before changing strategy. Use the pre-posting check (where available) on borderline videos. Appeal wrongly restricted videos.
- **When NOT to use:** Do not equate "low views" with "restricted"; the tools tell you which is which.
- **Example:** An automated channel that keeps posting watermark-bearing reposts risks having *all* its videos excluded from the FYF, not just the reposts.
- **Evidence:** [V] (the 27% figure is TikTok-reported via Engadget, method not disclosed) · **Confidence:** High
- **Sources:** [Community Guidelines update](https://newsroom.tiktok.com/en-us/cgupdate), TikTok Newsroom, 2024-04-22 (via search summary); [TikTok 'content check' tells creators if their videos will be blocked from For You pages](https://www.engadget.com/social-media/tiktok-content-check-tells-creators-if-their-videos-will-be-blocked-from-for-you-pages-110015168.html), Engadget, 2025-07, accessed 2026-12-20 (via search summary); [Tubefilter](https://www.tubefilter.com/2024/04/18/tiktok-moderation-problematic-content-accounts-on-for-you-page/), 2024-04-18 (via search summary).

### TT-12: The August 2025 Community Guidelines rewrite (effective 2025-09-13)
- **What:** TikTok announced simpler, rewritten Community Guidelines on 2025-08-14, effective 2025-09-13. Coverage describes it as largely a clarity rewrite, with more detail for LIVE creators (including responsibility for third-party tools used on LIVE), new commercial-content guidance, clearer rules on AI-generated misinformation, a consolidated "regulated goods and services" policy (gambling, alcohol, tobacco, drugs, weapons), and a simplified FYF eligibility section without the long list of examples.
- **How it works:** Same enforcement logic (remove / age-restrict / FYF-ineligible), reorganised.
- **Why it works:** Easier compliance; responds to regulator pressure.
- **When to use:** Use the current guideline text as the compliance checklist. A New York Attorney General filing indicates TikTok US guidelines received a further update dated 2026-09-24 (not verified this session); check the live page.
- **When NOT to use:** Do not rely on 2023/2024 checklists published by agencies without comparing them with the current text.
- **Example:** A LIVE stream using a third-party "spin the wheel for gifts" overlay must be checked against the LIVE rules on gift manipulation.
- **Evidence:** [V] (dated 2025-08) · **Confidence:** High
- **Sources:** [Create, discover and connect on TikTok with simpler and stronger Community Guidelines](https://newsroom.tiktok.com/create-discover-and-connect-on-tiktok-with-simpler-and-stronger-community-guidelines?lang=en), TikTok Newsroom, 2025-08-14, accessed 2026-12-20 (via search summary); [TikTok's new guidelines add subtle changes for LIVE creators, AI content and more](https://techcrunch.com/2025/08/15/tiktoks-new-guidelines-add-subtle-changes-for-live-creators-ai-content-and-more/), TechCrunch, 2025-08-15 (via search summary); [TikTok Takes Clearer Stance Against AI Misinformation](https://www.mediapost.com/publications/article/408219/tiktok-takes-clearer-stance-against-ai-misinformat.html), MediaPost, 2025-08 (via search summary); [TikTok Inc. policy report 2026 Q1–Q2](https://ag.ny.gov/sites/default/files/social-media-policy-report/2026-q1q2-tiktok-inc-policy-1.pdf), New York Attorney General, 2026 (via search summary).

### TT-13: Commercial content must be disclosed with the in-app toggle
- **What:** Paid or brand-partnered posts must be disclosed using the "Disclose commercial content" setting (choosing "Your brand" or "Branded content"). A vendor report says TikTok tightened enforcement of commercial-content rules in the US from 2025-09-01. ‡ Undisclosed branded content can be restricted.
- **How it works:** The toggle adds a visible label and routes the post through branded-content policies (including music restrictions, TT-26).
- **Why it works:** Legal advertising-disclosure requirements in many markets, plus platform policy.
- **When to use:** Every sponsored video, gifted-product video where the creator was compensated, and affiliate content as required locally.
- **When NOT to use:** Not needed for unpaid, genuinely independent content; do not label everything "ad" by default, as it changes how the post is treated.
- **Example:** A sponsored skincare demo: toggle on, "Branded content" selected, and music chosen from the Commercial Music Library.
- **Evidence:** [V] ‡ for the toggle; [M] for the 2025-09-01 date (vendor source) · **Confidence:** Medium
- **Sources:** [The new rules of TikTok: what brands and creators need to know](https://www.bazaarvoice.com/updates/the-new-rules-of-tiktok-what-brands-and-creators-need-to-know/), Bazaarvoice (vendor), 2025, accessed 2026-12-20 (via search summary); [TechCrunch on the August 2025 guidelines](https://techcrunch.com/2025/08/15/tiktoks-new-guidelines-add-subtle-changes-for-live-creators-ai-content-and-more/), 2025-08-15 (via search summary).

### TT-14: Originality has two bars: FYF eligibility and Creator Rewards eligibility
- **What:** For distribution, content that is unoriginal or reproduced without new or creative changes is FYF-ineligible (TT-10). For payment, Creator Rewards requires original content; TikTok's support page says qualifying videos must be filmed, designed and produced entirely by the creator. Third-party guides add that Duets, Stitches and sponsored content do not count as original for rewards.
- **How it works:** Two separate checks: one for whether the video is pushed, one for whether it earns.
- **Why it works:** Paying for reposted or lightly remixed material would reward copying.
- **When to use:** For automated or template pipelines, add substantial original elements (own narration, own footage or design, own structure). Keep source-attribution records.
- **When NOT to use:** Duets and Stitches are still valid creative and community formats; they just may not earn Creator Rewards.
- **Example:** A stock-footage montage with a text-to-speech read of a Wikipedia paragraph is at high risk on both bars; an original explainer with self-shot B-roll and a written script is not.
- **Evidence:** [V] (support FAQ, via search summary); [O] for the Duet/Stitch detail · **Confidence:** Medium
- **Sources:** [Creator Rewards Program FAQ](https://www.tiktok.com/support/faq_detail?id=7581821550694013452), TikTok Support, undated, accessed 2026-12-20 (via search summary); [Integrity and Authenticity](https://www.tiktok.com/community-guidelines/en/integrity-authenticity/), TikTok Community Guidelines, 2024-04-17 (via search summary).

---

## 3. Engagement, watch time and follower conversion

### TT-15: What TikTok says it rewards financially is a clue to what it values: play duration, originality, search value, engagement
- **What:** When the Creativity Program Beta became the **Creator Rewards Program** (announced March 2024), TikTok said rewards for qualifying videos (over one minute) use an optimised formula focused on four metrics: **originality, play duration (watch time and finish rate), search value, and audience engagement**.
- **How it works:** These metrics decide payout per qualified view, not distribution directly, but they show what TikTok considers "quality".
- **Why it works:** Aligns creator incentives with longer, original, searchable, engaging videos.
- **When to use:** For monetised accounts, plan videos longer than one minute that hold attention to the end, answer a search-able question, and invite genuine engagement.
- **When NOT to use:** Do not assume these four are the For You ranking signals; TikTok described them as the rewards formula.
- **Example:** A 90-second "why your sourdough is flat: three causes" answers a common search, holds viewers through three numbered causes, and invites "which one was it for you?" comments.
- **Evidence:** [V] (dated 2024-03) · **Confidence:** High for the stated metrics
- **Sources:** [Introducing the new Creator Rewards Program](https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program?lang=en), TikTok Newsroom, 2024-03-18, accessed 2026-12-20 (via search summary); [TikTok announces revamped Creator Rewards Program to incentivize longer uploads](https://www.socialmediatoday.com/news/tiktok-announces-revamped-creator-rewards-program-to-incentivize-longer-u/710639/), Social Media Today, 2024-03 (via search summary).

### TT-16: Likes, comments, shares, follows: official status vs creator belief
- **What (official):** TikTok lists liking, sharing, commenting, following accounts and creating content among the interactions that inform recommendations (TT-01), and finishing a longer video as a strong signal (TT-02). It has not published relative weights for likes vs comments vs shares vs saves.
- **What (creator observation):** Practitioners consistently treat shares (especially sends via DM), saves and rewatches as stronger than likes, and comments as useful mainly when they are substantive. This is plausible given the "strong vs weak indicator" principle but is not confirmed.
- **How it works:** Higher-effort actions are better evidence of value.
- **When to use:** Build in a reason to share (a "send this to someone who..." moment that is genuinely relevant), a reason to save (a list, recipe, settings), and a reason to comment (a real question with multiple valid answers).
- **When NOT to use:** Do not use engagement bait such as "comment 'yes' for part 2" if the only purpose is to manipulate metrics; "content that seeks to trick or manipulate others to increase... engagement" was explicitly FYF-ineligible in the 2024 standards (TT-10).
- **Example:** A packing-hack video ending with a printable checklist shown on screen invites saves without asking for them.
- **Evidence:** [V] for the list of interactions; [O] for relative weights · **Confidence:** Medium
- **Sources:** [How TikTok recommends videos #ForYou](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you/), TikTok Newsroom, 2020-06-18 (via search summary); [Hootsuite TikTok algorithm guide](https://blog.hootsuite.com/tiktok-algorithm/), Hootsuite, 2026 (via search summary).

### TT-17: Follower conversion: why and how a viewer follows
- **What:** TikTok documents that accounts you follow are an interaction signal and that follower count is not a direct ranking factor (TT-03). It does not document a follow-conversion mechanism. Creators observe that follows come from a promise of more of the same: series formats ("Part 1 of 5"), recurring characters, a consistent niche, and a profile that clearly states what the account posts.
- **How it works (observed):** The viewer follows when the next video is predictable and wanted.
- **Why it works:** Following is a bet on future value; clear niche and series reduce uncertainty.
- **When to use:** Use numbered series, recurring segments, a pinned-video "start here", and a one-line bio stating the value.
- **When NOT to use:** Do not split a single complete idea into parts just to farm follows; incomplete "Part 1" videos can raise "Not interested" responses.
- **Example:** "Restoring a 1970s radio, day 3 of 10" gives a reason to follow for day 4.
- **Evidence:** [O] · **Confidence:** Medium
- **Sources:** Practitioner consensus; no official TikTok documentation located this session. See [analytics](./analytics.md) for measuring follows per 1,000 views.

### TT-18: Video length: incentives and limits
- **What:** Creator Rewards only pays for videos over one minute (TT-15). ‡ In-app recording and uploads went up to 10 minutes in 2022, and TikTok has since tested and staged longer uploads (reported tests of 15-, 30- and 60-minute uploads); the current universal maximum was not verified this session.
- **How it works:** Monetisation favours 1+ minute; the feed accepts short and long.
- **Why it works:** Longer videos mean more ad and watch-time inventory; TikTok competes with YouTube.
- **When to use:** Choose length by idea density. Use 1–3 minutes when the idea genuinely needs it and monetisation matters; use under a minute for single-beat jokes or visual payoffs.
- **When NOT to use:** Do not stretch a 20-second idea to 61 seconds for rewards; lower completion and more "Not interested" taps are the predictable cost.
- **Example:** A 25-second visual gag stays short; a 2-minute "how I fixed my bike's gears" earns from length because each step is needed.
- **Evidence:** [V] for the 1-minute rewards rule; ‡ for upload limits · **Confidence:** High / Low respectively
- **Sources:** [Introducing the new Creator Rewards Program](https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program?lang=en), TikTok Newsroom, 2024-03-18 (via search summary).

---

## 4. Search discovery and keywords

### TT-19: Search is an official discovery surface and a monetisation factor
- **What:** TikTok counts "search value" in the Creator Rewards formula (TT-15), lists searches among the reasons a video is recommended (TT-07), and notes that FYF-ineligible videos can still be found through search (TT-10). TikTok provides a Creator Search Insights tool showing what people search for (covered by Hootsuite in the context of Creator Rewards). The 2020 explainer lists captions, sounds and hashtags as video information used for recommendations.
- **How it works:** Text attached to a video (caption, hashtags, on-screen text and, per creator observation, spoken words via auto-captions) lets search match it to queries.
- **Why it works:** Many users search TikTok for how-tos, reviews and places; search traffic is intent-led and long-lived.
- **When to use:** For utility, review, tutorial and local content: put the natural-language query in the caption and say it in the first sentence; show it as on-screen text.
- **When NOT to use:** Do not stuff unrelated trending keywords or hashtags; misleading metadata can count as spam or manipulation.
- **Example:** Caption "How to descale a Breville espresso machine (no vinegar)" plus spoken "Here's how to descale a Breville without vinegar" in the first two seconds.
- **Evidence:** [V] for search as a surface and rewards factor; [O] for indexing of spoken/on-screen text · **Confidence:** Medium
- **Sources:** [Introducing the new Creator Rewards Program](https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program?lang=en), TikTok Newsroom, 2024-03-18 (via search summary); [Creator Rewards Program search insights tool](https://blog.hootsuite.com/social-media-updates/tiktok/creator-rewards-program-search-insights-tool/), Hootsuite, accessed 2026-12-20 (title only via search results); [Learn why a video is recommended For You](https://newsroom.tiktok.com/learn-why-a-video-is-recommended-for-you?lang=en), TikTok Newsroom, 2022-12-20 (via search summary).

### TT-20: Content categorisation
- **What:** TikTok categorises content for viewer controls (Manage Topics offers roughly ten topic categories, TT-06) and for policy (remove / age-restricted / FYF-ineligible). It does not publish how individual videos are classified into topics. Creators observe that clear, consistent subject matter (visual, spoken and caption cues agreeing) helps the system find the right audience faster.
- **How it works:** Multimodal understanding of the video plus metadata (captions, sounds, hashtags) and viewer behaviour.
- **When to use:** Make the topic obvious in the first seconds through all channels (visual, spoken, text). Keep a channel's topic set narrow while it builds an audience.
- **When NOT to use:** Do not mislabel topics to chase a bigger category; mismatch hurts watch behaviour.
- **Example:** A fitness clip with a gym visual, a spoken "leg day for beginners" and the caption "beginner leg workout, no machines".
- **Evidence:** [V] for the existence of categories and controls; [O] for consistency advice · **Confidence:** Medium
- **Sources:** [TikTok's new features to help you control your scroll](https://newsroom.tiktok.com/tiktoks-new-features-to-help-you-control-your-scroll), TikTok Newsroom, 2025-06-03 (via search summary); [Engadget](https://www.engadget.com/social-media/tiktok-is-making-it-easier-to-control-what-is-and-isnt-in-your-for-you-feed-175301931.html), 2025-06 (via search summary).

---

## 5. Monetisation

### TT-21: Creator Rewards Program: eligibility
- **What:** At launch (March 2024) TikTok listed: at least 18 years old, at least 10,000 followers, at least 100,000 video views in the last 30 days, and original videos longer than one minute. Current support pages restate the 100,000-views requirement; third-party guides add a personal (not business) account in good standing in a supported country. The follower requirement appears in TikTok's 2024 announcement and in third-party guides; one source in this search did not show it on the current FAQ, so check in-app.
- **Re-check 2026-12-20:** third-party guides citing TikTok's US programme terms (reported as updated July 2026) still give 18+ (19+ in South Korea), 10,000 followers, 100,000 views in the last 30 days and original videos of at least 1 minute; ads, paid promotions and sponsored content are not eligible. No 2026 announcement changing the thresholds was found; the country list differs between guides (most often US, UK, France, Germany, Japan, South Korea, Brazil). Sources: [How to join the TikTok Creator Rewards Program](https://www.toptal.com/creator/post/how-to-join-the-tiktok-creator-rewards-program), Toptal (via search summary); [TikTok Creator Rewards requirements by country](https://www.lilachbullock.com/tiktok-creator-rewards-program-requirements-by-country/) (via search summary).
- **How it works:** Application in TikTok Studio once thresholds are met; then per-video rewards.
- **When to use:** Plan the channel's first months around reaching the thresholds with original content.
- **When NOT to use:** Business accounts and accounts outside supported countries cannot join; do not build a revenue plan on Creator Rewards there.
- **Example:** A UK creator with 12,000 followers and 140,000 views in the last 30 days, posting 90-second originals from a personal account, meets the launch criteria.
- **Evidence:** [V] (dated 2024-03; restated in later support pages) · **Confidence:** Medium (country list and follower rule should be re-checked)
- **Sources:** [Introducing the new Creator Rewards Program](https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program?lang=en), TikTok Newsroom, 2024-03-18 (via search summary); [Social Media Today](https://www.socialmediatoday.com/news/tiktok-announces-revamped-creator-rewards-program-to-incentivize-longer-u/710639/), 2024-03 (via search summary); [Creator Rewards Program FAQ](https://www.tiktok.com/support/faq_detail?id=7581821550694013452), TikTok Support, undated (via search summary).

### TT-22: Creator Rewards: qualified views and how rewards are calculated
- **What:** Rewards are paid on **qualified views**, not total views. The programme terms (via search summary) describe qualified views as views of five seconds or more that are not marked "Not interested", with repeat views from the same account counted once; paid or promoted views do not qualify. TikTok's support FAQ describes a **Standard Reward** (qualified views × RPM) plus an **Additional Reward** for well-crafted, engaging, specialised content, and says eligible videos start collecting rewards once they reach 1,000 qualified For You feed views. (A third-party guide claims the first 1,000 qualified views are never paid; TikTok's own wording says rewards start at that point. Treat as contested until checked.)
- **How it works:** Watch past five seconds and avoid "Not interested" for the view to count; promotion spend does not buy rewards.
- **Why it works:** Filters out accidental, repeat and paid views.
- **When to use:** Optimise the first five seconds for monetised videos; every early swipe is an unpaid view.
- **When NOT to use:** Do not boost (Promote) a video expecting extra rewards; promoted views are excluded.
- **Example:** A video with 400,000 views but heavy early drop-off may earn less than one with 250,000 views and strong five-second retention.
- **Evidence:** [V] (via search summary) (contested on the 1,000-view detail) · **Confidence:** Medium
- **Sources:** [Creator Rewards Program Terms (EEA)](https://www.tiktok.com/legal/page/global/tiktok-creator-rewards-program-eea/en), TikTok, undated, accessed 2026-12-20 (via search summary); [Creator Rewards Program FAQ](https://www.tiktok.com/support/faq_detail?id=7581821550694013452), TikTok Support, undated (via search summary).

### TT-23: RPM numbers are creator reports, not TikTok data
- **What:** TikTok publishes no RPM. Third-party sites report roughly USD 0.40–1.00 per 1,000 qualified views; figures vary by country, niche and time.
- **When to use:** Only for rough scenario planning, labelled as unverified.
- **When NOT to use:** Never as a promise or a forecast in client work.
- **Evidence:** [O] (unverified stat) · **Confidence:** Low
- **Sources:** [TikTok Creator Rewards Program: RPM & Additional Reward Math](https://influencermarketinghub.com/tiktok-creator-rewards-program/), Influencer Marketing Hub (vendor), 2025–2026, accessed 2026-12-20 (via search summary).

### TT-24: TikTok Shop and affiliate (brief)
- **What:** ‡ TikTok Shop lets sellers list products and creators earn commission by tagging products in videos and LIVE (affiliate). Eligibility (age, follower and market thresholds) varies by country and changes often; it was not verified this session. TikTok said a pre-posting quality-check test for Shop sellers cut "low-quality uploads" by 27% (TT-11).
- **When to use:** Product-demo, review and tutorial niches where the product appears naturally.
- **When NOT to use:** Do not tag products in videos that do not demonstrate them; misleading product content falls under commercial and integrity rules.
- **Evidence:** ‡ for programme mechanics; [V] for the 27% claim (TikTok-reported) · **Confidence:** Low
- **Sources:** [Engadget on Content Check](https://www.engadget.com/social-media/tiktok-content-check-tells-creators-if-their-videos-will-be-blocked-from-for-you-pages-110015168.html), 2025-07 (via search summary).

---

## 6. Analytics available

### TT-25: TikTok Studio analytics metrics
- **What:** ‡ TikTok Studio / TikTok Analytics (on personal-creator and business accounts) provides: an **Overview** (video views, profile views, likes, comments, shares, followers, estimated rewards where applicable); per-video **Content** analytics (total play time, **average watch time**, **watched full video** percentage, **retention graph** showing where viewers leave, new followers from the video, **traffic sources** such as For You, Following, personal profile, Search, Sound; **search queries** that led to the video; audience territories and demographics); and a **Viewers / Followers** view (new vs returning viewers, follower activity by hour). Restriction notices for FYF-ineligible videos also appear in Analytics (TT-11, via search summary).
- **How it works:** Per-video diagnostics map directly to the signals TikTok has described (completion, interactions, search).
- **When to use:** After each post: check first-seconds drop on the retention graph, watched-full-video %, share of traffic from Search, and the search terms list (to write follow-up videos that answer them).
- **When NOT to use:** Do not compare raw view counts across platforms; definitions differ (see [analytics](./analytics.md)).
- **Example:** If 30% of traffic comes from Search with the query "budget meal prep for one", make the next video answer that exact query.
- **Evidence:** [V] ‡ (feature names from prior knowledge of TikTok Studio; not re-verified this session) · **Confidence:** Medium
- **Sources:** No official URL retrieved this session; FYF restriction notices in Analytics are reported in [Engadget](https://www.engadget.com/tiktok-is-trying-to-clean-up-its-for-you-recommendations-210057825.html), 2024-04 (via search summary).

---

## 7. Posting frequency and audience behaviour

### TT-26: Posting frequency: no current official cadence was found
- **What:** No current official TikTok statement prescribing a posting frequency was located this session. A "post 1–4 times per day" recommendation is widely attributed to TikTok's former creator portal, but the original page was not traced. TikTok's own principles (video-level evaluation, TT-03; duplicates excluded, TT-04) suggest quality per video matters more than volume.
- **When to use:** Choose the highest cadence you can sustain *without* lowering per-video quality or repeating yourself; test cadence as an experiment.
- **When NOT to use:** Do not mass-post near-duplicates to hit a number.
- **Evidence:** [O] (unverified stat for "1–4 per day") · **Confidence:** Low
- **Sources:** No official source located this session.

### TT-27: Audience behaviour the platform itself reveals
- **What:** From TikTok's own descriptions: viewers can and do curate their feeds (Not interested, Manage Topics, keyword filters, refresh; TT-06), regional popularity is an explicit reason for recommendations (TT-07), and new users start on a popularity-based feed (TT-05). Creator observation adds that the For You feed is a lean-back, sound-on experience, and that search use is rising for practical topics.
- **When to use:** Assume viewers did not choose you; the first frame and first words must justify the stop. Expect a portion of viewers to arrive from Search with a specific question.
- **When NOT to use:** Do not assume sound-on for every viewer; add captions or on-screen text (accessibility and silent viewing).
- **Evidence:** [V] for platform-described behaviours; [O] for sound-on and search-growth observations · **Confidence:** Medium
- **Sources:** See TT-05, TT-06, TT-07.

---

## 8. Music, copyright and AI-generated content

### TT-28: Music licensing: personal vs business accounts and the Commercial Music Library
- **What:** ‡ TikTok's music catalogue is licensed for personal, non-commercial use on personal accounts. Business accounts, and branded or sponsored content, are limited to the **Commercial Music Library (CML)**, which is pre-cleared for commercial use; mainstream label tracks are generally not available to business accounts. Licensing deals change: in early 2024 Universal Music Group's catalogue was removed from TikTok during a licensing dispute and returned after a new agreement in May 2024 (‡). Audio that loses its licence can be muted on existing videos.
- **How it works:** Licence scope depends on account type and whether content is commercial.
- **Why it works:** Labels license promotional use differently from advertising use.
- **When to use:** Brands, agencies and any sponsored video: use CML tracks or own-produced audio. For evergreen videos, prefer original or properly licensed audio so the video does not go silent later.
- **When NOT to use:** Do not move trending label audio into sponsored posts or ads.
- **Example:** A café's business account uses a CML track for its menu reel; a creator's sponsored post for that café also uses a CML track.
- **Evidence:** [V] ‡ (not re-verified this session) · **Confidence:** Medium
- **Sources:** No official URL retrieved this session (TikTok Commercial Music Library / Business Help Center). Verify before use.

### TT-29: Copyright and reposting
- **What:** Reposting others' material without new or creative changes is FYF-ineligible (TT-10) and does not qualify for Creator Rewards (TT-14). ‡ Separately, TikTok's intellectual-property policy removes content on valid copyright or trademark complaints, and repeat infringers can lose their accounts.
- **When to use:** Use only footage, music and images you own or have licensed; transform any third-party clip substantially (commentary, analysis, original structure) and keep licence records.
- **When NOT to use:** Do not assume crediting the original creator in the caption makes a repost acceptable; neither the FYF standard nor copyright law treats credit as permission.
- **Evidence:** [V] for FYF/rewards originality; ‡ for IP policy details · **Confidence:** Medium
- **Sources:** [Integrity and Authenticity](https://www.tiktok.com/community-guidelines/en/integrity-authenticity/), TikTok Community Guidelines, 2024-04-17 (via search summary).

### TT-30: AI-generated content (AIGC) labelling
- **What:** ‡ TikTok requires creators to label AI-generated content that contains realistic images, audio or video, and provides a creator "AI-generated" label (introduced 2023). ‡ Since 2024 TikTok has automatically labelled AIGC carrying C2PA Content Credentials metadata from other tools. The August 2025 guidelines rewrite tightened rules on misleading AI-generated content about matters of public importance (via MediaPost/TechCrunch summaries). ‡ In late 2025 TikTok announced invisible watermarking of AI content made with its tools and a Manage Topics control to see less AI-generated content; neither was re-verified this session.
- **Re-check 2026-12-20 (TikTok Newsroom, via search summary):** the ‡ items above are confirmed by TikTok's own posts. TikTok adds C2PA Content Credentials to AI content made with its tools and auto-labels uploads carrying C2PA metadata (since 2024-05; labelling depends on the metadata surviving). From late 2025 it began adding an invisible watermark, readable only by TikTok, to AI content made with its tools (e.g. AI Editor Pro) and to C2PA-tagged uploads, so labels survive re-uploads that strip metadata; 2026 posts describe checking uploads for its proprietary invisible watermark and joining the C2PA Steering Committee. 2026 posts report billions of videos labelled (figures differ by post date). Sources: [More ways to spot, shape and understand AI-generated content](https://newsroom.tiktok.com/more-ways-to-spot-shape-and-understand-ai-content?lang=en), 2025-11-19; [More tools to provide clarity and control around AI-generated content](https://newsroom.tiktok.com/more-tools-to-provide-clarity-and-control-around-ai-generated-content?lang=en-GB), 2026-11-20; [Partnering with our industry to advance AI transparency and literacy](https://newsroom.tiktok.com/partnering-with-our-industry-to-advance-ai-transparency-and-literacy?lang=en), 2024-05-09 (all via search summary).
- **How it works:** Creator self-label plus automatic detection of provenance metadata; misleading AIGC can be removed or made FYF-ineligible regardless of labelling.
- **Why it works:** Transparency for viewers and regulatory pressure (EU, US states).
- **When to use:** Label any realistic AI visuals or voices (AI avatars, cloned voices, generated realistic scenes). Expect metadata from AI tools to trigger auto-labels.
- **When NOT to use:** Labelling does not make prohibited content acceptable (e.g. fake endorsements, realistic depictions of public figures in misleading contexts, fake crisis footage).
- **Example:** A history explainer using AI-generated "photo-real" reconstructions of a 1900s street labels the video AI-generated and says "reconstruction" on screen.
- **Evidence:** [V] ‡ for label requirement and auto-labelling; [V] (via search summary) for the 2025 rewrite's AI misinformation focus · **Confidence:** Medium
- **Sources:** [TikTok Takes Clearer Stance Against AI Misinformation](https://www.mediapost.com/publications/article/408219/tiktok-takes-clearer-stance-against-ai-misinformat.html), MediaPost, 2025-08 (via search summary); [TechCrunch](https://techcrunch.com/2025/08/15/tiktoks-new-guidelines-add-subtle-changes-for-live-creators-ai-content-and-more/), 2025-08-15 (via search summary).

---

## 9. Availability and ownership in the United States (factual)

### TT-31: US timeline 2025–2026 and what changed for creators
- **What:**
  - **2025-01-18/19:** TikTok went offline in the US to comply with the divestiture law the Supreme Court had upheld; service was restored within about a day after President-elect Trump said he would delay enforcement. An executive order on 2025-01-20 gave a 75-day enforcement delay (further extensions followed). App stores did not immediately restore the app.
  - **2026-01-22:** TikTok announced the **TikTok USDS Joint Venture LLC** was established. Reported structure: Oracle, Silver Lake and MGX hold 15% each as managing investors; ByteDance keeps 19.9%; American entities hold 80.1%. Adam Presser was named CEO. The JV licenses ByteDance's recommendation algorithm and is retraining and testing it on US user data, hosted in Oracle's US cloud. US users keep the same app.
  - **Terms:** US users now contract with TikTok USDS Joint Venture LLC under updated terms and privacy policy effective 2026-01-22 (some coverage cites a later 2026 revision date; unresolved). Commentary suggests creators may need to re-accept monetisation and partner agreements.
- **How it affects creators:** US recommendation behaviour may diverge from other markets because the US model is trained on US data; TikTok has not published what changed. Cross-market benchmarks (e.g. US vs UK retention norms) should be kept separate.
- **When to use:** Segment analytics and experiments by market; recheck US monetisation agreements in-app.
- **When NOT to use:** Do not attribute every 2026 reach change to the JV retraining; no official details were published.
- **Evidence:** [V] for the JV announcement (TikTok) and the 2025 shutdown/restoration (widely reported); [O] for creator implications · **Confidence:** High for facts, Low for algorithmic effects
- **Sources:** [Americans lose access to TikTok as U.S. ban takes effect](https://www.pbs.org/newshour/politics/americans-lose-access-to-tiktok-as-u-s-ban-takes-effect-and-app-goes-dark), PBS NewsHour, 2025-01-18 (via search summary); [TikTok restoring service after Trump vows to delay ban](https://www.axios.com/2025/01/19/trump-tiktok-ban-delay-executive-order), Axios, 2025-01-19 (via search summary); [Here's what you should know about the US TikTok deal](https://techcrunch.com/2025/12/30/heres-whats-you-should-know-about-the-us-tiktok-deal), TechCrunch, 2025-12-30 (via search summary); [TikTok divestiture deal closes](https://axios.com/2026/01/23/tiktok-deal-trump-app-ban), Axios, 2026-01-23 (via search summary); [TikTok finalizes deal for its US entity](https://www.engadget.com/huge-tech/tiktok-finalizes-deal-for-its-us-entity-010543484.html), Engadget, 2026-01 (via search summary); [TikTok US deal closes after years of regulatory uncertainty](https://www.searchenginejournal.com/tiktok-us-deal-closes-after-years-of-regulatory-uncertainty/565688/), Search Engine Journal, 2026-01 (via search summary); [TikTok new terms and conditions explained as US deal finalized](https://www.newsweek.com/tiktok-new-terms-conditions-explained-us-deal-11405123), Newsweek, 2026-01 (via search summary).

---

## 10. Specs table

All rows were checked for an official source. Where the official page could not be retrieved this session, the row says so. **Re-verify every ‡ row before using it in production templates.**

| Spec | Value | Status | Source |
|------|-------|--------|--------|
| Aspect ratio | 9:16 vertical is the native For You format | ‡ not re-verified | TikTok Creator Academy / Business Help Center (URL not retrieved) |
| Recommended resolution | 1080 × 1920 | ‡ not re-verified | TikTok Ads/Business Help Center specs (URL not retrieved) |
| Max length, in-app recording | 10 minutes (expanded 2022) | ‡ not re-verified | TikTok Newsroom 2022 (URL not retrieved) |
| Max length, upload | TikTok Studio web: Help Center reportedly 30 minutes (files < 10 GB, MP4/WebM); Creator Academy (updated 2026-01-13) reportedly 60 minutes (up to 30 GB, 1080p–4K); 60-minute app uploads on some accounts (re-checked 2026-12-20) | reported (contested 30 vs 60 min) | [TikTok video size and limits](https://www.lilachbullock.com/tiktok-video-size/) (third-party, via search summary); [How long can a TikTok be?](https://createsocial.ai/blog/how-long-can-a-tiktok-be) (third-party, via search summary) |
| Min length to earn Creator Rewards | Over 1 minute | [V] | [TikTok Newsroom, 2024-03-18](https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program?lang=en) (via search summary) |
| Qualified view (rewards) | 5 s or more, not marked "Not interested", one per account, no paid views | [V] (via search summary) | [Creator Rewards Program Terms](https://www.tiktok.com/legal/page/global/tiktok-creator-rewards-program-eea/en) |
| Rewards start | After 1,000 qualified FYF views (TikTok wording; contested by one guide) | [V] (via search summary) | [Creator Rewards FAQ](https://www.tiktok.com/support/faq_detail?id=7581821550694013452) |
| File size | Ad spec historically ≤ 500 MB; organic upload limits differ by device/web | ‡ not re-verified | TikTok Ads Manager specs (URL not retrieved) |
| Caption length | 4,000 characters in the app (history: 150 → 300 → 2,200 → 4,000); posting via the Content Posting API (scheduling tools) reportedly 2,200; the feed truncates after roughly the first line (re-checked 2026-12-20) | reported | [TikTok captions limit 4,000](https://onlinemarketing.de/social-media-marketing/tiktok-captions-limit-4000-zeichen), OnlineMarketing.de (via search summary); [TikTok character limits](https://recurpost.com/tiktok-scheduler/tiktok-character-limits-and-hashtags/), RecurPost (vendor, via search summary); [TikTok video descriptions now 2,200](https://searchengineland.com/tiktok-video-descriptions-now-have-a-2200-character-limit-388204), Search Engine Land (superseded step) |
| Hashtags | No official count limit found; count against caption length; misleading/unrelated tags risk spam rules | ‡ / [O] | Community Guidelines (spam/manipulation) — see TT-10 |
| Cover / thumbnail | Choose a frame from the video and add text; custom image covers available on some upload paths | ‡ not re-verified | TikTok Support (URL not retrieved) |
| Safe zones | TikTok publishes ad safe-zone templates (UI overlays on right side and bottom); organic guidance not located | ‡ not re-verified | TikTok Ads Manager / Creative Center (URL not retrieved) |
| Commercial disclosure | "Disclose commercial content" toggle required for branded content | ‡ / [M] | [Bazaarvoice](https://www.bazaarvoice.com/updates/the-new-rules-of-tiktok-what-brands-and-creators-need-to-know/) (vendor, via search summary) |
| Music for business accounts | Commercial Music Library only | ‡ not re-verified | TikTok Business Help Center (URL not retrieved) |
| FYF age rule | Content created by under-16s ineligible for FYF | [V] (2024 wording) | [Community Guidelines](https://www.tiktok.com/community-guidelines/en/integrity-authenticity/) (via search summary) |

---

## 11. Adapting a video for TikTok

What to change compared with other platforms (see [platform adaptation framework](../frameworks/platform-adaptation.md) and [YouTube Shorts](./youtube-shorts.md), [Instagram Reels](./instagram-reels.md)):

1. **Remove other platforms' watermarks and end cards.** Watermarked uploads were the named example of unoriginal, FYF-ineligible content (TT-10). Export a clean master and add platform-specific text natively.
2. **Rewrite the caption for search.** TikTok captions are long (‡ up to 4,000 characters) and search matters (TT-19). Write a natural-language query plus one sentence of context; YouTube Shorts titles (100 characters) need a different, shorter line.
3. **Re-select audio.** Use TikTok's own sound library on personal accounts for trend participation, or the Commercial Music Library for business/branded posts (TT-28). Audio licensed elsewhere may not be licensed on TikTok.
4. **Length by goal.** If monetising through Creator Rewards, a version over one minute is required (TT-15); a 45-second Shorts cut may need an extended TikTok cut, but only if the idea supports it.
5. **First five seconds.** Qualified views need five seconds (TT-22); tighten the cold open more aggressively than for platforms where the counted view starts earlier.
6. **Native features.** Consider Stitch/Duet invites, reply-to-comment videos and series playlists, but remember Duets/Stitches may not earn Creator Rewards (TT-14).
7. **Disclosures.** Turn on the commercial-content toggle for sponsored versions (TT-13) and the AI-generated label for realistic AI content (TT-30), even if another platform used a different mechanism.
8. **Safe zones.** Keep key text away from the right-hand action buttons and the bottom caption area (‡ ad safe-zone templates exist; organic guidance not located).
9. **Market split.** For US audiences, analyse separately (US model retrained on US data, TT-31).

---

## 12. Myths and unverified claims

| Claim | Status | What TikTok has actually said |
|-------|--------|-------------------------------|
| "Follower count decides your reach" | Contradicted | Follower count and past hits are not direct For You factors (TT-03). |
| "Hashtags don't matter at all" / "Use 30 hashtags" | Both unverified | TikTok lists hashtags as one kind of video information used in recommendations (TT-01) without stating weight; no official count recommendation was found. Unrelated hashtags risk spam/manipulation rules. |
| "Post 1–4 times a day" | (unverified stat) | Widely attributed to an old TikTok creator page; not traced this session. Duplicates are not recommended (TT-04). |
| "Delete and repost a flop to get a second chance" | Unverified; risky | TikTok excludes duplicated content and content a viewer has already seen (TT-04); no official endorsement of reposting was found. Reposting identical files may count as duplicate/spam. |
| "Shadowbans are secret and permanent" | Partly mislabelled | TikTok openly documents FYF-ineligibility for videos and whole accounts, shows it in Account status/Analytics and allows appeals (TT-10, TT-11). Low reach without a notice is not evidence of a ban. |
| "The first hour decides everything" | Unverified | No official timing disclosed; videos under review can be temporarily ineligible (TT-05). |
| "Batch of 300–500 test viewers" | (unverified stat) | Batch sizes have never been published (TT-08). |
| "March/April 2026 algorithm update rewards search intent / creator quality score" | Unverified | No official announcement found; blogs reconstructed it from analytics (TT-09). |
| "Promoting a video increases Creator Rewards" | Contradicted | Paid/promoted views are not qualified views (TT-22). |
| "Crediting the original creator makes reposts fine" | Contradicted | Unoriginal content without new or creative changes is FYF-ineligible regardless of credit (TT-10, TT-29). |

---

---

## Additions (re-check 2026-12-20)

### TT-32: "Post 1–4 times a day" cannot be traced to a current official TikTok page
- **What:** Many guides attribute a "1–4 posts per day" recommendation to TikTok's own creator or business resources, but no official page with that wording surfaced in a 2026-12-20 search; one guide says TikTok states there is no limit on organic posting for businesses. Third-party data (e.g. Buffer's analysis of 11M+ posts) and surveys give different cadences.
- **Re-check 2026-12-20 (US joint venture):** the TikTok USDS Joint Venture was formally established on 2026-01-22/23 (investor consortium 50% with Silver Lake, Oracle and MGX at 15% each; ByteDance 19.9%; existing ByteDance investors 30.1%). Its announcement says it will retrain, test and update the recommendation algorithm on US user data, secured in Oracle's US cloud, while keeping US creators discoverable worldwide. No public description of how the retrained US model ranks differently was found; a 2026-05-29 letter from Senator Markey questions the algorithm-licensing tie to ByteDance. Sources: [Announcement from the new TikTok USDS Joint Venture LLC](https://newsroom.tiktok.com/announcement-from-the-new-tiktok-usds-joint-venture-llc?lang=en), TikTok Newsroom, 2026-01-23; [Here's what you should know about the US TikTok deal](https://techcrunch.com/2025/12/30/heres-whats-you-should-know-about-the-us-tiktok-deal), TechCrunch; [TikTok's confirmed U.S. deal still leaves unanswered questions](https://digiday.com/marketing/tiktoks-confirmed-u-s-deal-still-leaves-unanswered-questions), Digiday; [Letter to TikTok USDS](https://www.markey.senate.gov/imo/media/doc/letter_to_tiktok_usds.pdf), US Senate (all via search summary).
- **How it works:** Posting more creates more chances to find an audience, but there is no official cadence and no documented penalty or bonus for frequency.
- **When to use:** Choose the highest cadence you can sustain at quality; test cadence as an experiment (one variable, several weeks).
- **When NOT to use:** Do not cite "1–4 per day" as TikTok policy.
- **Evidence:** [O] (practitioner guidance; attribution unverified) · **Confidence:** Medium
- **Sources:** [How often should you post on TikTok in 2026?](https://buffer.com/resources/how-often-should-you-post-on-tiktok/), Buffer (vendor data, via search summary); [How often to post on TikTok](https://www.wordstream.com/blog/ws/2023/09/20/how-often-to-post-on-tiktok), WordStream (via search summary); [How often you should post on TikTok for a business](https://stackinfluence.com/blog/how-often-you-post-on-tiktok-for-a-business), Stack Influence (via search summary). Accessed 2026-12-20.

### TT-33: Business accounts must use the Commercial Music Library for commercial activity
- **What:** TikTok's help centre (page updated July 2025) says businesses cannot use the general music library for commercial use and should use the Commercial Music Library (CML) for all commercial TikTok activity. TikTok describes the CML as a free, pre-cleared global library of about 1 million tracks. Music-licensing vendors add that a personal account posting paid or sponsored content falls under the business rules, and that a business can use music it has licensed itself if the track is in the video before upload ([M], vendor interpretation).
- **How it works:** Account type and commercial intent decide which music is cleared; trending tracks in the general library are licensed for personal, non-commercial use.
- **When to use:** Any brand, product, affiliate or sponsored video: pick from the CML or licensed music.
- **When NOT to use:** Do not assume a trending sound is cleared for a brand video because it is available in the app.
- **Evidence:** [V] (help page via search summary) + [M] (vendor interpretations) · **Confidence:** High for the business rule
- **Sources:** [About the Commercial Music Library](https://ads.tiktok.com/help/article/commercial-music-library), TikTok Business Help Center, updated 2025-07 (via search summary); [TikTok music licensing rules for creators and brands](https://www.soundstripe.com/blogs/tiktok-music-licensing-rules), Soundstripe (vendor, via search summary); [TikTok changes rules on music usage by businesses](https://www.socialmediatoday.com/news/tiktok-changes-rules-on-music-usage-by-businesses/577734/), Social Media Today (via search summary). Accessed 2026-12-20.

### TT-34: TikTok Support: web uploads up to 30 minutes; Creator Rewards criteria (official pages via search)
- **What:** TikTok Support pages (official content via searches restricted to support.tiktok.com on 2026-12-21; direct requests redirect to www.tiktok.com, which this environment does not allow) say videos uploaded through TikTok Studio on the web must be MP4 or WebM, at least 720×1280, **up to 30 minutes** and under **10 GB**; TikTok Series videos range from 30 seconds to 20 minutes (up to 4 GB each). The Creator Rewards Program pages list: Personal account (not Business), 18+ (19+ in South Korea), at least **10,000 followers** and **100,000 video views in the last 30 days**, original videos **at least one minute** long (Duets and Stitches don't count as original), and rewards starting after **1,000 qualified For You views**; qualified views are unique FYF views excluding fraudulent, paid, promoted, artificial and disliked views and views under 5 seconds. No official caption length was found on support.tiktok.com (the 4,000 figure remains third-party).
- **Evidence:** [V] (official support text via search summary) · **Confidence:** Medium-High
- **Sources:** [Creator tools on TikTok](https://support.tiktok.com/en/using-tiktok/creating-videos/creator-tools-on-tiktok?lang=en); [About TikTok Series](https://support.tiktok.com/en/business-and-creator/tiktok-series/about-tiktok-series?lang=en); [Creator Rewards Program](https://support.tiktok.com/en/business-and-creator/creator-rewards-program/creator-rewards-program); [How rewards work](https://support.tiktok.com/en/business-and-creator/creator-rewards-program/how-rewards-work). TikTok Support (via search summary), accessed 2026-12-21.

## Practical checklist

- [ ] Export a clean, watermark-free master; never upload a file carrying another platform's logo.
- [ ] Check the concept against FYF eligibility categories (broad-audience suitability, engagement manipulation, misinformation, originality) before production.
- [ ] Make the topic obvious in the first two seconds through visual, spoken and on-screen text cues.
- [ ] Design for completion: progress cues, no dead air, payoff at the end; especially for videos over one minute.
- [ ] Protect the first five seconds on monetised videos (qualified-view threshold).
- [ ] Write the caption as the search query a viewer would type, and say it aloud early.
- [ ] Give a genuine reason to save, share or comment; never use "comment X" bait whose only purpose is metrics.
- [ ] Use the Commercial Music Library or original audio for business accounts and sponsored posts; turn on the commercial-content toggle.
- [ ] Label realistic AI-generated visuals or voices with the AI-generated label.
- [ ] After posting: review retention graph drop-off, watched-full-video %, traffic sources (share from Search) and search terms; log results in [analytics](./analytics.md).
- [ ] If reach collapses, check Account status / Analytics for FYF restriction notices and appeal mistakes before changing strategy.
- [ ] Keep US analytics separate from other markets in 2026.
- [ ] Treat posting-frequency and "algorithm update" claims as experiments, not rules.

---

## Sources

1. [How TikTok recommends videos #ForYou](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you/), TikTok Newsroom, 2020-06-18, accessed 2026-12-20 (via search summary).
2. [TikTok lifts veil on ForYou page algorithm](https://www.tubefilter.com/2020/06/19/tiktok-lifts-veil-foryou-page-algorithm/amp/), Tubefilter, 2020-06-19, accessed 2026-12-20 (via search summary).
3. [TikTok explains how the recommendation system behind its For You feed works](https://techcrunch.com/2020/06/18/tiktok-explains-how-the-recommendation-system-behind-its-for-you-feed-works), TechCrunch, 2020-06-18, accessed 2026-12-20 (via search summary).
4. [Introduction to the TikTok recommendation system](https://www.tiktok.com/transparency/recommendation-system/?lang=hi), TikTok Transparency Center, undated, accessed 2026-12-20 (via search summary; host not reachable for direct fetch).
5. [How TikTok recommends content](https://support.tiktok.com/he_IL/using-tiktok/exploring-videos/how-tiktok-recommends-content), TikTok Support (localized copy), undated, accessed 2026-12-20 (via search summary).
6. [For You](https://support.tiktok.com/en/getting-started/for-you/t), TikTok Support, undated, accessed 2026-12-20 (via search summary).
7. [Learn why a video is recommended For You](https://newsroom.tiktok.com/learn-why-a-video-is-recommended-for-you?lang=en), TikTok Newsroom, 2022-12-20, accessed 2026-12-20 (via search summary).
8. [TikTok will tell you why a particular video appeared in your For You feed](https://techcrunch.com/2022/12/20/tiktoks-tell-you-why-a-particular-video-appeared-in-for-you-feed), TechCrunch, 2022-12-20, accessed 2026-12-20 (via search summary).
9. [Introducing a way to refresh your For You feed on TikTok](https://newsroom.tiktok.com/introducing-a-way-to-refresh-your-for-you-feed-on-tiktok?lang=en-150), TikTok Newsroom, 2023, accessed 2026-12-20 (via search summary).
10. [TikTok refresh feature](https://techcrunch.com/?p=2501043), TechCrunch, 2023, accessed 2026-12-20 (via search summary).
11. [TikTok's new features to help you control your scroll](https://newsroom.tiktok.com/tiktoks-new-features-to-help-you-control-your-scroll), TikTok Newsroom, 2025-06-03, accessed 2026-12-20 (via search summary).
12. [More ways to discover new content and creators you love](https://newsroom.tiktok.com/more-ways-to-discover-new-content-and-creators-you-love), TikTok Newsroom, 2025-06-03, accessed 2026-12-20 (via search summary).
13. [TikTok rolls out AI-powered smart keyword filters](https://techcrunch.com/2025/06/03/tiktok-rolls-out-ai-powered-smart-keyword-filters-to-limit-content-you-dont-want-to-see), TechCrunch, 2025-06-03, accessed 2026-12-20 (via search summary).
14. [TikTok is making it easier to control what is (and isn't) in your For You feed](https://www.engadget.com/social-media/tiktok-is-making-it-easier-to-control-what-is-and-isnt-in-your-for-you-feed-175301931.html), Engadget, 2025-06, accessed 2026-12-20 (via search summary).
15. [Integrity and Authenticity](https://www.tiktok.com/community-guidelines/en/integrity-authenticity/), TikTok Community Guidelines, released 2024-04-17, accessed 2026-12-20 (via search summary).
16. [Community Guidelines update](https://newsroom.tiktok.com/en-us/cgupdate), TikTok Newsroom, 2024-04-22, accessed 2026-12-20 (via search summary).
17. [TikTok is cleaning up the For You Page by cracking down on "problematic" content](https://www.tubefilter.com/2024/04/18/tiktok-moderation-problematic-content-accounts-on-for-you-page/), Tubefilter, 2024-04-18, accessed 2026-12-20 (via search summary).
18. [TikTok is trying to clean up its For You recommendations](https://www.engadget.com/tiktok-is-trying-to-clean-up-its-for-you-recommendations-210057825.html), Engadget, 2024-04, accessed 2026-12-20 (via search summary).
19. [TikTok 'content check' tells creators if their videos will be blocked from For You pages](https://www.engadget.com/social-media/tiktok-content-check-tells-creators-if-their-videos-will-be-blocked-from-for-you-pages-110015168.html), Engadget, 2025-07, accessed 2026-12-20 (via search summary).
20. [Create, discover and connect on TikTok with simpler and stronger Community Guidelines](https://newsroom.tiktok.com/create-discover-and-connect-on-tiktok-with-simpler-and-stronger-community-guidelines?lang=en), TikTok Newsroom, 2025-08-14, accessed 2026-12-20 (via search summary).
21. [TikTok's new guidelines add subtle changes for LIVE creators, AI content and more](https://techcrunch.com/2025/08/15/tiktoks-new-guidelines-add-subtle-changes-for-live-creators-ai-content-and-more/), TechCrunch, 2025-08-15, accessed 2026-12-20 (via search summary).
22. [TikTok Takes Clearer Stance Against AI Misinformation](https://www.mediapost.com/publications/article/408219/tiktok-takes-clearer-stance-against-ai-misinformat.html), MediaPost, 2025-08, accessed 2026-12-20 (via search summary).
23. [The new rules of TikTok: what brands and creators need to know](https://www.bazaarvoice.com/updates/the-new-rules-of-tiktok-what-brands-and-creators-need-to-know/), Bazaarvoice (vendor), 2025, accessed 2026-12-20 (via search summary).
24. [TikTok Inc. social media policy report 2026 Q1–Q2](https://ag.ny.gov/sites/default/files/social-media-policy-report/2026-q1q2-tiktok-inc-policy-1.pdf), New York State Attorney General (filing by TikTok), 2026, accessed 2026-12-20 (via search summary).
25. [Introducing the new Creator Rewards Program](https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program?lang=en), TikTok Newsroom, 2024-03-18, accessed 2026-12-20 (via search summary).
26. [TikTok announces revamped Creator Rewards Program to incentivize longer uploads](https://www.socialmediatoday.com/news/tiktok-announces-revamped-creator-rewards-program-to-incentivize-longer-u/710639/), Social Media Today, 2024-03, accessed 2026-12-20 (via search summary).
27. [Creator Rewards Program Terms (EEA)](https://www.tiktok.com/legal/page/global/tiktok-creator-rewards-program-eea/en), TikTok, undated, accessed 2026-12-20 (via search summary).
28. [Creator Rewards Program FAQ](https://www.tiktok.com/support/faq_detail?id=7581821550694013452), TikTok Support, undated, accessed 2026-12-20 (via search summary).
29. [Creator Rewards Program search insights tool](https://blog.hootsuite.com/social-media-updates/tiktok/creator-rewards-program-search-insights-tool/), Hootsuite (vendor blog), accessed 2026-12-20 (title only, via search results).
30. [TikTok Creator Rewards Program: RPM & Additional Reward Math](https://influencermarketinghub.com/tiktok-creator-rewards-program/), Influencer Marketing Hub (vendor), accessed 2026-12-20 (via search summary).
31. [How the TikTok algorithm works in 2026](https://blog.hootsuite.com/tiktok-algorithm/), Hootsuite (vendor blog), 2026, accessed 2026-12-20 (via search summary).
32. [2026 TikTok algorithm roundup](https://ttcalculator.net/blog/tiktok-algorithm-changes-2026-roundup/), ttcalculator.net (blog), 2026, accessed 2026-12-20 (via search summary).
33. [Americans lose access to TikTok as U.S. ban takes effect and app goes dark](https://www.pbs.org/newshour/politics/americans-lose-access-to-tiktok-as-u-s-ban-takes-effect-and-app-goes-dark), PBS NewsHour, 2025-01-18, accessed 2026-12-20 (via search summary).
34. [TikTok restoring service after Trump vows to delay ban](https://www.axios.com/2025/01/19/trump-tiktok-ban-delay-executive-order), Axios, 2025-01-19, accessed 2026-12-20 (via search summary).
35. [Here's what you should know about the US TikTok deal](https://techcrunch.com/2025/12/30/heres-whats-you-should-know-about-the-us-tiktok-deal), TechCrunch, 2025-12-30, accessed 2026-12-20 (via search summary).
36. [TikTok divestiture deal closes](https://axios.com/2026/01/23/tiktok-deal-trump-app-ban), Axios, 2026-01-23, accessed 2026-12-20 (via search summary).
37. [TikTok finalizes deal for its US entity](https://www.engadget.com/huge-tech/tiktok-finalizes-deal-for-its-us-entity-010543484.html), Engadget, 2026-01, accessed 2026-12-20 (via search summary).
38. [TikTok US deal closes after years of regulatory uncertainty](https://www.searchenginejournal.com/tiktok-us-deal-closes-after-years-of-regulatory-uncertainty/565688/), Search Engine Journal, 2026-01, accessed 2026-12-20 (via search summary).
39. [TikTok new terms and conditions explained as US deal finalized](https://www.newsweek.com/tiktok-new-terms-conditions-explained-us-deal-11405123), Newsweek, 2026-01, accessed 2026-12-20 (via search summary).

## Open questions / gaps

- **Network/search limits:** `support.tiktok.com` and `www.tiktok.com` must be allowed in the session's network settings to fetch help-centre, Community Guidelines, transparency and programme pages directly. Every "via search summary" citation should be re-checked against the live page.
- **Resolved 2026-12-20:** Commercial Music Library rule (TT-33), AIGC labelling, C2PA auto-labels and invisible watermarks (TT-30 re-check), Creator Rewards thresholds (TT-21 re-check), USDS joint-venture structure (TT-31 re-check). **Still ‡:** the AI-content topic control (TT-30), TikTok Studio analytics metric names (TT-25), all ‡ spec rows (resolution, upload length, file size, caption limit, cover options, safe zones), TikTok Shop affiliate eligibility (TT-24), IP policy details (TT-29).
- **Current FYF eligibility wording** after the 2025-09-13 rewrite and the reported 2026-09-24 US update: which specific examples (e.g. unoriginal content, low-quality content) remain named?
- **Creator Rewards 2025–2026 changes:** current follower threshold, country list, and the 1,000-qualified-view rule (contested between TikTok FAQ and a third-party guide).
- **US joint-venture effects:** has the USDS JV published anything on how the retrained US recommendation model differs? Which terms date is current (2026-01-22 vs a later 2026 revision)?
- **Relative weights** of shares, saves, comments, likes and rewatches remain undisclosed; only "strong vs weak indicator" logic is official.
- **Posting frequency:** "1–4 posts per day" could not be traced to a current official page (TT-32); treat as unverified practitioner advice.
- **Search indexing:** does TikTok officially confirm that spoken words (auto-captions) and on-screen text are used for search? Not found this session.
