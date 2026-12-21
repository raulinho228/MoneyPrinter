# Category Playbooks
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: one production playbook for each of the 21 content categories in the controlled vocabulary — audience motivations, hook families, pacing, structures, editing, formats, length, CTA, accuracy/ethics/policy, pitfalls and an original example. · Related: [content formats](content-formats.md), [hooks research](../research/hooks.md), [hook library](../databases/hook-library.md), [storytelling frameworks](../databases/storytelling-frameworks.md), [editing techniques](../databases/editing-techniques.md), [TikTok](../research/tiktok.md), [YouTube Shorts](../research/youtube-shorts.md), [Instagram Reels](../research/instagram-reels.md)

## How to read this file

- **Evidence.** Audience motivations, pacing, editing style and pitfalls are practitioner consensus **[O]** or our inference **[H]** — no study in this session measured them per category. Platform rules are **[V]** and carry source IDs (`R…`) that resolve in [Sources](#sources). Policy pages were read through search summaries (direct fetching was blocked in this session).
- **Policy shorthand.** `P1`–`P9` are defined in [content-formats § Cross-cutting policy rules](content-formats.md#cross-cutting-policy-rules) (YouTube inauthentic and reused content, TikTok FYF originality and Creator Rewards, Facebook unoriginal content, Instagram aggregators, Snapchat recommendation eligibility, AI labelling, misinformation). `P10`–`P17` are added [below](#policy-notes-added-in-this-file) (P15 game publishers, P16 sports leagues and broadcasters, P17 Meta music added 2026-12-20).
- **Formats** are referenced by ID (`F-01`…`F-50`) from [content-formats](content-formats.md).
- **Lengths** are working defaults **[H]** to be tested. Two hard constraints shape them: YouTube Shorts over one minute with an active Content ID claim are blocked globally (P12), and TikTok's Creator Rewards Program only rewards videos over one minute (P3).
- **Pacing terms [H]:** *fast* = new visual information roughly every 1–3 s and payoff early; *medium* = every 2–4 s with short holds after key points; *slow* = held shots and music-led beats, used for emotion or atmosphere.

## Comparison table

| ID | Category | Best hook families | Pacing | Typical length [H] | Key risk |
|----|----------|--------------------|--------|--------------------|----------|
| CAT-01 | entertainment | visual, humor, mystery, audio | fast | 8–35 s | reposts/compilations (P2–P6) |
| CAT-02 | comedy | humor, social, visual, contrarian | fast | 7–40 s | punching down; stolen premises; pranks (P10) |
| CAT-03 | gaming | visual, challenge, results, educational | fast | 15–60 s | game footage rights; publisher rules differ by game (Nintendo: listed monetisation methods only); claimed Shorts >60 s blocked (P12, P13, P15) |
| CAT-04 | education | question, curiosity, contrarian, educational, authority | medium | 30–90 s | accuracy, health claims (P8, P14) |
| CAT-05 | storytelling | story, mystery, emotional, curiosity | medium, escalating | 45–180 s | templated narrated stories (P1); privacy |
| CAT-06 | facts-trivia | curiosity, question, contrarian, visual | fast | 15–45 s | viral false facts; mass-produced fact channels (P1, P8) |
| CAT-07 | history | mystery, story, curiosity, visual | medium | 45–120 s | AI "historical" images unlabelled (P7); archive rights |
| CAT-08 | technology | demonstration, results, contrarian, educational | fast–medium | 20–60 s | undisclosed sponsorship (P11); outdated info |
| CAT-09 | science | demonstration, question, curiosity, contrarian | medium | 30–90 s | health misinformation (P8); dangerous demos (P10) |
| CAT-10 | sports | visual, emotional, contrarian, authority | fast (highlights) / medium (analysis) | 15–60 s | broadcast footage claims; league/broadcaster takedowns vary (Premier League, NFL enforce; NBA tolerant); music in clips (P2, P12, P16, P17) |
| CAT-11 | business | results, contrarian, authority, story, curiosity | medium | 30–90 s | financial claims and promotions (P8, P11) |
| CAT-12 | product-demo | demonstration, results, visual, question | fast | 15–45 s | disclosure and claim substantiation (P11) |
| CAT-13 | reviews | authority, contrarian, results, question | medium | 30–90 s | undisclosed gifts/affiliates (P11) |
| CAT-14 | documentary | mystery, story, visual, emotional | medium–slow | 60–180 s | accuracy; reconstructions (P7); third-party footage (P2) |
| CAT-15 | challenges | challenge, visual, social, results | fast | 15–60 s | dangerous challenges; minors (P10) |
| CAT-16 | experiments | question, demonstration, curiosity, challenge | medium | 30–90 s | safety (P10); faked results |
| CAT-17 | tutorials | results, demonstration, educational, question | medium | 30–90 s | dangerous or wrong instructions (P8, P10) |
| CAT-18 | motivation | emotional, story, authority, contrarian | medium–slow | 20–60 s | reused speeches; quote-over-stock templates (P1, P2) |
| CAT-19 | news | educational, question, visual, authority | medium | 30–90 s | unverified claims in unfolding events (P8); sensational framing (P6) |
| CAT-20 | commentary | contrarian, question, social, authority | medium | 30–90 s | reused clips without significant commentary (P2) |
| CAT-21 | fiction | mystery, story, visual, emotional, humor | varies; cliffhanger end | 20–120 s (serial) | fiction mistaken for real; realistic AI (P7, P8) |

## Policy notes added in this file

### P10 — Dangerous challenges, stunts and pranks
- **YouTube:** the Harmful or dangerous content policy covers extremely dangerous challenges that pose an imminent risk of physical injury, dangerous acts, and pranks that make victims fear imminent serious physical danger or that create serious emotional distress in minors. Dangerous acts by minors are not allowed (examples given: minors drinking alcohol, using tobacco or vapes, misusing fireworks). Adults doing dangerous acts others could easily copy may be age-restricted rather than removed, and saying "Don't try this at home" may not earn an exception. The Child safety policy says never put minors in harmful situations (dangerous stunts, challenges, dares, pranks) and bars simulating parental abuse or abandonment, simulating exposure to death or violence, or causing minors intense shame or humiliation. **[V]** · Confidence: High. Sources: R43, R44. YouTube clarified these rules in January 2019 after viral challenges (R55).
- **TikTok:** TikTok's policy text bars showing or promoting dangerous acts — dares, games, tricks, inappropriate use of dangerous tools, eating harmful substances — that may lead to significant physical harm (wording seen on TikTok's ads policy page, updated 2026-01, R38). Its Community Guidelines (2024-04 version) restrict to 18+ content showing activity likely to be imitated that may lead to physical harm, defining dangerous activities as acts by non-professionals with inherent or known risks (R37). TikTok says it removes videos about dangerous challenges that contain unfounded, fear-spreading warnings or that include instructions or depictions of the harmful behaviour (R36), and in 2020 added a harmful-activities section to its minor-safety policy (R56). **[V]** · Confidence: Medium–High (Community Guidelines text not read in full).
- **Creator action:** if a stunt could hurt a copier, don't make it. Never involve minors in risk or distress. Do not spread "hoax challenge" warnings either.

### P11 — Branded content and paid-promotion disclosure
- **YouTube:** videos with branded content must be declared with the paid-promotion setting in YouTube Studio, which shows a disclosure label on the video; this covers paid product placements, endorsements, sponsorships and other commercial relationships that might have influenced the content. YouTube may auto-apply a branded-content label if it detects undisclosed branded content. Creators and brands are responsible for meeting legal disclosure obligations in their own jurisdiction. **[V]** · Sources: R49, R50.
- **TikTok:** creators must switch on the commercial content disclosure toggle when posting branded content (branded content policy, last updated 2023-11). **[V]** · Source: R45. In 2021 TikTok added financial services (loans, credit cards, buy-now-pay-later, trading platforms, crypto) to the industries prohibited in *branded content* (R46, press, **dated 2021-07**), while TikTok's *Ads* financial-services policy allows licensed advertisers (R47) — the two policies differ and TikTok says content prohibited in branded content may be allowed in ads. Current status of the branded-content ban: **(contested)**.
- **Meta / Snapchat** disclosure tools and national advertising law (FTC, ASA, etc.) were not verified this session **[gap]**.

### P12 — YouTube Shorts length and Content ID claims
- Since 2024-10-15, square or vertical uploads up to three minutes are Shorts. Any Short over one minute with an active Content ID claim of any type (including manual claims) is blocked globally and is not eligible for monetization until the claim is resolved; Shorts under one minute are unaffected. Music labels can auto-claim 1–3 minute Shorts that use their music synced offline. **[V] (dated 2024-10)** · Confidence: High. Sources: R48, R53.
- **Creator action [H]:** any Short containing third-party music, sport, film or game material that could be claimed should stay at or under 60 s, or have cleared rights.

### P13 — Video game footage (YouTube)
- Without the publisher's licence, use of a video game's UI must be minimal; video game content may be monetized where step-by-step commentary is tied to the action shown and provides instructional or educational value. Reused-content guidance lists content that earns views mainly through non-verbal reactions without added voice commentary as a problem, and notes the reused-content policy is separate from copyright. **[V]** · Sources: R1, R51, R52.
- Advertiser-friendly guidance reportedly treats violence in unedited gameplay as generally acceptable for ads, but not montages whose focus is gratuitous violence. **[V] via search summary** · Confidence: Medium. Source: R58.
- Each publisher's own video policy can change the answer for a specific game **[gap]** — partly filled 2026-12-20: Nintendo, Microsoft, Epic, Riot and EA in P15.

### P14 — Health and STEM credibility programmes
- **YouTube health features:** licensed healthcare professionals and eligible organisations can apply for health source information panels; YouTube checks licensure, applicants attest to health information sharing principles, some for-profit healthcare brands are ineligible, and approved channels' videos can surface on health content shelves above related search results. **[V]** · Source: R32.
- **TikTok STEM feed:** launched in the US on 2023-03-14 and expanded (Europe 2024-04 and other markets); content is reviewed by Common Sense Networks for suitability and Poynter for accuracy and must pass both to be eligible. **[V]** · Sources: R33, R34.
- **Creator action:** for education, science and health, sourced and verifiable accuracy is not only ethical but an eligibility condition for these surfaces.

### P15 — Game publisher video content rules
Publisher permission sits on top of platform rules. A video can pass YouTube's reused-content test (P13) and still break the game owner's terms, or the reverse. Rules seen this session (all via search summary, added 2026-12-20):

| Publisher | Monetised videos allowed? | Key conditions | Sources / date |
|-----------|---------------------------|----------------|----------------|
| **Nintendo** (Game Content Guidelines) | Only through the monetisation methods Nintendo lists. The English list, as summarised, includes the YouTube Partner Program, TwitCasting Item Revenue and Video Ad Revenue, 17LIVE Gift, and Instagram's subscription and bonus programmes, "subject to updates". Other monetisation of Nintendo IP is not permitted. | Selling videos, music or images made with Nintendo game content is not allowed. A law-firm summary says uploading or streaming existing footage without creative or editorial input is prohibited. Nintendo may object to content it believes is unlawful, infringing, inappropriate or not in line with the guidelines, and may stop allowing violators to use its content (press: this covers leaks and "immoral" content). Applies to individuals only. The monetisation lists differ between language versions; an older FAQ snapshot listed Facebook/Meta and X programmes that the current English list does not. | R59, R60, R61; updated 2024-09-02 |
| **Microsoft** (Game Content Usage Rules) | Yes: ad revenue from gameplay videos through partner programmes (2015 coverage named YouTube and Twitch). | Footage from normal play, without reverse engineering or hacking. Not behind paywalls or subscription services (network-partnership revenue is allowed). Include a notice that the work is not endorsed by or affiliated with Microsoft, with a link to the rules. No selling. No objectionable content (Microsoft decides). Coverage reports a restriction on using the game's name in your title; check the exact wording. The licence is revocable. **Minecraft is excluded** and follows Mojang's separate guidelines. | R62, R63, R64; dated 2015-01 |
| **Epic Games** (Fan Content Policy) | The summary says the policy covers non-commercial fan content with no monetary goal. It did not show whether videos have a separate allowance, so read the page before monetising Fortnite footage. | No implied Epic endorsement; permission can be revoked at any time. Fortnite's Developer Terms describe a separate payout programme for content published through your own account; that is not a video licence. | R65, R66 |
| **Riot Games** ("Legal Jibber Jabber") | Individual streamers may ask for donations or offer subscriber extras, as long as non-subscribers can still watch. | Commercial projects may not use paywalls (e.g. Patreon) or crowdfunding, must stay fan projects, and may not use Riot trademarks in titles or branding (as summarised; the text seen may be the 2018 version). | R67 |
| **EA** (content policy) | Yes, through partner programmes such as YouTube or Twitch (as summarised). | Other conditions not read. | R68 |

- **Evidence:** [V] (publishers' own documents), read via search summary · **Confidence:** Medium. Documents change, language versions differ, and summaries did not show every clause.
- **What this changes [H]:** (1) "monetise anywhere" is not safe for Nintendo footage: check the current list for each platform (TikTok's Creator Rewards Program was not in the English list as summarised); (2) Microsoft titles need the non-affiliation notice and link in the description; (3) every publisher above expects your own capture and your own creative input, never leaked or ripped footage; (4) every permission is revocable, so a channel built on one game carries concentration risk.
- **Creator action:** keep a per-game rights note in each project: publisher, policy URL, date checked, platforms where monetisation is allowed, required notice. Check it before choosing a game for a series. Sony/PlayStation, Activision Blizzard, Ubisoft, Take-Two/Rockstar, Mojang and Roblox were not checked **[gap]**.

### P16 — Sports leagues and broadcasters: unlicensed highlight clips
Enforcement differs by league, broadcaster and country, and has moved from takedowns alone towards licensing footage to chosen creators. Added 2026-12-20; all via search summary.
- **Premier League (England):** runs an IP Enforcement Programme; its official page lists investigators and open-source research "including social media" among its methods (R69). Its reported 2018/19 results, relayed from the UK IPO's IP Crime and Enforcement Report, were over 360,000 clips and over 210,000 live streams removed or blocked (R70, R71) **[M — self-reported enforcement figures; no later season found]**. In 2014 it warned fans that posting goal clips (Vines, GIFs) breached copyright and said it was working with platforms and developing tools to detect such clips (R72, R73) **[O, press, dated 2014]**. A UK law firm says reproducing all or part of a Sky or BT broadcast on social media is highly likely to infringe (R74) **[O]**.
- **NFL:** in 2015 the league's DMCA notices led Twitter to suspend Deadspin's and SB Nation's GIF accounts; the league said it reported content but did not ask for specific accounts to be closed (R75, R76) **[O, press, dated 2015-10]**. It now licenses footage to selected creators: an Access Pass Program giving a select group of creators officially approved game footage (R77); "Access Pass for Legends", letting former players use archive highlights on their YouTube channels (Bloomberg, 2025-01-29, R78); and "Creator of the Week" with YouTube, reported at more than 86 million views in the 2025 season and returning in 2026 with 12 creators (R79, R80) **[O, press]**. The licence terms for approved footage were not seen.
- **NBA:** historically tolerant. An NBA communications executive said "We have always believed that fans sharing highlights via social media is a great way to drive interest and excitement in the NBA" (as quoted in search summary); commentary says the NHL and MLS took a similar line, while the broadcaster Sky pursued strict takedowns (R81) **[O]**. A 2026 report says creator-made NBA edits often outperform official league posts on TikTok and Instagram, and NBA teams have been sued for syncing third-party music into social videos without consent (R81, R82; the summary did not show which source carries which point) **[O]**. For sports clips, the music can be the bigger risk than the footage (see P17).
- **Platform scale:** TikTok reported handling over 400,000 takedown requests through its rights-holder tool in July–December 2024 (all rights holders, not just sports; relayed by the EU IP Helpdesk, R84) **[V via secondary]**; Digital Music News reported TikTok copyright takedowns tripled in 2022, from 49,821 copyright removal requests in July–December 2021 (R85) **[O]**.
- **Law [O]:** U.S. fair use and UK fair dealing differ; no source this session settled whether highlight reposts qualify in either. Assume they do not.
- **Evidence:** [O]/[M] (press reports and self-reported enforcement; no league policy document was opened) · **Confidence:** Medium that enforcement is real and varies by league; Low on current details.
- **Creator action:** default to footage you shot or licensed (league creator programmes, team or club partnerships). When analysing a broadcast moment, use the shortest clip that supports your own analysis, keep YouTube Shorts with claimable footage at or under 60 s (P12), and never add commercial music. Treat a league's tolerance (NBA) as a policy choice that can change, and remember that broadcasters (Sky) can be stricter than the league.

### P17 — Music in Reels on Facebook and Instagram (Meta)
Shared note for every category that uses music. Added 2026-12-20; all via search summary.
- **General rule:** Meta's music guidelines (published in 2020 on Instagram's and Facebook's sites) bar using music in video for commercial or non-personal purposes unless you have the appropriate licences. The video must have a visual component — audio cannot be the main point — and videos used "to create a music listening experience" are blocked. Shorter clips of recorded music are reportedly more likely to be allowed than full tracks (R86 official; R87, R88 press) **[V, dated 2020-05]** · Confidence: Medium (2020 text; current version not opened).
- **Business accounts:** Instagram's Help Centre says that, to make sure the music in its licensed library is not used for commercial purposes, "certain business accounts and certain types of posts" do not have access to the library, and licensed music may be unavailable in some countries or regions (R89) **[V]**. It does not say which accounts.
- **Meta Sound Collection:** third-party sources describe it as Meta's own royalty-free library usable by business accounts and licensed for commercial use on Meta's apps (vendor blogs say "over 14,000 tracks" — unverified stat); trade press reported Meta offering a royalty-free music library to Instagram Reels advertisers (R90, R91). One third-party blog instead calls it personal, non-commercial (R92) **(contested)**. Meta's own terms page was not found this session **[O]** · Confidence: Low.
- **Licence edges [O]:** vendor guides note that business-library licences (TikTok's Commercial Music Library, Meta's library) end at that app: a track cleared in the app is not cleared for download and reuse elsewhere. Music rights are also negotiated territory by territory (R90).
- **Enforcement context [O]:** a vendor guide reports that Sony Music sued Marriott in May 2024 over 931 alleged unlicensed uses on TikTok and Instagram (R93; check the court record before citing); NBA teams faced similar suits (P16).
- **Creator action:** on personal creator accounts, add licensed music inside the app and keep the visuals primary. On business or brand accounts and any sponsored post, use Sound Collection (after checking its current terms) or music you have licensed for social-video sync. Do not upload a file with a popular track already mixed in from another tool. **MoneyPrinter note:** the pipeline mixes a track from `Songs/` into the file before upload, so no in-app licence covers it; use only tracks you have the right to sync (and see P12 for YouTube).

---

## Playbooks

Each playbook: audience motivations · best hook families (and why) · pacing · story structures · editing style · best formats · length · CTA style · accuracy/ethics/policy · common pitfalls · original example · evidence.

### CAT-01 entertainment
- **Audience motivations:** escape and mood repair, boredom relief, something to send to friends (social currency), company of familiar creators. [O]
- **Best hook families:** **visual** (a striking frame already in motion), **humor**, **mystery** ("what is that?") and **audio** (recognisable sounds). Why [H]: entertainment viewers have no task goal, so the first frame must deliver pleasure itself rather than promise later value.
- **Pacing:** fast; minimal setup; first payoff inside ~5 s, bigger payoff by the end; end on a loop point. [H]
- **Story structures:** setup–payoff, escalation in threes, reversal, loop ending — see [storytelling frameworks](../databases/storytelling-frameworks.md).
- **Editing style:** tight cuts, sound hits on reveals, captions for muted viewing, seamless loop — see [editing techniques](../databases/editing-techniques.md).
- **Best formats:** F-03, F-12, F-13, F-21, F-27, F-34, F-48.
- **Length:** 8–35 s; up to 60 s if it is a real narrative.
- **CTA style:** share-oriented ("send this to the friend who…") or none — the loop is the CTA. [O]
- **Accuracy / ethics / policy:** this category is where compilations and reposts concentrate; every platform demotes or demonetises them (P2–P6). Pranks fall under P10. Realistic AI-generated spectacle must be labelled (P7). "Wait for it" with no payoff is ineligible engagement bait on Snapchat (P6, R18).
- **Common pitfalls:** compiling others' clips; slow intros; trend participation with no twist; teasing a payoff that never comes.
- **Example concept:**
  - **Hook (visual + text):** a phone-sized domino tips over; text: "11 hours. One shot. One gap I didn't plan for."
  - **Beats:** 1) first domino falls (0–2 s) → 2) chain accelerates room to room → 3) chain stalls at a gap; two seconds of silence; text "do I cheat?" → 4) a marble released down a ramp bridges the gap → 5) final piece rings a bell; cut back to the first domino for the loop.
  - **Target length:** 25 s.
