# Content Formats Database
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: 50 short-form video formats — what each is, where it works, its beat structure, cost, strengths, weaknesses and sourced originality/policy risks. · Related: [category playbooks](category-playbooks.md), [hooks research](../research/hooks.md), [hook library](../databases/hook-library.md), [storytelling frameworks](../databases/storytelling-frameworks.md), [editing techniques](../databases/editing-techniques.md), [TikTok](../research/tiktok.md), [YouTube Shorts](../research/youtube-shorts.md), [Instagram Reels](../research/instagram-reels.md)

## How to read this file

- **Evidence.** A format's *existence* and typical beat structure is observable practice, tagged **[O]**. Claims about *why* it works are **[O]** or **[H]** unless a study is cited. Policy statements are **[V]** and carry a source ID (`R1`, `R2`…) that resolves in [Sources](#sources). Almost every policy page here was read through search-result summaries, not fetched directly (the session's network blocked direct fetches); those are marked "via search summary" in Sources.
- **Lengths** are working defaults **[H]**, not platform rules. Test them (see `experiments/`).
- **Cost scale [H]:** Low = phone + free editor, under ~2 h per video. Medium = some gear, props, a second person or real editing skill, ~2–8 h. High = crew, locations, animation, travel or licensed footage, more than a day.
- **Originality risk** (Low / Medium / High) is our judgement **[H]** of how close a format sits to the platforms' reused / unoriginal / inauthentic-content rules, summarised in [Cross-cutting policy rules](#cross-cutting-policy-rules).
- **Platforms** and **categories** use the controlled vocabularies in [CONVENTIONS](../CONVENTIONS.md). "all" = tiktok, youtube-shorts, instagram-reels, facebook-reels, snapchat-spotlight.
- **Hook families** referenced: curiosity, mystery, contrarian, question, results, demonstration, story, educational, emotional, humor, challenge, audio, visual, social, authority — full definitions in the [hook library](../databases/hook-library.md).

## Quick-pick table

