# MASTER KNOWLEDGE: Short-Form Content Intelligence
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: the central index. The principles below summarise the research files; follow the IDs to the evidence. Evidence tags: [V] verified · [S] strong · [M] moderate · [O] professional opinion · [H] hypothesis ([CONVENTIONS](CONVENTIONS.md)).

## How to use this knowledge base

| I want to… | Start here | Tool |
|------------|-----------|------|
| Turn an idea into a full video package | [production pipeline](frameworks/production-pipeline.md) | `python -m shortform_intel develop --idea "..." --category ... --out pkg/` |
| Write or fix a hook | [hook research](research/hooks.md) → [hook library](databases/hook-library.md) (248 structures) | `hooks draft --topic "..." --category ...` |
| Tighten a script | [script optimisation](frameworks/script-optimization.md) | `retention script.txt` |
| Score or compare concepts | [video scoring](frameworks/video-scoring.md) | `score a.txt b.txt --script script.txt` |
| Adapt for each platform | [platform adaptation](frameworks/platform-adaptation.md) | `platform package.json` |
| Analyse an existing video | [video analysis template](templates/video-analysis.md) | `analyze video.srt --category ...` |
| Diagnose performance | [analytics diagnostics](frameworks/analytics-diagnostics.md) | `analytics metrics.csv` |
| Research a niche or competitor | [content research](frameworks/content-research.md) | — |
| Check the knowledge base | [CONVENTIONS](CONVENTIONS.md) | `kb check`, `kb stats` |

## The core principles

### A. What the platforms actually reward

1. **Every platform predicts, per viewer, what they will watch and value; none publishes
   weights.** [V] ([PLT-01](research/platform-algorithms.md); [TT-01](research/tiktok.md),
   [YTS-01](research/youtube-shorts.md), [IGR-01](research/instagram-reels.md)). Treat any precise
   "algorithm rule" you read online as unverified unless the platform said it.
2. **Watching is the one signal family every platform names.** TikTok: finishing a longer video
   is a strong interest signal ([TT-02](research/tiktok.md), [RET-01](research/retention.md)). YouTube
   aims at *valued* watch time measured with surveys ([RET-02](research/retention.md)). Instagram
   names watch time, likes and sends as its top three signals ([IGR-03](research/instagram-reels.md)). [V]
3. **The opening has official metrics now:** YouTube "viewed vs swiped away"
   ([YTS-04](research/youtube-shorts.md)) and Instagram skip rate, defined on the first 3 seconds
   ([IGR-08](research/instagram-reels.md)). Use them to judge hooks. [V]
4. **Sends (private shares) are the strongest named active signal where named** — Instagram tells
   creators to watch sends per reach ([IGR-04](research/instagram-reels.md),
   [PLT-04](research/platform-algorithms.md)). [V]
5. **Originality is a gate on every platform.** Reposts, watermarked copies, aggregation and
   mass-produced template content lose recommendation and/or monetisation; penalties increasingly
   hit whole accounts ([PLT-08](research/platform-algorithms.md), [PLT-11](research/platform-algorithms.md),
   [YTS-24](research/youtube-shorts.md)–[YTS-26](research/youtube-shorts.md),
   [IGR-13](research/instagram-reels.md), [TT-14](research/tiktok.md)). [V] **This directly affects
   MoneyPrinter's default stock-footage + AI-voice output** — add genuine value per video.
6. **"Allowed" is not "recommended".** Each platform has stricter recommendation-eligibility rules
   than its community guidelines ([PLT-10](research/platform-algorithms.md),
   [TT-10](research/tiktok.md), [IGR-23](research/instagram-reels.md)). [V]
7. **Views mean different things on each platform** (YouTube counts every play since 2025-03-31;
   Meta unified Views including replays). Compare rates, not raw views, and never across
   platforms ([PLT-07](research/platform-algorithms.md), [YTS-09](research/youtube-shorts.md),
   [ANL-01](research/analytics.md)–[ANL-06](research/analytics.md)). [V]