- **Evidence:** [O]/[H]; policy [V] · Confidence: Medium.

### CAT-02 comedy
- **Audience motivations:** laughter, relatability ("that's me"), bonding by tagging friends, relief. [O]
- **Best hook families:** **humor** (premise clear instantly), **social** (relatable "POV:" or "when your…"), **visual** (a funny image or character signal), **contrarian**. Why [O]: a joke only lands if the premise is understood before the punchline, so the premise *is* the hook.
- **Pacing:** fast; premise within ~3 s; first laugh early; a "button" (small last laugh) at the end. [H]
- **Story structures:** setup–punchline, rule of three, escalation, reversal, callbacks across a series.
- **Editing style:** cut on the laugh; reaction shots; deliberate silence before punchlines; premise in on-screen text.
- **Best formats:** F-03, F-34, F-48, F-17, F-19, F-27.
- **Length:** 7–40 s.
- **CTA style:** "tag the person who does this"; "part 2?" only for genuine series.
- **Accuracy / ethics / policy:** pranks are covered by P10 (YouTube bans pranks that make victims fear serious danger or that seriously distress minors, R43). Parody that uses a realistic AI likeness of a real person needs AI labels and can breach impersonation rules — TikTok's cartoon-style exemption excludes impersonation (P7, R26). Copying another creator's premise word for word is unoriginal content (P3, P6). Harassment and hate rules apply to "punching down" [H — rule text not gathered here].
- **Common pitfalls:** explaining the joke; long setup; recycled premises; mean-spirited targets; canned laugh tracks.
- **Example concept:**
  - **Hook (text + visual):** "POV: you asked the office printer for ONE page."
  - **Beats:** 1) the printer (creator's voice) cheerfully accepts → 2) prints 40 pages of a stranger's lasagne recipe → 3) creator tries to cancel; printer negotiates like a hostage taker → 4) finally prints the single page — upside down → 5) button: the printer asks for a five-star review.
  - **Target length:** 30 s.