| ID | Format | Cost | Best platforms | Best categories | Typical length [H] | Originality risk [H] |
|----|--------|------|----------------|-----------------|--------------------|----------------------|
| F-01 | Talking head | Low | all | education, commentary, business | 20–60 s | Low |
| F-02 | Green-screen commentary | Low | tiktok, instagram-reels, youtube-shorts | news, commentary, technology | 30–90 s | Medium |
| F-03 | POV skit | Low–Med | all | comedy, entertainment, fiction | 10–45 s | Low |
| F-04 | Duet / stitch / remix reaction | Low | tiktok, youtube-shorts, instagram-reels | commentary, education, comedy | 15–60 s | Low–Med |
| F-05 | Reaction / watch-along | Low–Med | youtube-shorts, tiktok, facebook-reels | entertainment, sports, gaming | 20–60 s | High |
| F-06 | Reply-to-comment video | Low | tiktok, instagram-reels, youtube-shorts | education, tutorials, business | 15–60 s | Low |
| F-07 | Step-by-step tutorial | Low–Med | all | tutorials, technology, education | 30–90 s | Low |
| F-08 | Listicle / countdown | Low–Med | all | facts-trivia, technology, reviews | 20–60 s | Medium |
| F-09 | Myth vs fact | Low | all | science, education, facts-trivia | 15–60 s | Low |
| F-10 | Day-in-the-life | Low–Med | tiktok, instagram-reels, youtube-shorts | entertainment, business, documentary | 30–90 s | Low |
| F-11 | Before/after reveal | Low | all | product-demo, tutorials, experiments | 10–30 s | Low |
| F-12 | Transformation (process + reveal) | Med–High | all | entertainment, tutorials, product-demo | 30–90 s | Low |
| F-13 | Satisfying process | Low–Med | all | entertainment, experiments, product-demo | 8–30 s | High if compiled |
| F-14 | ASMR | Low–Med | tiktok, youtube-shorts, instagram-reels | entertainment, product-demo, reviews | 15–60 s | Low |
| F-15 | B-roll explainer with voiceover | Low–Med | all | education, science, history | 30–90 s | Medium |
| F-16 | Text-on-screen story | Low | tiktok, youtube-shorts, facebook-reels | storytelling, fiction, entertainment | 30–120 s | High |
| F-17 | Story time (sit-down) | Low | tiktok, youtube-shorts, instagram-reels | storytelling, comedy, motivation | 45–180 s | Low |
| F-18 | Mini-documentary | Med–High | youtube-shorts, tiktok, facebook-reels | documentary, history, science | 60–180 s | Medium |
| F-19 | Street interview / vox pop | Medium | tiktok, instagram-reels, youtube-shorts | entertainment, facts-trivia, comedy | 20–60 s | Low |
| F-20 | Sit-down interview clip / expert Q&A | Medium | youtube-shorts, instagram-reels, tiktok | business, science, sports | 30–90 s | Low (own) / High (others') |
| F-21 | Challenge | Low–Med | tiktok, snapchat-spotlight, youtube-shorts | challenges, entertainment, sports | 15–60 s | Low |
| F-22 | Experiment / test | Medium | youtube-shorts, tiktok, instagram-reels | experiments, science, technology | 30–90 s | Low |
| F-23 | Product demo | Low–Med | all | product-demo, technology, business | 15–60 s | Low |
| F-24 | Unboxing / first impressions | Low | tiktok, youtube-shorts, instagram-reels | product-demo, reviews, technology | 20–60 s | Low |
| F-25 | Review / verdict | Low–Med | youtube-shorts, tiktok, instagram-reels | reviews, technology, entertainment | 30–90 s | Low–Med |
| F-26 | Versus / comparison | Medium | all | reviews, technology, sports | 20–60 s | Low |
| F-27 | Ranking / tier list | Low | tiktok, youtube-shorts, instagram-reels | entertainment, gaming, sports | 30–90 s | Low |
| F-28 | Quiz / guess-the | Low | all | facts-trivia, education, history | 15–45 s | Low |
| F-29 | Timelapse | Low–Med | all | experiments, science, documentary | 10–30 s | Low |
| F-30 | Behind the scenes | Low | instagram-reels, tiktok, facebook-reels | business, entertainment, documentary | 20–60 s | Low |
| F-31 | News explainer | Low–Med | tiktok, youtube-shorts, instagram-reels | news, business, technology | 30–90 s | Low–Med |
| F-32 | Commentary / hot take | Low | tiktok, youtube-shorts, instagram-reels | commentary, sports, entertainment | 20–75 s | Medium |
| F-33 | Breakdown / analysis | Medium | youtube-shorts, tiktok, instagram-reels | sports, gaming, education | 30–90 s | Medium |
| F-34 | Recurring-character skit series | Low–Med | tiktok, instagram-reels, youtube-shorts | comedy, fiction, entertainment | 15–60 s | Low |
| F-35 | Hypothetical / what-if | Low–Med | youtube-shorts, tiktok | science, entertainment, history | 30–90 s | Low |
| F-36 | Animation / 3D | High (Med with templates) | all | education, science, fiction | 20–90 s | Low–Med |
| F-37 | Whiteboard / drawing explainer | Low–Med | youtube-shorts, tiktok, instagram-reels | education, science, business | 30–90 s | Low |
| F-38 | Screen-recording walkthrough | Low | youtube-shorts, tiktok | tutorials, technology, gaming | 20–75 s | Low |
| F-39 | Data visualisation | Medium | youtube-shorts, tiktok, facebook-reels | business, history, sports | 20–60 s | Low |
| F-40 | Map animation | Medium | youtube-shorts, tiktok, instagram-reels | history, news, documentary | 20–60 s | Low |
| F-41 | Faceless AI-voice + stock footage | Low | youtube-shorts, tiktok, facebook-reels | facts-trivia, education, motivation | 30–60 s | **High** |
| F-42 | Long-form clip repurposing (own) | Low | youtube-shorts, tiktok, instagram-reels | education, business, entertainment | 30–90 s | Low (own) |
| F-43 | Podcast clips | Low | all | business, commentary, motivation | 30–90 s | Low (own) / High (others') |
| F-44 | Live / stream highlights | Low | youtube-shorts, tiktok | gaming, sports, entertainment | 15–60 s | Medium |
| F-45 | Photo-dump / slideshow / photo mode | Low | tiktok, instagram-reels | storytelling, history, tutorials | 10–45 s | Medium |
| F-46 | Tier-of-mistakes | Low | tiktok, youtube-shorts, instagram-reels | tutorials, business, gaming | 30–75 s | Low |
| F-47 | "Things I wish I knew" | Low | all | business, education, motivation | 30–75 s | Low |
| F-48 | Trend / sound participation | Low | tiktok, instagram-reels, snapchat-spotlight | comedy, entertainment, business | 7–25 s | Low–Med |
| F-49 | Prank / hidden camera | Medium | tiktok, youtube-shorts, snapchat-spotlight | comedy, entertainment | 15–60 s | Low originality / **High safety** |
| F-50 | Compilation / clip montage | Low | (avoid unless own footage) | entertainment, sports, comedy | 15–60 s | **High** |

## Cross-cutting policy rules

These rules apply to many formats. Each format entry below points back here instead of repeating them.

### P1 — YouTube: inauthentic (mass-produced / repetitive) content
- **What:** On 2025-07-15 YouTube renamed its "repetitious content" monetization policy to "inauthentic content" and clarified it covers mass-produced or repetitive content — content that looks template-made with little to no variation across videos, or that is easily replicable at scale. YouTube called this a minor update to a long-standing rule and said reaction, clips and commentary channels are not specifically targeted. **[V] (dated 2025-07)** · Confidence: High. Sources: R1, R2, R3, R4, R6.
- **Examples quoted from the policy by third-party guides:** "a channel that uploads narrated stories with only superficial differences between them" and "a channel that uploads slideshows that all have the same narration". **[V] via secondary quotation** · Confidence: Medium (wording not checked against the live page this session). Sources: R1, R39, R40.
- **2026 clarification:** TechCrunch (2026-07-20) reports YouTube broke inauthentic content into three groups: generic/repetitive/template-based content; off-putting or distressing content; and content in which AI personas are used to discuss topics — described as a clarification, not a new rule. **[V] via press report, (dated 2026-07)** · Confidence: Medium. Source: R5.
- **Enforcement:** channels that keep publishing flagged content can be removed from the YouTube Partner Program (R2/R3). A "warning → 90-day suspension → removal" ladder appears in vendor guides but was **not** confirmed in official text **(unverified)**.
- **Creator action:** never ship the same template with new words. Vary structure, visuals, voice and research per video.

### P2 — YouTube: reused content
- **What:** Channels that repurpose content already on YouTube or elsewhere "without adding significant original commentary, substantive modifications or educational or entertainment value" are ineligible for monetization. The policy is applied to the channel as a whole, and monetization can be removed from the entire channel if YouTube "cannot clearly tell that you made the content". Commentary, clips, compilations and reaction videos are reviewed under this policy, which YouTube said was unchanged by the July 2025 update. **[V]** · Confidence: High. Sources: R1, R2.
- A vendor guide reports that permission from the original creator does not by itself satisfy the policy. **[O] via search summary** · Confidence: Low. Source: R41.
- **Creator action:** your contribution (analysis, narration that adds facts, a test, a ranking) should be the reason to watch, not a garnish on someone else's footage.

### P3 — TikTok: For You feed (FYF) originality and the Creator Rewards Program
- **What:** TikTok's Integrity & Authenticity guidelines (version released 2024-04-17) make content ineligible for the For You feed if it is unoriginal or reproduced without any new or creative changes. Ineligible content stays up (profile, search) but is not recommended; repeated violations can make a whole account temporarily ineligible. **[V] (dated 2024-04)** · Confidence: High. Sources: R8, R11.
- A third-party guide lists content uploaded with another platform's watermark, or a simple GIF, as typical unoriginal examples. **[O]** · Source: R11.
- TikTok tested a "content check" in TikTok Studio that tells creators before posting whether a video may be ineligible for the FYF. **[V] via press** · Source: R10.
- **Creator Rewards Program:** TikTok's newsroom (2024-03-18) says the program rewards high-quality, original content over one minute long, scored on originality, play duration, search value and audience engagement. **[V] (dated 2024-03)** · Confidence: High. Source: R7. Eligibility thresholds (18+, 10k followers, 100k views in 30 days) and "qualified view" definitions come from third-party guides and disagree with each other **(unverified stat)**.

### P4 — Facebook (Meta): unoriginal content
- **What:** On 2025-07-14 Meta announced action against accounts that repeatedly repost other creators' content without permission or meaningful enhancement. Penalties reported: temporary loss of monetization and reduced distribution. Reactions, commentary and trend participation with a unique take remain allowed. Meta also reported removing about 10 million profiles impersonating large creators and acting against 500,000+ spam accounts that year, testing a link back to the original on duplicates, and adding post-level insights in the Professional Dashboard that show distribution/monetization risk. **[V] (dated 2025-07)** · Confidence: High. Sources: R12, R13.

### P5 — Instagram: originality ranking and aggregators
- **What:** Instagram said in 2022 it would rank original content higher and not "overvalue aggregators" (R17). In April 2024 it described replacing reposted Reels in recommendations with the original ("Direct Replace") and tagging the original creator (R14). On 2026-04-30 press reported Instagram extended the aggregator rule beyond Reels to photos and carousels: accounts that mainly share content they did not create or meaningfully transform will no longer be recommended to non-followers; Mosseri advised aggregators to remix and "make it your own" (R15, R16). Meta had not published detailed edge-case guidance (R15). **[V] via press, (dated 2026-04)** · Confidence: Medium–High.

### P6 — Snapchat: recommendation eligibility (Spotlight)
- **What:** Snap's Content Guidelines for Recommendation Eligibility (English version released 2024-05-13) make ineligible: posting content you did not create and have not transformed in a creative way (via commentary, reactions, etc.); low-effort "reaction" content that is merely a pretext to repost someone else's content; engagement bait such as a "wait for it" caption with no payoff; misleading or sensationalised headlines or tiles (e.g. presenting a celebrity's years-old arrest as breaking news); and false or unsubstantiated health information. Creators are responsible for fact-checking their content, moderation blends technology and human review, and accounts that repeatedly violate the guidelines may have reach reduced. **[V] (dated 2024-05)** · Confidence: High. Source: R18.
- Snap's Creator Monetization Policy says monetized accounts should consistently demonstrate originality and authenticity (R19). Spotlight Terms set payout eligibility (public profile, account ≥1 month old, ≥1,000 followers, eligible country) and warn only a small percentage of submitters get paid (R20). **[V]**
- Third-party guides say Spotlight Snaps should carry no other-platform watermarks and cite 5–60 s and a ≥3:4 aspect ratio — not confirmed on an official page this session **[O]** · Source: R42.

### P7 — AI-generated / synthetic media labelling
- **YouTube:** creators must disclose realistic content that is meaningfully altered or synthetically generated (any AI audio, video or image tool); clearly unrealistic/animated content and minor edits do not need disclosure. YouTube may apply the label itself; photorealistic content gets a label on the player; sensitive topics (elections, conflicts, disasters, finance, health) can get a more prominent label. YouTube says disclosure does not limit audience or monetization eligibility. **[V] (rollout 2024-03; label changes 2026-05)** · Sources: R21, R22, R23.
- **TikTok:** creators must label AIGC that contains realistic images, audio or video; TikTok can auto-label (creators cannot remove an auto-label); cartoon-style AI is outside the realism rule if it breaks no other policy; TikTok reads C2PA Content Credentials and (Nov 2025) tests invisible watermarking. **[V]** · Sources: R24, R25, R26.
- **Meta (Facebook, Instagram):** Meta may require an AI label for photorealistic video or realistic-sounding audio digitally created or altered with AI (examples: a realistic AI person talking; an AI-generated song; a cartoon landscape needs no label); penalties may apply to unlabelled required content. Label renamed "AI info" in 2024 (Instagram's help page still says "Made with AI" — naming inconsistency). **[V] (dated 2024)** · Sources: R27, R28, R29.
- **Open point:** whether a generic synthetic *narrator* voice (no real person imitated) counts as "realistic-sounding audio" on Meta is not settled by the text we saw **(contested)**. Default: disclose on Meta when the voice could pass as human **[H]**.

### P8 — Accuracy and misinformation
- **TikTok:** misinformation that may cause significant harm is removed regardless of intent; misinformation that may cause moderate harm (e.g. unproven treatment for a minor illness, conspiracy theories, repurposed media, misrepresented authoritative sources) is FYF-ineligible; content fact-checkers cannot verify can be labelled "unverified" and made FYF-ineligible; unverified information about emergencies or unfolding events is FYF-ineligible. **[V]** · Sources: R8, R9, R35.
- **YouTube medical misinformation:** content contradicting local health authority guidance on prevention, treatment or denial of conditions is not allowed (examples: vaccines causing cancer outside recognised rare side effects; promoting diet/exercise instead of approved cancer treatment). Content that condemns, disputes or satirises misinformation can be allowed with context. **[V]** · Sources: R30, R31.
- **Snapchat:** false/unsubstantiated health information ineligible; creators must fact-check (P6, R18).

### P9 — Gaps in this section
Dangerous challenges/stunts, pranks, branded-content/paid-partnership disclosure, music licensing (commercial music on business accounts), and sports/game/broadcast footage rights could not be verified against official pages this session (search budget exhausted). Formats that depend on them say **[gap]**. See [Open questions](#open-questions--gaps).

---

## Formats

Each entry: what · best platforms · best categories · beats · length · production & cost · strengths · weaknesses · originality/policy risk · original example · evidence.

### F-01 Talking head (direct to camera)
- **What:** Creator speaks to camera (chest-up), cut tight with jump cuts, punch-in zooms, captions and occasional B-roll or on-screen text.
- **Best platforms:** all (snapchat-spotlight skews lighter/entertainment [H]). **Best categories:** education, commentary, business, motivation, technology, news, storytelling.
- **Beats:** 1) Hook line with a visual cue in the first second (close framing, gesture, prop, on-screen text) → 2) one-sentence context → 3) 2–4 points, each marked by a cut, zoom or B-roll → 4) payoff (the answer) → 5) optional CTA or loop line back to the opening.
- **Length:** 20–60 s for one point; 60–120 s when depth is the value [H].
- **Production / cost:** phone, lavalier mic, window light, captions. **Low.**
- **Strengths:** fastest to produce; builds a recognisable face and trust; easiest format to keep unambiguously original.
- **Weaknesses:** visually static — success rides on delivery and edit density; crowded; depends on the creator (hard to delegate).
- **Originality / policy risk:** Low. Health and financial claims fall under misinformation rules (P8). Realistic AI-avatar talking heads need AI labels (P7), and YouTube's 2026 clarification names AI personas discussing topics as inauthentic content (P1, R5).
- **Example concept:** "Your phone isn't broken — cold air makes the battery percentage lie." Creator holds phone at 31 %, puts it in a freezer bag outside, cuts back to it reading 9 %, explains in three beats, ends: "warm it up and watch it come back." (Verify the chemistry before scripting.)
- **Evidence:** [O] · Confidence: High that the format is widespread; its performance relative to other formats is untested.

### F-02 Green-screen commentary
- **What:** Creator keyed over a screenshot, article, chart, web page or still (TikTok's Green Screen effect; most mobile editors offer one), pointing at the evidence.
- **Best platforms:** tiktok, instagram-reels, youtube-shorts. **Best categories:** news, commentary, technology, business, history, science.
- **Beats:** 1) Artefact on screen + a provocative reading of it → 2) zoom/highlight the key line → 3) what it means → 4) counterpoint or implication → 5) take-away or question for comments.
- **Length:** 30–90 s. **Production / cost:** phone + screenshots. **Low.**
- **Strengths:** "receipts on screen" raise credibility [O]; fastest way to respond to news; viewer sees the source.
- **Weaknesses:** small text is unreadable on phones (enlarge and crop); screenshots age fast; easy to cherry-pick.
- **Originality / policy risk:** Medium. The background belongs to someone else, so commentary must be the substance (P2; Snap counts commentary as transformation, P6). Misrepresenting an authoritative source is FYF-ineligible misinformation on TikTok (P8). Copyright/fair use of screenshots is a legal question that platform policy does not settle [H].
- **Example concept:** Creator keyed over their own electricity bill: "This €4.20 line isn't electricity at all." Circles the network charge, explains what it pays for, asks viewers to find theirs.
- **Evidence:** [O] · Confidence: Medium.

