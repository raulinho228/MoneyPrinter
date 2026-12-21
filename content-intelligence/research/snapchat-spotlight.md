# Snapchat Spotlight: Platform Intelligence
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: how Snapchat's Spotlight feed selects, restricts and pays for short videos, who watches it, and how to adapt a short video for it. · Related: [platform-algorithms](./platform-algorithms.md), [tiktok](./tiktok.md), [instagram-reels](./instagram-reels.md), [youtube-shorts](./youtube-shorts.md), [facebook-reels](./facebook-reels.md), [analytics](./analytics.md), [platform adaptation](../frameworks/platform-adaptation.md)

**How to read this file.** Findings follow the block format in [CONVENTIONS](../CONVENTIONS.md).
"Officially documented" = Snap newsroom (newsroom.snap.com), Snap terms and policy pages
(snap.com, values.snap.com), Snap creator site (creators.snap.com), Snap investor material.
"Creator observations" = third-party guides and practitioners.

**Research limits for this session.** Snap publishes much less about Spotlight ranking than
Meta or TikTok. help.snapchat.com Spotlight pages did not surface in searches, and pages could
not be opened directly (network policy). Claims were confirmed through search-result
summaries, marked "(via search summary)". Several official statements are old (2020–2021) and
are flagged as dated.

---

## 1. Recommendation system and ranking signals

### Officially documented