- **Evidence:** [O]/[H] · Confidence: Medium.

### CAT-03 gaming
- **Audience motivations:** getting better at the game, highlight moments, fandom identity, update news, following favourite streamers. [O]
- **Best hook families:** **visual** (the clutch moment or bizarre glitch at frame one), **challenge** ("finish this level without jumping"), **results** ("top 500 using only…"), **educational** ("the setting pros change first"), **humor**. Why [H]: gaming viewers recognise game states instantly, so an unusual state is a strong pattern interrupt.
- **Pacing:** fast; action within the first second; freeze-frames to explain, then back to speed.
- **Story structures:** challenge → attempt → setback → outcome; highlight → breakdown → lesson; tip → proof.
- **Editing style:** reframe 16:9 gameplay for vertical (face cam top, cropped action bottom); zoom to the action; slow-motion replays; on-screen input display; game audio ducked under voice.
- **Best formats:** F-44, F-33, F-38, F-21, F-27, F-46, F-26.
- **Length:** 15–60 s. Keep claimable footage at or under 60 s on YouTube Shorts (P12).
- **CTA style:** "follow for the next attempt"; "what's your loadout?"; stream schedule.
- **Accuracy / ethics / policy:** game footage use without a publisher licence must be minimal on YouTube, while instructional step-by-step commentary can be monetised (P13). Silent gameplay or others' stream clips run into reused content (P2) and aggregator rules (P5, P6). Gratuitous-violence montages are not advertiser-friendly (P13, R58). "Story over gameplay background" videos (F-16) combine two reuse risks (P1). Publisher rules sit on top: Nintendo allows monetisation only through the methods it lists and requires creative input; Microsoft requires a non-affiliation notice and excludes Minecraft (Mojang's own rules); Epic's fan content policy is framed as non-commercial; all can revoke permission (P15). See [case study CS-18](case-studies.md#cs-18-camman18) for a Shorts gaming channel built on scripted voiceover over the creator's own gameplay.
- **Common pitfalls:** raw gameplay with no voice; unreadable 16:9 frames on phones; inside jokes; reposting other streamers' clips; background music that triggers claims.
- **Example concept:**
  - **Hook (challenge, text):** "Can I finish this level without touching the floor once?"
  - **Beats:** 1) rules + a quick fly-over of the level → 2) first attempt fails at the spinning platform (freeze, red circle) → 3) creator explains the timing trick with an input overlay → 4) clean run, slow-motion on the hard jump → 5) "Next: no double jump."
  - **Target length:** 45 s, creator's own footage of a game whose publisher allows monetised videos (check first).
- **Evidence:** [O]; policy [V] · Confidence: Medium.

### CAT-04 education
- **Audience motivations:** curiosity, self-improvement, school or work utility, identity as "someone who learns", saving for later. [O]
- **Best hook families:** **question** ("why does…?"), **curiosity** (information gap), **contrarian** (a misconception), **educational** (a promised skill), **authority** (a relevant credential), **demonstration**. Why [O]: a concrete question the viewer cannot yet answer opens an information gap the video then closes — see [hooks research](../research/hooks.md).
- **Pacing:** medium; one idea per video; brief holds after key points; visual change every 2–4 s. [H]
- **Story structures:** question → evidence → answer; misconception → correction; worked example; problem → solution.
- **Editing style:** diagrams and progressive reveals; key words on screen (not the full transcript); highlight boxes; consistent visual language per series.
- **Best formats:** F-01, F-15, F-37, F-09, F-06, F-36, F-39, F-22.
- **Length:** 30–90 s; YouTube Shorts allow up to 3 minutes (P12) when depth is the value; TikTok Creator Rewards needs over 1 minute (P3). Test whether extra length earns its keep.
- **CTA style:** "save this"; "comment the next question"; series pointer.
- **Accuracy / ethics / policy:** health content must match health-authority guidance on YouTube (P8, R30); TikTok's STEM feed requires passing Poynter's accuracy review (P14); licensed health professionals can apply for YouTube health panels (P14). Show sources on screen. Clearly non-realistic animation needs no AI label (P7).
- **Common pitfalls:** too many ideas; jargon; "Hi guys, today we're going to…" intros; unverified viral facts; simplifying until it is wrong.
- **Example concept:**
  - **Hook (question + visual):** a glass of water with ice — "Almost every solid sinks in its own liquid. Why doesn't ice?"
  - **Beats:** 1) demo: a frozen olive-oil cube sinks in olive oil; an ice cube floats in water → 2) diagram: water molecules lock into an open hexagonal pattern when frozen, so ice is less dense → 3) consequence: lakes freeze from the top down → 4) why that lets fish survive winter → 5) loop back to the glass.
  - **Target length:** 50 s (verify the oil demo on camera before scripting).
- **Evidence:** [O]/[H]; policy [V] · Confidence: Medium.