### F-03 POV skit
- **What:** Short acted scene labelled "POV: you're…", camera as the viewer's eyes; one performer often plays several roles.
- **Best platforms:** all. **Best categories:** comedy, entertainment, fiction, storytelling.
- **Beats:** 1) "POV:" text naming a relatable situation → 2) escalation in 2–3 beats → 3) twist/punchline → 4) button (a small final laugh) or loop.
- **Length:** 10–45 s. **Production / cost:** phone, simple costume swaps, multi-role editing. **Low–Medium.**
- **Strengths:** relatability drives tagging and sending to friends [O]; one premise becomes a series.
- **Weaknesses:** taste-dependent; premises are copied within days; weak acting is obvious.
- **Originality / policy risk:** Low. If a skit depicts something that could be taken as a real event (fake emergency, fake news bulletin), say it is fiction [H]. Realistic AI-generated characters need AI labels (P7). Music on trending sounds: [gap].
- **Example concept:** "POV: your smart fridge has started judging your midnight snacks." The fridge (creator's voice, door-light glow) goes from polite to passive-aggressive across three snack attempts, then auto-orders a salad.
- **Evidence:** [O] · Confidence: Medium.

### F-04 Duet / stitch / remix reaction
- **What:** Native features that place another creator's video beside or before yours, with automatic attribution (TikTok Duet/Stitch; YouTube Shorts Remix; Instagram Remix).
- **Best platforms:** tiktok, youtube-shorts, instagram-reels. **Best categories:** commentary, education (corrections), comedy, reviews, science.
- **Beats:** 1) The original's key moment (1–5 s) → 2) your reaction or claim → 3) evidence or demonstration → 4) resolution → 5) invite the original creator or viewers to respond.
- **Length:** 15–60 s. **Production / cost:** **Low.**
- **Strengths:** borrows a proven hook; attribution is built in; ideal for expert corrections.
- **Weaknesses:** dependent on others' content and settings (creators can disable these features [O]); can read as "dunking".
- **Originality / policy risk:** Low–Medium — the most clearly "transformative" way to use another video. Meta lists reactions/commentary as allowed (P4); Snap accepts commentary/reaction as creative transformation but rejects low-effort pretexts (P6); YouTube reviews reaction videos under reused content (P2).
- **Example concept:** Stitch a viral "never rinse rice" claim. Creator cooks both versions side by side, shows texture with a fork, gives a nuanced verdict by rice type.
- **Evidence:** [O] for format; [V] for the policy lines · Confidence: Medium.

### F-05 Reaction / watch-along (full frame)
- **What:** Creator watches a clip (picture-in-picture or cutaways) and reacts, outside the native duet tools.
- **Best platforms:** youtube-shorts, tiktok, facebook-reels. **Best categories:** entertainment, sports, gaming, commentary, reviews.
- **Beats:** 1) "Watch what happens at the left edge" → 2) clip segment → 3) pause + insight → 4) clip resumes → 5) payoff reaction → 6) verdict.
- **Length:** 20–60 s. **Production / cost:** **Low–Medium.**
- **Strengths:** rides known moments; pause-and-explain adds value.
- **Weaknesses:** the highest reused-content exposure of the commentary formats; copyright claims are common [O]; saturated.
- **Originality / policy risk:** High. YouTube reviews reactions under reused content and requires significant commentary (P2, R4); Snap excludes low-effort reaction (P6); Instagram demotes aggregators (P5); Meta allows reactions only with meaningful enhancement (P4). Working rule [H]: your contribution should be the reason to watch and fill most of the runtime.
- **Example concept:** A grassroots referee reacts to a handball call in footage from their own league (shared with permission), freezing on the frame to show arm position against the rule text.
- **Evidence:** [O] / [V] · Confidence: Medium.

### F-06 Reply-to-comment video
- **What:** A video that pins a viewer's comment on screen (TikTok "reply with video"; Instagram and YouTube equivalents) and answers it.
- **Best platforms:** tiktok, instagram-reels, youtube-shorts. **Best categories:** education, tutorials, business, science, commentary, storytelling (part 2s).
- **Beats:** 1) Comment bubble on screen (the comment is the hook) → 2) restate the question → 3) answer → 4) proof → 5) "ask me the next one".
- **Length:** 15–60 s. **Production / cost:** **Low.**
- **Strengths:** topics come from proven audience demand; signals community; builds series.
- **Weaknesses:** needs comment volume; answering trolls amplifies them.
- **Originality / policy risk:** Low. Avoid pointing a pile-on at a commenter; crop or blur handles on critical comments [H].
- **Example concept:** Comment: "Why do flights to the US curve up toward Greenland?" Creator stretches a string across a globe to show the great-circle route, then flattens it onto a paper map.
- **Evidence:** [O] · Confidence: Medium.

### F-07 Step-by-step tutorial
- **What:** Teaches a procedure in numbered steps, usually showing the result first.
- **Best platforms:** all; youtube-shorts and tiktok for search-led demand [H] (TikTok's Creator Rewards scoring includes "search value", P3). **Best categories:** tutorials, technology, education, business, science.
- **Beats:** 1) Finished result (results hook) → 2) "You need: X, Y" → 3) steps 1–N with on-screen numbers → 4) the common mistake → 5) result again + save prompt.
- **Length:** 30–90 s; split longer procedures into parts. **Production / cost:** overhead rig for hands-on steps. **Low–Medium.**
- **Strengths:** utility drives saves [O]; evergreen; searchable.
- **Weaknesses:** hard to follow at speed; viewers skip to the result.
- **Originality / policy risk:** Low. Health how-tos fall under P8. Dangerous procedures (electrical, chemical, stunts): [gap].
- **Example concept:** "Make the text in any screenshot searchable in 20 seconds" — screen capture of the phone, three numbered steps, final search finding the screenshot.
- **Evidence:** [O] · Confidence: Medium.

### F-08 Listicle / countdown
- **What:** N items with numbered labels; the countdown variant builds to #1.
- **Best platforms:** all. **Best categories:** facts-trivia, technology, reviews, history, education, business.
- **Beats:** 1) Promise ("3 camera settings that fix blurry night shots — #1 is buried in a menu") → 2) items, fastest first → 3) best item last → 4) bonus or comment prompt.
- **Length:** 20–60 s; 3–5 items is common practice [O]. **Production / cost:** **Low–Medium.**
- **Strengths:** visible progress markers may reduce abandonment [H]; easy to script.
- **Weaknesses:** template sameness; filler items; viewers scrub to #1.
- **Originality / policy risk:** Medium — listicles cloned from one template at volume are what P1 describes. Vary structure, research and visuals per video.
- **Example concept:** "3 settings that fix blurry night photos on your phone — #1 is hidden." Each item shown as a before/after pair shot by the creator.
- **Evidence:** [O] / [H] · Confidence: Medium.

### F-09 Myth vs fact
- **What:** States a common belief, stamps it MYTH, shows evidence, states the FACT.
- **Best platforms:** all. **Best categories:** science, education, facts-trivia, history, technology, business.
- **Beats:** 1) Myth stated the way viewers believe it → 2) "MYTH" stamp → 3) evidence with the source on screen → 4) fact restated simply → 5) nuance: when the myth is partly true.
- **Length:** 15–60 s. **Production / cost:** **Low.**
- **Strengths:** contrarian hook plus utility.
- **Weaknesses:** repeating a myth may reinforce it; practitioners advise leading with the fact ("truth sandwich") [O] — the size of any backfire effect was not researched here **(contested)**.
- **Originality / policy risk:** Low originality risk; high accuracy risk. YouTube allows content that disputes medical misinformation with context, but your "fact" must match health-authority guidance (P8).
- **Example concept:** "Myth: closing background apps saves battery." Creator runs two identical phones for a day, one with apps force-closed, shows both battery graphs. (Run the test; publish whatever it shows.)
- **Evidence:** [O] / [H] · Confidence: Medium.

### F-10 Day-in-the-life
- **What:** Time-stamped clips of someone's day, held together by a question or a narrative thread.
- **Best platforms:** tiktok, instagram-reels, youtube-shorts. **Best categories:** entertainment, business (careers), documentary, storytelling, motivation.
- **Beats:** 1) Unusual premise or question ("What does a lift inspector actually do before 7 a.m.?") → 2) time stamps with micro-moments → 3) one surprising moment → 4) closing reflection or result.
- **Length:** 30–90 s. **Production / cost:** **Low–Medium.**
- **Strengths:** curiosity about other lives; identity; recurring viewers [O].
- **Weaknesses:** needs an unusual life or a sharp frame; filming workplaces and bystanders.
- **Originality / policy risk:** Low. Consent of people on camera and workplace permission [H]; sponsored items need disclosure [gap].
- **Example concept:** "A day as the person who tests escalators before a shopping centre opens" — for a creator who does the job; ends with the doors opening to shoppers.
- **Evidence:** [O] · Confidence: Medium.

### F-11 Before/after reveal
- **What:** Shows the end state against the start state, with little or no process.
- **Best platforms:** all. **Best categories:** product-demo, tutorials, experiments, reviews, entertainment.
- **Beats:** 1) After first (results hook) or before → hard cut → 2) one-line "how" → 3) side-by-side hold.
- **Length:** 10–30 s. **Production / cost:** **Low.**
- **Strengths:** instant payoff; loops; works muted.
- **Weaknesses:** little depth; viewers suspect editing.
- **Originality / policy risk:** Low originality risk. AI-edited or filtered "after" footage that looks real needs labels (P7); health, cosmetic or weight-loss results claims carry misinformation and advertising risk (P8; advertising rules [gap]). Show unedited lighting and the same angle for honesty [H].
- **Example concept:** Sun-faded black car trim restored with a heat gun — same angle, same light, split screen, one-sentence caveat ("lasts about a season" only if tested).
- **Evidence:** [O] · Confidence: Medium.