8. **Realistic AI content must be labelled** on every platform; on Instagram unlabelled realistic AI
   loses recommendation ([PLT-12](research/platform-algorithms.md), [IGR-26](research/instagram-reels.md),
   [YTS-28](research/youtube-shorts.md), [TT-30](research/tiktok.md)). [V]

8a. **Regulators now treat addictive feed design as a legal risk.** The European Commission
   preliminarily found TikTok's design (infinite scroll, autoplay, notifications, personalised
   recommendations) in breach of the DSA (2026-02-06); US juries found Meta and Google negligent over
   design harms to a young user (2026-03) ([PSY-40](research/psychology.md)–[PSY-45](research/psychology.md)). [V]
   For creators: no fake urgency, no exploitative variable-reward tricks, extra care with minors.
8b. **Search reads different text on each platform.** YouTube names title, tags, description and the
   video's content; Instagram names usernames, bios, captions, hashtags and places, and public
   professional-account posts are indexed by Google/Bing since 2025-07-10; TikTok publishes nothing on
   reading on-screen text or speech ([CPY-25](research/copywriting.md), [IGR-30](research/instagram-reels.md)). [V]
8c. **Short video is a mainstream news habit outside the US,** strongest in Southeast Asia, Africa and
   Latin America and weakest in Western Europe — localise hooks, references and platform priority by
   country, not just age ([PLT-21](research/platform-algorithms.md)). [S]

### B. How attention works (why people stop, stay and leave)

9. **The first frame works before the video "starts".** Feed content can register in about a
   quarter of a second (Facebook IQ, ad-recall research) ([ATT-19](research/attention.md),
   [HOOK-R-03](research/hooks.md)). Salience, faces, text and motion onset draw the eye first
   ([ATT-01](research/attention.md)–[ATT-04](research/attention.md)). [M]/[S]
10. **Curiosity is a gap the viewer believes will be closed.** It peaks when the viewer half-knows
    the answer and holds only if the payoff seems likely ([PSY-01](research/psychology.md),
    [PSY-02](research/psychology.md), [PSY-05](research/psychology.md),
    [HOOK-R-24](research/hooks.md)). [S]
11. **Open loops work through curiosity, not the Zeigarnik effect,** which does not reliably
    replicate ([PSY-21](research/psychology.md), [PSY-29](research/psychology.md)). [S]
12. **Surprise must carry meaning.** Information-bearing surprise predicts where people look;
    unrelated cuts and novelty for its own sake overload viewers ([ATT-07](research/attention.md),
    [ATT-09](research/attention.md), [RET-11](research/retention.md)–[RET-14](research/retention.md),
    [EDT-05](research/editing.md)). [M]
13. **Self-relevance and concreteness win:** "this is about me" and specific, imageable details
    are processed and remembered better ([PSY-15](research/psychology.md),
    [ATT-16](research/attention.md), [CPY-08](research/copywriting.md)). [S]/[M]
14. **People leave when the hook lies, the video confuses, or nothing new happens**
    ([HOOK-R-02](research/hooks.md), [ATT-21](research/attention.md)–[ATT-23](research/attention.md),
    [RET-33](research/retention.md)). [M]/[O]
15. **Negativity raises clicks on average but varies hugely between people and costs trust**
    ([ATT-12](research/attention.md), [ATT-13](research/attention.md), [CPY-02](research/copywriting.md),
    [HOOK-R-26](research/hooks.md)). [S] Use only truthful negative framing.

### C. Hooks and retention craft

16. **The hook is a promise the body must keep; every channel must say the same thing** — frame 1,
    first spoken line, on-screen text and sound ([HOOK-R-01](research/hooks.md),
    [HOOK-R-17](research/hooks.md)). [O] backed by [M] mismatch research.