### CAT-05 storytelling
- **Audience motivations:** being transported by a story, empathy, finding out what happens, lessons. [O]
- **Best hook families:** **story** (start in the middle of the action), **mystery**, **emotional**, **curiosity**. Why [O]: an unresolved situation creates a question the viewer stays to close.
- **Pacing:** medium but escalating; a new development roughly every 5–10 s; no dead air. [H]
- **Story structures:** in medias res → flashback → escalation → climax → resolution; three-act micro-story; and–but–therefore — see [storytelling frameworks](../databases/storytelling-frameworks.md).
- **Editing style:** cut on story beats; props and B-roll as visual evidence; sparing music under emotional beats; captions.
- **Best formats:** F-17, F-16 (original stories only), F-45, F-10, F-34, F-18.
- **Length:** 45–180 s; serialise anything longer.
- **CTA style:** "follow for part 2" only when part 2 exists; "has this happened to you?".
- **Accuracy / ethics / policy:** YouTube's inauthentic-content examples include narrated stories with only superficial differences (P1). Copying forum stories is reuse (P2–P6). Label fiction and embellishment; protect the privacy of real people [H]. Synthetic voices or realistic AI visuals follow P7.
- **Common pitfalls:** long preamble; splitting a story only to force a follow (bait); stolen stories; too many characters to track.
- **Example concept (for a creator with a true story of this shape):**
  - **Hook (story):** "I returned a library book 23 years late. The librarian already knew my name."
  - **Beats:** 1) the book slides across the counter → 2) flashback: borrowed at age nine, family moved cities → 3) found it in a moving box last month — close-up of the date stamp → 4) at the library, the record shows a note a staff member left years ago → 5) resolution: fine waived; the book gets a second date stamp.
  - **Target length:** 75 s.
- **Evidence:** [O] · Confidence: Medium.

### CAT-06 facts-trivia
- **Audience motivations:** quick curiosity hits, something surprising to repeat to others, the small win of knowing. [O]
- **Best hook families:** **curiosity**, **question**, **contrarian**, **visual**. Why [H]: a single surprising claim is the whole value, so it must appear immediately and be proved visually.
- **Pacing:** fast; the fact within 3–5 s; one fact per video or a rapid list.
- **Story structures:** claim → proof → twist; listicle/countdown; quiz.
- **Editing style:** bold on-screen text; visuals that *prove* the fact; source caption in a corner.
- **Best formats:** F-08, F-28, F-09, F-15, F-39, F-40; F-41 only with the mitigations listed in [content-formats](content-formats.md#f-41-faceless-ai-voice--stock-footage-moneyprinter-default).
- **Length:** 15–45 s.
- **CTA style:** "did you know this?"; quiz score in comments.
- **Accuracy / ethics / policy:** this is the category most often produced by automated AI-voice pipelines, so P1 (template sameness) is the main monetisation risk. Misrepresenting authoritative sources is misinformation on TikTok (P8); Snapchat makes creators responsible for fact-checking (P6).
- **Common pitfalls:** unverifiable "facts"; facts everyone has already seen; no visual proof; no source.
- **Example concept:**
  - **Hook (visual + question):** a jar of crystallised honey — "Why doesn't honey go off?"
  - **Beats:** 1) close-up of the jar → 2) very low water content (diagram) → 3) acidity and other antimicrobial properties (check the chemistry against a reliable source) → 4) caveat: let water in and it can ferment → 5) "keep the lid on".
  - **Target length:** 35 s.
- **Evidence:** [O]/[H]; policy [V] · Confidence: Medium.

### CAT-07 history
- **Audience motivations:** curiosity about the past, heritage and identity, stories, explaining the present. [O]
- **Best hook families:** **mystery**, **story**, **curiosity**, **visual** (an archive image with something odd in it), **contrarian** (myth-busting).
- **Pacing:** medium; archive stills need movement (slow push or pan); a new image every 2–4 s. [H]
- **Story structures:** cold open → context → turning point → consequence today; mystery → clues → solution; then vs now.
- **Editing style:** slow pans across archive stills, map animations, dates on screen, period-appropriate sound.
- **Best formats:** F-18, F-40, F-15, F-45, F-09, F-35.
- **Length:** 45–120 s.
- **CTA style:** "follow for the next chapter"; "what should I cover next?".
- **Accuracy / ethics / policy:** AI-generated "historical photos" are realistic synthetic content — label them and present them as reconstructions (P7). Archive licensing **[gap]**. Distressing historical material: TechCrunch reports YouTube's 2026 clarification groups "off-putting or distressing" content under inauthentic content (P1, R5) — handle atrocities with context, not shock. Disputed borders draw hostile comments.
- **Common pitfalls:** date dumps; legends told as fact; colourised or AI images passed off as authentic; judging the past only by present-day norms without context.
- **Example concept:**
  - **Hook (mystery + visual):** close-up of an old street sign — "Your town's oldest street name is a clue to something that's gone."
  - **Beats:** 1) the sign → 2) an old map shows a mill on the spot → 3) a parish or council record from the local archive → 4) what happened to the mill → 5) the same corner today, matched shot.
  - **Target length:** 60 s (built from a real local example and licensed archive material).
- **Evidence:** [O]/[H] · Confidence: Medium.

### CAT-08 technology
- **Audience motivations:** doing things faster, buying decisions, staying current, curiosity about how things work. [O]
- **Best hook families:** **demonstration**, **results**, **contrarian** ("stop doing this"), **educational**, **curiosity**. Why [H]: tech claims are cheap and proof is easy to show on screen, so showing beats telling.
- **Pacing:** fast–medium; the demo starts within ~2 s.
- **Story structures:** problem → solution; before/after; myth vs fact; head-to-head comparison.
- **Editing style:** screen-capture zooms, hand-held close-ups, on-screen shortcuts, device and OS version on screen.
- **Best formats:** F-38, F-07, F-23, F-25, F-26, F-02, F-31.
- **Length:** 20–60 s.
- **CTA style:** "save this"; "which phone do you use?" (to plan follow-ups).
- **Accuracy / ethics / policy:** declare sponsorships and gifted devices (P11). Date-stamp OS versions — tips go stale. Security advice must be correct. Realistic AI demos follow P7.
- **Common pitfalls:** reading spec sheets; unreadable screens; tips that only work on one OS without saying so.
- **Example concept:**
  - **Hook (demonstration):** phone camera pointed at a menu in another language — "Your phone can read this aloud to you. Hold it like this."
  - **Beats:** 1) point the camera → 2) translation overlay appears → 3) read-aloud plays → 4) limitation: what happens offline → 5) "save for your next trip".
  - **Target length:** 30 s (name the app and OS version on screen).
- **Evidence:** [O] · Confidence: Medium.

### CAT-09 science
- **Audience motivations:** wonder, understanding, trustworthy explanations. [O]
- **Best hook families:** **demonstration**, **question** (invite a prediction), **curiosity**, **contrarian**, **visual**. Why [H]: a phenomenon that contradicts intuition creates an expectation violation the explanation resolves.
- **Pacing:** medium; demonstrations at speed, explanations slowed with holds.
- **Story structures:** phenomenon → question → explanation → implication; experiment; myth vs fact.
- **Editing style:** macro and slow motion, labelled diagrams, prediction pause before the reveal.
- **Best formats:** F-22, F-37, F-36, F-15, F-29, F-09, F-35.
- **Length:** 30–90 s.
- **CTA style:** "predict in the comments"; "try this" only if it is genuinely safe.
- **Accuracy / ethics / policy:** health-related science falls under P8. TikTok's STEM feed requires suitability and accuracy review (P14). Dangerous demos: YouTube says "Don't try this at home" may not earn an exception (P10, R43). Distinguish a single preliminary study from settled findings.
- **Common pitfalls:** overclaiming from one study; dangerous demos; outdated explanations; no prediction moment.
- **Example concept:**
  - **Hook (question + visual):** two blocks, an ice cube on each; one melts much faster — "Which block is colder?"
  - **Beats:** 1) prediction prompt → 2) touch test: the aluminium block *feels* colder → 3) reveal: the "colder-feeling" block melts the ice faster → 4) explanation: thermal conductivity → 5) twist: a thermometer shows both blocks are the same temperature.
  - **Target length:** 45 s.
- **Evidence:** [O]/[H] · Confidence: Medium.

### CAT-10 sports
- **Audience motivations:** fandom and identity, emotional highs, debate, learning technique, results news. [O]
- **Best hook families:** **visual** (the moment), **emotional**, **contrarian** (hot takes), **authority** (coach or player analysis), **question**.
- **Pacing:** fast for highlights; medium for breakdowns with freeze-frames.
- **Story structures:** moment → breakdown → lesson; claim → evidence (debate); comeback arc.
- **Editing style:** slow motion, telestration (drawn arrows and circles), crowd sound, score overlays.
- **Best formats:** F-33, F-32, F-27, F-21, F-07 (drills), F-39, F-05 (with care).
- **Length:** 15–60 s; keep anything with broadcast footage at or under 60 s on YouTube Shorts (P12).
- **CTA style:** debate prompt ("who's right?"); team identity.
- **Accuracy / ethics / policy:** broadcast footage is usually claimed by rights holders; a claimed Short over one minute is blocked globally (P12) and reposted highlights hit reused-content and aggregator rules (P2, P5, P6). League and broadcaster clip policies **[gap]** — partly filled by P16: the Premier League reports removing hundreds of thousands of clips a season, the NFL has issued DMCA takedowns and now licenses footage to selected creators, the NBA has historically tolerated fan highlights, and music synced into clips has drawn lawsuits (P16, P17). Filming youth sport: YouTube's child safety policy applies (P10, R44); get guardians' consent [H].
- **Common pitfalls:** reposting broadcast highlights; hot takes without evidence; ignoring rights; filming minors without consent.
- **Example concept:**
  - **Hook (authority + visual):** "Goalkeeper coach here — this is the half-second that decides a penalty."
  - **Beats:** 1) a penalty from the creator's own training session → 2) freeze: the kicker's hips vs eyes → 3) the keeper's early lean, telestrated → 4) the drill that fixes it → 5) "Keepers: do you guess or wait?"
  - **Target length:** 45 s, all footage self-shot with consent.
- **Evidence:** [O]; policy [V] · Confidence: Medium.

