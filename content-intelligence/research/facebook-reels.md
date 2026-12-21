# Facebook Reels: Platform Intelligence
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: how Facebook ranks, recommends, restricts and pays for Reels (which, since 2025, means almost all Facebook video), and how to adapt a short video for Facebook's audience. · Related: [instagram-reels](./instagram-reels.md), [platform-algorithms](./platform-algorithms.md), [tiktok](./tiktok.md), [youtube-shorts](./youtube-shorts.md), [snapchat-spotlight](./snapchat-spotlight.md), [analytics](./analytics.md), [platform adaptation](../frameworks/platform-adaptation.md)

**How to read this file.** Findings follow the block format in [CONVENTIONS](../CONVENTIONS.md).
"Officially documented" = Meta newsroom (about.fb.com), Meta Transparency Center
(transparency.meta.com), Facebook creators site (creators.facebook.com), Meta Engineering.
"Creator observations" = practitioners, vendors and commentators.

**Research limits for this session.** Primary Meta pages could not be opened directly
(network policy blocks direct fetches); claims were confirmed through search-result summaries
of those pages and of reputable reporting, marked "(via search summary)". Re-check exact
wording on the primary page before quoting. Many Instagram rules are shared across Meta;
where Facebook has no separate statement, see [instagram-reels](./instagram-reels.md).

---

## 1. Recommendation system and ranking signals

### Officially documented