17. **Design for sound-off and sound-on at once:** hook text on screen, spoken hook in the first
    line ([HOOK-R-14](research/hooks.md), [HOOK-R-15](research/hooks.md), [ATT-27](research/attention.md)).
    The "85% sound-off" figure is a 2016 Facebook publisher number, not a current fact
    ([ATT-26](research/attention.md)). [M]
18. **Cut extraneous material** — the best-supported design rule in the multimedia-learning
    literature ([RET-20](research/retention.md), [ATT-29](research/attention.md)). [S]
19. **Highlight what matters as it happens** (signalling): key word or number on screen, not full
    transcripts over busy shots ([RET-21](research/retention.md), [RET-22](research/retention.md),
    [EDT-31](research/editing.md)). [S]/[M]
20. **Visual change helps when related; "pattern interrupt every N seconds" is contested.**
    More within-scene edits raised arousal and memory; unrelated cuts cost capacity
    ([RET-12](research/retention.md), [RET-13](research/retention.md), [RET-27](research/retention.md)). [M]
21. **Endings are remembered disproportionately: make the payoff the peak and end fast**
    ([RET-24](research/retention.md), [RET-31](research/retention.md)). [M]/[O]
22. **Length confounds watch time.** Compare videos only within similar lengths — Instagram's own
    system card predicts watching "more of a reel than 95% of users who watched reels of the same length"
    ([IGR-32](research/instagram-reels.md)); no platform says longer ranks better ([RET-06](research/retention.md), [PLT-13](research/platform-algorithms.md)). [M]/[V]

### D. Story and writing

23. **Link beats with "but" and "therefore", never "and then"**
    ([STO-01](research/storytelling.md), [STO-02](research/storytelling.md)). [O]
24. **Order of information sets the emotion:** reveal-first → curiosity, viewer-knows-more →
    suspense, withheld → surprise ([STO-12](research/storytelling.md), [PSY-10](research/psychology.md)). [M]
25. **Runtime sets the beat budget:** ~10 s is a moment, ~30 s one small arc, 60 s+ a full arc
    with a reversal ([STO-29](research/storytelling.md),
    [story-length matrix](databases/storytelling-frameworks.md)). [H]
26. **Stories help understanding and memory a lot, persuasion a little**
    ([STO-22](research/storytelling.md), [STO-27](research/storytelling.md)). [S]
26a. **Trends are short.** In measured TikTok data (Australia; Publicis with TikTok) the median hashtag
    trend lasted about 3 days and only about 27% lasted beyond 14 days; sound lifespans quoted online are
    unsourced ([TRD-21](research/trends.md), [TRD-23](research/trends.md)). [M] Ship trend videos fast or
    make the evergreen version.
26b. **Comments are social acts:** people write comments mainly to interact and read them for
    information and entertainment; give viewers something to say to someone, not bait
    ([PSY-36](research/psychology.md), [PSY-28](research/psychology.md)). [M]
27. **Write for the ear, test aloud, avoid machine-sounding phrasing**
    ([CPY-17](research/copywriting.md), [CPY-18](research/copywriting.md),
    [CPY-20](research/copywriting.md)). [O]

### E. Measurement and learning

28. **Judge each video against your own median, using rates**
    ([ANL-16](research/analytics.md), [ANL-17](research/analytics.md)). [O]/[V]
29. **Views are heavy-tailed; expect regression to the mean after a hit; change one thing at a time**
    ([ANL-18](research/analytics.md)–[ANL-21](research/analytics.md)). [S]/[O]
30. **Every diagnosis is a hypothesis until tested** ([ANL-27](research/analytics.md),
    [experiments](experiments/experiments.md)). [H]

## Myths and contested claims (do not repeat as fact)