### F-12 Transformation (process + reveal)
- **What:** The process *is* the content — restoration, build, makeover — compressed into stages ending in a reveal.
- **Best platforms:** all. **Best categories:** entertainment, tutorials, product-demo, experiments.
- **Beats:** 1) Glimpse of the final state → 2) the "problem" state → 3) 4–8 stage montage, stages labelled → 4) obstacle or near-failure → 5) reveal with a sound cue → 6) reaction/use.
- **Length:** 30–90 s. **Production / cost:** real work hours plus a tripod. **Medium–High.**
- **Strengths:** anticipation and completion satisfaction [O]; high rewatch [O].
- **Weaknesses:** time-intensive; the reveal must justify the wait.
- **Originality / policy risk:** Low. Tool safety; sponsored tools need disclosure [gap].
- **Example concept:** Turning a thrift-shop valve radio into a Bluetooth speaker while keeping the original dial working — ends with the dial lighting up as a song plays.
- **Evidence:** [O] · Confidence: Medium.

### F-13 Satisfying process
- **What:** Precise, repetitive, tactile processes (cutting, sorting, pressure-washing) with clean sound and little or no talk.
- **Best platforms:** all. **Best categories:** entertainment, experiments, product-demo.
- **Beats:** 1) Motion from frame one → 2) the pattern → 3) near-completion tension → 4) completion → 5) loop point back to the start.
- **Length:** 8–30 s. **Production / cost:** **Low–Medium.**
- **Strengths:** language-independent [H]; loops well; works muted.
- **Weaknesses:** weak brand recall; heavily copied; the space is dominated by compilations.
- **Originality / policy risk:** Low with your own footage; **High** when compiled from others' clips (P2, P3, P4, P5, P6).
- **Example concept:** Hand-sorting 2,000 mixed screws into a printed grid, sped up; ends as the last screw clicks into place and the grid spells the channel name.
- **Evidence:** [O] · Confidence: Medium.

### F-14 ASMR
- **What:** Sound-first video built around tactile or soft audio triggers.
- **Best platforms:** tiktok, youtube-shorts, instagram-reels. **Best categories:** entertainment, product-demo, reviews.
- **Beats:** 1) Trigger sound from 0 s → 2) layering → 3) peak trigger → 4) fade or loop.
- **Length:** 15–60 s. **Production / cost:** a good close mic is non-negotiable. **Low–Medium.**
- **Strengths:** strong audio hook; loyal niche.
- **Weaknesses:** many viewers scroll muted [O], so the picture must also hold interest; polarising.
- **Originality / policy risk:** Low. Avoid sexualised framing and minors on camera [H].
- **Example concept:** Unwrapping a hand-bound notebook: paper rustle, wax-seal crack, pen nib on cotton paper, closed with the cover's soft thud.
- **Evidence:** [O] · Confidence: Low–Medium.

### F-15 B-roll explainer with voiceover
- **What:** Narrated script over footage (own, licensed stock, archive, screen capture, diagrams) with captions; no face needed.
- **Best platforms:** all. **Best categories:** education, science, history, technology, business, documentary, facts-trivia, news.
- **Beats:** 1) Hook line over the most striking shot → 2) the question → 3) 3–5 evidence beats, each with a fresh visual that *shows* what is said → 4) payoff → 5) loop or CTA.
- **Length:** 30–90 s. **Production / cost:** scripting and footage matching are the cost. **Low–Medium.**
- **Strengths:** scales; explains anything; no on-camera talent.
- **Weaknesses:** generic stock looks generic; voice–picture mismatch kills trust; weak personal bond.
- **Originality / policy risk:** Medium. Many near-identical videos from one template and one stock library is exactly the P1 pattern. What separates this from F-41 [H]: original research per video, varied and partly self-made visuals, a consistent human (or clearly identified) narrator.
- **Example concept:** "How a fish ladder gets salmon over a dam" — own footage of a local dam, a hand-drawn cross-section animated in three steps, ends on a fish clearing the last step.
- **Evidence:** [O] / [V] for policy · Confidence: Medium.

### F-16 Text-on-screen story
- **What:** A story told in captions over background video (gameplay, satisfying footage, own footage), often read by a text-to-speech voice — the "forum story" genre.
- **Best platforms:** tiktok, youtube-shorts, facebook-reels, instagram-reels. **Best categories:** storytelling, fiction, entertainment.
- **Beats:** 1) Dramatic first line → 2) context → 3) 3–5 escalating cards → 4) twist → 5) resolution or "part 2".
- **Length:** 30–120 s; often serialised. **Production / cost:** **Low.**
- **Strengths:** readable muted; serialisation can drive follows [O].
- **Weaknesses:** commoditised; usually borrows both text and footage; low trust.
- **Originality / policy risk:** **High.** Two layers of reuse: the story (often copied from forums) and the background (others' gameplay or clips). YouTube's inauthentic-content examples include narrated stories with only superficial differences (P1); reused footage triggers P2–P6. Gameplay-footage rights depend on each publisher [gap]. Safer version: write original stories, label them fiction, shoot your own background.
- **Example concept:** Original serial "My flat's previous tenant still gets post — dated next year." Creator's own writing over self-shot hallway and letterbox footage, labelled "fiction", one letter opened per episode.
- **Evidence:** [O] / [V] · Confidence: Medium.

### F-17 Story time (sit-down narrative)
- **What:** One personal story told to camera, built like a joke or a thriller.
- **Best platforms:** tiktok, youtube-shorts, instagram-reels. **Best categories:** storytelling, comedy, entertainment, motivation.
- **Beats:** 1) In-medias-res line ("The day a hotel billed me for a goat") → 2) back up to the start → 3) escalation → 4) turning point → 5) resolution or lesson → 6) part-2 promise only if there is one.
- **Length:** 45–180 s. **Production / cost:** **Low.**
- **Strengths:** narrative transportation; personality [O].
- **Weaknesses:** long; needs storytelling skill; rambling loses viewers.
- **Originality / policy risk:** Low. Real, identifiable people → privacy/defamation risk [H]; mark embellished stories as such [H].
- **Example concept:** "I spent three hours at a stranger's family reunion before anyone noticed." Cuts to a single prop (the name badge they were handed) at each escalation.
- **Evidence:** [O] · Confidence: Medium.

### F-18 Mini-documentary
- **What:** A reported micro-film on one subject: narration, interviews or archive, maps and graphics.
- **Best platforms:** youtube-shorts, tiktok, facebook-reels. **Best categories:** documentary, history, science, news, sports, business.
- **Beats:** 1) Cold open on the most striking fact or image → 2) stakes → 3) 3–4 short chapters → 4) turning point → 5) present-day consequence → 6) pointer to a longer version.
- **Length:** 60–180 s. **Production / cost:** research, licensing, editing. **Medium–High.**
- **Strengths:** depth and authority; feeds long-form; shareable.
- **Weaknesses:** hard to pace in short-form; heavy research; archive rights.
- **Originality / policy risk:** Medium. Mostly third-party footage without real commentary → P2. AI-recreated realistic scenes need labels (P7). Archive licensing [gap].
- **Example concept:** "Why our town's bridge has a strange bend" — library archive photos (licensed), a council map, one interview with a local historian, final drone shot of the bend today.
- **Evidence:** [O] · Confidence: Medium.

### F-19 Street interview / vox pop
- **What:** One question put to passers-by, answers cut rapidly.
- **Best platforms:** tiktok, instagram-reels, youtube-shorts. **Best categories:** entertainment, facts-trivia, comedy, business, education.
- **Beats:** 1) The question on screen → 2) 3–6 rapid answers → 3) the standout answer → 4) the correct answer or twist → 5) ask viewers.
- **Length:** 20–60 s. **Production / cost:** wireless mics, approach skill, release forms. **Medium.**
- **Strengths:** real faces; social proof; surprise answers.
- **Weaknesses:** selection can misrepresent people; consent; local filming rules.
- **Originality / policy risk:** Low. Get releases; do not edit answers out of context; do not stage "spontaneous" interviews without saying so [H]. Privacy law in the EU/UK [gap].
- **Example concept:** "Name the country from its outline" — five shapes on a card, five strangers; the last stranger nails the hardest one.
- **Evidence:** [O] · Confidence: Medium.

### F-20 Sit-down interview clip / expert Q&A
- **What:** A clipped answer from a recorded interview, often cold-opened with the strongest line.
- **Best platforms:** youtube-shorts, instagram-reels, tiktok, facebook-reels. **Best categories:** business, science, sports, education, motivation, documentary.
- **Beats:** 1) Punchiest line (cold open) → 2) the question → 3) the answer, trimmed → 4) follow-up line → 5) pointer to the full conversation.
- **Length:** 30–90 s. **Production / cost:** two cameras, good audio. **Medium.**
- **Strengths:** borrows the guest's authority; natural repurposing from long-form.
- **Weaknesses:** static picture; trimmed quotes can distort meaning.
- **Originality / policy risk:** Low with your own interviews; **High** when clipping other people's interviews (P2, P5, P6).
- **Example concept:** Cold open: "Most new beekeepers lose their first hive in week two, and it's not the bees' fault." → question → answer with hive B-roll.
- **Evidence:** [O] · Confidence: Medium.

### F-21 Challenge
- **What:** A self-imposed or community task with clear rules and an uncertain outcome.
- **Best platforms:** tiktok, snapchat-spotlight, youtube-shorts, instagram-reels. **Best categories:** challenges, entertainment, sports, gaming, comedy.
- **Beats:** 1) Rules in 3 s → 2) attempt → 3) setback → 4) final attempt → 5) outcome + invite others.
- **Length:** 15–60 s. **Production / cost:** **Low–Medium.**
- **Strengths:** participation and repeatability; easy to understand.
- **Weaknesses:** pressure to escalate; trend half-life is short.
- **Originality / policy risk:** Low originality risk; safety risk. Platform rules on dangerous challenges and stunts: [gap — verify before producing anything physically risky].
- **Example concept:** "One sheet, no tape — can I fold a paper plane that flies 10 metres?" Tape measure on a hallway floor, three attempts, the third uses a fold learned from a viewer's comment.
- **Evidence:** [O] · Confidence: Medium.