### FBR-01: Facebook Reels ranking is a four-step pipeline that ends in a relevance score
- **What:** Meta's Transparency Center publishes a "system card" for Facebook Reels. It describes four steps: gather candidate reels, weigh input signals, generate predictions, and order reels by a relevance score calculated for each reel.
- **How it works:** Each AI system has models that make several predictions about content a person is likely to find relevant and valuable. Meta says the models and their input signals change frequently, and that each card shows only the top predictions. The Facebook Reels card was reported as last updated 2026-06-19.
- **Why it works:** Combining several predictions avoids optimising one metric. Meta's 2023 announcement of the cards said no single prediction reliably shows whether a post is valuable to a given person.
- **When to use:** Read the live card before planning; it is the most specific official description of Facebook Reels ranking that exists.
- **When NOT to use:** Do not treat the card as a full formula; it lists top predictions and examples of signals, not weights.
- **Example:** A creator reviewing the card sees watch-time and finish predictions near the top and restructures a 70-second reel so the payoff lands at 0:55 rather than 0:20 followed by filler.
- **Evidence:** [V] (dated 2026-06) · **Confidence:** High
- **Sources:** [Facebook Reels AI system (system card)](https://transparency.meta.com/features/explaining-ranking/fb-reels/), Meta Transparency Center, updated 2026-06-19, accessed 2026-12-20 (via search summary). [Our approach to explaining ranking](https://transparency.meta.com/en-gb/features/explaining-ranking/), Meta Transparency Center, accessed 2026-12-20 (via search summary). [How AI influences what you see on Facebook and Instagram](https://about.fb.com/news/2023/06/how-ai-ranks-content-on-facebook-and-instagram/), Meta Newsroom, 2023-06, accessed 2026-12-20 (via search summary).

### FBR-02: The card's named predictions centre on watching: how long, watch vs skip, finish
- **What:** Text extracted from the Facebook Reels card lists predictions about how long you are likely to watch a reel, how likely you are to watch rather than skip it, and how likely you are to finish it. Signals named include total watch time from people who watched the reel to the end, the reel's author, and how well its topic matches topics you usually watch.
- **How it works:** Watch behaviour of people who completed a reel is used as evidence of its quality; author and topic history personalise the prediction to you.
- **Why it works:** Watching (and not skipping) is the most frequent, least effortful satisfaction signal on a full-screen feed.
- **When to use:** Prioritise the opening (skip prediction), the middle (watch duration) and a real ending (finish prediction). Keep each reel on one clear topic so topic matching works.
- **When NOT to use:** Do not loop artificially or hide the end to inflate watch time; finish and skip predictions are separate, and viewers who feel tricked hide or skip the next one.
- **Example:** A home-repair reel shows the broken hinge in frame one (reduces skips), fixes it in three numbered steps (sustains watching), and ends on the door closing cleanly (finish).
- **Evidence:** [V] · **Confidence:** Medium-High (several prediction headings were missing from the extracted text; check the live card for the full list)
- **Sources:** [Facebook Reels (system card)](https://transparency.meta.com/features/explaining-ranking/fb-reels/), Meta Transparency Center, accessed 2026-12-20 (via search summary).

### FBR-03: Social discovery on Reels: "friend bubbles" show what friends liked
- **What:** In October 2025 Meta added "friend bubbles" to Facebook Reels and Feed posts: small profile icons showing that a friend liked the content. Tapping a bubble opens a private chat with that friend. Meta's engineering team reported in March 2026 that bubble-annotated videos consistently receive higher interest scores and more positive sentiment ratings in user surveys than videos without bubbles.
- **How it works:** Facebook layers its social graph (friends' reactions) on top of interest-based recommendations. The October 2025 announcement also described smarter Reels recommendations and easier sharing.
- **Why it works:** Knowing a friend liked something is social proof and a conversation starter; it turns watching into a reason to message.
- **When to use:** Content that friends discuss together: local topics, shared hobbies, relatable family or work situations.
- **When NOT to use:** Content people would not want friends to see them like (embarrassing, edgy or partisan) gets less of this social lift.
- **Example:** A reel about "the parking rule everyone in this city gets wrong" is the kind of post a friend likes and another friend taps to discuss.
- **Evidence:** [V] (dated 2025-10; survey result 2026-03) · **Confidence:** High for the feature; Medium for effect size (Meta reports direction, not numbers, in the summary)
- **Sources:** [Finding and sharing reels on Facebook just got easier and more fun](https://about.fb.com/news/2025/10/finding-sharing-reels-facebook-just-got-easier-more-fun/), Meta Newsroom, 2025-10, accessed 2026-12-20 (via search summary). [Friend bubbles: enhancing social discovery on Facebook Reels](https://engineering.fb.com/2026/03/18/ml-applications/friend-bubbles-enhancing-social-discovery-on-facebook-reels/), Meta Engineering, 2026-03-18, accessed 2026-12-20 (via search summary). [Facebook improves Reels recommendations, adds friend bubbles](https://www.socialmediatoday.com/news/facebook-improves-reels-recommendations-friend-bubbles/802263/), Social Media Today, 2025-10, accessed 2026-12-20 (via search summary).

### Creator observations (not confirmed by Meta in this session)

### FBR-04: Reported extra predictions (hides, likes, sends to WhatsApp/Messenger) and a survey model
- **What:** Secondary analyses of Meta's cards report predictions for skipping, liking, hiding and sharing to WhatsApp or Messenger, and a "Reels chaining" card (reported as dated 2025-11-11) listing ten predictions. Blogs also report that in January 2026 Meta added a survey-based model ("User True Interest Survey") asking viewers how well a video matches their interests on a 1–5 scale.
- **How it works:** If accurate, negative signals (hide) and private shares are modelled alongside watch time, and survey answers calibrate predictions.
- **Why it matters:** It matches Instagram's emphasis on DM sends (see [IGR-04](./instagram-reels.md)) and Meta's own use of surveys in the friend-bubble study (FBR-03).
- **When to use:** As a working hypothesis: design reels people would send in a private chat, and avoid content people hide.
- **When NOT to use:** Do not quote the survey model name or "ten predictions" as official until checked on the live card.
- **Example:** n/a until verified.
- **Evidence:** [O] (secondary blogs; one Medium analysis) · **Confidence:** Low-Medium
- **Sources:** [Reverse-engineering the Reels algorithm: what Meta actually publishes](https://nuhmanpk.medium.com/reverse-engineering-the-reels-algorithm-what-meta-actually-publishes-and-what-everyone-else-is-60e0f836f688), Medium (independent author), accessed 2026-12-20 (via search summary). [Facebook algorithm 2026: how feed and Reels rank posts](https://petalie.ai/learn/facebook-algorithm), Petalie (vendor blog), 2026, accessed 2026-12-20 (via search summary).

---

## 2. Format change: every Facebook video is now a Reel

### FBR-05: All Facebook videos are shared as Reels, with no length or format limits (June 2025)
- **What:** On 2025-06-17 Meta announced that all videos on Facebook would be shared as reels, removing the choice between "video" and "reel". Meta said Reels on Facebook would have no length or format restrictions (previously Facebook Reels were capped at 90 seconds). The Video tab was renamed the Reels tab.
- **How it works:** Previously uploaded videos stay on profiles and Pages and remain eligible for distribution; all new videos are classified as reels. Live video keeps its own category and flow. Meta said the change "won't change what videos we recommend to you", which remain personalised to interests, and that monetisation payouts should stay consistent if content volume and engagement stay steady. Rollout was "over the coming months".
- **Why it works:** One upload path and one surface simplify creation and let one ranking system handle all video.
- **When to use:** Post both short vertical edits and longer horizontal videos through the same flow; choose length by story.
- **When NOT to use:** Do not assume "no limit" means long videos perform like short ones in the full-screen Reels feed; the ranking still predicts watch, skip and finish (FBR-02).
- **Example:** A cooking Page posts a 45-second vertical recipe reel for discovery and a 12-minute horizontal "full dinner" video for followers; both are now reels.
- **Evidence:** [V] (dated 2025-06) · **Confidence:** High
- **Sources:** [Making it easier to create videos on Facebook](https://about.fb.com/news/2025/06/making-it-easier-create-videos-facebook/), Meta Newsroom, 2025-06-17, accessed 2026-12-20 (via search summary). [Making it easier to create videos on Facebook](https://creators.facebook.com/blog/making-it-easier-to-create-videos-on-facebook), Facebook Creators blog, 2025-06, accessed 2026-12-20 (via search summary). [Facebook announces that all videos on its platform will soon be shared as reels](https://techcrunch.com/2025/06/17/facebook-announces-that-all-videos-on-its-platform-will-soon-be-shared-as-reels), TechCrunch, 2025-06-17, accessed 2026-12-20 (via search summary). [Facebook videos are all just going to be reels now](https://www.engadget.com/social-media/facebook-videos-are-all-just-going-to-be-reels-now-185807805.html), Engadget, 2025-06-17, accessed 2026-12-20 (via search summary).

---

## 3. Originality, reposts and watermarks

### FBR-06: The July 2025 crackdown: repeat reposters lose monetisation and distribution
- **What:** In July 2025 Meta said accounts that repeatedly reuse other people's videos, photos or text posts without permission lose access to Facebook monetisation programmes for a period of time and receive reduced distribution on everything they share. When Facebook detects duplicate videos it reduces distribution of the copies so the original creator keeps the views and credit.
- **How it works:** Meta's stated target is "the repeated reposting of content from other creators without permission or meaningful enhancements". Simply stitching clips together or adding your own watermark does not qualify as meaningful enhancement. Meta reported acting on about 500,000 accounts for spammy behaviour or fake engagement in the first half of 2025 and removing about 10 million impersonator profiles. Rollout was gradual; creators can see post-level penalty information in Professional Dashboard insights. Coverage notes Meta, like YouTube, separates unoriginal content from transformative content such as reaction or commentary.
- **Why it works:** Facebook's recommendation-heavy feed had rewarded content farms that reposted viral clips; penalising the whole account (not just the post) removes the incentive.
- **When to use:** Build Facebook pages on your own footage. If you use others' clips, add commentary, analysis or new information and get permission.
- **When NOT to use:** Do not run "compilation" Pages of downloaded viral clips, even with your logo on them.
- **Example:** A sports Page replaces reposted highlight clips with its own 40-second breakdowns that freeze, annotate and explain a play.
- **Evidence:** [V] (dated 2025-07) · **Confidence:** High
- **Sources:** [Combating unoriginal content](https://creators.facebook.com/blog/combating-unoriginal-content), Facebook Creators blog, 2025-07, accessed 2026-12-20 (via search summary). [Following YouTube, Meta announces crackdown on unoriginal Facebook content](https://techcrunch.com/2025/07/14/following-youtube-meta-announces-crackdown-on-unoriginal-facebook-content), TechCrunch, 2025-07-14, accessed 2026-12-20 (via search summary). [Meta follows YouTube in crackdown on unoriginal content](https://www.searchenginejournal.com/meta-follows-youtube-in-crackdown-on-unoriginal-content/551096/), Search Engine Journal, 2025-07, accessed 2026-12-20 (via search summary). [Facebook cracking down on unoriginal content and AI replicas](https://www.socialmediatoday.com/news/facebook-cracking-down-unoriginal-content-ai-replicas/753001/), Social Media Today, 2025-07, accessed 2026-12-20 (via search summary).

### FBR-07: March 2026 definition: what "meaningful value" means, and the penalty ladder
- **What:** In March 2026 Meta's "Rewarding Original Creators on Facebook" clarified that content that is duplicative or involves minor edits to another creator's post is unoriginal and deprioritised; creators who keep posting primarily unoriginal content may have their account deemed non-recommendable and demonetised.
- **How it works:** Reported examples of meaningful value: fresh insights, new information, analysis, or a significant improvement to a storyline. Reported examples that do *not* count: simply watching along, reacting with facial expressions, stitching multiple clips together, or narrating what is already on screen. Meta also made it easier to report impersonators (March 2026).
- **Why it works:** The rule targets low-effort "reaction" formats that add a face but no information, while keeping real commentary eligible.
- **When to use:** Reaction and commentary formats: say something the viewer could not get from the original clip (context, expertise, a counter-argument).
- **When NOT to use:** "Face-cam reacting in a corner" over someone else's full video is now explicitly unoriginal.
- **Example:** Instead of reacting to a viral cooking fail, a chef pauses at the mistake, explains the chemistry of why the sauce split and shows the fix.
- **Evidence:** [V] (dated 2026-03) · **Confidence:** High for the rule; Medium for the exact example wording (from reporting of the post)
- **Sources:** [Rewarding original creators on Facebook](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/), Meta Newsroom, 2026-03, accessed 2026-12-20 (via search summary). [Meta defines 'original' content, tests protection tools](https://www.mediapost.com/publications/article/413530/meta-defines-original-content-tests-content-pro.html), MediaPost, 2026-03, accessed 2026-12-20 (via search summary). [Meta adds more measures to ensure original creators get credit](https://www.socialmediatoday.com/news/meta-adds-more-measures-to-ensure-original-creators-get-credit/814764/), Social Media Today, 2026-03, accessed 2026-12-20 (via search summary). [Facebook makes it easier for creators to report impersonators](https://techcrunch.com/2026/03/13/facebook-makes-it-easier-for-creators-to-report-impersonators/), TechCrunch, 2026-03-13, accessed 2026-12-20 (via search summary).

### FBR-08: Cross-posting your own Instagram Reels to Facebook
- **What:** Instagram Reels can be shared to Facebook when both accounts are linked in the same Meta Accounts Center. Sharing a reel to Facebook is done from the Instagram app (Android or iPhone), per reel from the share screen or automatically via Accounts Center → Sharing across profiles. Instagram business accounts can only cross-post to a Facebook Page. Meta's help page says reels set to "recommend on Facebook" can be seen by anyone on Facebook. The feature has been available to everyone since August 2022 but "isn't available to everyone" per the help page.
- **How it works:** The same file appears on both apps under the creator's own accounts.
- **Why it matters:** Meta's unoriginal-content rules target reusing *other creators'* content without permission (FBR-06); nothing found says cross-posting your own reel is penalised. Whether a cross-posted reel ranks the same as a native Facebook upload is not documented.
- **When to use:** Low-effort reach extension for content that suits both audiences.
- **When NOT to use:** When the Facebook audience differs (older, more local, friend-network sharing; FBR-11), a re-cut with a different hook or caption may fit better than an identical cross-post. Check the destination (personal profile vs Page) to avoid posting to the wrong place.
- **Example:** A creator auto-shares Instagram Reels to their Facebook Page but re-writes captions on Facebook for an older audience that wants more context.
- **Evidence:** [V] for mechanics; [H] that own cross-posts are not penalised · **Confidence:** Medium
- **Sources:** [Share reels to Facebook (help centre)](https://help.instagram.com/iphone-app/459497729122868), Instagram Help Centre, accessed 2026-12-20 (via search summary). [Crossposting tools](https://creators.facebook.com/tools/crossposting), Facebook Creators, accessed 2026-12-20 (via search summary). [Meta adds ability for anyone to cross-post Instagram Reels to Facebook](https://petapixel.com/2022/08/17/meta-adds-ability-for-anyone-to-cross-post-instagram-reels-to-facebook), PetaPixel, 2022-08-17, accessed 2026-12-20 (via search summary).

---

## 4. Restrictions and recommendation eligibility

### FBR-09: Meta's Recommendation Guidelines and reduced distribution of problematic content
- **What:** Since 2020 Meta has published Recommendation Guidelines: content can be allowed on Facebook but not recommended. Categories reported include content users broadly dislike (clickbait, engagement bait, giveaways), low-quality or unoriginal content, sensitive health or finance content, regulated products, and false or misleading content. Meta's Transparency Center also documents how it lowers distribution of problematic content in Feed.
- **How it works:** Recommendation surfaces (including Reels) apply a stricter bar than the Community Standards. Facebook-side wording is close to Instagram's (see [IGR-23](./instagram-reels.md)).
- **Why it works:** Recommendations put content in front of people who did not choose to follow the source.
- **When to use:** Check whether your niche (supplements, finance tips, giveaways) falls into a non-recommendable category before investing in it.
- **When NOT to use:** Do not rely on engagement-bait captions ("share if you agree", "type AMEN") for Facebook's older audience; they are a listed low-quality pattern.
- **Example:** A money-tips Page avoids "guaranteed income" claims and giveaway posts on reels it wants recommended.
- **Evidence:** [V] (dated 2020-08; reduction policy current) · **Confidence:** Medium-High
- **Sources:** [Recommendation Guidelines](https://about.fb.com/news/2020/08/recommendation-guidelines/), Meta Newsroom, 2020-08, accessed 2026-12-20 (via search summary). [Facebook provides an overview of content that it looks to exclude from its recommendations](https://www.socialmediatoday.com/news/facebook-provides-an-overview-of-content-that-it-looks-to-exclude-from-its/584442), Social Media Today, 2020, accessed 2026-12-20 (via search summary). [Reducing the distribution of problematic content](https://transparency.meta.com/en-gb/enforcement/taking-action/lowering-distribution-of-problematic-content), Meta Transparency Center, accessed 2026-12-20 (via search summary).

### FBR-10: AI labels on Facebook: realistic AI must be disclosed; "AI-generated Page" label
- **What:** Meta may require an AI label on photorealistic video or realistic-sounding audio that was digitally created or altered. In December 2026 reporting on Instagram's crackdown on undisclosed realistic AI, Facebook was reported to be replacing its "AI creator" label with an "AI-generated Page" label for Pages that post content featuring AI-generated people.
- **How it works:** Self-disclosure plus Meta detection; Meta admits detection can miss content and make mistakes. Instagram's December 2026 rule removes unlabelled realistic AI from recommendations (see [IGR-26](./instagram-reels.md)); whether Facebook applies the identical recommendation penalty was not confirmed this session.
- **Why it works:** Facebook's older audience is a frequent target of realistic AI fakes; labels set expectations.
- **When to use:** Label AI voice clones, AI people and AI footage that could pass for real; Pages built around AI personas should expect a Page-level label.
- **When NOT to use:** Not needed for ordinary edits or obviously stylised animation (check current help page).
- **Example:** A storytelling Page using an AI-generated narrator avatar discloses it in the post and accepts the Page label.
- **Evidence:** [V] (dated 2026-12, reported) · **Confidence:** Medium
- **Sources:** [Instagram cracks down on undisclosed realistic AI-generated content](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/), TechCrunch, 2026-12-02, accessed 2026-12-20 (via search summary). [AI labels help page](https://help.instagram.com/761121959519495), Meta/Instagram Help Centre, accessed 2026-12-20 (via search summary).

---

## 5. Audience behaviour

### FBR-11: Facebook's audience is broader and older than Instagram's, and reaches every age group
- **What:** Pew Research Center's 2025 survey of 5,022 U.S. adults (fielded 2025-02-05 to 2025-06-18) found 71% of adults use Facebook and 84% use YouTube; these are the only platforms used by a majority of every age group. Daily Facebook visits are most likely among 30–49-year-olds (58%) and 50–64-year-olds (54%). By contrast, 80% of 18–29-year-olds use Instagram vs 19% of those 65 and older.
- **How it works:** Facebook's reach is spread across age groups, with daily habits strongest in mid-life adults; Instagram skews young.
- **Why it matters:** Hooks, references, pacing and captions that work for a 20-year-old Instagram audience can miss a 45-year-old Facebook viewer.
- **When to use:** On Facebook, lean into family, home, local, practical money and nostalgia topics; give slightly more context; captions in full sentences.
- **When NOT to use:** Do not assume Facebook is "only older people": Meta stated in 2024 that over 40 million young adults (US/Canada) use Facebook daily and that young adults are a strategic focus.
- **Example:** The same "renter's rights" explainer opens on Instagram with "Your landlord can't do this" and on Facebook with "If you rent, or your kids do, know this rule".
- **Evidence:** [M] (Pew: disclosed method, large sample; U.S. only) · **Confidence:** High for the U.S.; unknown elsewhere
- **Sources:** [Americans' social media use 2025](https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/), Pew Research Center, 2025-11-20, accessed 2026-12-20 (via search summary). [The future of Facebook](https://about.fb.com/news/2024/05/the-future-of-facebook/), Meta Newsroom (Tom Alison), 2024-05, accessed 2026-12-20 (via search summary). [Meta says the future of Facebook is young adults (again)](https://www.engadget.com/meta-says-the-future-of-facebook-is-young-adults-again-203500866.html), Engadget, 2024-05, accessed 2026-12-20 (via search summary).

### FBR-12: Sharing on Facebook runs through friends, chats and the social graph
- **What:** Facebook's product changes in 2025–2026 (friend bubbles, chat from a bubble, easier sharing of reels) push Reels discovery through friends and private messages. Secondary analyses of the system cards report sharing to WhatsApp or Messenger among predictions (FBR-04).
- **How it works:** A reel's spread on Facebook depends partly on whether friends react to it and send it to each other, not only on interest matching.
- **Why it works:** Facebook's graph is made of real-life connections (family, school, local community), so "send to someone I know" is a natural action.
- **When to use:** Content with a clear "who to send this to": a partner, a parent, a group chat, a local community.
- **When NOT to use:** Group-specific sharing mechanics (Facebook Groups) were not researched this session; do not assume Groups distribution follows Reels ranking.
- **Example:** "Three things to check before you buy a used car" framed for "send this to the friend who's car shopping".
- **Evidence:** [V] for features; [H] for the creative rule · **Confidence:** Medium
- **Sources:** [Finding and sharing reels on Facebook just got easier and more fun](https://about.fb.com/news/2025/10/finding-sharing-reels-facebook-just-got-easier-more-fun/), Meta Newsroom, 2025-10, accessed 2026-12-20 (via search summary). [Friend bubbles](https://engineering.fb.com/2026/03/18/ml-applications/friend-bubbles-enhancing-social-discovery-on-facebook-reels/), Meta Engineering, 2026-03-18, accessed 2026-12-20 (via search summary).

---

## 6. Monetisation and analytics

### FBR-13: Facebook Content Monetization: one programme, paid on qualified views, still invite-based
- **What:** In October 2024 Meta merged its three Facebook-funded programmes (In-stream ads, Ads on Reels, Performance bonus) into Facebook Content Monetization. Earnings are based on qualified views and cover Reels, Stories, photos and text posts. Facebook's page says the programme is invite-only, with invitations sent periodically and open enrolment planned.
- **How it works:** One dashboard, one payout; approximate earnings scale with qualified views. A search summary of Meta material states Meta paid nearly $3 billion to creators in 2025, 60% of it for Reels (figure from Meta; method not disclosed).
- **Why it matters:** Facebook is one of the few platforms paying per-view revenue for short video at scale, but only to admitted creators and only for content that passes originality rules (FBR-06/07).
- **When to use:** Check the Professional Dashboard for an invitation; keep content original to stay eligible.
- **When NOT to use:** Do not plan on a per-view rate; none was published in our sources.
- **Example:** A creator already posting original reels accepts the invitation and tracks qualified views per reel in the dashboard.
- **Evidence:** [V] (dated 2024-10; status as of 2026-03) · **Confidence:** Medium-High (the $3B figure is Meta's own and was seen only in a summary)
- **Sources:** [Monetize more content with Facebook's new streamlined program](https://about.fb.com/news/2024/10/monetize-content-facebook/), Meta Newsroom, 2024-10, accessed 2026-12-20 (via search summary). [Facebook Content Monetization](https://creators.facebook.com/tools/facebook-content-monetization), Facebook Creators, accessed 2026-12-20 (via search summary). [New tips to help you earn on Facebook Content Monetization](https://creators.facebook.com/blog/new-tips-to-help-you-earn-on-facebook-content-monetization), Facebook Creators blog, 2025, accessed 2026-12-20 (via search summary).

### FBR-14: Creator Fast Track (March 2026): guaranteed pay to attract creators from other platforms
- **What:** On 2026-03-18 Meta announced Creator Fast Track, reported as aimed at popular creators from TikTok and YouTube. Creators with 20,000 or more followers get three months of guaranteed pay for sharing eligible reels and immediate access to Facebook Content Monetization.
- **How it works:** A time-limited onboarding incentive on top of the standard programme. Exact eligibility (where the followers must be, which reels qualify) should be checked on the Meta page.
- **Why it matters:** Facebook is actively recruiting established short-form creators, which makes posting adapted versions of existing content to Facebook more attractive, as long as the content is the creator's own.
- **When to use:** Creators with an established audience elsewhere who own their content.
- **When NOT to use:** Not for accounts reposting others' work; originality rules still apply.
- **Example:** A TikTok creator with 60,000 followers applies, then posts native Facebook versions of their own videos without TikTok watermarks.
- **Evidence:** [V] (dated 2026-03) · **Confidence:** Medium (details via summary)
- **Sources:** [Creator Fast Track: a new way to quickly grow your audience and earn money on Facebook](https://about.fb.com/news/2026/03/creator-fast-track-grow-your-audience-earn-money-on-facebook/), Meta Newsroom, 2026-03-18, accessed 2026-12-20 (via search summary). [Facebook launches a new monetization program to attract popular creators from TikTok, YouTube](https://techcrunch.com/2026/03/18/facebook-launches-a-new-monetization-program-to-attract-popular-creators-from-tiktok-youtube/), TechCrunch, 2026-03-18, accessed 2026-12-20 (via search summary).

### FBR-15: Analytics: Professional Dashboard shows post-level penalties and reel performance
- **What:** Meta said creators can use post-level insights in the Professional Dashboard to see whether a post has been penalised for unoriginal content (July 2025). Content Monetization earnings are shown against qualified views (FBR-13).
- **How it works:** Penalty visibility gives an official alternative to guessing about "shadowbans".
- **Why it matters:** Diagnose originality problems before assuming a ranking change.
- **When to use:** After any unexplained drop in a reel's reach, check the post-level insight first, then compare watch-time and finish metrics with your typical reel ([analytics](./analytics.md)).
- **When NOT to use:** Facebook-specific Reels metric definitions (views, retention) were not researched in this session; do not assume they match Instagram's ([IGR-07, IGR-08](./instagram-reels.md)).
- **Example:** A Page sees a penalty flag on a compilation reel, deletes it and stops compilations.
- **Evidence:** [V] (dated 2025-07) · **Confidence:** Medium
- **Sources:** [Following YouTube, Meta announces crackdown on unoriginal Facebook content](https://techcrunch.com/2025/07/14/following-youtube-meta-announces-crackdown-on-unoriginal-facebook-content), TechCrunch, 2025-07-14, accessed 2026-12-20 (via search summary).

---

## Specs table

| Spec | Value | Source |
|------|-------|--------|
| Max length | No length limit for Reels on Facebook since the June 2025 change (previously 90 s) | Meta Newsroom 2025-06-17; TechCrunch 2025-06-17 (via search summary) |
| Format | No format restrictions; all new videos are classified as reels; Live is separate | Meta Newsroom 2025-06-17 (via search summary) |
| Aspect ratio | Vertical 9:16 is the full-screen Reels format; horizontal is accepted since 2025 | Format acceptance: Meta Newsroom 2025-06-17 (via search summary); recommended pixel spec not verified this session |
| Resolution / frame rate / file size | Not verified this session | — |
| Caption / hashtag limits | Not verified this session (Instagram's 5-hashtag cap is Instagram-only as far as found) | — |
| Cover image | Not verified this session | — |
| Safe zones | Meta publishes Reels safe-zone guidance for ads; percentages not verified this session | — |
| Monetisation basis | Qualified views; invite-only programme | Facebook Creators (via search summary) |
| Cross-posting | From Instagram app via Accounts Center; business accounts to Pages only | Instagram Help Centre (via search summary) |

---

## Adapting a video for Facebook Reels

1. **Upload a clean, original file.** No other app's watermark; your own footage or clearly transformed material (FBR-06, FBR-07).
2. **Open for the skip decision.** The card predicts watch vs skip; show the subject in the first second (FBR-02).
3. **Earn the finish.** A clear ending matters to the finish prediction; avoid padding now that length is unlimited (FBR-05).
4. **Write for a broader, older audience.** More context, fewer in-jokes, full-sentence captions, practical stakes (FBR-11).
5. **Design for friends and chats.** Make the "send to someone you know" reason obvious (FBR-03, FBR-12).
6. **Avoid engagement bait** ("share if you agree", "type YES"); it is a non-recommendable pattern (FBR-09).
7. **Label realistic AI** (FBR-10).
8. **Decide cross-post vs re-cut.** Auto cross-post from Instagram for shared-appeal content; re-cut hook and caption when the Facebook audience differs (FBR-08).
9. **Check the Professional Dashboard** for penalty flags and qualified views (FBR-13, FBR-15).
See [platform adaptation](../frameworks/platform-adaptation.md) for the cross-platform workflow.

---

## Myths and unverified claims

| Claim | Status | Notes |
|-------|--------|-------|
| "Facebook Reels must be under 90 seconds." | Outdated | No length limit since June 2025 (FBR-05). |
| "Adding my watermark makes a repost original." | False | Meta says it does not qualify (FBR-06). |
| "Reaction videos are banned." | False | Transformative commentary is allowed; pure watch-along reacting is unoriginal (FBR-07). |
| "Cross-posting from Instagram is penalised as duplicate content." | No evidence found | Rules target others' content without permission (FBR-08). |
| "The 'Andromeda' algorithm ranks organic Reels." | Unverified | Vendor blogs use this name; no Meta source in our research ties it to organic Reels ranking. |
| "Trending audio boosts Facebook Reels." | Unverified | Not among the card predictions seen this session. |
| "Facebook pays a fixed amount per 1,000 Reel views." | No evidence found | Earnings are based on qualified views; no rate published (FBR-13). |
| "Facebook only reaches people over 50." | False | Majority of every U.S. age group uses Facebook (FBR-11). |
| "Meta publishes signal weights." | False | Cards list top predictions and signals, not weights (FBR-01). |

---

---

## Additions (re-check 2026-12-20)

### FBR-18: Facebook Content Monetization is invite-only in 2026; Creator Fast Track targets creators from other platforms
- **What:** Facebook Content Monetization remains invite-only: creators can register interest in the Professional Dashboard (Monetization → Content Monetization), Meta has not published eligibility criteria, and third-party guides list conflicting thresholds. On 2026-03-18 Meta launched **Creator Fast Track** for established creators from other platforms: increased reach on eligible reels, three months of guaranteed pay for sharing eligible reels on Facebook, and immediate access to Content Monetization.
- **How it works:** Meta recruits creators who already have audiences elsewhere, which also rewards posting original reels natively on Facebook.
- **When to use:** Creators with an audience on TikTok/YouTube should check Fast Track eligibility; others register interest and post original reels consistently.
- **When NOT to use:** Do not rely on third-party threshold numbers; do not cross-post other creators' content (FBR unoriginal-content rules).
- **Evidence:** [V] (Meta newsroom via search summary) + [O] (third-party criteria) · **Confidence:** Medium
- **Sources:** [Creator Fast Track: a new way to quickly grow your audience and earn money on Facebook](https://about.fb.com/news/2026/03/creator-fast-track-grow-your-audience-earn-money-on-facebook/), Meta Newsroom, 2026-03-18 (via search summary); [Facebook launches a new monetization program to attract popular creators from TikTok, YouTube](https://techcrunch.com/2026/03/18/facebook-launches-a-new-monetization-program-to-attract-popular-creators-from-tiktok-youtube/), TechCrunch, 2026-03-18 (via search summary); [How to make money on Facebook in 2026](https://buffer.com/resources/how-to-make-money-on-facebook/), Buffer (via search summary). Accessed 2026-12-20.

### FBR-19: The Facebook Reels system card's named predictions (opened 2026-12-21)
- **What:** Meta's Transparency Center card for Facebook Reels (rendered and read 2026-12-21) describes the pipeline (gather inventory from followed and similar accounts plus a sequence model; apply input signals such as reel length, similarity and topic match; a lightweight model narrows the set; integrity processes; prediction models; rank by relevance score). The significant predictions it lists are: how long you're likely to watch a reel; how likely you are to keep watching reels after opening one in full screen; to click a reel in Feed to view it full screen; to like a reel; to **watch a reel rather than skip past it**; to **watch a reel to completion**; to ask to see less content like this; to hide a reel; to start a viewing session after clicking a reel rather than leaving; and to move on to the next reel. Input signals include total watch time from people who watched to the end, completions in Feed, view counts, topic match and the author. If Facebook and Instagram are in the same Meta account, Instagram activity (likes, saves, shares, comments, watches) can inform predictions.
- **Implication:** On Facebook, watching (not skipping, finishing, continuing the session) dominates the named predictions; shares and comments appear as input signals rather than named predictions.
- **Evidence:** [V] (official card opened 2026-12-21) · **Confidence:** High
- **Sources:** [Facebook Reels AI system](https://transparency.meta.com/features/explaining-ranking/fb-reels/), Meta Transparency Center, accessed 2026-12-21.

## Practical checklist

- Read the live Facebook Reels system card on transparency.meta.com before each quarterly planning cycle.
- Make the subject visible in the first second to reduce skip predictions; end with a clear payoff.
- Cut to the shortest version that completes the idea, even though length is unlimited.
- Post only your own footage or clearly transformed material; never compilations of downloaded clips.
- In commentary formats, add analysis, context or new information; do not just react on camera.
- Remove other platforms' watermarks by exporting a clean master.
- Write captions and hooks with more context for Facebook's broader, older audience.
- Frame each reel around someone the viewer would send it to.
- Drop engagement-bait prompts entirely.
- Label realistic AI visuals, voices or people.
- Check Professional Dashboard post-level insights for originality penalties after any reach drop.
- If invited, join Facebook Content Monetization; established creators should check Creator Fast Track terms.

---

## Sources

1. [Facebook Reels AI system (system card)](https://transparency.meta.com/features/explaining-ranking/fb-reels/), Meta Transparency Center, updated 2026-06-19, accessed 2026-12-20 (via search summary).
2. [Our approach to explaining ranking](https://transparency.meta.com/en-gb/features/explaining-ranking/), Meta Transparency Center, accessed 2026-12-20 (via search summary).
3. [How AI influences what you see on Facebook and Instagram](https://about.fb.com/news/2023/06/how-ai-ranks-content-on-facebook-and-instagram/), Meta Newsroom, 2023-06, accessed 2026-12-20 (via search summary).
4. [Finding and sharing reels on Facebook just got easier and more fun](https://about.fb.com/news/2025/10/finding-sharing-reels-facebook-just-got-easier-more-fun/), Meta Newsroom, 2025-10, accessed 2026-12-20 (via search summary).
5. [Friend bubbles: enhancing social discovery on Facebook Reels](https://engineering.fb.com/2026/03/18/ml-applications/friend-bubbles-enhancing-social-discovery-on-facebook-reels/), Meta Engineering, 2026-03-18, accessed 2026-12-20 (via search summary).
6. [Facebook improves Reels recommendations, adds friend bubbles](https://www.socialmediatoday.com/news/facebook-improves-reels-recommendations-friend-bubbles/802263/), Social Media Today, 2025-10, accessed 2026-12-20 (via search summary).
7. [Reverse-engineering the Reels algorithm](https://nuhmanpk.medium.com/reverse-engineering-the-reels-algorithm-what-meta-actually-publishes-and-what-everyone-else-is-60e0f836f688), Medium (independent author), accessed 2026-12-20 (via search summary).
8. [Facebook algorithm 2026: how feed and Reels rank posts](https://petalie.ai/learn/facebook-algorithm), Petalie (vendor blog), 2026, accessed 2026-12-20 (via search summary).
9. [Making it easier to create videos on Facebook](https://about.fb.com/news/2025/06/making-it-easier-create-videos-facebook/), Meta Newsroom, 2025-06-17, accessed 2026-12-20 (via search summary).
10. [Making it easier to create videos on Facebook](https://creators.facebook.com/blog/making-it-easier-to-create-videos-on-facebook), Facebook Creators blog, 2025-06, accessed 2026-12-20 (via search summary).
11. [Facebook announces that all videos on its platform will soon be shared as reels](https://techcrunch.com/2025/06/17/facebook-announces-that-all-videos-on-its-platform-will-soon-be-shared-as-reels), TechCrunch, 2025-06-17, accessed 2026-12-20 (via search summary).
12. [Facebook videos are all just going to be reels now](https://www.engadget.com/social-media/facebook-videos-are-all-just-going-to-be-reels-now-185807805.html), Engadget, 2025-06-17, accessed 2026-12-20 (via search summary).
13. [Combating unoriginal content](https://creators.facebook.com/blog/combating-unoriginal-content), Facebook Creators blog, 2025-07, accessed 2026-12-20 (via search summary).
14. [Following YouTube, Meta announces crackdown on unoriginal Facebook content](https://techcrunch.com/2025/07/14/following-youtube-meta-announces-crackdown-on-unoriginal-facebook-content), TechCrunch, 2025-07-14, accessed 2026-12-20 (via search summary).
15. [Meta follows YouTube in crackdown on unoriginal content](https://www.searchenginejournal.com/meta-follows-youtube-in-crackdown-on-unoriginal-content/551096/), Search Engine Journal, 2025-07, accessed 2026-12-20 (via search summary).
16. [Facebook cracking down on unoriginal content and AI replicas](https://www.socialmediatoday.com/news/facebook-cracking-down-unoriginal-content-ai-replicas/753001/), Social Media Today, 2025-07, accessed 2026-12-20 (via search summary).
17. [Rewarding original creators on Facebook](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/), Meta Newsroom, 2026-03, accessed 2026-12-20 (via search summary).
18. [Meta defines 'original' content, tests protection tools](https://www.mediapost.com/publications/article/413530/meta-defines-original-content-tests-content-pro.html), MediaPost, 2026-03, accessed 2026-12-20 (via search summary).
19. [Meta adds more measures to ensure original creators get credit](https://www.socialmediatoday.com/news/meta-adds-more-measures-to-ensure-original-creators-get-credit/814764/), Social Media Today, 2026-03, accessed 2026-12-20 (via search summary).
20. [Facebook makes it easier for creators to report impersonators](https://techcrunch.com/2026/03/13/facebook-makes-it-easier-for-creators-to-report-impersonators/), TechCrunch, 2026-03-13, accessed 2026-12-20 (via search summary).
21. [Share reels to Facebook (help centre)](https://help.instagram.com/iphone-app/459497729122868), Instagram Help Centre, accessed 2026-12-20 (via search summary).
22. [Crossposting](https://creators.facebook.com/tools/crossposting), Facebook Creators, accessed 2026-12-20 (via search summary).
23. [Meta adds ability for anyone to cross-post Instagram Reels to Facebook](https://petapixel.com/2022/08/17/meta-adds-ability-for-anyone-to-cross-post-instagram-reels-to-facebook), PetaPixel, 2022-08-17, accessed 2026-12-20 (via search summary).
24. [Recommendation Guidelines](https://about.fb.com/news/2020/08/recommendation-guidelines/), Meta Newsroom, 2020-08, accessed 2026-12-20 (via search summary).
25. [Facebook provides an overview of content that it looks to exclude from its recommendations](https://www.socialmediatoday.com/news/facebook-provides-an-overview-of-content-that-it-looks-to-exclude-from-its/584442), Social Media Today, 2020, accessed 2026-12-20 (via search summary).
26. [Reducing the distribution of problematic content](https://transparency.meta.com/en-gb/enforcement/taking-action/lowering-distribution-of-problematic-content), Meta Transparency Center, accessed 2026-12-20 (via search summary).
27. [Instagram cracks down on undisclosed realistic AI-generated content](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/), TechCrunch, 2026-12-02, accessed 2026-12-20 (via search summary).
28. [AI labels help page](https://help.instagram.com/761121959519495), Meta/Instagram Help Centre, accessed 2026-12-20 (via search summary).
29. [Americans' social media use 2025](https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/), Pew Research Center, 2025-11-20, accessed 2026-12-20 (via search summary).
30. [The future of Facebook](https://about.fb.com/news/2024/05/the-future-of-facebook/), Meta Newsroom (Tom Alison), 2024-05, accessed 2026-12-20 (via search summary).
31. [Meta says the future of Facebook is young adults (again)](https://www.engadget.com/meta-says-the-future-of-facebook-is-young-adults-again-203500866.html), Engadget, 2024-05, accessed 2026-12-20 (via search summary).
32. [Monetize more content with Facebook's new streamlined program](https://about.fb.com/news/2024/10/monetize-content-facebook/), Meta Newsroom, 2024-10, accessed 2026-12-20 (via search summary).
33. [Facebook Content Monetization](https://creators.facebook.com/tools/facebook-content-monetization), Facebook Creators, accessed 2026-12-20 (via search summary).
34. [New tips to help you earn on Facebook Content Monetization](https://creators.facebook.com/blog/new-tips-to-help-you-earn-on-facebook-content-monetization), Facebook Creators blog, 2025, accessed 2026-12-20 (via search summary).
35. [Creator Fast Track](https://about.fb.com/news/2026/03/creator-fast-track-grow-your-audience-earn-money-on-facebook/), Meta Newsroom, 2026-03-18, accessed 2026-12-20 (via search summary).
36. [Facebook launches a new monetization program to attract popular creators from TikTok, YouTube](https://techcrunch.com/2026/03/18/facebook-launches-a-new-monetization-program-to-attract-popular-creators-from-tiktok-youtube/), TechCrunch, 2026-03-18, accessed 2026-12-20 (via search summary).

---

## Open questions / gaps

- **Full system card.** Named predictions now recorded (FBR-19, read 2026-12-21); the "Reels chaining" card is not covered. Previous note: The complete list of Facebook Reels predictions and signals (and the "Reels chaining" card) needs reading on the live Transparency Center page; summaries were partial.
- **Survey model.** The reported January 2026 "User True Interest Survey" model is unconfirmed.
- **Specs.** Recommended resolution, frame rate, file size, caption and hashtag limits, cover and safe zones for Facebook Reels were not confirmed from Meta this session.
- **Facebook-specific metrics.** Definitions of views, retention and any skip-rate equivalent in Facebook insights were not researched.
- **Groups.** How Reels shared in Facebook Groups are distributed was not researched.
- **AI penalty parity.** Whether Facebook applies Instagram's December 2026 "no recommendations for unlabelled realistic AI" rule is unconfirmed.
- **Music and copyright.** Facebook's music licensing for Reels, Rights Manager and muting rules were not researched.
- **Monetisation status.** Content Monetization still invite-only (FBR-18); exact Creator Fast Track eligibility criteria not confirmed.
- **Cross-post ranking.** Whether a cross-posted Instagram reel is ranked identically to a native Facebook upload is undocumented; candidate for an experiment in `experiments/`.
- **Non-U.S. audience data.** Audience figures here are U.S.-only (Pew).