| Claim | Status | Where |
|-------|--------|-------|
| "Attention spans are 8 seconds, shorter than a goldfish" | Debunked | [ATT-24](research/attention.md), [RET-34](research/retention.md) |
| Open loops work because of the Zeigarnik effect | Not reliably replicated | [PSY-21](research/psychology.md) |
| "Arousal alone makes people share" | Contested (failed replications) | [PSY-24](research/psychology.md) |
| "Stories release oxytocin" | Weak replication record | [STO-28](research/storytelling.md) |
| "85% of videos are watched without sound" | 2016 Facebook publisher figure | [ATT-26](research/attention.md) |
| "TikTok's 90% of recall happens in 6 s", ABCD "+30% sales" | Platform-commissioned ad research; modelled | [HOOK-R-05](research/hooks.md), [HOOK-R-07](research/hooks.md) |
| "Test batch of 300–500 viewers, then expand" | Creator model, not official | [TT-08](research/tiktok.md), [PLT-20](research/platform-algorithms.md) |
| "A send is worth N likes" | Unverified | [IGR-06](research/instagram-reels.md) |
| "Post N times a day" | No official cadence | [TT-26](research/tiktok.md), [YTS-05](research/youtube-shorts.md) |
| "Spoilers ruin enjoyment" / "spoilers improve it" | Contested both ways | [PSY-12](research/psychology.md), [STO-15](research/storytelling.md) |
| "Platforms normalise to −14 LUFS" | Undocumented by short-form platforms | [EDT-28](research/editing.md) |
| "Hashtags drive reach" | Classification aids with caps (Instagram: 5; Mosseri: they help search, not reach) | [PLT-16](research/platform-algorithms.md), [IGR-21](research/instagram-reels.md) |
| "TikTok says post 1–4 times a day" | No current official page found | [TT-32](research/tiktok.md) |
| "YouTube ignores all hashtags if you use more than 15" | Official page says more than 60 (and only 3 show by the title) | [YTS-32](research/youtube-shorts.md) |
| "The narrower the niche, the better" | Little evidence; one study points the other way | [NIC-22](research/niches.md) |
| "Parasocial fans are lonely people" | Meta-analysis: bonds extend normal social life | [PSY-38](research/psychology.md) |

## Platform cheat sheet

| | TikTok | YouTube Shorts | Instagram Reels | Facebook Reels | Snapchat Spotlight |
|-|--------|----------------|-----------------|----------------|--------------------|
| Graph | Interest | Interest | Interest + social | Social + interest | Mixed |
| Opening metric | Retention graph | Viewed vs swiped away [V] | Skip rate [V] | Retention | — |
| Length | ≤ 10 min in app; Studio uploads 30–60 min (reported) | ≤ 3 min [V] | Recommended ≤ 3 min; uploads to 20 min (reported) | No cap (reported 2025) | ≤ 3 min recorded / 5 min uploaded [V] |
| Money | Creator Rewards: > 1 min only [V] | Shorts pool needs 10M qualified views/90 d from 2027-02-01; new YPP bar 8,000 h or 20M Shorts views (reported) | Bonuses, gifts, subscriptions | Content Monetization (invite-only); Creator Fast Track (2026) | Invite-only: 50K followers + 15,000 h view time/28 d; Spotlight videos ≥ 30 s earn [V] |
| Biggest risk | FYF ineligibility for unoriginal content | Inauthentic/mass-produced content | Watermarks, reposts | Repeat reposting | Reposts |
| Details | [tiktok](research/tiktok.md) | [youtube-shorts](research/youtube-shorts.md) | [instagram-reels](research/instagram-reels.md) | [facebook-reels](research/facebook-reels.md) | [snapchat-spotlight](research/snapchat-spotlight.md) |

Specs with verification status: [data/platforms.json](data/platforms.json).

## Decision aids

- **Length:** the shortest that completes the idea. 10–15 s = one moment; 30 s = one arc; 45–60 s =
  arc with escalation; 90–180 s = multi-sequence ([RET-32](research/retention.md),
  [story-length matrix](databases/storytelling-frameworks.md)). TikTok monetisation needs > 60 s;
  YouTube blocks Content ID-claimed Shorts > 60 s.
