# Platform Adaptation Framework
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: how to turn one video idea into native versions for TikTok, YouTube Shorts, Instagram Reels, Facebook Reels and Snapchat Spotlight, instead of uploading identical files everywhere.
> Related: [platform synthesis](../research/platform-algorithms.md) · [TikTok](../research/tiktok.md) · [YouTube Shorts](../research/youtube-shorts.md) · [Instagram Reels](../research/instagram-reels.md) · [Facebook Reels](../research/facebook-reels.md) · [Snapchat Spotlight](../research/snapchat-spotlight.md) · [specs data](../data/platforms.json)

## 1. Principle

Make **one clean master** and **adapt** it per platform. Adapting the same video is not
reposting, but another app's watermark makes it look like a repost
([PLT-09](../research/platform-algorithms.md)). Whether adapted versions beat identical uploads is
our hypothesis ([PLT-17](../research/platform-algorithms.md), tested in
[experiments](../experiments/experiments.md)).

What holds everywhere ([PLT-18](../research/platform-algorithms.md)): watching is the signal family
every platform names; all penalise unoriginal and reposted content; realistic AI must be
disclosed; "allowed" is not "recommended". What differs: interest graph vs social graph, audience
age, monetisation rules, how views are counted, hashtag caps and length rules.

## 2. Master spec

- 9:16 vertical, 1080×1920 if the source allows; no burned-in watermark or app UI.
- Keep text and faces inside the safe zone (roughly 10–12% top, 20–25% bottom, 15% right clear on
  most apps — **[O]** practitioner defaults; see `safe_zone` in the data file).
- Export versions with and without burned-in captions; keep the project file so each platform can
  get its own text and length.
- Mix speech clearly; a final mix around −14 LUFS integrated with true peak ≤ −1 dBTP is a
  defensible default, but no short-form platform documents its loudness target
  ([research/editing.md](../research/editing.md)).

## 3. Per-platform changes

| Change | TikTok | YouTube Shorts | Instagram Reels | Facebook Reels | Snapchat Spotlight |
|--------|--------|----------------|-----------------|----------------|--------------------|
| **Length** | ≤ 10 min in app (reported); Creator Rewards pays only for > 1 min [V] | ≤ 3 min [V]; claimed music only ≤ 1 min | Recommended ≤ 3 min; longer uploads (to 20 min, reported) not shown to non-followers | No cap since 2025 (reported) | ≤ 3 min recorded, 5 min uploaded [V]; monetised only if ≥ 30 s [V] |
| **Opening** | Fast; topic clear for search | Hook measured by viewed vs swiped away [V] | Skip rate measures first 3 s [V] | Front-load context for a broader audience | Very fast, entertaining |
| **Text** | Keep clear of right and bottom UI | Title is shown and searchable | Larger bottom UI area | Similar to Instagram | Keep clear of bottom |
| **Caption / title** | Searchable keywords in caption, on-screen text and speech | Write a real title (≤ 100 chars, aim ≤ 60) | Keywords in caption; ≤ 5 hashtags (reported, Dec 2025) | Write for sharing to friends and groups | Short; topics |
| **Audio** | Native sounds; business accounts and sponsored posts: Commercial Music Library [V] | Avoid Content ID-claimed music in Shorts > 1 min | Original audio / audio page | Licensed audio | Snap sounds |
| **Features** | Stitch, Duet, reply with video, series | Related video link, Remix | Trial Reels, Collabs, sends | Groups, Messenger shares | Challenges, Lenses |
| **Originality risk** | Reposts and watermarks excluded from FYF | Inauthentic (mass-produced) content loses monetisation | Watermarks and recycled content down-ranked | Repeat reposters lose monetisation and reach | Reposts excluded |

Statuses ("verified", "reported", "unverified") are tracked per spec in
[data/platforms.json](../data/platforms.json); re-check anything not verified before relying on it.

## 4. Process

1. Finish the master and the [scorecard](./video-scoring.md).
2. Write a package file per platform (duration, aspect, caption, title, hashtags, music, AI
   content, text regions) and run
   `python -m shortform_intel platform package.json --platforms tiktok youtube-shorts instagram-reels`.
3. Fix every FAIL; decide each WARN.
4. Adjust the hook wording to each platform's audience (age and context differ:
   [PLT-15](../research/platform-algorithms.md)), not just the file.
5. Stagger or simultaneous posting is a choice to test, not a rule.
6. After 7 days, compare **rates**, not raw views, across platforms (view definitions differ:
   [PLT-07](../research/platform-algorithms.md)).

## 5. MoneyPrinter note

MoneyPrinter's default output (AI voice over stock footage from one template) is the content type
most exposed to inauthentic, unoriginal and reused-content rules on YouTube and Meta
([research/youtube-shorts.md](../research/youtube-shorts.md),
[databases/content-formats.md](../databases/content-formats.md)). Add real original value per video:
your own research and angle, your own narration or footage, a specific payoff. The `develop`
pipeline exists to supply that value before rendering.