### F-22 Experiment / test
- **What:** A fair test of a question with a visible method and an uncertain result.
- **Best platforms:** youtube-shorts, tiktok, instagram-reels. **Best categories:** experiments, science, technology, product-demo, reviews.
- **Beats:** 1) Question/hypothesis → 2) setup with controls visible → 3) run → 4) result (surprising or not) → 5) explanation → 6) next test.
- **Length:** 30–90 s. **Production / cost:** **Medium.**
- **Strengths:** genuine uncertainty holds attention [O]; credibility.
- **Weaknesses:** needs honest method; boring results still have to be published.
- **Originality / policy risk:** Low. Faked results are deception (ethics rule in CONVENTIONS). Fire, chemicals, electricity: [gap] on platform rules; follow safety practice.
- **Example concept:** "Foil, a wool sock or newspaper — which keeps an ice cube longest?" Same-size cubes, thermometer, timer overlay, one-line explanation of insulation.
- **Evidence:** [O] · Confidence: Medium.

### F-23 Product demo
- **What:** Shows a product solving a problem on camera.
- **Best platforms:** all. **Best categories:** product-demo, technology, business, reviews.
- **Beats:** 1) Problem in 2 s → 2) product solves it on camera → 3) 2–3 features with proof → 4) one honest limitation → 5) where to get it.
- **Length:** 15–60 s. **Production / cost:** **Low–Medium.**
- **Strengths:** demonstration is proof; short path to action.
- **Weaknesses:** reads as an ad; viewers discount it.
- **Originality / policy risk:** Low originality risk. Paid or gifted products need platform branded-content tools and legal disclosure [gap]; claims need substantiation [H].
- **Example concept:** One cable organiser tidying three different messy desks in one continuous take, ending on the one desk it couldn't fix.
- **Evidence:** [O] · Confidence: Medium.

### F-24 Unboxing / first impressions
- **Best platforms:** tiktok, youtube-shorts, instagram-reels. **Best categories:** product-demo, reviews, technology, entertainment.
- **What:** Opening a product and reacting to first contact.
- **Beats:** 1) Sealed box tease → 2) opening with sound → 3) first-item reaction → 4) detail close-up → 5) first verdict → 6) "full review after a week".
- **Length:** 20–60 s. **Production / cost:** **Low.**
- **Strengths:** anticipation; tactile.
- **Weaknesses:** little information; commoditised.
- **Originality / policy risk:** Low. Gifted items need disclosure [gap].
- **Example concept:** Unboxing a budget e-reader on a front step and testing, in the first 30 seconds, whether it's readable in direct sun.
- **Evidence:** [O] · Confidence: Medium.

### F-25 Review / verdict
- **What:** An evaluated opinion with evidence, ending in a clear recommendation.
- **Best platforms:** youtube-shorts, tiktok, instagram-reels. **Best categories:** reviews, technology, product-demo, entertainment.
- **Beats:** 1) Verdict teaser ("Only buy this if…") → 2) context → 3) 3 pros/cons with proof shots → 4) who it is for → 5) score.
- **Length:** 30–90 s. **Production / cost:** **Low–Medium.**
- **Strengths:** high trust when honest; search demand.
- **Weaknesses:** needs time with the product; access dependence.
- **Originality / policy risk:** Low–Medium. Free products and affiliate links need disclosure [gap]. Film trailers and game footage invite copyright claims [gap].
- **Example concept:** "Thirty days with a standing-desk converter: the one thing that annoyed me every day."
- **Evidence:** [O] · Confidence: Medium.

### F-26 Versus / comparison
- **What:** Two (or three) options put through identical tests, often split screen.
- **Best platforms:** all. **Best categories:** reviews, technology, product-demo, sports, gaming, science.
- **Beats:** 1) A vs B question → 2) identical test 1 → 3) test 2 → 4) surprise round → 5) winner *by use case*.
- **Length:** 20–60 s. **Production / cost:** **Medium.**
- **Strengths:** built-in tension; clear payoff.
- **Weaknesses:** unfair tests destroy trust.
- **Originality / policy risk:** Low. Disclose any sponsorship [gap].
- **Example concept:** "$8 vs $80 kitchen knife: tomato, onion, crusty bread." Same board, same hand, slow-motion on the tomato skin.
- **Evidence:** [O] · Confidence: Medium.

### F-27 Ranking / tier list
- **What:** Items placed into tiers (S–F) or ranked, with reasons.
- **Best platforms:** tiktok, youtube-shorts, instagram-reels. **Best categories:** entertainment, gaming, sports, reviews, history, comedy.
- **Beats:** 1) State the criterion → 2) fast placements with one controversial placement early → 3) explain top and bottom → 4) ask viewers to disagree.
- **Length:** 30–90 s. **Production / cost:** **Low.**
- **Strengths:** controversial placements prompt comments [O].
- **Weaknesses:** deliberately provocative placements read as bait.
- **Originality / policy risk:** Low.
- **Example concept:** "Every way to reheat pizza, ranked" — oven, pan, microwave, air fryer, waffle iron — each tested on camera, tier board filling in.
- **Evidence:** [O] · Confidence: Medium.

### F-28 Quiz / guess-the
- **What:** Viewer is challenged to answer before a timed reveal.
- **Best platforms:** all. **Best categories:** facts-trivia, education, history, entertainment, sports.
- **Beats:** 1) Challenge the viewer → 2) item 1 with countdown → 3) reveal → 4) harder items → 5) hardest last → 6) "score in the comments".
- **Length:** 15–45 s. **Production / cost:** **Low.**
- **Strengths:** active participation; rewatch to check answers [O].
- **Weaknesses:** shallow; one wrong answer ruins credibility.
- **Originality / policy risk:** Low. Engagement bait with no payoff is ineligible on Snapchat (P6) — every question must be answered.
- **Example concept:** "Guess the city from its metro map" — five maps stripped of names, three-second timer each.
- **Evidence:** [O] · Confidence: Medium.

### F-29 Timelapse
- **Best platforms:** all. **Best categories:** experiments, science, documentary, entertainment, tutorials.
- **What:** Hours or days compressed into seconds.
- **Beats:** 1) Start state → 2) compressed change → 3) speed ramp at the key moment → 4) hold on the final state → 5) loop.
- **Length:** 10–30 s. **Production / cost:** **Low–Medium** (time, a stable mount).
- **Strengths:** visible change is inherently interesting [O]; loops.
- **Weaknesses:** needs context or it is wallpaper.
- **Originality / policy risk:** Low.
- **Example concept:** Sourdough rising over 12 hours beside a clock and a thermometer, with a caption at the moment it doubles.
- **Evidence:** [O] · Confidence: Medium.

### F-30 Behind the scenes
- **Best platforms:** instagram-reels, tiktok, facebook-reels. **Best categories:** business, entertainment, documentary, product-demo.
- **What:** The unseen work behind a finished product, event or performance.
- **Beats:** 1) Final product glimpse → 2) "Here's what it took" → 3) messy reality → 4) a failure or blooper → 5) final product again.
- **Length:** 20–60 s. **Production / cost:** **Low.**
- **Strengths:** authenticity; humanises brands [O].
- **Weaknesses:** interesting only if the process is unfamiliar.
- **Originality / policy risk:** Low. Staff consent [H].
- **Example concept:** "Our bakery's 4 a.m. croissant shift" — lamination in close-up, one torn batch, the first tray at opening.
- **Evidence:** [O] · Confidence: Medium.

### F-31 News explainer
- **What:** A plain-language explanation of a current event and what it means for the viewer.
- **Best platforms:** tiktok, youtube-shorts, instagram-reels. **Best categories:** news, business, technology, science, sports.
- **Beats:** 1) Headline in plain words → 2) why it matters to *you* → 3) 2–3 key facts with sources on screen → 4) what is still unknown → 5) what happens next → 6) date stamp.
- **Length:** 30–90 s. **Production / cost:** verification time is the main cost. **Low–Medium.**
- **Strengths:** timely; search demand; builds trust if consistently accurate.
- **Weaknesses:** short shelf life; speed vs accuracy tension.
- **Originality / policy risk:** Low–Medium. TikTok makes unverified claims about unfolding events FYF-ineligible and can label unverifiable content (P8). Snap makes sensational headlines and old news presented as breaking ineligible (P6). YouTube may add prominent AI labels on elections, conflicts, disasters, finance and health (P7). Always say what is unconfirmed and show the date.
- **Example concept:** "A new rule just changed what charger comes with your phone — what it means for you in 45 seconds." (Check the rule, region and date before scripting.)
- **Evidence:** [O] / [V] · Confidence: Medium.

### F-32 Commentary / hot take
- **What:** A clearly argued opinion on a topic, trend or event.
- **Best platforms:** tiktok, youtube-shorts, instagram-reels. **Best categories:** commentary, sports, entertainment, technology, business, news.
- **Beats:** 1) Thesis stated bluntly → 2) steelman of the other side → 3) evidence → 4) nuance → 5) question to viewers.
- **Length:** 20–75 s. **Production / cost:** **Low.**
- **Strengths:** drives comments; builds a point of view (TikTok names "original point of view" in originality, P3 via secondary summary).
- **Weaknesses:** rage-bait reputation; harassment risk.
- **Originality / policy risk:** Medium when built on others' clips (P2). Clickbait framing is ineligible on Snap (P6).
- **Example concept:** "Unpopular opinion: autoplaying trailers make streaming menus worse — here's why apps still do it." Screen captures of the creator's own account, one design-reason explained.
- **Evidence:** [O] · Confidence: Medium.