### SNP-01: Snap's stated Spotlight ranking factors: time watched, favourites, shares to friends
- **What:** When Spotlight launched (2020-11-23), Snap said its ranking looks at factors that show people are interested in a Snap, such as the amount of time spent watching it, whether it is favourited, and whether it is shared with friends. Snap also said it actively monitors for fraud so it only counts authentic engagement.
- **How it works:** Watch time is the passive signal; favouriting (saving) and sharing in Chat are active signals of value. Fake engagement is filtered out.
- **Why it works:** Snapchat is a messaging app first; a Snap that people send to friends is both a strong satisfaction signal and a distribution path.
- **When to use:** Design Spotlight videos to be watched through and sent in Chat ("this is us", "look at this").
- **When NOT to use:** Do not buy views or use engagement pods; Snap says it filters inauthentic engagement.
- **Example:** A 20-second clip of a dog "helping" with groceries ends on a punchline that makes viewers send it to the friend who has the same dog.
- **Evidence:** [V] (dated 2020-11) · **Confidence:** Medium (the only ranking description Snap has published that we found; may not reflect today's system)
- **Sources:** [Rewarding creativity (Spotlight launch)](https://newsroom.snap.com/rewarding-creativity), Snap Newsroom, 2020-11-23, accessed 2026-12-20 (via search summary).

### SNP-02: Snap may decline to recommend based on moderation history, user feedback, engagement signals or editorial discretion
- **What:** Snap's Content Guidelines for Recommendation Eligibility say Snap moderates with a blend of technology and human review and may restrict or decline to recommend any content based on moderation history, user feedback, engagement signals or its own editorial discretion. Accounts that repeatedly violate non-severe harms, or the eligibility guidelines, may have their reach reduced.
- **How it works:** Recommendation is a privilege layered on top of the Community Guidelines, with account-level consequences for repeat issues. Third-party guides add that each Spotlight submission is reviewed before it can appear on Spotlight.
- **Why it works:** Spotlight shows public content to strangers, including teens, so Snap applies a higher bar than in private messaging.
- **When to use:** Keep a clean record on your public profile; one borderline post can affect the reach of later posts.
- **When NOT to use:** Do not treat a non-recommended Snap as "shadowbanned" without checking the guidelines first.
- **Example:** A prank creator stops posting staged "fake injury" pranks after two get no Spotlight distribution, and the account's later Snaps recover.
- **Evidence:** [V] (guidelines released 2024-05-13 per a localised copy) · **Confidence:** Medium-High
- **Sources:** [Content Guidelines for Recommendation Eligibility](https://snap.com/content-recommendation-guidelines), Snap, 2024-05-13, accessed 2026-12-20 (via search summary). [Content Recommendation Eligibility (Snap Values)](https://values.snap.com/policy/content-guidelines-recommendation-eligibility), Snap, accessed 2026-12-20 (via search summary).

### Creator observations

### SNP-03: "Completion rate is the strongest predictor" and fixed view-batch numbers are unverified
- **What:** Third-party guides claim completion rate is the strongest predictor of continued distribution and give orderings of lesser factors (categories, creator info, device, region, friends' engagement). One guide lists possible inputs such as personalisation, age and location, user feedback, engagement signals and moderation history.
- **How it works:** These lists overlap with Snap's official statements (SNP-01, SNP-02) but add rankings Snap has not published.
- **Why it matters:** The parts that match Snap's text (watch time, shares, favourites, moderation history, user feedback) are usable; the orderings and weights are not.
- **When to use:** Use watch time and shares as your primary Spotlight KPIs.
- **When NOT to use:** Do not cite any weight or "batch" size as Snap fact.
- **Example:** n/a.
- **Evidence:** [O] (vendor/third-party blogs) · **Confidence:** Low
- **Sources:** [Snapchat Spotlight algorithm](https://watsspace.com/blog/snapchat-spotlight-algorithm/), WatsSpace (blog), accessed 2026-12-20 (via search summary). [How Snapchat Spotlight works (2026)](https://www.documentarytube.com/blog/how-snapchat-spotlight-works-the-tiktok-like-feature-explained-2026/), DocumentaryTube (blog), 2026, accessed 2026-12-20 (via search summary).

---

## 2. Content restrictions and recommendation eligibility

### SNP-04: The Recommendation Eligibility Guidelines cover Spotlight, Discover and Snap Map
- **What:** The guidelines apply when public content may be recommended beyond a creator's friends or subscribers on surfaces such as Spotlight, Discover or Snap Map (Snap applies similar guidelines to Lenses). Snap separates "sensitive" content (not necessarily violating, but possibly unwelcome to some users), which it may avoid recommending to certain Snapchatters based on age, location, preferences or other criteria.
- **How it works:** Content can be: removed (violates Community Guidelines), allowed but not recommended, or recommended only to some audiences (sensitive). Ineligible examples found: poor video quality; flashing or strobing effects without a warning; unreadable text on partner tiles; off-platform links; promotion of accounts on other messaging or social platforms (the summary mentions exceptions for attributed content that adds original commentary; check the primary page for the exact scope). Political content is eligible for Spotlight recommendation only from trusted, pre-approved partners or Snap Star creators.
- **Why it works:** A young audience (SNP-10) and a public discovery feed push Snap to restrict sensitive and commercial-promotion content.
- **When to use:** Before posting, remove "follow me on [other app]" end cards, links and handles from the video; add warnings before strobe effects; keep image quality high.
- **When NOT to use:** Do not plan political commentary for Spotlight discovery unless you are an approved partner or Snap Star.
- **Example:** A creator re-exports a TikTok-origin video without the TikTok end card and without "link in bio" text before submitting to Spotlight.
- **Evidence:** [V] (dated 2024-05) · **Confidence:** Medium-High (pages fragmented in search results)
- **Sources:** [Content Guidelines for Recommendation Eligibility](https://snap.com/content-recommendation-guidelines), Snap, 2024-05-13, accessed 2026-12-20 (via search summary). [Recommendation eligibility: quality (Snap Values)](https://values.snap.com/policy/content-guidelines-recommendation-eligibility/recommendation-eligibility/quality?lang=en-GB), Snap, accessed 2026-12-20 (via search summary).

### SNP-05: Who can submit, and what a submission must be
- **What:** Snap's Spotlight Submission and Revenue Terms govern submissions. Third-party guides add: in the U.S., you must be 13 or older; Snaps must follow the Community Guidelines and be suitable for a broad audience; attachments and URLs are not allowed on Spotlight Snaps; a moderator reviews a Snap before it can appear on Spotlight.
- **How it works:** Spotlight is opt-in per Snap (you choose to submit it), not automatic for every public Story.
- **Why it matters:** Links that work on Stories will not carry over to Spotlight.
- **When to use:** Put calls to action inside the Snapchat ecosystem (subscribe to your public profile) rather than off-platform links.
- **When NOT to use:** Do not submit Snaps that depend on a link to make sense.
- **Example:** A recipe creator ends with "subscribe for part 2" rather than "recipe at link in bio".
- **Evidence:** [V] for the terms' existence; [O] for the specific requirements (third-party, partly dated 2021–2022) · **Confidence:** Medium
- **Sources:** [Snap Spotlight Submission and Revenue Terms](https://snap.com/terms/spotlight-terms), Snap, accessed 2026-12-20 (via search summary). [Spotlight terms updates](https://www.snap.com/terms/spotlight-terms-updates), Snap, accessed 2026-12-20 (via search summary). [How to submit to Spotlight](https://creators.snap.com/learn-shine-in-the-spotlight-how-to-submit-to-spotlight), Snap Creators, accessed 2026-12-20 (via search summary). [What is Snapchat Spotlight and how to submit one](https://www.online-tech-tips.com/what-is-snapchat-spotlight-and-how-to-submit-one/), Online Tech Tips, accessed 2026-12-20 (via search summary).

---

## 3. Length and format

### SNP-06: Spotlight lifted its 60-second cap in March 2024: record up to 3 minutes, upload up to 5 minutes
- **What:** On 2024-03-28 Snap announced that the maximum length for video Snaps recorded in the camera was extended to three minutes, and that users can upload videos up to five minutes long to Chats, Stories and Spotlight. Spotlight had previously been limited to 60 seconds.
- **How it works:** Longer uploads are allowed; the 2025 monetisation programme pays specifically for Spotlight videos over one minute (SNP-07), which gives creators a reason to go past 60 seconds when the content supports it.
- **Why it matters:** Older guides (5–60 seconds) are out of date.
- **When to use:** Use 60–180 seconds for stories, tutorials and episodic content that hold attention; keep quick gags short.
- **When NOT to use:** Do not stretch a 15-second joke past a minute just to meet the monetisation threshold; watch time is what Snap ranks on (SNP-01).
- **Example:** A travel creator posts a 75-second "48 hours in Lisbon on €100" with a running budget counter, and a 12-second "the view from the tram" clip separately.
- **Evidence:** [V] (dated 2024-03; supersedes the 60-second limit) · **Confidence:** High
- **Sources:** [More ways to create and personalize with Snaps, Stories, Spotlight and Bitmoji](https://newsroom.snap.com/new-creative-and-personalization-features), Snap Newsroom, 2024-03-28, accessed 2026-12-20 (via search summary). [Snapchat adds generative AI Lenses, longer video uploads and more](https://www.socialmediatoday.com/news/snapchat-adds-new-generative-ai-lenses-longer-video-uploads-and-more/711706/), Social Media Today, 2024-03, accessed 2026-12-20 (via search summary). Superseded value: [What is Snapchat Spotlight](https://filmora.wondershare.com/more-tips/what-is-snapchat-spotlight.html), Wondershare Filmora (blog), accessed 2026-12-20 (via search summary).

---

## 4. Monetisation

### SNP-07: Unified Monetization Program (from 2025-02-01): Stories and Spotlight ads, high eligibility bar
- **What:** Snap announced on 2024-12-16 a unified creator monetisation programme combining the Stories and Spotlight revenue-share schemes. From 2025-02-01, eligible creators can monetise Spotlight videos longer than one minute, with ads placed in or around them, as well as Stories.
- **How it works:** Reported eligibility: 50,000 followers; posting at least 25 times a month to Saved Stories or Spotlight; and, in the last 28 days, one of 12,000 hours of view time, 10 million Snap views, or 1 million Spotlight views. Coverage notes some requirements are higher than the old Spotlight bar.
- **Why it matters:** Spotlight income now requires an established, frequent-posting creator; one-off viral Snaps no longer pay on their own (SNP-08).
- **When to use:** Creators planning Snapchat as a revenue channel need volume (25+ posts per month) and over-one-minute Spotlight videos.
- **When NOT to use:** New creators should treat Spotlight as an audience-building surface, not income.
- **Example:** A comedy creator builds a weekly rhythm of daily Stories plus several 70–90-second Spotlight sketches to meet the posting requirement.
- **Evidence:** [V] (dated 2024-12; effective 2025-02) · **Confidence:** High for structure; Medium for exact thresholds (reported by press, check current terms)
- **Sources:** [Snapchat introduces new, unified monetization program for creators](https://newsroom.snap.com/snapchat-new-creator-monetization), Snap Newsroom, 2024-12-16, accessed 2026-12-20 (via search summary). [Snapchat introduces a unified monetization program for creators](https://techcrunch.com/2024/12/16/snapchat-introduces-a-unified-monetization-program-for-creators), TechCrunch, 2024-12-16, accessed 2026-12-20 (via search summary). [Snap will expand ad revenue sharing to creators on Spotlight](https://www.engadget.com/social-media/snap-will-expand-ad-revenue-sharing-to-creators-on-spotlight-193029473.html), Engadget, 2024-12, accessed 2026-12-20 (via search summary). [Snap overhauls creator monetization, raises performance bar](https://searchengineland.com/snap-creator-monetization-449379), Search Engine Land, 2024-12, accessed 2026-12-20 (via search summary).

### SNP-08: Spotlight Rewards (per-Snap payouts) ended January 2025
- **What:** Spotlight launched in November 2020 with Snap paying out a total of $1 million a day to the best-performing Snaps. That model was later replaced by the Spotlight Rewards programme, which Snap's terms say ended on 2025-01-31 (Engadget reported 2025-01-30) when the unified programme began.
- **How it works:** Old model: pay for individual viral Snaps. New model: ad revenue share for qualifying creators (SNP-07).
- **Why it matters:** Guides that promise "get paid for a viral Snap" describe a superseded system.
- **When to use:** Historical context only.
- **When NOT to use:** Do not plan around per-Snap rewards.
- **Example:** n/a.
- **Evidence:** [V] (superseded; end date contested by one day between sources) · **Confidence:** High
- **Sources:** [Snap Spotlight Submission and Revenue Terms](https://snap.com/terms/spotlight-terms), Snap, accessed 2026-12-20 (via search summary). [Snapchat introduces a unified monetization program for creators](https://techcrunch.com/2024/12/16/snapchat-introduces-a-unified-monetization-program-for-creators), TechCrunch, 2024-12-16 (via search summary). [Snapchat takes on TikTok: Snap launches Spotlight, will pay creators over $1M daily](https://www.yahoo.com/entertainment/snapchat-takes-tiktok-snap-launches-140041818.html), Yahoo, 2020-11, accessed 2026-12-20 (via search summary).

### SNP-09: Spotlight Challenges: prizes for using specific Lenses, Sounds or #Topics
- **What:** Announced 2021-10-06, Spotlight Challenges reward top Spotlight entries that use a particular Lens, Sound or #Topic. Snap's page set a minimum prize of $250; launch reporting gave prize pools of about $1,000–$25,000 with roughly three to five winners per challenge. Entries were judged on originality and creativity, use of Snapchat tools, point of view and "entertainment value". Challenges appear on the Trending page in Spotlight. Each challenge has a Challenge Page stating the contest period and prizes under Snap's Official Rules. At launch it was U.S.-only, for users over 16.
- **How it works:** A creative prompt plus prize, judged editorially rather than by views alone.
- **Why it works:** Prompts concentrate creation around Snap's own tools (Lenses, Sounds), which keeps content native.
- **When to use:** When a live challenge matches your niche; use Snap-native tools prominently.
- **When NOT to use:** Do not rely on challenges as income; whether the programme runs in the same form in 2026 was not confirmed.
- **Example:** A challenge built around a new Lens: a creator builds a 30-second mini-story where the Lens effect is the twist, not decoration.
- **Evidence:** [V] (dated 2021-10) · **Confidence:** Medium (current status unknown)
- **Sources:** [Spotlight Challenges](https://newsroom.snap.com/spotlight-challenges/), Snap Newsroom, 2021-10-06, accessed 2026-12-20 (via search summary). [Spotlight Challenges official rules](https://snap.com/terms/spotlight-challenges-official-rules), Snap, accessed 2026-12-20 (via search summary). [Snapchat revamps creator payouts by offering chance to win prizes with Spotlight Challenges](https://techcrunch.com/2021/10/06/snapchat-revamps-creator-payouts-by-offering-chance-to-win-prizes-with-spotlight-challenges), TechCrunch, 2021-10-06, accessed 2026-12-20 (via search summary). [Snapchat unveils Spotlight Challenges, touting $25,000 max prize pools](https://tubefilter.com/2021/10/06/snapchat-spotlight-challenges-25000-max-prize/), Tubefilter, 2021-10-06, accessed 2026-12-20 (via search summary).

---

## 5. Audience behaviour

### SNP-10: Snapchat's audience skews young: Snap claims 90% of 13–24s and 75% of 13–34s in 25+ countries
- **What:** Snap's advertising materials say Snapchat reaches 90% of 13–24-year-olds and 75% of 13–34-year-olds in 25+ countries (Snap internal data, Q4 2023; method: monthly active users divided by 2021 population estimates). Snap's 2025 "Snapchat Generation" report repeats 75% of 13–34s and cites 900 million monthly active users. Independently, Pew Research Center's autumn 2025 survey of 1,458 U.S. teens (13–17) found 55% use Snapchat, more girls (61%) than boys (49%).
- **How it works:** The audience is teens and young adults who use Snapchat mainly to message friends.
- **Why it matters:** References, humour, music and pacing should suit a 13–24 audience; content must also be suitable for minors (SNP-04).
- **When to use:** School, first jobs, friendships, dating, gaming, pop culture, "relatable" humour.
- **When NOT to use:** Content aimed at older professionals or parents usually belongs on Facebook or LinkedIn instead.
- **Example:** A study-tips creator frames a memory technique as "how to remember a whole history unit the night before" for Spotlight.
- **Evidence:** [V] for Snap's own reach claims (self-reported, advertiser-facing); [M] for Pew (disclosed method, U.S. only) · **Confidence:** Medium-High
- **Sources:** [Snapchat for business / ads](https://www.Snapchat.com/ads), Snap, accessed 2026-12-20 (via search summary). [Snapchat Generation report](https://newsroom.snap.com/snapchat-generation-report), Snap Newsroom, 2025-06-11, accessed 2026-12-20 (via search summary). [Americans' social media use 2025 (incl. teen survey)](https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/), Pew Research Center, 2025-11-20, accessed 2026-12-20 (via search summary).

### SNP-11: Spotlight is growing in creators and viewers in 2026, while total DAU is flat
- **What:** Reporting on Snap's Q3 2026 results: 495 million daily active users (493 million in Q2), with all growth outside North America and Europe; the number of people posting to Spotlight grew about 130% year over year and Spotlight daily active viewers about 40%. In Q1 2026 total time spent watching Spotlight rose 11% year over year. Snap said global monthly active users will become its primary audience metric from Q1 2027 results.
- **How it works:** More creators are competing for a viewer base growing more slowly than the creator base.
- **Why it matters:** Supply is rising faster than demand; differentiation and quality matter more each quarter.
- **When to use:** Plan for international (Rest-of-World) audiences where Snapchat growth is.
- **When NOT to use:** Do not quote these numbers without checking Snap's investor letter.
- **Example:** n/a.
- **Evidence:** [V] (company-reported results, via press) · **Confidence:** Medium (figures seen in search summaries of press reports, not in the investor letter)
- **Sources:** [Snapchat posts modest user increase in Q3](https://socialmediatoday.com/news/snapchat-posts-modest-user-increase-in-q3/873823), Social Media Today, 2026-11, accessed 2026-12-20 (via search summary). [Snap Q3 ad growth falls below targets](https://www.mediapost.com/publications/article/419256/snap-q3-ad-growth-falls-below-targets.html), MediaPost, 2026-11, accessed 2026-12-20 (via search summary). [Snap Q3 2026 deep dive](https://stockstory.org/us/stocks/nyse/snap/news/earnings-call/snap-q3-2026-deep-dive-advertising-softness-ai-gains-and-shifting-engagement-metrics), StockStory, 2026-11, accessed 2026-12-20 (via search summary). [Snap Inc. Q1 2026 investor letter (Form 8-K)](https://www.sec.gov/Archives/edgar/data/0001564408/000156440826000024/snapincq12026investorlet.htm), Snap Inc. / SEC, 2026, accessed 2026-12-20 (via search summary).

### SNP-12: Design for the Chat send: Snapchat's distribution is friend-to-friend
- **What:** "Shared with friends" is one of the three ranking factors Snap named (SNP-01), and Snapchat's core use is messaging between close friends.
- **How it works:** A send in Chat is a satisfaction signal and also puts the Snap in front of the friend directly.
- **Why it works:** Close-friend networks share inside jokes and "this is so you" content.
- **When to use:** Relatable situations, friend-group humour, "tag the friend who…" ideas expressed through the content itself.
- **When NOT to use:** Do not add "send this to 5 friends" text; that is engagement bait.
- **Example:** "Every friend group has one person who…" sketches, with each character instantly recognisable.
- **Evidence:** [V] for the ranking factor; [H] for the creative rule · **Confidence:** Medium
- **Sources:** [Rewarding creativity (Spotlight launch)](https://newsroom.snap.com/rewarding-creativity), Snap Newsroom, 2020-11-23, accessed 2026-12-20 (via search summary).

---

## 6. Topics with little or no official guidance found this session

| Topic | Status |
|-------|--------|
| Originality / reposted or watermarked content | No Spotlight-specific originality rule found beyond the ban on promoting other platforms (SNP-04) and the Challenges' "originality" judging criterion (SNP-09). Gap. |
| AI-content labelling on Spotlight | Not researched this session. Gap. |
| Music and copyright | Not researched (Snap offers in-app Sounds; licensing rules not checked). Gap. |
| Analytics for Spotlight | Not researched this session. Gap. |
| Search and #Topics | #Topics exist (SNP-09) but how they affect discovery was not documented. Gap. |
| Posting frequency | Only the monetisation requirement of 25 posts/month (SNP-07). |

---

## Specs table

| Spec | Value | Source |
|------|-------|--------|
| Max length (camera recording) | 3 minutes (since March 2024) | Snap Newsroom 2024-03-28 (via search summary) |
| Max length (upload) | 5 minutes for Chats, Stories and Spotlight | Snap Newsroom 2024-03-28 (via search summary) |
| Old limits (superseded) | 5–60 seconds | Third-party guides, dated (via search summary) |
| Monetisable Spotlight length | At least 30 seconds (current help page, opened 2026-12-21); the 2024 newsroom said longer than 1 minute (superseded) | [About Snapchat's Monetization Program](https://help.snapchat.com/hc/en-us/articles/14669003687444-About-Snapchat-s-Monetization-Program) |
| Orientation | Portrait (vertical) | Third-party guide (via search summary); official pixel spec not verified this session |
| Links / attachments | Not allowed on Spotlight Snaps; off-platform links ineligible for recommendation | Snap recommendation guidelines 2024-05-13; third-party guide (via search summary) |
| Strobe / flashing | Needs a warning or is ineligible | Snap recommendation guidelines (via search summary) |
| Minimum age to submit (U.S.) | 13 | Third-party guide (via search summary) |
| Caption / #Topic limits, cover, safe zones | Not verified this session | — |
| Monetisation eligibility | 50k followers; 25 posts/month; one 28-day view threshold | Snap Newsroom / TechCrunch 2024-12-16 (via search summary) |

---

## Adapting a video for Snapchat Spotlight

1. **Strip off-platform promotion.** Remove other apps' watermarks, end cards, handles and "link in bio" text (SNP-04, SNP-05).
2. **Write for 13–24.** Check references, slang and humour against a young audience; keep it suitable for minors (SNP-10).
3. **Make it sendable in Chat.** Relatable, friend-group framing (SNP-01, SNP-12).
4. **Choose length by goal.** Under 60 seconds for quick gags; over 60 seconds when you are in the monetisation programme and the content holds attention (SNP-06, SNP-07).
5. **Use Snap-native tools** (Lenses, Sounds, #Topics), especially for Challenges (SNP-09).
6. **Keep quality high** and add warnings before flashing effects (SNP-04).
7. **Avoid political content** unless you are an approved partner (SNP-04).
8. **Submit to Spotlight explicitly** and expect review before distribution (SNP-05).
See [platform adaptation](../frameworks/platform-adaptation.md).

---

## Myths and unverified claims

| Claim | Status | Notes |
|-------|--------|-------|
| "Snap pays $1 million a day to top Spotlight Snaps." | Superseded | 2020 launch model; Spotlight Rewards ended Jan 2025 (SNP-08). |
| "Spotlight videos must be under 60 seconds." | Outdated | 3 min record / 5 min upload since March 2024 (SNP-06). |
| "Completion rate is the #1 Spotlight signal." | Unverified | Snap names time watched, favourites, shares (SNP-01, SNP-03). |
| "Any viral Snap earns money." | False since Feb 2025 | Eligibility bar applies (SNP-07). |
| "Adding a link or handle to another app is fine." | False for recommendation | Off-platform promotion is ineligible (SNP-04). |
| "Snapchat is only for teens." | Partly false | Snap claims 75% of 13–34s; skew is young, not teen-only (SNP-10). |

---

---

## Additions (re-check 2026-12-20)

### SNP-15: Unified monetisation (from 2025-02-01) is invite-only with high thresholds (partly superseded by SNP-18)
- **What:** Snap's Unified Monetization Program replaced Spotlight Rewards (which ended 2025-01-31) from 2025-02-01. Snap's December 2024 announcement listed at least **50,000 followers**, at least **25 posts per month** to Saved Stories or Spotlight, and posting on at least **10 of the last 28 days**; view-time thresholds are reported differently by different outlets (e.g. 12,000 or 15,000 hours of view time in 28 days, one source citing at least 3,000 from Spotlight). Invitations are sent to qualifying creators; meeting the criteria does not guarantee entry. ~~Spotlight videos must be longer than 1 minute to be monetised~~ (superseded: the current help page says at least 30 seconds, and gives the view-time criterion as 15,000 hours in 28 days with 3,000 from Spotlight — see SNP-18).
- **How it works:** Revenue comes from ads inserted in eligible Stories and Spotlight videos.
- **When to use:** Plan Spotlight as reach for creators below the bar; for monetisation, the volume requirement (25+ posts/month) shapes the production plan.
- **When NOT to use:** Do not quote a single view-time figure as official until confirmed on Snap's help page.
- **Evidence:** [V] (Snap Newsroom via search summary) (contested on view-time figures) · **Confidence:** Medium
- **Sources:** [Snapchat introduces new, unified monetization program for creators](https://newsroom.snap.com/snapchat-new-creator-monetization), Snap Newsroom, 2024-12-16 (via search summary); [Snapchat introduces a unified monetization program for creators](https://techcrunch.com/2024/12/16/snapchat-introduces-a-unified-monetization-program-for-creators), TechCrunch, 2024-12-16 (via search summary); [Snapchat is changing how creators earn money](https://www.tubefilter.com/2024/12/16/snapchat-new-monetization-program-shutting-down-spotlight-rewards/), Tubefilter, 2024-12-16 (via search summary). Accessed 2026-12-20.

### SNP-16: Snap's recommendation guidelines reward "authentic, human-made content"; reposts must be transformed
- **What:** Snap's Content Guidelines for Recommendation Eligibility apply to recommended surfaces including Spotlight; they state that newsworthy, educational or satirical value does not by itself make content eligible everywhere, that accounts are evaluated holistically, and that Snap's ranking "rewards authentic, human-made content". Snap's Creator Monetization Policy requires reactions to respond to the reposted material (generic reactions don't count). No official Snap statement about other apps' watermarks was found; the claim that watermarked clips are down-ranked comes from third-party blogs ([O]).
- **When to use:** Post original material; when reacting to or reusing content, add substantial commentary or transformation.
- **When NOT to use:** Do not mass-produce AI or template content for Spotlight expecting distribution.
- **Evidence:** [V] (Snap policy pages via search summary) + [O] (watermark claim) · **Confidence:** Medium
- **Sources:** [Content Guidelines for Recommendation Eligibility](https://snap.com/content-recommendation-guidelines), Snap (via search summary); [Creator Monetization Policy](https://values.snap.com/policy/creator-monetization-policy), Snap (via search summary); [Spotlight Terms](https://snap.com/terms/spotlight-terms), Snap (via search summary). Accessed 2026-12-20.

### SNP-17: Snap's current official description of Spotlight ranking (help page)
- **What:** Snap's help page "How We Rank Content on Spotlight" (opened 2026-12-21) says the indicators that "tend to have the highest importance" for Spotlight are: the viewer's country, language, age and gender (to show local, appropriate content); content or creators similar to what the viewer has been watching or engaging with; information about the content such as posted location, language and hashtags; and content the viewer chose to hide or report. Lower-importance indicators include preferred content categories and information about the creator (country, language, and whether the creator is liked by similar users). Predictions produce a score per item; ranking then applies "further adjustments and limits so a diverse range of content is shown." Users are grouped with similar users in their age group. This supersedes the 2020 statement as the current description (SNP-01).
- **How to use it:** Localise (language, location tag), use accurate #topics/hashtags, and expect early distribution to similar-demographic viewers.
- **Evidence:** [V] (official help page opened 2026-12-21) · **Confidence:** High
- **Sources:** [How We Rank Content on Spotlight](https://help.snapchat.com/hc/en-us/articles/8961653169940-How-We-Rank-Content-on-Spotlight), Snapchat Support, accessed 2026-12-21.

### SNP-18: Official monetisation and posting rules (help pages, current)
- **What:** Snap's "About Snapchat's Monetization Program" page (opened 2026-12-21): invitation criteria are at least **50,000 followers** and **15,000 hours of view time over the last 28 days, with at least 3,000 of those hours from Spotlight**, age 18+ (or local majority), and original, advertiser-friendly content; ads are served mainly according to time spent watching a creator's Stories and Spotlights; **"In order for Spotlight videos to be eligible to earn revenue, they must be at least 30 seconds long"**; from **2026-05-07** creators must keep at least **100 hours of Total Spotlight View Time over 28 days** to qualify for maximum Creator Rewards (shown under "Daily Rewards Eligibility" in Insights). "How do I post Snaps to Spotlight?": the Post button appears for users 16+, in enabled regions, for videos **5 seconds or longer**; an **"Add AI Label"** toggle is provided for AI-made content; posts are also shared to the creator's Story by default.
- **Supersedes:** the "> 1 minute" monetisable length (2024 newsroom) and the conflicting view-time figures in SNP-15.
- **Evidence:** [V] (official help pages opened 2026-12-21) · **Confidence:** High
- **Sources:** [About Snapchat's Monetization Program](https://help.snapchat.com/hc/en-us/articles/14669003687444-About-Snapchat-s-Monetization-Program); [How do I post Snaps to Spotlight?](https://help.snapchat.com/hc/en-us/articles/7012288096532-How-do-I-post-Snaps-to-Spotlight). Snapchat Support, accessed 2026-12-21.

## Practical checklist

- Export a clean file with no other platform's watermark, handle or end card.
- Remove links and "follow me on…" calls to action before submitting.
- Optimise for watch time, favourites and Chat sends; track them as primary KPIs.
- Frame content around friend-group relatability for a 13–24 audience.
- Keep everything suitable for minors; add warnings before flashing effects.
- Keep quick gags short; use 60–180 seconds only when attention holds.
- If monetising, plan 25+ posts per month across Saved Stories and Spotlight and prefer over-one-minute Spotlight videos.
- Check the Trending page for Spotlight Challenges that fit your niche and use the named Lens or Sound prominently.
- Avoid political content on Spotlight unless approved.
- Maintain a clean public-profile record; repeated borderline posts reduce account reach.
- Re-check Snap's Spotlight terms and recommendation guidelines before relying on any value in this file.

---

## Sources

1. [Rewarding creativity (Spotlight launch)](https://newsroom.snap.com/rewarding-creativity), Snap Newsroom, 2020-11-23, accessed 2026-12-20 (via search summary).
2. [Content Guidelines for Recommendation Eligibility](https://snap.com/content-recommendation-guidelines), Snap, 2024-05-13, accessed 2026-12-20 (via search summary).
3. [Content Recommendation Eligibility (Snap Values)](https://values.snap.com/policy/content-guidelines-recommendation-eligibility), Snap, accessed 2026-12-20 (via search summary).
4. [Recommendation eligibility: quality (Snap Values)](https://values.snap.com/policy/content-guidelines-recommendation-eligibility/recommendation-eligibility/quality?lang=en-GB), Snap, accessed 2026-12-20 (via search summary).
5. [Snapchat Spotlight algorithm](https://watsspace.com/blog/snapchat-spotlight-algorithm/), WatsSpace (blog), accessed 2026-12-20 (via search summary).
6. [How Snapchat Spotlight works (2026)](https://www.documentarytube.com/blog/how-snapchat-spotlight-works-the-tiktok-like-feature-explained-2026/), DocumentaryTube (blog), 2026, accessed 2026-12-20 (via search summary).
7. [Snap Spotlight Submission and Revenue Terms](https://snap.com/terms/spotlight-terms), Snap, accessed 2026-12-20 (via search summary).
8. [Spotlight terms updates](https://www.snap.com/terms/spotlight-terms-updates), Snap, accessed 2026-12-20 (via search summary).
9. [How to submit to Spotlight](https://creators.snap.com/learn-shine-in-the-spotlight-how-to-submit-to-spotlight), Snap Creators, accessed 2026-12-20 (via search summary).
10. [What is Snapchat Spotlight and how to submit one](https://www.online-tech-tips.com/what-is-snapchat-spotlight-and-how-to-submit-one/), Online Tech Tips, accessed 2026-12-20 (via search summary).
11. [What is Snapchat Spotlight](https://filmora.wondershare.com/more-tips/what-is-snapchat-spotlight.html), Wondershare Filmora (blog), accessed 2026-12-20 (via search summary).
12. [More ways to create and personalize with Snaps, Stories, Spotlight and Bitmoji](https://newsroom.snap.com/new-creative-and-personalization-features), Snap Newsroom, 2024-03-28, accessed 2026-12-20 (via search summary).
13. [Snapchat adds generative AI Lenses, longer video uploads and more](https://www.socialmediatoday.com/news/snapchat-adds-new-generative-ai-lenses-longer-video-uploads-and-more/711706/), Social Media Today, 2024-03, accessed 2026-12-20 (via search summary).
14. [Snapchat introduces new, unified monetization program for creators](https://newsroom.snap.com/snapchat-new-creator-monetization), Snap Newsroom, 2024-12-16, accessed 2026-12-20 (via search summary).
15. [Snapchat introduces a unified monetization program for creators](https://techcrunch.com/2024/12/16/snapchat-introduces-a-unified-monetization-program-for-creators), TechCrunch, 2024-12-16, accessed 2026-12-20 (via search summary).
16. [Snap will expand ad revenue sharing to creators on Spotlight](https://www.engadget.com/social-media/snap-will-expand-ad-revenue-sharing-to-creators-on-spotlight-193029473.html), Engadget, 2024-12, accessed 2026-12-20 (via search summary).
17. [Snap overhauls creator monetization, raises performance bar](https://searchengineland.com/snap-creator-monetization-449379), Search Engine Land, 2024-12, accessed 2026-12-20 (via search summary).
18. [Snapchat takes on TikTok: Snap launches Spotlight, will pay creators over $1M daily](https://www.yahoo.com/entertainment/snapchat-takes-tiktok-snap-launches-140041818.html), Yahoo, 2020-11, accessed 2026-12-20 (via search summary).
19. [Spotlight Challenges](https://newsroom.snap.com/spotlight-challenges/), Snap Newsroom, 2021-10-06, accessed 2026-12-20 (via search summary).
20. [Spotlight Challenges official rules](https://snap.com/terms/spotlight-challenges-official-rules), Snap, accessed 2026-12-20 (via search summary).
21. [Snapchat revamps creator payouts with Spotlight Challenges](https://techcrunch.com/2021/10/06/snapchat-revamps-creator-payouts-by-offering-chance-to-win-prizes-with-spotlight-challenges), TechCrunch, 2021-10-06, accessed 2026-12-20 (via search summary).
22. [Snapchat unveils Spotlight Challenges, touting $25,000 max prize pools](https://tubefilter.com/2021/10/06/snapchat-spotlight-challenges-25000-max-prize/), Tubefilter, 2021-10-06, accessed 2026-12-20 (via search summary).
23. [Snapchat for business / ads](https://www.Snapchat.com/ads), Snap, accessed 2026-12-20 (via search summary).
24. [Snapchat Generation report](https://newsroom.snap.com/snapchat-generation-report), Snap Newsroom, 2025-06-11, accessed 2026-12-20 (via search summary).
25. [Americans' social media use 2025](https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/), Pew Research Center, 2025-11-20, accessed 2026-12-20 (via search summary).
26. [Snapchat posts modest user increase in Q3](https://socialmediatoday.com/news/snapchat-posts-modest-user-increase-in-q3/873823), Social Media Today, 2026-11, accessed 2026-12-20 (via search summary).
27. [Snap Q3 ad growth falls below targets](https://www.mediapost.com/publications/article/419256/snap-q3-ad-growth-falls-below-targets.html), MediaPost, 2026-11, accessed 2026-12-20 (via search summary).
28. [Snap Q3 2026 deep dive](https://stockstory.org/us/stocks/nyse/snap/news/earnings-call/snap-q3-2026-deep-dive-advertising-softness-ai-gains-and-shifting-engagement-metrics), StockStory, 2026-11, accessed 2026-12-20 (via search summary).
29. [Snap Inc. Q1 2026 investor letter](https://www.sec.gov/Archives/edgar/data/0001564408/000156440826000024/snapincq12026investorlet.htm), Snap Inc. / SEC, 2026, accessed 2026-12-20 (via search summary).

---

## Open questions / gaps

- **help.snapchat.com Spotlight pages** did not surface in search; official current length, orientation, caption and #Topic rules should be confirmed there.
- **Current ranking description.** Snap's only published ranking statement found is from 2020 (SNP-01). Whether Snap publishes a newer explanation (for example, in its transparency or EU DSA materials) is unknown.
- **Originality rules.** Recommendation guidelines reward authentic, human-made content and require transformation for reposts (SNP-16); an official watermark rule was not found.
- **AI labelling** on Spotlight: not researched.
- **Music/copyright:** Sounds licensing and commercial use not researched.
- **Spotlight analytics** (what creators see in Snapchat insights): not researched.
- **Spotlight Challenges in 2025–2026:** whether they still run and in which countries.
- **Monetisation thresholds:** follower/posting criteria found (SNP-15); view-time figures still conflict between sources.
- **Q3 2026 Spotlight growth figures** should be confirmed in the investor letter.