- **Framework by goal:** [framework chooser](databases/storytelling-frameworks.md) (laugh →
  setup–misdirect–punch; teach → tutorial with a promise; explain → ABT; story → but–therefore chain).
- **Hook family by category:** [category playbooks](databases/category-playbooks.md) comparison table.
- **Format by category:** [content formats](databases/content-formats.md) quick-pick table.

## File map

| Folder | Files |
|--------|-------|
| `research/` | [psychology](research/psychology.md) · [attention](research/attention.md) · [retention](research/retention.md) · [hooks](research/hooks.md) · [storytelling](research/storytelling.md) · [editing](research/editing.md) · [platform-algorithms](research/platform-algorithms.md) · [tiktok](research/tiktok.md) · [youtube-shorts](research/youtube-shorts.md) · [instagram-reels](research/instagram-reels.md) · [facebook-reels](research/facebook-reels.md) · [snapchat-spotlight](research/snapchat-spotlight.md) · [analytics](research/analytics.md) · [niches](research/niches.md) · [trends](research/trends.md) · [copywriting](research/copywriting.md) · [audience-research](research/audience-research.md) |
| `databases/` | [hook-library](databases/hook-library.md) · [storytelling-frameworks](databases/storytelling-frameworks.md) · [editing-techniques](databases/editing-techniques.md) · [viral-patterns](databases/viral-patterns.md) · [content-formats](databases/content-formats.md) · [case-studies](databases/case-studies.md) · [category-playbooks](databases/category-playbooks.md) |
| `frameworks/` | [video-scoring](frameworks/video-scoring.md) · [retention-analysis](frameworks/retention-analysis.md) · [script-optimization](frameworks/script-optimization.md) · [platform-adaptation](frameworks/platform-adaptation.md) · [content-research](frameworks/content-research.md) · [analytics-diagnostics](frameworks/analytics-diagnostics.md) · [production-pipeline](frameworks/production-pipeline.md) |
| `templates/` | [video-script](templates/video-script.md) · [scene-breakdown](templates/scene-breakdown.md) · [video-analysis](templates/video-analysis.md) · [content-calendar](templates/content-calendar.md) · [competitor-analysis](templates/competitor-analysis.md) · [production-package](templates/production-package.md) · [scorecard](templates/scorecard.txt) |
| `experiments/` | [experiments](experiments/experiments.md) · [results](experiments/results.md) · [lessons-learned](experiments/lessons-learned.md) |
| `reports/` | [research-progress](reports/research-progress.md) · [knowledge-gaps](reports/knowledge-gaps.md) · [monthly-review](reports/monthly-review.md) |
| `data/` | Machine-readable: hooks, scoring, platforms, retention rules, diagnostics, frameworks, angles, categories |
| Project | [README](README.md) · [ROADMAP](ROADMAP.md) · [TODO](TODO.md) · [DECISIONS](DECISIONS.md) · [CONVENTIONS](CONVENTIONS.md) |

## State of the evidence (2026-12-20)

- ~500 findings and catalogue entries across 15+ research files and 7 databases; run `kb stats`
  for current counts by evidence tag.
- **Caveat:** official help pages and many papers could not be opened directly in the build
  session (the network blocked fetching), so most citations were read from search-result
  summaries and are marked "(via search summary)". Some classic papers in
  [attention](research/attention.md) are cited without URLs (marked †). Verify before quoting
  exact numbers. Priorities are in [reports/knowledge-gaps.md](reports/knowledge-gaps.md).

## Update protocol

1. New evidence goes into the right `research/` file as a finding block with an evidence tag and
   dated source ([CONVENTIONS](CONVENTIONS.md) §2–3).
2. If it contradicts an entry, mark the old one (superseded) or (contested) and update the
   principle here.
3. If it changes a number a tool uses, update the `data/` file and its `basis`/`source` field.
4. Log the change in [reports/research-progress.md](reports/research-progress.md); run `kb check`.