### F-33 Breakdown / analysis
- **What:** Frame-by-frame analysis of a play, scene, design or speech, with telestrator drawings.
- **Best platforms:** youtube-shorts, tiktok, instagram-reels. **Best categories:** sports, gaming, education, entertainment, commentary, business.
- **Beats:** 1) The moment at full speed → 2) "Watch the left side" → 3) slow motion + drawings → 4) the hidden decision → 5) lesson the viewer can apply.
- **Length:** 30–90 s. **Production / cost:** **Medium.**
- **Strengths:** expertise on display; rewatch value [O].
- **Weaknesses:** footage access.
- **Originality / policy risk:** Medium. Broadcast and game footage rights [gap]; analysis must dominate (P2).
- **Example concept:** A club-level chess blitz game (creator's own): freeze on the move both players missed, draw the arrows, replay at speed.
- **Evidence:** [O] · Confidence: Medium.

### F-34 Recurring-character skit series
- **What:** The same character in new situations, episode after episode.
- **Best platforms:** tiktok, instagram-reels, youtube-shorts, facebook-reels. **Best categories:** comedy, fiction, entertainment, business (brand mascots).
- **Beats:** 1) Instantly recognisable character signal (costume, line) → 2) new situation → 3) the character's trait drives the conflict → 4) signature payoff → 5) episode marker.
- **Length:** 15–60 s. **Production / cost:** **Low–Medium.**
- **Strengths:** familiarity brings viewers back [O]; easy to brief.
- **Weaknesses:** writing fatigue; jokes wear thin.
- **Originality / policy risk:** Low. Realistic AI-generated characters need labels (P7); YouTube's 2026 clarification lists AI personas discussing topics as inauthentic (P1).
- **Example concept:** "The brutally honest estate agent", episode 4: showing a flat with "a view — of the bins".
- **Evidence:** [O] · Confidence: Medium.

### F-35 Hypothetical / what-if
- **What:** Plays out an impossible or unlikely scenario with real reasoning.
- **Best platforms:** youtube-shorts, tiktok. **Best categories:** science, entertainment, history, facts-trivia, fiction.
- **Beats:** 1) Absurd question → 2) plausible first consequence → 3) escalating consequences with visuals → 4) twist → 5) real-world tie-in.
- **Length:** 30–90 s. **Production / cost:** **Low–Medium.**
- **Strengths:** pure curiosity; shareable.
- **Weaknesses:** speculation can be mistaken for fact.
- **Originality / policy risk:** Low. Label speculation; realistic simulated footage needs AI labels (P7).
- **Example concept:** "What if every car on Earth honked at the same moment?" Decibel math on a whiteboard (verify), then the creator's own street audio layered up.
- **Evidence:** [O] · Confidence: Medium.

### F-36 Animation / 3D
- **What:** Motion graphics, 2D or 3D animation, explainer animation.
- **Best platforms:** all. **Best categories:** education, science, fiction, comedy, history, storytelling.
- **Beats:** depends on the story; lead with a striking frame and motion in the first second.
- **Length:** 20–90 s. **Production / cost:** **High** (Medium with templates or AI tools).
- **Strengths:** shows the invisible (inside machines, the body, history).
- **Weaknesses:** slow and costly; templated animation looks generic.
- **Originality / policy risk:** Low–Medium. Clearly unrealistic or animated AI content generally needs no AI label on YouTube, TikTok or Meta (P7). Mass-produced AI animation from one template is the P1 pattern. Children's content rules [gap].
- **Example concept:** 3D cutaway of a mechanical watch's escapement, slowed until each tick is a visible "catch and release".
- **Evidence:** [O] / [V] · Confidence: Medium.

### F-37 Whiteboard / drawing explainer
- **What:** A drawing or diagram built live while the creator explains.
- **Best platforms:** youtube-shorts, tiktok, instagram-reels. **Best categories:** education, science, business, history, tutorials.
- **Beats:** 1) Blank page + question → 2) drawing builds the explanation → 3) final diagram → 4) one-line summary.
- **Length:** 30–90 s. **Production / cost:** top-down camera, drawing skill. **Low–Medium.**
- **Strengths:** "what is it becoming?" anticipation [H]; pairs words with pictures [O].
- **Weaknesses:** slow drawing must be sped up; messy handwriting.
- **Originality / policy risk:** Low.
- **Example concept:** Drawing why the moon looks bigger near the horizon — two equal circles, then the surrounding cues added one by one. (Use the current scientific explanation.)
- **Evidence:** [O] · Confidence: Medium.

### F-38 Screen-recording walkthrough
- **What:** Cursor-led software or game walkthrough with zooms.
- **Best platforms:** youtube-shorts, tiktok. **Best categories:** tutorials, technology, business, gaming, education.
- **Beats:** 1) Result first → 2) steps with zoom-to-cursor → 3) shortcut reveal → 4) recap.
- **Length:** 20–75 s. **Production / cost:** **Low.**
- **Strengths:** exact and searchable.
- **Weaknesses:** small UI on phones (zoom hard); goes out of date with updates.
- **Originality / policy risk:** Low. Hide personal data on screen [H]. Game footage policies vary by publisher [gap].
- **Example concept:** "Messy spreadsheet to dashboard in 40 seconds" — three shortcuts, final chart.
- **Evidence:** [O] · Confidence: Medium.

### F-39 Data visualisation
- **What:** Animated charts — bar-chart races, line charts, unit charts — built around one question.
- **Best platforms:** youtube-shorts, tiktok, facebook-reels, instagram-reels. **Best categories:** business, history, sports, science, news, facts-trivia.
- **Beats:** 1) Question → 2) axis and units → 3) animation → 4) inflection-point call-out → 5) take-away → 6) source on screen.
- **Length:** 20–60 s. **Production / cost:** data cleaning + animation. **Medium.**
- **Strengths:** concrete numbers; authority; shareable.
- **Weaknesses:** misleading axes; dense on a phone.
- **Originality / policy risk:** Low. Credit the data; misrepresenting authoritative sources is misinformation on TikTok (P8).
- **Example concept:** "How many minutes of work bought a loaf of bread, 1950 to today?" — one country, official price and wage series, source in the corner.
- **Evidence:** [O] · Confidence: Medium.

### F-40 Map animation
- **What:** Animated maps showing change over space and time.
- **Best platforms:** youtube-shorts, tiktok, instagram-reels. **Best categories:** history, news, documentary, education, sports, facts-trivia.
- **Beats:** 1) Zoom from globe → 2) highlight the region → 3) animate change → 4) present-day consequence.
- **Length:** 20–60 s. **Production / cost:** **Medium.**
- **Strengths:** high visual clarity; history and geography demand.
- **Weaknesses:** disputed borders draw hostile comments; accuracy burden.
- **Originality / policy risk:** Low. Disputed territories and map-data licences [H].
- **Example concept:** "Every course change of one river since 1800, in 40 seconds" — historical survey maps aligned and dissolved.
- **Evidence:** [O] · Confidence: Medium.

### F-41 Faceless AI-voice + stock footage (MoneyPrinter default)
- **What:** An AI-written script read by a text-to-speech voice over stock clips, with burned-in subtitles and background music. This is what the host project produces by default: script from a local LLM (Ollama), TikTok TTS voice, Pexels stock clips, ImageMagick subtitles, optional music, optional YouTube upload (see `CLAUDE.md`).
- **Best platforms:** youtube-shorts, tiktok, facebook-reels (lowest originality tolerance: instagram-reels, snapchat-spotlight [H]). **Best categories:** facts-trivia, education, motivation, history, science.
- **Beats:** 1) Hook line over the single most striking clip → 2) the claim or question → 3) 3 evidence beats, each with a visual that literally shows the sentence → 4) payoff → 5) loop line.
- **Length:** 30–60 s (over 60 s only if aiming at TikTok Creator Rewards, which requires >1 min, P3).
- **Production / cost:** near zero marginal cost. **Low.**
- **Strengths:** scale; no on-camera talent; fast topical response.
- **Weaknesses:** every input (stock library, TTS voice, subtitle style, pacing) is available to everyone, so nothing on screen is unique; voice–visual mismatch; low trust and no personal bond.
- **Originality / policy risk — HIGH. Precisely:**
  1. **YouTube inauthentic content (P1).** A pipeline that outputs one template with different words is the stated target: "made with a template with little to no variation across videos" and "easily replicable at scale"; the quoted examples (narrated stories with superficial differences, slideshows with the same narration) are close cousins of this format. Consequence: YPP ineligibility for the channel. [V]
  2. **YouTube 2026 clarification (P1, R5):** "AI personas used to discuss topics" listed as inauthentic — relevant if the channel builds a synthetic presenter. [V via press]
  3. **YouTube reused content (P2).** Licensed stock is not "someone else's video" in the reposting sense, but if YouTube "cannot clearly tell that you made the content", monetization can be removed channel-wide. [V] / [H] for the application to stock.
  4. **TikTok (P3).** FYF requires new or creative changes; Creator Rewards scores originality. Third-party guides that discuss AI voice say verbatim TTS over stock slideshows without variation is what gets demonetized, while AI voice plus real added value is acceptable [O] (R39, R40).
  5. **Facebook (P4) / Instagram (P5) / Snapchat (P6).** These rules target reposting others' content; stock-only videos are not named, but they fail the spirit of "meaningful enhancement" / "make it your own" if nothing is original [H]. Snap's monetization policy asks for consistent originality and authenticity (R19).
  6. **AI labelling (P7).** A generic narrator voice is not, in the text we saw, a YouTube or TikTok disclosure trigger by itself (those target realistic depictions of people, places and events). Meta's rule covers realistic-sounding AI audio, so a human-sounding TTS voice may need the AI label on Facebook/Instagram **(contested)**. AI-generated realistic visuals always need labels.
  7. **Accuracy (P8).** LLM scripts can state false facts confidently. Health and finance topics carry removal or FYF-ineligibility risk. [V] for the rules; [H] for the LLM error risk in this pipeline (test it).
  8. **Inputs (re-checked 2026-12-20).**
     - **Pexels footage:** free for commercial use, but the Pexels Terms say footage showing trademarks, logos or brands cannot be used commercially in relation to goods and services; commercial use tied to selling or promoting a product may need consent; unmodified files cannot be resold or uploaded to other stock platforms; collecting Pexels media or metadata at scale through the API to train or evaluate AI models is not allowed without permission. Identifiable people in stock clips have no guaranteed model release (third-party summary). [V] for the Terms excerpts (via search summary), [M] for the summary. Sources: [Pexels Terms of Service](https://pexels.com/terms-of-service), [Can I sell photos or videos from Pexels?](https://help.pexels.com/hc/en-us/articles/360042790573-Can-I-sell-photos-or-videos-from-Pexels), [Pexels Acceptable Use Policy](https://www.pexels.com/acceptable-use-policy/) (all via search summary).
     - **TikTok TTS:** MoneyPrinter's voice calls TikTok's undocumented internal text-to-speech endpoint with a `sessionid` login cookie (community wrappers document this; one notes a ~200-character limit per request and unexplained error codes). No official API or terms for this use were found. Risks [H]: the cookie gives full access to the TikTok account it came from; the endpoint can change or stop without notice; automated use of an undocumented endpoint may breach TikTok's terms (not confirmed either way). Prefer a licensed TTS provider or your own recorded voice for anything monetised. Sources: [tiktok-voice](https://github.com/Zain-Balkhi/tiktok-voice), [tiktok-tts (npm)](https://www.npmjs.com/package/tiktok-tts) (community code, via search summary).
     - **Music in `Songs/`:** user-supplied; the uploader needs the rights for each platform and account type (see P-notes on music and [category playbooks](./category-playbooks.md)).
- **Mitigation checklist [H] (test in `experiments/`):** one researched, specific angle per video with human fact-check and sources kept; rotate structures (not one template) and hook families; add at least one self-made asset per video (own footage, diagram, data chart, screen capture); a consistent, identifiable narrator (human voice preferred; if synthetic, a named persona disclosed in the bio); a human edit pass; cap volume and avoid near-duplicate topics; disclose AI where required; never cross-post with another platform's watermark; watch TikTok's content check (R10) and Facebook's Professional Dashboard risk indicators (R12).
- **Example concept (improved version):** "Why your city's traffic lights turn red when nobody's coming" — script built from the city's own published signal-timing document (cited on screen), creator-shot footage of two local intersections, an animated diagram of a detector loop, human narration; stock used only for one establishing shot.
- **Evidence:** [V] for policy facts; [O]/[H] for mitigations · Confidence: High that the risk is real; Medium on exactly where each platform draws the line.

### F-42 Long-form clip repurposing (own content)
- **What:** Cutting your own long videos, streams or webinars into vertical shorts.
- **Best platforms:** youtube-shorts, tiktok, instagram-reels, facebook-reels. **Best categories:** education, business, entertainment, commentary, gaming.
- **Beats:** 1) The strongest self-contained moment, re-cut to open on its payoff or question → 2) minimal context caption → 3) the moment → 4) pointer to the full video.
- **Length:** 30–90 s. **Production / cost:** **Low.**
- **Strengths:** multiplies existing work; funnels to long-form.
- **Weaknesses:** horizontal-to-vertical reframing; clips that need context fail.
- **Originality / policy risk:** Low for your own work. Third-party material inside the long-form carries over (P2). Cross-posting with another app's watermark harms TikTok FYF eligibility (P3).
- **Example concept:** From a 40-minute bike-repair livestream: the 50-second moment the creator finds a hidden crack, re-cut to open on the crack under a torch.
- **Evidence:** [O] · Confidence: Medium.