### CAT-11 business
- **Audience motivations:** income, career growth, aspiration, decision support, curiosity about how companies make money. [O]
- **Best hook families:** **results** (with honest proof), **contrarian**, **authority**, **story**, **curiosity** ("where does the money from a coffee go?").
- **Pacing:** medium; numbers on screen as they are said.
- **Story structures:** problem → solution; case study; ranked mistakes; "how X makes money" breakdown.
- **Editing style:** numbers and charts, B-roll of real operations, talking head with receipts.
- **Best formats:** F-01, F-47, F-46, F-39, F-30, F-02, F-43.
- **Length:** 30–90 s.
- **CTA style:** save; ask a question in comments. Avoid "comment WORD for my link" mechanics that read as engagement bait (P6) [H].
- **Accuracy / ethics / policy:** TikTok states it does not want people misled about financial issues (P8, R8). TikTok banned financial services in *branded content* in 2021 while allowing licensed advertisers in ads (P11, **contested**). YouTube may add more prominent AI labels to finance content (P7). Disclose affiliate links and sponsorships (P11). Income claims are regulated by advertising law in many countries **[gap]**.
- **Common pitfalls:** fake income screenshots; guru promises; generic advice; undisclosed affiliate links.
- **Example concept (with a café owner's permission and real numbers):**
  - **Hook (curiosity + visual):** a café receipt — "This €3.20 coffee: where every cent goes."
  - **Beats:** 1) receipt close-up → 2) pie chart builds slice by slice: beans, milk, cup, rent, wages, tax → 3) the slice that surprised the owner → 4) what is left as profit → 5) "Which business should I break down next?"
  - **Target length:** 50 s.
- **Evidence:** [O]; policy [V] · Confidence: Medium.

### CAT-12 product-demo
- **Audience motivations:** deciding whether to buy, solving a specific problem, the satisfaction of watching something work. [O]
- **Best hook families:** **demonstration**, **results**, **visual**, **question** ("does this actually work?"). Why [H]: the viewer's question is "does it work?", and only on-camera proof answers it.
- **Pacing:** fast; the product is in use within 1–2 s.
- **Story structures:** problem → solution; before/after; feature ladder ending in one honest limitation.
- **Editing style:** macro close-ups, hands on the product, crisp sound; no hidden cuts at the proof moment — keep it in one continuous shot.
- **Best formats:** F-23, F-11, F-24, F-26, F-07.
- **Length:** 15–45 s.
- **CTA style:** where to get it, with the disclosure visible.
- **Accuracy / ethics / policy:** paid or gifted products must be declared (YouTube paid-promotion setting, TikTok commercial content toggle — P11). Claims need substantiation [H]. AI-enhanced or composited product visuals that look real follow P7. Financial products in TikTok branded content: P11 (**contested**).
- **Common pitfalls:** a cut right at the proof moment; ad-copy tone; never showing a limitation.
- **Example concept:**
  - **Hook (question + demonstration):** two crisp packets, one vacuum-sealed — "Can a $15 sealer save an open bag of crisps for a week?"
  - **Beats:** 1) day 7: sealed vs clipped packet → 2) the seal process in one shot → 3) crunch test, close mic → 4) it fails on anything wet → 5) verdict: who should buy it.
  - **Target length:** 30 s.
- **Evidence:** [O]; policy [V] · Confidence: Medium.

### CAT-13 reviews
- **Audience motivations:** avoiding a bad purchase (loss aversion), finding a trusted voice, the entertainment of a verdict. [O]
- **Best hook families:** **authority** (time actually spent with the product), **contrarian** ("overrated"), **results** (verdict first), **question**.
- **Pacing:** medium; every claim followed by a proof shot.
- **Story structures:** verdict-first → evidence → who it is for; pros/cons; long-term check-ins.
- **Editing style:** proof shot per claim, score card, split-screen comparisons.
- **Best formats:** F-25, F-26, F-24, F-27, F-32.
- **Length:** 30–90 s.
- **CTA style:** "ask me anything about it"; "follow for the 6-month update".
- **Accuracy / ethics / policy:** disclose free products, affiliate links and sponsorships (P11). Film trailers, game footage and music invite Content ID claims, and claimed Shorts over a minute are blocked (P12, P13). Never fabricate reviews or results (CONVENTIONS ethics rule).
- **Common pitfalls:** undisclosed freebies; reviewing after one day; reading specs aloud; verdicts with no "who is this for".
- **Example concept:**
  - **Hook (authority + results):** "I walked 100 km in these 'all-day comfort' shoes. Verdict at km 3, 40 and 100."
  - **Beats:** 1) new shoes on the scale and in hand → 2) km 3: fine → 3) km 40: the heel-rub problem, shown → 4) km 100: sole wear close-up next to a new pair → 5) verdict + who should buy them.
  - **Target length:** 60 s.
- **Evidence:** [O]; policy [V] · Confidence: Medium.

### CAT-14 documentary
- **Audience motivations:** understanding real events and places, depth, trustworthy reporting. [O]
- **Best hook families:** **mystery**, **story**, **visual**, **emotional**, **curiosity**.
- **Pacing:** medium–slow but dense; short chapters, each ending in a small open question.
- **Story structures:** cold open → stakes → chapters → turning point → present day; investigation (question → clues → answer).
- **Editing style:** archive, interview bites, maps, natural sound; restrained music; dates and locations on screen.
- **Best formats:** F-18, F-20, F-40, F-15, F-10.
- **Length:** 60–180 s; YouTube Shorts allow up to 3 minutes (P12) but any claimed archive or music then blocks the Short — clear rights or stay under 60 s. Serialise longer subjects.
- **CTA style:** pointer to the long-form film; "follow the series".
- **Accuracy / ethics / policy:** reconstructions made with AI that look real must be labelled and called reconstructions (P7). Mostly third-party footage without real narration or analysis runs into reused content (P2). Archive licensing **[gap]**. Consent of interviewees [H]. Distressing material: see the 2026 YouTube clarification (P1, R5).
- **Common pitfalls:** squeezing a 20-minute film into 60 s; wall-to-wall talking heads; unsourced claims; music that tells the viewer what to feel.
- **Example concept (template — research a real local oddity):**
  - **Hook (mystery + visual):** an empty railway platform in a field — "Trains stopped here for decades. There was never a village."
  - **Beats:** 1) drone/walk-up shot of the platform → 2) archive timetable showing the stop → 3) local historian interview → 4) the reason the stop existed → 5) what stands there today.
  - **Target length:** 90 s.
- **Evidence:** [O]/[H] · Confidence: Medium.

### CAT-15 challenges
- **Audience motivations:** participating, competing, belonging to a trend, watching stakes play out. [O]
- **Best hook families:** **challenge**, **visual**, **social** ("everyone's trying this"), **results**.
- **Pacing:** fast; rules stated in ≤3 s; attempts cut tight.
- **Story structures:** attempt → fail → adjust → outcome; escalation; head-to-head.
- **Editing style:** timers, attempt counters, scoreboards, a clear win/lose sound.
- **Best formats:** F-21, F-48, F-26, F-28.
- **Length:** 15–60 s.
- **CTA style:** invite participation via duet/stitch/remix; tag a challenger.
- **Accuracy / ethics / policy:** dangerous challenges are prohibited or age-restricted on YouTube and TikTok; "Don't try this at home" may not earn an exception; dangerous acts by minors and putting minors in risky stunts, dares or pranks are not allowed (P10, R43, R44, R37, R38). TikTok also removes fear-spreading "hoax challenge" warnings (R36).
- **Common pitfalls:** escalating toward danger; eating non-food items; involving children in risk; amplifying hoax challenges.
- **Example concept:**
  - **Hook (challenge):** "Stack 10 coins on a skateboard while it's rolling. 60 seconds. Go."
  - **Beats:** 1) rules + timer → 2) attempt 1 collapses at coin 4 → 3) technique change: slower push, lower stack base → 4) final attempt against the countdown → 5) invite: "Stitch me with your record."
  - **Target length:** 40 s.
- **Evidence:** [O]; policy [V] · Confidence: Medium.

### CAT-16 experiments
- **Audience motivations:** genuine uncertainty about the outcome, curiosity, rooting for a "winner", learning. [O]
- **Best hook families:** **question** (ask for a prediction), **demonstration**, **curiosity**, **challenge**. Why [H]: a stated prediction makes the viewer invested in the outcome.
- **Pacing:** fast setup; the decisive moment in real time or a clearly labelled timelapse; brief explanation.
- **Story structures:** hypothesis → method → result → explanation; tournament bracket across episodes.
- **Editing style:** timer overlays, side-by-side frames, measurement close-ups; no cut at the result.
- **Best formats:** F-22, F-26, F-29, F-11.
- **Length:** 30–90 s.
- **CTA style:** "predict before the reveal"; "what should I test next?".
- **Accuracy / ethics / policy:** safety rules (P10); faked or staged results are deception (CONVENTIONS ethics rule); experiments on your own health fall under P8. Publish boring results too.
- **Common pitfalls:** unfair tests; no control; burying the result; hiding the method.
- **Example concept:**
  - **Hook (question + visual):** three identical ice slabs on a path — "Salt, sugar or sand: which clears ice fastest?"
  - **Beats:** 1) prediction prompt → 2) equal amounts poured, timer starts → 3) labelled timelapse → 4) result with a ruler on the melt area → 5) explanation: salt and sugar lower the freezing point; sand adds grip, not melt.
  - **Target length:** 50 s.
- **Evidence:** [O]/[H] · Confidence: Medium.

