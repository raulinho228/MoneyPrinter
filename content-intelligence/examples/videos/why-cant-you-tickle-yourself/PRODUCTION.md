# Why you can't tickle yourself — production sheet
> YouTube Shorts + TikTok · animated version rendered: 35.8 s (see [render/](render/README.md)) · planned live-action cut: 42 s · 9:16 · science · audience: curious teens and adults who like quick science they can try
> Score **7.56 / 10 (Strong)** · retention analyser: **no flags** · platform checks: **no fails or warnings**
> Workbook (all 15 steps): [package.md](package.md) · tool outputs: [score](score-output.txt), [YouTube check](platform-youtube-output.txt), [TikTok check](platform-tiktok-output.txt)

## The idea
Viewers try to tickle themselves while watching (it fails), then learn why: the brain predicts its own
touch and turns it down. The proof is a real 1999 UCL robot experiment, where adding a tiny delay made
self-tickling work again. Payoff line: *"You can't tickle yourself because you can't surprise yourself."*

**Why it should hold attention:** a dare in the first second that every viewer can do (self-relevance);
two open questions ("why?" and "what did the robot show?") held until 31–36 s; a surprising experimental
twist; and an ending that sends the viewer to a friend (shareability).

## Hook
| | First frame | On-screen text | Spoken |
|---|---|---|---|
| **Main** | POV: your own fingers creeping toward your ribs | Try to tickle yourself | "Try to tickle yourself. Right now." |
| Test B | Split screen: friend tickling = laughing / self = blank face | Same hand. Different brain. | "Why does it tickle when they do it — but not when you do?" |
| Test C | Robot arm with a foam tip touching a palm | Scientists built this to tickle people | "Scientists built a robot just to figure out tickling." |

## Script (shot by shot)
| Time | Visual | On-screen text | Voiceover |
|---|---|---|---|
| 0:00 | POV fingers creeping to ribs | Try to tickle yourself | Try to tickle yourself. Right now. |
| 0:03 | Same shot, fingers wiggle, deadpan face | — | Nothing. Scientists built a robot to find out why. |
| 0:07 | Friend's fingers on a forearm, person flinches laughing | Someone else = tickles | When someone else does it, you can't predict the exact touch. |
| 0:11 | Animated brain sends a "forecast" arrow down the arm | Your brain predicts your own touch | But when you move, your brain predicts the feeling before it lands. |
| 0:15 | Two waves meet and flatten | — | So it turns that feeling down. Your own touch arrives already muted. |
| 0:19 | Robot arm with soft foam tip (prop or clean 3D) | UCL, 1999 | In London, researchers let people tickle their own palm through a robot. |
| 0:24 | Close-up: palm under the foam tip, calm | — | You move a handle, the robot strokes your palm. Barely tickles. |
| 0:28 | Timer ticks up a fraction of a second | Add a tiny delay | Then they added a tiny delay. |
| 0:30.6 | *0.4 s pause — silence* | | |
| 0:31 | Palm twitches, hand jerks away | It tickles again | And it started to tickle. The prediction missed, so the touch got through. |
| 0:36 | Back to the POV hand at the ribs; hand drops | You can't surprise yourself | You can't tickle yourself because you can't surprise yourself. |
| 0:40–0:42 | A friend's hand sneaks in from the side of frame | — | Your friends, though, absolutely can. |

106 spoken words at ~2.6 words/s. Machine-readable version: [script-final.txt](script-final.txt).

## Editing
- Cut on the first word; no intro, no logo. A new shot every ~3–4 s; hold the robot close-up still before the delay reveal.
- Burned-in captions, 2–4 words at a time, high contrast, inside the safe zone (keep clear of the bottom ~20% and right ~15%). Highlight one word per line: *tickle, predicts, muted, robot, delay, surprise*.
- Sound: dry, close voice; low playful bed (royalty-free, e.g. YouTube Audio Library); one soft "tick" SFX when the timer appears and a pop when the palm jerks. Silence for the 0.4 s before the reveal.
- The last shot (friend's hand entering) should loop cleanly back to the first frame.

## Platform versions
| | YouTube Shorts | TikTok |
|---|---|---|
| Title / first caption line | Why you can't tickle yourself (a robot proved it) | why can't you tickle yourself? try it first, then watch the robot experiment |
| Caption | Try it right now. Then watch what happened when scientists added a tiny delay. | (as above) |
| Hashtags | #science #brain #shorts | #science #brainfacts #tickle |
| Music | Royalty-free only (avoids Content ID problems) | Original audio or Commercial Music Library if posting from a business account |
| Notes | Check "viewed vs swiped away" after 24 h to judge the hook; link a related long video if you have one | Say "tickle yourself" early (it's in the hook) so the topic is clear; reply to "it worked for me!" comments with a video |

Monetisation: at 42 s this does not qualify for TikTok Creator Rewards (needs ≥ 1 min). For a rewards
version, extend to ~65 s by adding why it matters (a 2000 Blakemore study found some people with
schizophrenia rate self-touch as more ticklish [VERIFY]) — only if you keep the pace.

## Before you publish
- Facts: Blakemore, Frith & Wolpert (1999), *Journal of Cognitive Neuroscience* 11(5):551–559, UCL. Self-produced touch through the robot was rated less tickly; tickliness rose with added delay. The exact delays aren't in the script on purpose ("a tiny delay"). Put the citation in the description or a pinned comment.
- Robot shots: use a prop, your own animation or licensed footage, not a clip of the original lab.
- Improve the score (top fixes): film it yourself on camera (originality); let a real friend tickle you in the last shot (emotion); trim ~2 s from the 0:07–0:15 section (pacing).
- Alternative ending (test): end on the dare — "Okay, now get someone to try it on you." (callback + participation).

## Render paths
- **Film/edit it** from the table above (best quality, fixes originality).
- **MoneyPrinter:** `curl -X POST http://localhost:8080/api/generate -H "Content-Type: application/json" -d @moneyprinter-job.json` — narrates this exact script, but MoneyPrinter picks its own stock footage and captions, so the shot list and on-screen text won't carry over.