### F-43 Podcast clips
- **What:** Vertical clips of podcast conversations with speaker labels and animated captions.
- **Best platforms:** all. **Best categories:** business, commentary, motivation, education, sports, entertainment.
- **Beats:** 1) Strongest 3-second line → 2) speaker ID caption → 3) context line → 4) the argument → 5) punchline → 6) "full episode" pointer.
- **Length:** 30–90 s. **Production / cost:** **Low.**
- **Strengths:** abundant raw material; guest authority.
- **Weaknesses:** two static heads; context loss.
- **Originality / policy risk:** Low for your own show. **High** for clipping others' shows (third-party "clipping" accounts): YouTube reviews clips under reused content (P2), Snap rejects pretext reposts (P6), Instagram demotes aggregators (P5), Facebook penalises reposting without meaningful enhancement (P4). A vendor guide says permission alone does not satisfy YouTube's policy (R41, [O]).
- **Example concept:** The host's own episode with a structural engineer: "Your balcony is not designed for a hot tub — here's the math" with a quick on-screen load calculation added in the edit.
- **Evidence:** [O] / [V] · Confidence: Medium.

### F-44 Live / stream highlights
- **What:** Peak moments from your livestreams (games, events, Q&A).
- **Best platforms:** youtube-shorts, tiktok. **Best categories:** gaming, sports, entertainment, comedy.
- **Beats:** 1) The peak moment's lead-in (2–3 s) → 2) the moment → 3) reaction → 4) chat reaction overlay → 5) stream schedule.
- **Length:** 15–60 s. **Production / cost:** **Low.**
- **Strengths:** authentic reactions; recruits live viewers.
- **Weaknesses:** inside jokes don't travel.
- **Originality / policy risk:** Medium. Background music and game footage rights [gap]; clipping other streamers → P2–P6.
- **Example concept:** A streamer's 1-in-500 lucky puzzle solve, with the chat flood shown as a waterfall overlay.
- **Evidence:** [O] · Confidence: Medium.

### F-45 Photo-dump / slideshow / photo mode
- **What:** Sequenced stills (TikTok photo mode, Reels slideshows, carousels converted to video) with music or narration.
- **Best platforms:** tiktok, instagram-reels. **Best categories:** storytelling, history, tutorials, entertainment, facts-trivia.
- **Beats:** 1) Most arresting image first → 2) sequence that tells a story or teaches steps → 3) final image that resolves it.
- **Length:** 10–45 s. **Production / cost:** **Low.**
- **Strengths:** cheap; viewer controls pace in swipe modes.
- **Weaknesses:** less motion; weaker on video-first surfaces.
- **Originality / policy risk:** Medium. YouTube's inauthentic examples include slideshows with the same narration (P1); Instagram's 2026 aggregator rule extends to photos and carousels (P5). Use your own photos or licensed ones with a real narrative.
- **Example concept:** "Ten photos from my grandfather's 1970s darkroom, and what each chemical stain meant" — family archive, creator narration.
- **Evidence:** [O] / [V] · Confidence: Medium.

### F-46 Tier-of-mistakes
- **What:** Mistakes ranked from minor to costly.
- **Best platforms:** tiktok, youtube-shorts, instagram-reels. **Best categories:** tutorials, business, gaming, technology, sports, education.
- **Beats:** 1) "Beginner mistakes ranked from annoying to expensive" → 2) tiers, fast → 3) worst mistake with a fix → 4) comment prompt.
- **Length:** 30–75 s. **Production / cost:** **Low.**
- **Strengths:** loss-avoidance framing [O]; self-identification ("I do that").
- **Weaknesses:** negative tone if overdone.
- **Originality / policy risk:** Low.
- **Example concept:** "Houseplant mistakes, ranked from harmless to plant-killer" — creator's own failed plants as evidence.
- **Evidence:** [O] · Confidence: Medium.

### F-47 "Things I wish I knew"
- **What:** Lessons from experience aimed at someone a step behind.
- **Best platforms:** all. **Best categories:** business, education, motivation, technology, storytelling.
- **Beats:** 1) Credential/context line → 2) 3–5 lessons with concrete specifics → 3) the costliest lesson last → 4) one-line advice.
- **Length:** 30–75 s. **Production / cost:** **Low.**
- **Strengths:** authority plus empathy; high saves [O].
- **Weaknesses:** generic lessons are forgettable.
- **Originality / policy risk:** Low. Financial and medical advice falls under P8; TikTok says it does not want people misled about financial issues (R8).
- **Example concept:** "Five things I wish I'd known before my first night shift as a nurse" — for a working nurse; each lesson with one physical object (the shoes, the snack, the notebook).
- **Evidence:** [O] · Confidence: Medium.

### F-48 Trend / sound participation
- **What:** Using a trending sound, meme template or dance with your own twist.
- **Best platforms:** tiktok, instagram-reels, snapchat-spotlight, youtube-shorts, facebook-reels. **Best categories:** comedy, entertainment, business, sports.
- **Beats:** follows the trend's known structure; your twist lands on the beat drop.
- **Length:** 7–25 s. **Production / cost:** **Low.**
- **Strengths:** familiar structure lowers effort to understand [O]; rides discovery.
- **Weaknesses:** short half-life; looks derivative without a twist.
- **Originality / policy risk:** Low–Medium. Meta names trend participation with a unique take as allowed (P4). Music licensing for business/brand accounts [gap].
- **Example concept:** Library staff use a before/after beat-drop trend to reveal a shelf they reorganised by colour.
- **Evidence:** [O] · Confidence: Medium.

### F-49 Prank / hidden camera
- **What:** Staged or real surprise on an unsuspecting person, filmed.
- **Best platforms:** tiktok, youtube-shorts, snapchat-spotlight. **Best categories:** comedy, entertainment.
- **Beats:** 1) Setup to camera → 2) target enters → 3) escalation → 4) reveal → 5) target laughs/consents.
- **Length:** 15–60 s. **Production / cost:** **Medium.**
- **Strengths:** surprise and reaction.
- **Weaknesses:** harms bystanders; staged pranks erode trust when exposed.
- **Originality / policy risk:** High safety/ethics risk. Platform rules on pranks that cause fear, distress or danger: [gap — verify before producing]. Consent before publishing; never fake danger; label staged pranks [H].
- **Example concept (low-harm):** Replacing a colleague's desk items, one per day for a week, with slightly bigger versions until they notice — revealed with their consent and laughter.
- **Evidence:** [O] / [H] · Confidence: Low.

### F-50 Compilation / clip montage
- **What:** Collected clips around a theme (fails, goals, cute animals).
- **Best platforms:** none recommended unless all footage is yours or properly licensed. **Best categories:** entertainment, sports, comedy.
- **Beats:** 1) Best clip first → 2) theme-escalating sequence → 3) best-of-best last.
- **Length:** 15–60 s. **Production / cost:** **Low.**
- **Strengths:** dense payoff.
- **Weaknesses:** the textbook target of every originality rule.
- **Originality / policy risk:** **High.** YouTube reviews compilations under reused content (P2); TikTok FYF unoriginal (P3); Facebook unoriginal-content penalties (P4); Instagram aggregator demotion (P5); Snap non-transformed reposts (P6). Only defensible with your own footage or licensed footage plus genuine editorial work (ranking with reasons, analysis, narration that adds facts).
- **Example concept (own footage):** "Every time my garden camera caught the same fox outsmarting the bird feeder — ranked by cunning", with the creator's commentary.
- **Evidence:** [V] for policy · Confidence: High.