### CAT-17 tutorials
- **Audience motivations:** getting a specific task done, saving time, feeling competent. [O]
- **Best hook families:** **results** (show the finished thing), **demonstration**, **educational**, **question**. Why [H]: tutorial viewers often arrive with intent (often via search — TikTok's Creator Rewards scores "search value", P3), so proving the outcome is reachable keeps them.
- **Pacing:** medium; one step per shot; repeat the tricky motion; short holds on each result.
- **Story structures:** result → steps → common mistake → result again.
- **Editing style:** numbered steps on screen, zooms, freeze-frames, one consistent camera angle.
- **Best formats:** F-07, F-38, F-37, F-46, F-06, F-11.
- **Length:** 30–90 s; split into parts rather than rushing.
- **CTA style:** "save this"; "part 2: the advanced version".
- **Accuracy / ethics / policy:** dangerous procedures fall under P10; health how-tos under P8; show safety gear where relevant; software steps should name the version.
- **Common pitfalls:** skipped steps; too fast; ambiguous tools or quantities; results that only work with special equipment.
- **Example concept:**
  - **Hook (results):** a perfectly flat folded fitted sheet — "Fold a fitted sheet flat in four moves."
  - **Beats:** 1) the result → 2) tuck corners inside out → 3) pair the corners → 4) fold to a rectangle → 5) the result again, side by side with a scrunched one.
  - **Target length:** 35 s.
- **Evidence:** [O] · Confidence: Medium.

### CAT-18 motivation
- **Audience motivations:** emotional lift, identity and discipline, comfort in hard moments. [O]
- **Best hook families:** **emotional**, **story**, **authority**, **contrarian** ("motivation is overrated — do this instead").
- **Pacing:** medium–slow; music-led; held shots on real effort.
- **Story structures:** struggle → turning point → lesson; then vs now; a principle → proof from a real life.
- **Editing style:** music swell timed to the turning point, B-roll of real effort, emphasis captions.
- **Best formats:** F-17, F-47, F-01, F-43, F-10.
- **Length:** 20–60 s.
- **CTA style:** "save this for a hard day"; "send it to someone who needs it".
- **Accuracy / ethics / policy:** the classic quote-over-stock-with-music channel is exactly what P1 (template sameness) and P2 (reused speeches, film clips) target. Promises about income or health fall under P8 and P11. Mental-health topics deserve extra care; platform-specific mental-health rules were not gathered this session **[gap]**.
- **Common pitfalls:** generic quotes over stock footage; borrowed celebrity speeches; toxic "hustle" claims; promising outcomes.
- **Example concept (for a creator with real footage):**
  - **Hook (story):** "Day 1, I couldn't run to the bus stop. Day 200, the bus stop is my halfway point."
  - **Beats:** 1) day-1 footage, out of breath → 2) the low point (week 3) → 3) the one tiny rule that stuck: "shoes on every day, even if I don't run" → 4) day-200 run past the bus stop → 5) one-line lesson.
  - **Target length:** 40 s.
- **Evidence:** [O]; policy [V] · Confidence: Medium.

### CAT-19 news
- **Audience motivations:** staying informed, knowing what affects *me*, having something to discuss, reducing anxiety by understanding. [O]
- **Best hook families:** **educational** ("what this means for you"), **question**, **visual** (the scene or document), **authority** (sourced). Why [H]: personal relevance beats drama for retention without misleading.
- **Pacing:** medium; facts and sources on screen as they are said.
- **Story structures:** what happened → why it matters → what's known/unknown → what's next (inverted pyramid).
- **Editing style:** sourced screenshots, maps, lower thirds, a visible date stamp; restrained music.
- **Best formats:** F-31, F-02, F-40, F-39, F-18.
- **Length:** 30–90 s.
- **CTA style:** "follow for updates"; "what questions do you have?".
- **Accuracy / ethics / policy:** TikTok makes unverified information about emergencies or unfolding events ineligible for For You, and can label content fact-checkers cannot verify as "unverified" (P8, R8, R9). Snapchat makes misleading or sensational headlines, and old events presented as breaking, ineligible (P6, R18). YouTube may add a more prominent AI label on elections, conflicts, disasters, finance and health (P7, R21). Realistic AI depictions of news events must be labelled. Broadcast clips follow P2 and P12. Research on how audiences use short video for news was not gathered this session **[gap]** — partly filled 2026-12-20 in [PLT-21](../research/platform-algorithms.md#plt-21-outside-the-us-short-video-is-a-mainstream-news-habit-strongest-in-southeast-asia-africa-and-latin-america-weakest-in-western-europe): weekly online news video use is above 80% in Thailand, Indonesia, Peru and South Africa and about 50% in Germany, the UK and the Netherlands; almost four in ten 18–24s use TikTok weekly for news video (Reuters Institute, 2026).
- **Common pitfalls:** speed over verification; sensational headline; old story presented as new; mixing opinion and reporting without labelling which is which.
- **Example concept (template — verify a real change first):**
  - **Hook (educational):** "Your train fare changes on Sunday. Here's what it means for a typical commute."
  - **Beats:** 1) the headline in plain words → 2) who is affected → 3) the operator's published numbers on screen → 4) what is not yet known → 5) source and date stamp.
  - **Target length:** 45 s.
- **Evidence:** [O]; policy [V] · Confidence: Medium.

### CAT-20 commentary
- **Audience motivations:** having a view validated or challenged, debate, entertainment, making sense of events. [O]
- **Best hook families:** **contrarian**, **question**, **social**, **authority**. Why [O]: a clear position invites agreement or disagreement, which drives comments.
- **Pacing:** medium; evidence cut in quickly.
- **Story structures:** thesis → steelman of the other side → evidence → conclusion; reaction with analysis.
- **Editing style:** green screen with receipts, jump cuts, on-screen quotes with sources.
- **Best formats:** F-32, F-02, F-04, F-05, F-33.
- **Length:** 30–90 s; if using claimable clips on YouTube Shorts, ≤60 s (P12).
- **CTA style:** invite respectful disagreement ("tell me where I'm wrong").
- **Accuracy / ethics / policy:** using others' clips requires significant original commentary on YouTube (P2); Meta and Snapchat accept commentary and reaction as transformation but not pretext reposts (P4, P6). Misrepresenting sources is misinformation (P8). Clickbait framing is ineligible on Snapchat (P6). Harassment rules apply when the subject is a person [H].
- **Common pitfalls:** rage bait; reacting without adding anything; strawmanning; dog-piling a small creator.
- **Example concept:**
  - **Hook (contrarian):** "Restaurants that hide their prices online are losing customers like me."
  - **Beats:** 1) thesis → 2) steelman: why some owners do it → 3) creator's own test: five local menus, three without prices — what happened when they called → 4) conclusion with nuance → 5) "Owners, tell me why you do it."
  - **Target length:** 60 s.
- **Evidence:** [O]; policy [V] · Confidence: Medium.

### CAT-21 fiction
- **Audience motivations:** escape, being transported by a story, solving a mystery, attachment to characters, waiting for the next episode. [O]
- **Best hook families:** **mystery**, **story**, **visual**, **emotional**, **humor**.
- **Pacing:** varies by genre; each episode advances one development and ends on a cliffhanger.
- **Story structures:** serial episodes with cliffhangers; twist ending; found-footage; anthology — see [storytelling frameworks](../databases/storytelling-frameworks.md).
- **Editing style:** cinematic framing, sound design, title cards, a consistent visual identity across episodes.
- **Best formats:** F-34, F-03, F-16 (original writing), F-36, F-45.
- **Length:** 20–120 s per episode.
- **CTA style:** "follow for episode 4"; "post your theory".
- **Accuracy / ethics / policy:** fiction that looks real (found footage, fake news bulletins, fake emergencies) can mislead — label it as fiction in caption or on screen [H]. Realistic AI characters or scenes must be labelled (P7); TikTok treats "repurposed media" as misinformation (P8); YouTube's 2026 clarification lists AI personas discussing topics as inauthentic (P1, R5). Never impersonate real people.
- **Common pitfalls:** fiction mistaken for real events; cliffhangers that never resolve (engagement bait, P6); broken continuity between episodes.
- **Example concept:**
  - **Hook (mystery, text):** "Every night at 3:07 my smart speaker adds one item to my shopping list. I live alone. (fiction)"
  - **Beats:** 1) phone screen: the list with one new item, "torch" → 2) the next nights add "spade", then "map of Elm Road" → 3) creator walks to Elm Road with a torch → 4) freshly turned soil under a streetlight → 5) cliffhanger: back home, the speaker says the creator's name.
  - **Target length:** 50 s per episode.
- **Evidence:** [O]/[H]; policy [V] · Confidence: Medium.

---

## Cross-category insights [H]

1. **Every platform now rewards transformation and punishes reposting.** YouTube (P1, P2), TikTok (P3), Facebook (P4), Instagram (P5) and Snapchat (P6) all draw the line at "new or creative changes" / "meaningful enhancement" / "significant original commentary". Categories that depend on borrowed footage (sports, gaming, commentary, entertainment, motivation) carry the highest structural risk.
2. **Rights shape length.** On YouTube, any claimable third-party material pushes a Short to ≤60 s (P12); TikTok's Creator Rewards needs >60 s (P3). For rights-heavy categories (sports, gaming, reviews of films/music) the two incentives conflict; original footage removes the conflict.
3. **Accuracy is an eligibility condition, not just ethics.** Health, finance, news and science content can lose For You eligibility (TikTok), recommendation eligibility (Snapchat) or be removed (YouTube medical policy). Credibility programmes (YouTube health panels, TikTok STEM feed) reward verified accuracy (P14).
4. **Physical-risk categories (challenges, experiments, pranks, tutorials) need a safety check before scripting.** Warnings do not make dangerous content acceptable (P10).
5. **AI is allowed; unlabelled realism and templated mass production are not.** Labels are required for realistic synthetic media on all three major platform families (P7), and YouTube says disclosure does not itself limit reach — but templated AI output and AI personas fall under inauthentic content (P1).