---

## Choosing a format: working rules [H]

1. **Start from the category playbook**, not the format list — see [category-playbooks](category-playbooks.md).
2. **Pick the format whose first second can show the promise.** If the payoff is visual (transformation, experiment), lead with it; if it is an idea (commentary, education), lead with a line plus a visual cue. See [hooks research](../research/hooks.md).
3. **Prefer formats where the creator's contribution is undeniable** (test, analysis, original footage, personal story). All five platforms converge on "transform it or don't post it" (P1–P6).
4. **Budget honestly.** Low-cost formats are crowded; differentiate with research depth or a recurring character rather than volume.
5. **One format per video, one variable per test.** Log format choice and results in `experiments/`.

## Sources

All accessed 2026-12-20. "Via search summary" = read through search-engine result summaries; the page itself could not be fetched in this session.

- **R1.** [Channel monetization policies (inauthentic content; reused content)](https://support.google.com/youtube/answer/1311392) — YouTube Help (official). Via search summary.
- **R2.** [YouTube clarifies monetization update targeting spam, not reaction channels](https://www.searchenginejournal.com/youtube-clarifies-monetization-update-targeting-spam-not-reaction-channels/550123/) — Search Engine Journal (trade press), 2025-07. Via search summary.
- **R3.** [YouTube clarifies monetization update on inauthentic, repeated content](https://www.socialmediatoday.com/news/youtube-clarifies-monetization-update-inauthentic-repeated-content/752892/) — Social Media Today (trade press), 2025-07. Via search summary.
- **R4.** [Never fear, reaction videos are still allowed under YouTube's new 'inauthentic content' policy](https://www.engadget.com/entertainment/youtube/never-fear-reaction-videos-are-still-allowed-under-youtubes-new-inauthentic-content-policy-222401009.html) — Engadget (press), 2025-07. Via search summary.
- **R5.** [YouTube clarifies policies around AI slop and upsetting videos](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/) — TechCrunch (press), 2026-07-20. Via search summary.
- **R6.** [YouTube targets "inauthentic" content](https://www.plagiarismtoday.com/2025/07/08/youtube-targets-inauthentic-content/) — Plagiarism Today (commentary site), 2025-07-08. Via search summary.
- **R7.** [Introducing the new Creator Rewards Program](https://newsroom.tiktok.com/introducing-the-new-creator-rewards-program) — TikTok Newsroom (official), 2024-03-18. Via search summary.
- **R8.** [Community Guidelines: Integrity and Authenticity](https://www.tiktok.com/community-guidelines/en/integrity-authenticity/) — TikTok (official; version released 2024-04-17). Via search summary.
- **R9.** [Combating harmful misinformation](https://www.tiktok.com/transparency/combating-misinformation/) — TikTok Transparency Center (official). Via search summary.
- **R10.** [TikTok 'content check' tells creators if their videos will be blocked from For You pages](https://www.engadget.com/social-media/tiktok-content-check-tells-creators-if-their-videos-will-be-blocked-from-for-you-pages-110015168.html) — Engadget (press). Via search summary.
- **R11.** [TikTok algorithm guide](https://blog.hootsuite.com/tiktok-algorithm/) — Hootsuite (vendor blog; treat as [O]). Via search summary.
- **R12.** [Combating unoriginal content](https://creators.facebook.com/blog/combating-unoriginal-content) — Meta for Creators blog (official), 2025-07-14. Via search summary.
- **R13.** [Following YouTube, Meta announces crackdown on unoriginal Facebook content](https://techcrunch.com/2025/07/14/following-youtube-meta-announces-crackdown-on-unoriginal-facebook-content) — TechCrunch (press), 2025-07-14. Via search summary.
- **R14.** [Instagram, Meta, Threads: original content, algorithm, bonus program](https://www.tubefilter.com/2024/04/30/instagram-meta-threads-original-content-algorithm-bonus-program-monetization/) — Tubefilter (trade press), 2024-04-30. Via search summary.
- **R15.** [New Instagram policies target reposted content](https://petapixel.com/2026/04/30/new-instagram-policies-target-reposted-content/) — PetaPixel (press), 2026-04-30. Via search summary.
- **R16.** [Instagram has a new penalty for unoriginal content aggregators: no recommendations](https://tubefilter.com/2026/04/30/instagram-removes-algorithm-recommendations-repost-content-aggregator) — Tubefilter (trade press), 2026-04-30. Via search summary.
- **R17.** [Instagram's algorithm overhaul will reward 'original content' and penalize aggregators](https://www.engadget.com/instagrams-algorithm-overhaul-will-reward-original-content-and-penalize-aggregators-130018977.html) — Engadget (press), 2022-04. Via search summary.
- **R18.** [Content Guidelines for Recommendation Eligibility](https://snap.com/content-recommendation-guidelines) — Snap (official; English version released 2024-05-13); sections [Quality](https://values.snap.com/policy/content-guidelines-recommendation-eligibility/recommendation-eligibility/quality) and [False or deceptive information](https://values.snap.com/policy/content-guidelines-recommendation-eligibility/recommendation-eligibility/false-deceptive-information). Via search summary.
- **R19.** [Creator Monetization Policy](https://values.snap.com/policy/creator-monetization-policy) — Snap (official). Via search summary.
- **R20.** [Spotlight Submission and Revenue Terms](https://snap.com/terms/spotlight-terms) — Snap (official terms). Via search summary.
- **R21.** [Disclosing use of altered or synthetic content](https://support.google.com/youtube/answer/14328491) — YouTube Help (official). Via search summary.
- **R22.** [How we're helping creators disclose altered or synthetic content](https://blog.youtube/news-and-events/disclosing-ai-generated-content) — YouTube Official Blog, 2024-03-18. Via search summary.
- **R23.** [Improving AI labels for viewers and creators](https://blog.youtube/news-and-events/improving-ai-labels-viewers-creators/) — YouTube Official Blog, 2026-05-27. Via search summary.
- **R24.** [About AI-generated content](https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content) — TikTok Support (official). Via search summary.
- **R25.** [More ways to spot, shape and understand AI-generated content](https://newsroom.tiktok.com/more-ways-to-spot-shape-and-understand-ai-content?lang=en) — TikTok Newsroom (official), 2025-11-19. Via search summary.
- **R26.** [TikTok will automatically label AI-generated content](https://fortune.com/2024/05/09/tiktok-ai-generated-content-label-misinformation/) — Fortune (press), 2024-05-09. Via search summary.
- **R27.** [AI content identification and labeling on Meta products](https://www.meta.com/help/artificial-intelligence/1783222608822690/) — Meta Help Center (official). Via search summary (the result carried an unrelated page title; wording less certain).
- **R28.** [Our approach to labeling AI-generated content and manipulated media](https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/) — Meta Newsroom (official), 2024-04. Via search summary.
- **R29.** [Labeling AI-generated images on Facebook, Instagram and Threads](https://about.fb.com/news/2024/02/labeling-ai-generated-images-on-facebook-instagram-and-threads/) — Meta Newsroom (official), 2024-02-06. Via search summary.
- **R30.** [Medical misinformation policy](https://support.google.com/youtube/answer/13813322) — YouTube Help (official). Via search summary.
- **R31.** [A long term vision for YouTube's medical misinformation policies](https://blog.youtube/inside-youtube/a-long-term-vision-for-medical-misinformation-policies/) — YouTube Official Blog, 2023-08. Via search summary.
- **R35.** [TikTok Inc. social media policy report, 2026 Q1–Q2](https://ag.ny.gov/sites/default/files/social-media-policy-report/2026-q1q2-tiktok-inc-policy-1.pdf) — filed with the New York Attorney General (official filing). Via search summary.
- **R39.** [YouTube inauthentic content policy and AI (2026)](https://joinveri.co/blog/youtube-ai-content-monetization-policy/) — Veri (vendor blog; [O]). Via search summary.
- **R40.** [YouTube monetization policy 2026: the rules in plain English](https://www.lilachbullock.com/youtube-channel-monetization-policies/) — Lilach Bullock (consultant blog; [O]). Via search summary.
- **R41.** [YouTube reused content policy: how to stay monetized in 2026](https://vidiq.com/blog/post/youtube-reused-content-policy-guide/) — vidIQ (vendor blog; [O]). Via search summary.
- **R42.** [What is Spotlight on Snapchat?](https://blog.hubspot.com/marketing/what-is-spotlight-on-snapchat) — HubSpot (vendor blog; [O]). Via search summary.

(IDs R32–R34 and R36–R38 are used in [category-playbooks](category-playbooks.md); the numbering is shared across both files.)

## Open questions / gaps

1. **Official wording not fetched.** Every policy line was read through search summaries. Before any monetised launch, re-read R1, R8, R12, R18, R21, R24 and R27 directly and update this file.
2. **YouTube 2026 inauthentic-content clarification (R5):** exact wording, examples and whether "AI personas" covers a disclosed synthetic narrator. High priority for F-41.
3. **Meta and synthetic narration:** does a human-sounding TTS voice with no real-person likeness require the "AI info" label? **(contested)**
4. **Not verified this session [gap]:** dangerous challenges/stunts and prank rules (F-21, F-22, F-49); branded-content and paid-partnership disclosure tools and FTC/ASA rules (F-10, F-23–F-26); music licensing for business accounts (F-03, F-48); sports broadcast, game-publisher and film-trailer footage rights (F-05, F-25, F-33, F-44); children's/made-for-kids rules (F-36); EU/UK privacy for street filming (F-19).
5. **Platform length limits** (current maximum upload lengths per platform) were not re-verified here; see the platform research files.
6. **Format performance:** no public dataset compares formats on retention or shares with a disclosed method. Every "best platform / best category" line is [O]/[H]. Candidate experiment: same topic, three formats (F-01 vs F-15 vs F-37), matched hooks.
7. **Myth repetition:** whether repeating a myth in F-09 reinforces it needs a proper literature review (misinformation-correction research).
8. **Inputs for F-41:** Pexels licence, TikTok TTS terms of use and music rights for `Songs/`.
9. **Qualified views (TikTok Creator Rewards):** third-party sources disagree (5 s vs other thresholds) **(unverified stat)**.