## Contradictions recorded

- **Length incentives:** TikTok Creator Rewards rewards videos over one minute (R7) while YouTube blocks claimed Shorts over one minute (R48). Not a factual contradiction, but opposite pressures on the same video.
- **AI disclosure vs inauthentic content:** YouTube says AI disclosure will not limit audience or monetization eligibility (R21), yet the 2026 clarification reported by TechCrunch lists AI personas discussing topics as inauthentic (R5). Disclosure is necessary, not sufficient.
- **TikTok financial promotions:** 2021 press reports a ban on financial services in branded content (R46); TikTok's current Ads policy allows licensed financial advertisers (R47). They are different policy tracks; the current branded-content status is unconfirmed **(contested)**.
- **Meta label name:** "AI info" (Meta newsroom, R28) vs "Made with AI" on an Instagram help page (see content-formats R27–R29).

## Sources

All accessed 2026-12-20. "Via search summary" = read through search-result summaries; the page could not be fetched in this session. IDs are shared with [content-formats](content-formats.md); entries R1–R31, R35 and R39–R42 are listed in full there and repeated briefly here where cited.

- **R1.** [Channel monetization policies (inauthentic content; reused content)](https://support.google.com/youtube/answer/1311392) — YouTube Help (official). Via search summary.
- **R5.** [YouTube clarifies policies around AI slop and upsetting videos](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/) — TechCrunch (press), 2026-07-20. Via search summary.
- **R7.** [Introducing the new Creator Rewards Program](https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program) — TikTok Newsroom (official), 2024-03-18. Via search summary.
- **R8.** [Community Guidelines: Integrity and Authenticity](https://www.tiktok.com/community-guidelines/en/integrity-authenticity/) — TikTok (official; 2024-04-17 version). Via search summary.
- **R9.** [Combating harmful misinformation](https://www.tiktok.com/transparency/combating-misinformation/) — TikTok Transparency Center (official). Via search summary.
- **R18.** [Content Guidelines for Recommendation Eligibility](https://snap.com/content-recommendation-guidelines) — Snap (official; 2024-05-13). Via search summary.
- **R21.** [Disclosing use of altered or synthetic content](https://support.google.com/youtube/answer/14328491) — YouTube Help (official). Via search summary.
- **R26.** [TikTok AI-generated content label](https://fortune.com/2024/05/09/tiktok-ai-generated-content-label-misinformation/) — Fortune (press), 2024-05-09. Via search summary.
- **R28.** [Our approach to labeling AI-generated content and manipulated media](https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/) — Meta Newsroom (official), 2024-04. Via search summary.
- **R30.** [Medical misinformation policy](https://support.google.com/youtube/answer/13813322) — YouTube Help (official). Via search summary.
- **R32.** [Apply to be a source in YouTube health features](https://support.google.com/youtube/answer/12796915) — YouTube Help (official). Via search summary.
- **R33.** [Take discovery to a new level with STEM feed](https://newsroom.tiktok.com/take-discovery-to-a-new-level-with-stem-feed?lang=en) — TikTok Newsroom (official), 2023-03-14. Via search summary.
- **R34.** [TikTok launches dedicated feed for STEM content across Europe](https://newsroom.tiktok.com/tiktok-launches-dedicated-feed-for-stem-content-across-europe) — TikTok Newsroom (official), 2024-04-02. Via search summary.
- **R36.** [Online challenges](https://www.tiktok.com/safety/online-challenges) — TikTok Safety Center (official). Via search summary.
- **R37.** [Community Guidelines: Mental and Behavioral Health](https://www.tiktok.com/community-guidelines/en/mental-behavioral-health) — TikTok (official; 2024-04-17 version). Via search summary.
- **R38.** [TikTok Ads policy: Violence and Dangerous Activities](https://ads.tiktok.com/help/article/tiktok-ads-policy-violence-and-dangerous-activities) — TikTok Ads Help (official), updated 2026-01. Via search summary.
- **R43.** [Harmful or dangerous content policy](https://support.google.com/youtube/answer/2801964) — YouTube Help (official). Via search summary.
- **R44.** [Child safety policy](https://support.google.com/youtube/answer/2801999) — YouTube Help (official). Via search summary.
- **R45.** [Branded Content Policy](https://www.tiktok.com/legal/bc-policy) — TikTok (official; last updated 2023-11). Via search summary.
- **R46.** [TikTok prohibits financial services and products in branded content](https://mumbrella.com.au/tiktok-prohibits-financial-services-and-products-branded-content-693178) — Mumbrella (trade press), 2021. Via search summary.
- **R47.** [TikTok Ads policy: Financial Services](https://ads.tiktok.com/help/article/tiktok-ads-policy-financial-services?lang=en) — TikTok Ads Help (official). Via search summary.
- **R48.** [Understand three-minute YouTube Shorts](https://support.google.com/youtube/answer/15424877?hl=en) — YouTube Help (official), effective 2024-10-15. Via search summary.
- **R49.** [Add branded content restrictions & disclosure labels (paid product placements, sponsorships & endorsements)](https://support.google.com/youtube/answer/154235?hl=en) — YouTube Help (official). Via search summary.
- **R50.** [YouTube Branded Content Policies](https://support.google.com/youtube/answer/17596007?hl=en) — YouTube Help (official). Via search summary.
- **R51.** [YouTube Copyright Basics](https://support.google.com/youtube/answer/138161) — YouTube Help (official). Via search summary.
- **R52.** [What kind of content can I monetize?](https://support.google.com/youtube/answer/2490020?hl=en) — YouTube Help (official). Via search summary (the summary did not say which of R51/R52 carries the game-commentary wording; both are cited together).
- **R53.** [Learn about Content ID claims](https://support.google.com/youtube/answer/6013276?hl=en) — YouTube Help (official). Via search summary.
- **R55.** [YouTube bans dangerous prank videos](https://www.cbsnews.com/dfw/news/youtube-bans-dangerous-prank-videos/) — CBS News (press), 2019-01. Via search summary.
- **R56.** [Refreshing our policies to support community well-being](https://newsroom.tiktok.com/refreshing-our-policies-to-support-community-well-being?lang=en) — TikTok Newsroom (official), 2020-12-15. Via search summary.
- **R58.** [Advertiser-friendly content guidelines](https://support.google.com/youtube/answer/6162278?hl=en) — YouTube Help (official). Via search summary; the gameplay-violence point appeared in a summary and its attribution to this page is our inference — confirm.

*Added 2026-12-20 (second pass; all via search summary):*

- **R59.** [Nintendo Game Content Guidelines for online video and image sharing platforms](https://www.nintendo.co.jp/networkservice_guideline/en/index.html) — Nintendo (official), updated 2024-09-02. Other language versions (e.g. [pt-br](https://www.nintendo.co.jp/networkservice_guideline/pt-br/), [es-mx](https://www.nintendo.co.jp/networkservice_guideline/es-mx/index.html)) list different monetisation methods. Via search summary.
- **R60.** [Nintendo content sharing guidelines](https://webiis08.mondaq.com/india/copyright/1523144/nintendo-content-sharing-guidelines) — Mondaq (law-firm article; one claim in it overstates monetisation freedom). Via search summary.
- **R61.** [Nintendo can now ban streamers and content creators from using their games…](https://automaton-media.com/en/news/nintendo-can-now-ban-streamers-and-content-creators-from-using-their-games-if-they-are-caught-posting-immoral-content-and-leaks/) — Automaton (press), 2024; [Nintendo updates its online media sharing guidelines](https://siliconera.com/nintendo-updates-its-online-media-sharing-guidelines) — Siliconera (press); [Guidelines 10/24/2023 → 09/02/2024 diff](https://www.diffchecker.com/7agWeGoE) — user-made text comparison. Via search summary.
- **R62.** [Game Content Usage Rules](https://www.xbox.com/en-US/Developers/Rules) — Microsoft/Xbox (official). Via search summary.
- **R63.** [Game Content Usage Rules clarification](https://news.xbox.com/en-us/2015/01/15/game-content-usage-rules-clarification/) — Xbox Wire (official), 2015-01-15. Via search summary.
- **R64.** [Microsoft lets content creators monetize its games on YouTube](https://www.tubefilter.com/2015/01/12/microsoft-content-creators-monetize/) — Tubefilter, 2015-01-12; [Microsoft Studios lays out Let's Play monetization rules](https://www.engadget.com/2015/01/12/microsoft-studios-lays-out-lets-play-monetization-rules/) — Engadget, 2015-01-12. Via search summary.
- **R65.** [Fan Content Policy](https://legal.epicgames.com/epicgames/fan-art-policy) — Epic Games (official). Via search summary.
- **R66.** [Fortnite Developer Terms](https://legal.epicgames.com/fortnite/developer-terms) — Epic Games (official). Via search summary.
- **R67.** [Legal Jibber Jabber](https://www.riotgames.com/en/legal) — Riot Games (official; text seen may be a 2018 version). Via search summary.
- **R68.** [EA's content policy](https://help.ea.com/en//articles/security-and-rules/ea-content-policy/) — EA Help (official). Via search summary.
- **R69.** [Intellectual Property Enforcement Programme](https://www.premierleague.com/en/ip-enforcement-policy) — Premier League (official). Via search summary.
- **R70.** [Premier League anti-piracy results (relaying the UK IPO report)](https://www.ispreview.co.uk/?p=19425) — ISPreview, 2019. Via search summary.
- **R71.** [Premier League claims victories with multi-faceted anti-piracy approach](https://torrentfreak.com/?p=176918) — TorrentFreak, 2019. Via search summary.
- **R72.** [Premier League issues red card to Vine goal uploads on eve of new season](https://techradar.com/news/internet/premier-league-disallows-goals-uploaded-to-vine-on-eve-of-new-season-1261703) — TechRadar, 2014. Via search summary.
- **R73.** [Premier League working on tech to detect copyright-infringing video clips on Twitter](https://silicon.co.uk/workspace/premier-league-video-twitter-vine-150948) — Silicon UK, 2014; [Premier League gets tough on Vine videos](https://www.advanced-television.com/2014/08/15/premier-league-gets-tough-on-vine-videos/) — Advanced Television, 2014-08-15. Via search summary.
- **R74.** [Copyright infringement: will football fans play ball?](https://www.kingsleynapley.co.uk/insights/blogs/corporate-and-commercial-law-blog/copyright-infringement-will-football-fans-play-ball) — Kingsley Napley (law firm). Via search summary.
- **R75.** [Deadspin, NFL and Twitter](https://fortune.com/2015/10/13/deadspin-nfl-twitter/) — Fortune, 2015-10-13. Via search summary.
- **R76.** [Is it #GIFAGEDDON?](https://techcrunch.com/2015/10/12/gifageddon/) — TechCrunch, 2015-10-12. Via search summary.
- **R77.** [The NFL gives creators access to its archives with pre-approved footage](https://digiday.com/marketing/the-nfl-gives-creators-access-to-its-archives-for-content-creation-with-pre-approved-footage) — Digiday. Via search summary.
- **R78.** [NFL lets former players tap its video archive for YouTube posts](https://www.bloomberg.com/news/articles/2025-01-29/nfl-lets-former-players-tap-its-video-archive-for-youtube-posts) — Bloomberg, 2025-01-29. Via search summary.
- **R79.** [NFL creator programmes return for 2026 season](https://lbbonline.com/news/NFL-Creator-Programmes-Return-for-2026-Season) — LBB Online, 2026; [NFL brings back creator programs for the 2026 season](https://www.sportsvideo.org/2026/09/10/nfl-brings-back-creator-programs-to-deliver-access-original-storytelling-during-the-2026-season/) — Sports Video Group, 2026-09-10. Via search summary.
- **R80.** [NFL Creator of the Week campaign](https://www.ana.net/miccontent/show/id/cs-2025-08-mma-nfl-14460) — ANA case study, 2025-08; [NFL partners with Deestroying, Zach King, Dhar Mann and more creators for 2026–2027](https://www.thewrap.com/culture-lifestyle/sports/nfl-creator-partners-2026-2027-season/) — TheWrap. Via search summary.
- **R81.** Commentary on league highlight policies: [Harvard Journal of Sports & Entertainment Law post](https://journals.law.harvard.edu/jsel/wp-json/wp/v2/posts/3001); [By throwing fans and writers in Twitter jail, sports leagues are abusing the law](https://www.inkl.com/news/by-throwing-fans-and-writers-in-twitter-jail-sports-leagues-are-abusing-the-law) — inkl; [Andrew Warren opinion](https://www.sportsbusinessdaily.com/Journal/Issues/2016/09/19/Opinion/Andrew-Warren.aspx) — Sports Business Journal, 2016-09-19. Via search summary; the summary did not show which carries the NBA quote.
- **R82.** [TikTok NBA highlights content creators](https://uk.complex.com/bets/a/andrew-hartley/tiktok-nba-highlights-content-creators) — Complex; [Sound clash](https://frontofficesports.com/article/sound-clash/) — Front Office Sports. Via search summary.
- **R84.** [TikTok Shop's latest IPR report…](https://intellectual-property-helpdesk.ec.europa.eu/news-events/news/tiktok-shops-latest-ipr-report-elton-john-and-dua-lipa-join-ai-copyright-legislative-debate-2025-05-16_en) — European Commission IP Helpdesk, 2025-05-16. Via search summary. (R83 intentionally unused.)
- **R85.** [TikTok copyright takedowns tripled in 2022](https://www.digitalmusicnews.com/2023/10/23/tiktok-copyright-takedowns-tripled-in-2022/) — Digital Music News, 2023-10-23. Via search summary.
- **R86.** [Updates and guidelines for including music in video](https://about.instagram.com/blog/announcements/updates-and-guidelines-for-including-music-in-video) — Instagram (official), 2020. Via search summary.
- **R87.** [Facebook clarifies guidelines around music usage in video posts](https://www.socialmediatoday.com/news/facebook-clarifies-guidelines-around-music-usage-in-video-posts/578357/) — Social Media Today, 2020. Via search summary.
- **R88.** [Facebook and Instagram music guidelines](https://www.digitalmusicnews.com/2020/05/21/facebook-instagram-music-guidelines/) — Digital Music News, 2020-05-21. Via search summary.
- **R89.** [Instagram Help Centre: music availability](https://help.instagram.com/ipad-app/402084904469945) — Instagram Help Centre (official). Via search summary.
- **R90.** [TikTok Commercial Music Library and Facebook Sound Collection](https://mubert.com/blog/tiktok-commercial-music-library-facebook-sound-collection) — Mubert (vendor blog); [Instagram music library for business accounts](https://www.lilachbullock.com/instagram-music-library-business-accounts/) — Lilach Bullock (marketing blog). Via search summary.
- **R91.** [Meta offers royalty-free music library to Instagram Reels advertisers](https://musicbusinessworldwide.com/meta-offers-royalty-free-music-library-to-instagram-reels-advertisers) — Music Business Worldwide (trade press). Via search summary.
- **R92.** [Meta Sound Collection](https://killthedj.com/meta-sound-collection) — Kill The DJ (third-party blog). Via search summary.
- **R93.** Vendor guides on brand music use: [Your brand's guide to safely using music on social media](https://www.epidemicsound.com/blog/brands-using-music-on-social-media/) — Epidemic Sound (vendor); [Instagram Reels music copyright: the 2026 legal guide](https://www.foximusic.com/blog/instagram-reels-music-copyright-legal-guide/) — Foximusic (vendor). Via search summary; the summary did not show which carries the Sony v. Marriott detail.

## Open questions / gaps

1. **News consumption research** (e.g. Reuters Institute Digital News Report, Pew on news influencers) was not gathered — the search budget ran out. CAT-19 has platform rules but no audience data. High priority.
2. **Education research** on short instructional video (segment length, multimedia learning, retention of learning from short clips) not gathered. CAT-04/CAT-17 pacing advice is [O]/[H] only.
3. **Sports and league clip policies**, broadcaster licensing for short-form, and how Content ID treats short sports clips under 60 s — **[gap]**.
4. **Game publisher video policies** (which publishers allow monetised footage) — **[gap]**; P13 covers YouTube only.
5. **Branded-content disclosure on Instagram, Facebook and Snapchat**, and national rules (FTC, ASA, others) — **[gap]**.
6. **Current status of TikTok's 2021 financial-services ban in branded content** — **(contested)**.
7. **Mental-health content rules** (motivation, storytelling about personal struggles) on each platform — **[gap]**.
8. **Platform rules on staged/scripted content presented as real** (fiction, pranks, street interviews) beyond AI labelling — **[gap]**; current advice is [H].
9. **Per-category performance data:** no public dataset with disclosed method compares hook families or lengths by category. Every "best hook" line is [O]/[H] — candidates for `experiments/` (e.g. CAT-04: question vs contrarian hook on the same script).
10. **Instagram, Facebook and Snapchat maximum lengths** were not re-verified here; only YouTube's 3-minute Shorts rule (R48) and TikTok's >1-minute Rewards rule (R7) were confirmed.

**Updates 2026-12-20 (second pass):**

11. **Gap 1 (news audiences)** is partly filled in [platform algorithms PLT-21](../research/platform-algorithms.md#plt-21-outside-the-us-short-video-is-a-mainstream-news-habit-strongest-in-southeast-asia-africa-and-latin-america-weakest-in-western-europe) (Reuters Institute Digital News Report 2025 and 2026). Pew's work on U.S. news influencers is still not gathered.
12. **Gap 3 (sports)** is partly filled by P16. Still missing: the current Premier League and NFL policy documents, the terms of the NFL's approved-footage programmes, enforcement figures after 2018/19, other leagues and broadcasters (UEFA, LaLiga, IPL, Formula 1, NHL, MLB), and how Content ID treats sports clips under 60 s.
13. **Gap 4 (game publishers)** is partly filled by P15. Still missing: Sony/PlayStation, Activision Blizzard (and whether Microsoft's rules now cover its titles), Ubisoft, Take-Two/Rockstar, Mojang (Minecraft), Roblox, and whether Nintendo's list now includes TikTok, YouTube Shorts-only channels or Facebook.
14. **Meta music (P17).** Not opened: the current Facebook music guidelines page, Meta Sound Collection's own terms (commercial vs personal use is **contested**), and which business accounts lose library access. The Sony v. Marriott suit should be checked against the court record.
15. **Music in automated pipelines.** No platform source states what happens when a pre-mixed licensed track (e.g. bought from a stock library) is uploaded to Reels from a business account; record the stock library's social-sync licence terms per track.
