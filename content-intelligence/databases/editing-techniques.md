# Editing Techniques Catalogue (Short-Form, 9:16)
> Part of the Content Intelligence knowledge base · Last updated: 2026-12-20
> Scope: a practical catalogue of 68 editing techniques for TikTok, YouTube Shorts, Instagram Reels, Facebook Reels and Snapchat Spotlight, plus a default edit spec for a 9:16 short. Evidence and full sources live in [research/editing.md](../research/editing.md) (finding IDs `EDT-xx`). · Related: [retention](../research/retention.md), [attention](../research/attention.md), [storytelling](../research/storytelling.md), [content formats](./content-formats.md)

## How to read an entry

Each technique has an ID (`ET-xx`), and six fields:

- **What** — the technique in one line.
- **Use when / Avoid when** — where it helps and where it backfires.
- **How** — tool-agnostic steps. Tools are named only as examples (CapCut, Premiere Pro,
  DaVinci Resolve, FFmpeg).
- **Effect** — expected effect on retention or clarity, with an evidence tag
  ([V]/[S]/[M]/[O]/[H], see [CONVENTIONS](../CONVENTIONS.md)) and the research finding behind it.
  Almost no technique here has been tested on short-form retention directly; most effects are
  [O] or [H]. Treat them as defaults to test, not laws.
- **Mistakes** — the common ways it goes wrong.

Numbers marked [O] are working defaults from practice, not measured values. Numbers marked [H]
are our own calculations.

## Contents

1. [Cuts](#1-cuts) (ET-01 – ET-10)
2. [Motion and camera](#2-motion-and-camera) (ET-11 – ET-17)
3. [Framing and composition](#3-framing-and-composition) (ET-18 – ET-23)
4. [Speed and time](#4-speed-and-time) (ET-24 – ET-28)
5. [Transitions](#5-transitions) (ET-29 – ET-33)
6. [Graphics and text](#6-graphics-and-text) (ET-34 – ET-40)
7. [Captions](#7-captions) (ET-41 – ET-46)
8. [Audio and music](#8-audio-and-music) (ET-47 – ET-52)
9. [Sound effects](#9-sound-effects) (ET-53 – ET-57)
10. [Pacing devices](#10-pacing-devices) (ET-58 – ET-62)
11. [Polish and finishing](#11-polish-and-finishing) (ET-63 – ET-68)
12. [Default edit spec for a 9:16 short](#12-default-edit-spec-for-a-916-short)

---

## 1. Cuts

### ET-01: Straight (hard) cut
- **What:** One shot ends, the next begins, no effect.
- **Use when:** Default for every join. Fastest route between two pieces of content.
- **Avoid when:** Never avoid as a default; replace only when a transition carries meaning (ET-29 – ET-33).
- **How:** Place the cut at a thought or phrase boundary; give the eye a target in the next shot
  near where it is already looking.
- **Effect:** Keeps information rate high; every cut is an orienting event. [S] orienting / [O] as default (EDT-04, EDT-12).
- **Mistakes:** Cutting mid-word; cutting so the next subject appears on the opposite side of the frame from where the eye was.

### ET-02: Jump cut (dead-air removal)
- **What:** Removing pauses, fillers and restarts inside one continuous take.
- **Use when:** Talking heads, hooks, explainers, commentary.
- **Avoid when:** Emotional pauses, comedic beats, calm/ASMR formats, interviews where cutting changes meaning.
- **How:** Transcribe or scrub the take; delete gaps longer than a breath; keep 2–4 frames of
  breath at phrase ends ([O]); many editors offer silence detection (e.g. CapCut auto-cut, Premiere
  text-based editing, Resolve's silence detection) — review its output by ear.
- **Effect:** Higher information density; related edits are low-cost. [O]; [H] for retention (EDT-08).
- **Mistakes:** Clipping the first consonant of words; removing every breath so the voice sounds breathless; leaving identical-framing jumps that look like glitches (pair with ET-03).

### ET-03: Punch-in cut (scale change)
- **What:** Alternating shot size between cuts of the same take, e.g. 100% → about 115–130% ([O]).
- **Use when:** Hiding jump cuts; marking the key line; single-camera content.
- **Avoid when:** Every cut (predictable tic); low-resolution source; when the crop removes gestures or props.
- **How:** Duplicate the clip at the cut, scale and reposition the second part so the eyes stay
  at a similar height; shoot 4K vertical so a 2× crop still delivers 1080p ([O]).
- **Effect:** Related cut → orienting response without a new scene; masks discontinuity. [M] mechanism, [O] practice (EDT-04, EDT-09).
- **Mistakes:** Eyes jumping vertically between sizes; soft, over-cropped image; zooming on filler lines.

### ET-04: Cut on action (match on action)
- **What:** Cut during a movement so it continues across two shots.
- **Use when:** Changing angle or shot size mid-gesture; demonstrations; sports and cooking.
- **Avoid when:** The two shots don't share direction and speed of motion.
- **How:** Find the movement in both clips; cut about one-third of the way into the motion in the
  outgoing shot and match the same moment in the incoming shot ([O]).
- **Effect:** Motion holds attention at the same place, hiding the cut. [M] (EDT-03, EDT-10).
- **Mistakes:** Repeating part of the action (double action); motion reversing direction across the cut.

### ET-05: Graphic match cut
- **What:** Join two shots through a shared shape, colour, position or movement.
- **Use when:** Transformations, before/after, outfit/location/time changes, loops.
- **Avoid when:** Framing cannot be matched closely; the trick overshadows the message.
- **How:** Lock the camera position or use a tripod mark; align the key shape in both shots using
  an onion-skin/overlay at 50% opacity; cut on the frame where they line up.
- **Effect:** Delivers a big content change with minimal attention cost. [M] mechanism / [O] (EDT-10).
- **Mistakes:** Near-misses in alignment that read as errors; using match cuts where nothing meaningful changes.

### ET-06: J-cut (audio leads)
- **What:** The next shot's audio starts before its picture.
- **Use when:** Voiceover leading into B-roll; scene changes; building anticipation for a reaction.
- **Avoid when:** The first second of a hook that needs a synchronous hit; lip-sync shots.
- **How:** Extend the incoming clip's audio earlier under the outgoing picture by about
  0.3–1 s ([O]); crossfade the audio a few frames.
- **Effect:** Sound pulls attention toward the coming shot; smoother scene changes. [M] mechanism / [O] (EDT-11).
- **Mistakes:** Lead so long the viewer is confused about who is speaking; audible pops at the edit.

### ET-07: L-cut (audio trails)
- **What:** The current shot's audio continues over the next picture.
- **Use when:** Cutting from a speaker to what they describe; showing a reaction while a line finishes.
- **Avoid when:** The new picture has its own important sound.
- **How:** Extend the outgoing audio past the picture cut; duck or fade it under the new shot's sound.
- **Effect:** Carries the thread across the cut so it doesn't feel like a restart. [O] (EDT-11).
- **Mistakes:** Visible mouth movement in the new shot that doesn't match the continuing audio.

### ET-08: Cutaway / insert on the keyword
- **What:** A B-roll or insert shot that shows what is being said, placed on the spoken word.
- **Use when:** Narration names something concrete (object, place, number, screen, result).
- **Avoid when:** The face carries the emotion or credibility of the line; the only footage is generic and loosely related.
- **How:** Mark the keyword's first frame in the waveform/transcript; start the insert 0–3 frames
  before it ([O]); hold long enough to recognise the subject (about 1 s or more, [O]).
- **Effect:** Words + matching pictures at the same time aid understanding. [S] learning context / [H] retention (EDT-15).
- **Mistakes:** Inserts landing late; decorative stock footage that changes scene every sentence (EDT-05).

### ET-09: Smash cut
- **What:** An abrupt cut from one mood, sound level or situation to a sharply contrasting one.
- **Use when:** Comedy (setup → contradicting reality), pattern interrupts, ending a build.
- **Avoid when:** Serious or sensitive topics where the jolt reads as mockery; more than once or twice per short.
- **How:** Build the first shot (often with rising audio), then cut on a hard frame boundary to the
  contrasting shot, often with an audio drop or change.
- **Effect:** Expectation violation; strong orienting response. [O] / [H] (EDT-04, EDT-26).
- **Mistakes:** Telegraphing it; using it as a crutch so it stops surprising.

### ET-10: Reaction cut
- **What:** A cut to a face (creator or subject) reacting to what was just shown.
- **Use when:** Reveals, taste tests, unboxings, storytelling beats.
- **Avoid when:** Fabricating a reaction by pairing a real person's face with unrelated footage (deceptive).
- **How:** Cut to the reaction as the reveal lands (or a few frames after); keep it short unless the reaction is the payoff.
- **Effect:** Context colours how a face is read (Kuleshov, contested); gives the viewer an emotional cue. [M] contested (EDT-07).
- **Mistakes:** Overacted reactions; reaction shot covering the actual reveal.

---

## 2. Motion and camera

### ET-11: Slow push-in
- **What:** A gradual zoom (optical, physical or digital) toward the subject over a line or a beat.
- **Use when:** Building tension, confession-style lines, emphasising a statement without a cut.
- **Avoid when:** Constantly on every shot (the motion stops meaning anything); low-resolution sources.
- **How:** Keyframe scale from 100% to about 105–115% over 2–5 s with ease-in/ease-out ([O]); keep the eyes on the same horizontal line.
- **Effect:** Adds continuous low-level motion and emphasis. [O]; [H] retention.
- **Mistakes:** Linear (robotic) zooms; push-ins that crop the subject's chin or the caption area.

### ET-12: Snap zoom
- **What:** A very fast zoom (a few frames) onto a detail or face.
- **Use when:** Comedic emphasis, "look at this" moments, reaction punctuation.
- **Avoid when:** Informational content where it adds no information; repeated more than a few times per short.
- **How:** Keyframe scale over 3–6 frames ([O]); add motion blur; optionally sync a whoosh (ET-54).
- **Effect:** Strong orienting cue; directs the eye. [O] / [H] (EDT-04, EDT-16).
- **Mistakes:** Zooming on nothing in particular; overuse turns it into noise (EDT-17).

### ET-13: Whip pan
- **What:** A fast camera pan that blurs the image, used within a shot or as a transition.
- **Use when:** Changing location or subject with energy; travel and lifestyle content.
- **Avoid when:** Slow, reflective content; when the motion directions of the two shots don't match.
- **How:** Shoot the outgoing pan and incoming pan in the same direction; cut at peak blur; add directional blur if needed.
- **Effect:** A motivated transition that doubles as a match cut. [O] (EDT-10, EDT-12).
- **Mistakes:** Opposite pan directions; whips between every clip.

### ET-14: Pan-and-scan on stills ("Ken Burns")
- **What:** Slow movement across a still image (photo, screenshot, document).
- **Use when:** History, news, story content with photographs; screenshots that need reading time.
- **Avoid when:** Text-heavy screenshots that need to be still to read; very low-resolution images.
- **How:** Keyframe position and scale so the movement ends on the detail being discussed; ease in/out.
- **Effect:** Keeps stills from feeling static and guides the eye to the relevant detail. [O]; signalling [S] (EDT-16).
- **Mistakes:** Movement that ends somewhere irrelevant; moving text while the viewer is reading it.

### ET-15: Handheld vs locked-off
- **What:** Choosing between a steady tripod shot and a deliberate handheld feel.
- **Use when:** Locked-off for talking heads, demos, tutorials; handheld for vlogs, behind-the-scenes, urgency.
- **Avoid when:** Handheld for detailed demos (the detail shakes); locked-off for walking vlogs.
- **How:** Decide per segment; if handheld, use stabilisation lightly (ET-16) to remove jitter but keep sway.
- **Effect:** Shapes the tone (polished vs immediate). [O].
- **Mistakes:** Jitter that makes text unreadable; mixing both without a reason.

### ET-16: Stabilisation and tracking reframe
- **What:** Software stabilisation, or a crop that tracks a moving subject to keep it framed.
- **Use when:** Shaky footage; reframing horizontal or wide footage to 9:16 with a moving subject.
- **Avoid when:** Footage with heavy motion blur (stabilised blur looks worse); when cropping removes too much resolution.
- **How:** Apply stabilisation (e.g. Premiere Warp Stabilizer, Resolve stabiliser, FFmpeg `vidstab`)
  at low strength; for tracking, use auto-reframe or keyframe the crop on the subject's eyes.
- **Effect:** Keeps the subject where the eye is (centre/people bias). [M] gaze bias / [O] (EDT-14).
- **Mistakes:** Warping ("jelly") artefacts; jerky auto-reframe that chases every head turn.

### ET-17: Point-of-view (POV) shot
- **What:** A shot from the viewer's or creator's eye position (hands visible, first person).
- **Use when:** Tutorials, cooking, crafts, "day in the life", gameplay facecam alternatives.
- **Avoid when:** The audience needs to see the creator's face for trust or emotion.
- **How:** Mount the phone at chest or head height pointing down/forward; keep hands entering from the bottom-centre, not the bottom-right UI area.
- **Effect:** Immediate, easy-to-follow framing of the task. [O].
- **Mistakes:** Hands and work happening in the bottom 35% where UI covers them.

---

## 3. Framing and composition

### ET-18: Close-up as default shot size
- **What:** Frame people from mid-chest up and objects so they fill most of the frame.
- **Use when:** Nearly always on a phone screen.
- **Avoid when:** Location and scale are the point (establishing shots, travel vistas), and then briefly.
- **How:** Set framing at capture; if wide, crop in post (keep resolution in mind).
- **Effect:** Faces and objects are where early gaze goes; small screens punish wide shots. [M] gaze bias / [O] (EDT-14).
- **Mistakes:** Wide shots with a tiny subject; cutting off foreheads and chins inconsistently.

### ET-19: Eyes high, content in the centre band
- **What:** Place the subject's eyes in the upper-middle of the frame, below the top UI band, and key action in the central band.
- **Use when:** Talking heads, presenters, reaction videos.
- **Avoid when:** The subject must interact with something low in the frame — raise the object instead.
- **How:** Eyes around 30–35% from the top ([O]); hands/props between about 40% and 65% from the top ([O]).
- **Effect:** Subject sits where viewers look first and UI covers least. [M] / [O] (EDT-14, EDT-21).
- **Mistakes:** Eyes in the top 15% under the account name; products held at waist height (bottom UI).

### ET-20: Core-box layout (safe zone)
- **What:** Keep all essential elements inside the cross-platform core box on 1080×1920: x 120–888,
  y 288–1248, and x ≤ 780 below y 840.
- **Use when:** Every short meant for more than one platform.
- **Avoid when:** Never for essentials; backgrounds can fill the frame.
- **How:** Add the core box as a guide/overlay layer in the editor (PNG overlay, guide lines, or a
  safe-zone template), toggle it off for export.
- **Effect:** Prevents essential content being hidden by UI. [H] derived from [O] templates (EDT-18 – EDT-21).
- **Mistakes:** Designing to one platform's template and cross-posting; forgetting long captions and ad anchors push the bottom UI up.

### ET-21: Stacked split-screen
- **What:** Two vertically stacked panels (e.g. clip on top, reaction or explanation below).
- **Use when:** Reactions, comparisons, before/after, gameplay + facecam, horizontal source + commentary.
- **Avoid when:** Either panel would be too small to read; the bottom panel falls mostly in the bottom UI zone.
- **How:** Scale each source to the full 1080 width; place the panel that carries the key information
  in the upper half; keep the bottom panel's key content above y ≈ 1248.
- **Effect:** Two related streams without unrelated cuts. [O]; [H] for attention split cost.
- **Mistakes:** Both panels moving busily so the eye can't settle; captions placed over the seam.

### ET-22: Reframing horizontal footage to 9:16
- **What:** Converting 16:9 footage to vertical by cropping, tracking or a designed layout.
- **Use when:** Repurposing long-form clips, interviews, gameplay.
- **Avoid when:** The meaning depends on the full width (wide group shots, slides) — use a layout (ET-21) or a zoomed sequence instead.
- **How:** Crop to the active subject and track it (ET-16); or place the 16:9 frame in the middle band
  with a blurred or designed background and enlarge important areas with insets.
- **Effect:** Avoids tiny letterboxed subjects. [O].
- **Mistakes:** Letterboxing a 16:9 frame at full width with a tiny subject; cropping off the speaker during dialogue.

### ET-23: Second camera angle
- **What:** Recording the same moment from two positions (e.g. front and 45°) and cutting between them.
- **Use when:** Talking heads longer than about 20 s, interviews, podcasts clipped for shorts.
- **Avoid when:** Single-take raw formats where one angle is part of the style.
- **How:** Sync by audio waveform; cut between angles at phrase ends or on emphasis.
- **Effect:** Related cuts without jump-cut artefacts. [M] related-edit mechanism / [O] (EDT-04).
- **Mistakes:** Crossing the 180° line so the speaker appears to flip direction; mismatched colour between cameras (ET-63).

---

## 4. Speed and time

### ET-24: Speed ramp
- **What:** A continuous change of playback speed, typically fast → slow → fast around a key moment.
- **Use when:** Action peaks (the jump, the catch, the pour), transformations, sports.
- **Avoid when:** Speech is audible during the ramp; real-incident footage where slow motion distorts judgement.
- **How:** Shoot at a high frame rate if possible (60 fps or more, [O]); keyframe speed with eased
  curves; drop or replace sync audio during the ramp.
- **Effect:** Emphasises the moment; directs attention to the peak. [O] (EDT-13).
- **Mistakes:** Stuttering slow motion from low-frame-rate sources; ramps on unimportant moments.

### ET-25: Slow-motion emphasis
- **What:** Playing a moment at reduced speed.
- **Use when:** Payoffs, sensory detail (splash, crumble, steam), craftsmanship.
- **Avoid when:** Footage of real people in incidents, sports fouls, conflicts — slow motion makes actions look more intentional (Caruso et al., 2016).
- **How:** Use high-frame-rate capture or optical-flow interpolation; label slow motion when judgement matters; show real speed too.
- **Effect:** More time on the moment; also increases perceived intent. [M] (EDT-13).
- **Mistakes:** Interpolation artefacts; using slow motion to imply wrongdoing.

### ET-26: Speed-up / time-lapse of a process
- **What:** Compressing a long process (cleaning, building, painting, cooking) into seconds.
- **Use when:** The arc of the process is the content; transformations.
- **Avoid when:** The viewer needs to learn the exact steps (tutorials) — slow down at each key step.
- **How:** Speed to 4–20× depending on length ([O]); remove sync audio; add music or a narrated summary; hold at real speed for the key step and the result.
- **Effect:** Shows a whole arc within attention limits. [O].
- **Mistakes:** Speed-up through the step that matters; speeding speech until it is unintelligible.

### ET-27: Freeze frame
- **What:** Holding one frame still, often with a label, zoom or annotation.
- **Use when:** "This is the moment..." setups, introducing a character, pointing out a detail.
- **Avoid when:** Used as filler; the frozen frame is blurry.
- **How:** Export or hold a sharp frame; add a callout (ET-35) or narration; keep it short (about 0.5–2 s, [O]).
- **Effect:** Gives reading/explaining time; signals importance. [O]; signalling [S] (EDT-16).
- **Mistakes:** Freezing on a motion-blurred frame; long holds with nothing to read.

### ET-28: Reverse / rewind
- **What:** Playing footage backwards, often with a rewind sound, to return to an earlier moment.
- **Use when:** "Let's go back" story beats; showing how something was before; comedy.
- **Avoid when:** It confuses cause and effect in an explanation.
- **How:** Reverse the clip; add a short rewind SFX or tape-stop; speed it up so it reads as a gesture.
- **Effect:** Clear temporal signal. [O].
- **Mistakes:** Using reverse as a random effect with no time meaning.

---

## 5. Transitions

### ET-29: Object or hand wipe
- **What:** An object or hand passes across the lens; the cut happens while the frame is covered.
- **Use when:** Location, outfit or time changes; trend formats built on the reveal.
- **Avoid when:** Information-heavy sections where the gimmick distracts.
- **How:** Shoot the outgoing wipe and the incoming wipe in the same direction; cut on the frame of maximum coverage.
- **Effect:** Motivated transition that hides the cut. [O] / [M] mechanism (EDT-10, EDT-12).
- **Mistakes:** Directions don't match; partially covered frame shows the cut.

### ET-30: Zoom-through (match zoom) transition
- **What:** Zoom into an element of shot A and out of a matching element in shot B.
- **Use when:** Moving "into" a screen, a map, a photo, an object; a scale change in story.
- **Avoid when:** There's no element linking the two shots.
- **How:** Keyframe a fast scale-up on A ending on a shape or colour; start B scaled up on a similar shape and scale down; match velocity at the cut; add motion blur.
- **Effect:** Graphic match with motion continuity. [O] / [M] mechanism (EDT-10).
- **Mistakes:** Different zoom speeds on each side (the move "stutters"); using it between every clip.

### ET-31: Dissolve (cross-fade) for time passage
- **What:** One image fades into the next.
- **Use when:** Clearly signalling time passing or a soft memory/dream; slow, emotional content.
- **Avoid when:** Fast information delivery; as a generic "smoothing" device.
- **How:** Short dissolves (about 6–15 frames at 30 fps, [O]); use only between shots with compatible composition.
- **Effect:** Conveys learned meaning ("time has passed"). [O] (EDT-12).
- **Mistakes:** Muddy double images; dissolves that imply time passing when none did.

### ET-32: Dip to black or white
- **What:** A brief fade through black (or white) between two shots.
- **Use when:** Chapter breaks, endings, before a big reveal, flashbacks (white).
- **Avoid when:** The first seconds (black can read as a loading error); frequently.
- **How:** Fade out over a few frames, hold 0–4 frames, fade in ([O]).
- **Effect:** Marks structure; creates a small reset. [O].
- **Mistakes:** Long black gaps that look like a broken video.

### ET-33: Seamless loop join
- **What:** The last frame and sound lead naturally into the first, so a replay feels continuous.
- **Use when:** Short loops, satisfying processes, jokes with a circular structure, trend formats.
- **Avoid when:** Stories that need a clear ending or a call to action.
- **How:** Match the final frame's composition and motion to the first frame; end the audio at a point
  that flows into the opening; avoid end cards that break the loop.
- **Effect:** Encourages replays; whether replays count toward ranking varies by platform and is not documented here. [O] / [H]. See [retention](../research/retention.md).
- **Mistakes:** Deceptive "you missed it" loops that never pay off (ethics rule).

---

## 6. Graphics and text

### ET-34: First-frame hook text
- **What:** A short on-screen line that states the premise from frame one.
- **Use when:** Almost always; essential for sound-off viewers.
- **Avoid when:** The visual alone is the hook and text would cover it.
- **How:** 3–7 words ([O]), large bold type (about 90–120 px on 1080 width, [O]), inside the upper part of the core box (about y 288–700, [H]); keep it on screen at least as long as reading speed needs (EDT-29).
- **Effect:** Makes the premise readable in the first second, muted or not. [O]; see [hooks](../research/hooks.md).
- **Mistakes:** Too many words; hook text that promises something the video doesn't deliver.

### ET-35: Callouts (arrows, circles, highlight boxes)
- **What:** Graphic cues pointing at the essential part of the frame.
- **Use when:** Busy frames, screen recordings, charts, "spot it" content.
- **Avoid when:** The frame has one obvious focus; on every element.
- **How:** One callout at a time; animate it in on the frame the detail is mentioned (sync with a click, ET-53); remove when done.
- **Effect:** Signalling improves learning, especially for fast or complex material. [S] (EDT-16).
- **Mistakes:** Callouts that linger and clutter; colours that fail contrast.

### ET-36: Labels and lower-thirds
- **What:** Short text identifying a person, place, step or source.
- **Use when:** Introducing a speaker, location, product name, step number.
- **Avoid when:** The label repeats what the narration just said and adds nothing.
- **How:** Place in the core box near the thing it labels (not in the bottom third — the "lower third" in 9:16 is under the UI); 2–5 words ([O]).
- **Effect:** Quick orientation; reduces confusion after cuts. [O]; redundancy caveat [M] (EDT-31).
- **Mistakes:** Classic TV lower-third position hidden by platform UI.

### ET-37: Progress or list counter
- **What:** An on-screen marker of position ("2/5", step numbers, a progress bar).
- **Use when:** List videos, multi-step tutorials, rankings.
- **Avoid when:** Narrative content where the counter breaks immersion.
- **How:** Small persistent element in an upper corner of the core box; update on each item.
- **Effect:** Signals structure; tells the viewer how much remains. [O]; signalling [S] (EDT-16); [H] for retention.
- **Mistakes:** Revealing "1/10" at the start of a long list may also tell viewers how long they must wait — test it.

### ET-38: Screen recording crop-and-zoom
- **What:** Cropping and zooming a desktop or phone recording to the active area.
- **Use when:** Software tips, app demos, website walkthroughs, data.
- **Avoid when:** The full screen is the point (rare); then use a quick full view followed by zooms.
- **How:** Record at the highest resolution; crop to the region of interest; scale until the text is
  at least caption-sized; animate pans between regions; enlarge the cursor or add click highlights.
- **Effect:** Makes content legible on a phone; directs the eye. [S] signalling / [O] (EDT-16).
- **Mistakes:** Full desktop shrunk to phone width; constant panning while the viewer reads.

### ET-39: Animated numbers and simple charts
- **What:** Counting numbers, growing bars, a single animated line.
- **Use when:** A number or trend is the payoff of the video.
- **Avoid when:** The data is too complex for 3–5 seconds; when the animation delays the number unnecessarily.
- **How:** One chart, one message; label directly (no legend); animate on the spoken number; hold the final state long enough to read.
- **Effect:** Signals and dramatises the key quantity. [O]; signalling [S] (EDT-16).
- **Mistakes:** Truncated axes that mislead; decorative 3D charts.

### ET-40: On-screen source text
- **What:** A short citation ("Source: Netflix style guide, 2026") shown when a claim is made.
- **Use when:** Facts, statistics, news, health, finance.
- **Avoid when:** Never skip for factual claims; keep it small but legible.
- **How:** Small text (still ≥ caption contrast) placed in the core box for 1–2 s on the claim; full links in the caption or comments.
- **Effect:** Supports credibility; required by the knowledge base's ethics rule for factual claims. [O].
- **Mistakes:** Unreadable 20 px source text; citing a source that does not say what the video claims.

---

## 7. Captions

### ET-41: Phrase captions (burned in)
- **What:** Captions showing one phrase (about 2–7 words, [O]) at a time, synchronised with speech, rendered into the video.
- **Use when:** All speech-led shorts.
- **Avoid when:** Music-only or ambience-only content (use text cards instead).
- **How:** Auto-transcribe (e.g. CapCut auto-captions, Premiere/Resolve transcription, Whisper) and
  correct by hand; segment at phrase boundaries; check reading speed ≤ 17 cps (≤ 20 cps ceiling) and
  ≥ 5/6 s per caption; render inside the core box.
- **Effect:** Serves sound-off and hard-of-hearing viewers; aids comprehension for many viewers. [M] / [S] contested (EDT-29, EDT-34).
- **Mistakes:** Uncorrected auto-transcription errors; captions under the platform caption overlay.

### ET-42: Word-by-word synced captions
- **What:** Words appear or highlight one at a time exactly as spoken.
- **Use when:** Fast talking heads where a dynamic look suits the brand; short phrases.
- **Avoid when:** Accessibility-critical content (DHH viewers reportedly prefer longer lines); slow speakers (single words linger awkwardly).
- **How:** Use word-level timestamps; show a phrase chunk and highlight the active word rather than flashing isolated words.
- **Effect:** No study found; style norm. [O]; [H] for retention (EDT-31).
- **Mistakes:** One word at a time in the centre of the frame, bouncing; timing drift from the audio.

### ET-43: Keyword highlight
- **What:** One or two key words per sentence coloured, bolded or enlarged.
- **Use when:** Numbers, the surprising word, the action word, product names.
- **Avoid when:** Every word is highlighted; highlight colour fails contrast.
- **How:** Pick the word that carries the point; change colour *and* weight (not colour alone); keep the same highlight colour through the video.
- **Effect:** A signalling cue. [S] signalling in learning / [H] for short-form (EDT-16, EDT-31).
- **Mistakes:** Rainbow captions; highlighting filler words.

### ET-44: Phrase-boundary line breaking
- **What:** Breaking caption lines at natural syntactic units.
- **Use when:** Any caption longer than one line.
- **Avoid when:** —
- **How:** Break after a complete clause or phrase; never split article and noun, verb and particle, or a name; avoid single-word orphan lines; 12–20 characters per line at phone size ([H]).
- **Effect:** Viewers prefer syntactically segmented breaks (eye-tracking research). [M] (EDT-30).
- **Mistakes:** Breaking purely by character count.

### ET-45: Caption contrast treatment
- **What:** Outline, drop shadow or background box behind caption text.
- **Use when:** Always on moving footage.
- **Avoid when:** —
- **How:** White or near-white text with a dark outline (about 4–8 px on 1080 width, [O]) or a dark box at about 60–80% opacity ([O]); check the brightest frame behind the text against 4.5:1.
- **Effect:** Meets the WCAG contrast floor on varying backgrounds. [V] threshold (EDT-32).
- **Mistakes:** Coloured text with no outline over busy footage; thin fonts.

### ET-46: Platform captions and sidecar files
- **What:** Using each platform's caption feature or uploading a caption file in addition to (or instead of) burned-in text.
- **Use when:** Accessibility; searchability; viewers who want to toggle captions.
- **Avoid when:** Burned-in captions already occupy the same position (double captions).
- **How:** Export an SRT/VTT from the edit; upload where supported; if burning in, position burned captions so they don't clash with platform auto-captions.
- **Effect:** Accessibility and viewer control. [O]; platform capabilities belong in the platform files ([tiktok](../research/tiktok.md), [youtube-shorts](../research/youtube-shorts.md)).
- **Mistakes:** Uncorrected auto-captions; double captions stacked on top of each other.

---

## 8. Audio and music

### ET-47: Voice cleanup chain
- **What:** A standard processing chain for speech: high-pass filter, light noise reduction, de-essing, compression, limiting.
- **Use when:** All voice recordings.
- **Avoid when:** Over-processing (watery, robotic voice).
- **How:** High-pass around 70–100 Hz ([O]); light broadband noise reduction; compressor so soft
  words remain audible; limiter with ceiling at −1 dBTP. FFmpeg example filters: `highpass`,
  `afftdn`, `acompressor`, `loudnorm`.
- **Effect:** Low audio quality lowers judged credibility of the speaker. [M] (EDT-22).
- **Mistakes:** Recording far from the mic and trying to fix it in post.

### ET-48: Music ducking
- **What:** Lowering music automatically or manually whenever someone speaks.
- **Use when:** Any music under speech.
- **Avoid when:** Music is the content (dance, lip-sync, montage).
- **How:** Sidechain compression or auto-ducking (e.g. Premiere "Auto Ducking", Resolve/Fairlight
  ducking, CapCut volume keyframes, FFmpeg `sidechaincompress`); fast attack, release of a few hundred
  milliseconds ([O]); let the music swell in gaps.
- **Effect:** Reduces auditory-channel competition; background music lowered learning in experiments. [M] (EDT-23).
- **Mistakes:** "Pumping" music; music lyrics competing with speech.

### ET-49: Music selection by tempo and mode
- **What:** Choosing tracks for energy (tempo) and emotional colour (mode).
- **Use when:** Every music choice.
- **Avoid when:** Choosing purely by trend when it contradicts the content's emotion.
- **How:** Decide the target feeling first: fast/major = upbeat; slow/minor = sad/reflective; fast/minor = tension; slow/major = calm. Check that the track has room (few lyrics, sparse midrange) under speech.
- **Effect:** Tempo shifts arousal; mode shifts mood. [M] (EDT-24).
- **Mistakes:** Mismatched mood; abrupt track changes without a reason. Licensing rules differ by platform — check the platform's sound library terms.

### ET-50: Cutting to the beat
- **What:** Aligning cuts, text pop-ins or movements with musical beats or downbeats.
- **Use when:** Montages, transitions, product reveals, dance/trend formats.
- **Avoid when:** Speech-led content where beat-aligned cuts would chop sentences.
- **How:** Mark beats (most editors can add beat markers); cut on downbeats for big changes, off-beats for small ones; vary — not every beat.
- **Effect:** Audio-visual sync makes visual events more salient. [M] pip-and-pop mechanism / [O] (EDT-25).
- **Mistakes:** Cutting on every beat for the whole video (metronome; EDT-06).

### ET-51: Room tone and ambience bed
- **What:** A continuous low-level background sound (the room's natural noise or ambience) under edits.
- **Use when:** Jump-cut talking heads (to hide gaps), silence drops, scene continuity.
- **Avoid when:** Ambience fights speech intelligibility.
- **How:** Record 10–20 s of room tone at every shoot ([O]); lay it under the dialogue track to fill gaps.
- **Effect:** Prevents dead-silent holes that sound like errors. [O].
- **Mistakes:** Digital silence between jump cuts; mismatched room tone between takes.

### ET-52: Loudness normalisation of the final mix
- **What:** Measuring and setting integrated loudness and true peak of the finished video.
- **Use when:** Every export.
- **Avoid when:** —
- **How:** Measure with a BS.1770 meter (e.g. Resolve/Premiere loudness meters, Youlean, FFmpeg
  `loudnorm` / `ebur128`); target about −14 LUFS integrated, true peak ≤ −1 dBTP ([O]; see spec).
- **Effect:** Avoids being turned down heavily on YouTube or sounding quiet where platforms don't normalise up. [M] YouTube behaviour / [O] others (EDT-27, EDT-28).
- **Mistakes:** Mastering to broadcast −23 LUFS; clipping peaks above 0 dBFS; calling −14 an official platform spec.

---

## 9. Sound effects

### ET-53: Synced pop or click on text and callouts
- **What:** A soft click, pop or tick exactly on the frame a text element or callout appears.
- **Use when:** List items, labels, highlight boxes, counters.
- **Avoid when:** Every caption word; under speech.
- **How:** Align the SFX transient to the first frame of the visual (frame-accurate); keep it quieter than the voice.
- **Effect:** A synchronised transient sound makes the visual change pop and speeds visual search. [M] (EDT-25).
- **Mistakes:** Sounds a few frames late; loud clicks on every element.

### ET-54: Whoosh on motion
- **What:** An air or swish sound matched to fast motion (snap zoom, whip pan, slide-in).
- **Use when:** Motion transitions and snap zooms.
- **Avoid when:** Calm content; repeated on every movement.
- **How:** Peak of the whoosh on the fastest frame of the motion; trim tails so they don't run under speech.
- **Effect:** Binds sound to motion; increases salience of the move. [M] mechanism / [O] (EDT-25).
- **Mistakes:** The same whoosh sample 20 times; whoosh louder than dialogue.

### ET-55: Impact hit on reveal
- **What:** A low "boom" or hit at the instant of a reveal, number or punchline.
- **Use when:** One to three key moments per video ([O]).
- **Avoid when:** Small moments (inflation of emphasis); sensitive topics.
- **How:** Place the transient on the reveal frame; often combined with a music drop (ET-59).
- **Effect:** Marks the payoff; orienting via audio change. [O] / [H] (EDT-26).
- **Mistakes:** Hits on every sentence; low-end hits that distort on phone speakers.

### ET-56: Riser into a payoff
- **What:** A rising sound (pitch or volume) building over 1–4 s into a reveal ([O]).
- **Use when:** Anticipation before a reveal, countdowns, before/after.
- **Avoid when:** The payoff is weak (the riser oversells it); speech-heavy build-ups.
- **How:** End the riser exactly at the reveal frame, often followed by silence or an impact.
- **Effect:** Builds anticipation. [O]; see [storytelling](../research/storytelling.md).
- **Mistakes:** Riser ending a few frames early or late; risers into nothing.

### ET-57: Hyped diegetic sound (foley)
- **What:** Enhancing real sounds of the action (crunch, sizzle, pour, click) or adding them.
- **Use when:** Food, crafts, ASMR-adjacent, product handling, satisfying content.
- **Avoid when:** The added sound misrepresents the product (e.g. implying crispness that isn't there).
- **How:** Record close-mic sound separately or use clean libraries; sync to the visual action; balance under the voice.
- **Effect:** Makes physical moments vivid; synchronised sound increases visual salience. [M] mechanism / [O] (EDT-25).
- **Mistakes:** Fake-sounding library effects; misleading product sounds (ethics).

---

## 10. Pacing devices

### ET-58: Visual reset (pattern interrupt)
- **What:** A deliberate change in visual state (new angle, graphic, B-roll, location) when attention is likely to drift.
- **Use when:** Long explanations, after a slow section, at points where analytics show drop-off.
- **Avoid when:** On a fixed timer regardless of content; when the change is an unrelated scene for its own sake.
- **How:** Prefer related changes (ET-03, ET-23, ET-35) over unrelated stock; place at idea boundaries.
- **Effect:** Orienting responses re-capture attention. [S] orienting / [H] retention (EDT-04, EDT-05). See [retention](../research/retention.md).
- **Mistakes:** "Every 2 seconds" rules producing unrelated-cut overload.

### ET-59: Silence drop before the reveal
- **What:** Cutting music and SFX to room tone just before a key line.
- **Use when:** One to three times per video before the most important line.
- **Avoid when:** In the first second; repeatedly.
- **How:** Drop the bed to room tone (not digital silence) 0.3–1 s before the line ([O]); bring music back after.
- **Effect:** Contrast and removed competition for the line. [O] / [H] (EDT-26).
- **Mistakes:** Overuse; silence long enough to look like a playback error.

### ET-60: Pace runs (fast/slow sections)
- **What:** Alternating clusters of quick shots with stretches of longer holds.
- **Use when:** Any video over about 20 s ([O]).
- **Avoid when:** Very short loops where one pace is the style.
- **How:** Plan pace on the script: fast hook cluster → slower explanation → fast build → held payoff.
- **Effect:** Film shot lengths cluster in runs that approach the 1/f pattern of attention. [M] film data / [H] short-form (EDT-06).
- **Mistakes:** A uniform cut every N seconds; a slow section in the first 3 seconds.

### ET-61: Flash-forward tease
- **What:** Showing a brief glimpse of the result or climax at the start, then going back.
- **Use when:** Transformations, builds, experiments, stories with a strong ending.
- **Avoid when:** The glimpse gives away the entire payoff; the payoff doesn't match the glimpse (deceptive).
- **How:** 0.5–2 s of the most striking frame of the end ([O]), then "here's how we got there"; pay it off exactly.
- **Effect:** Opens an information gap the viewer wants closed. [O] / [H]; see [retention](../research/retention.md) and [attention](../research/attention.md).
- **Mistakes:** Bait-and-switch teases that the video never delivers.

### ET-62: Hold on the payoff
- **What:** Giving the key moment, result or punchline enough screen time to land.
- **Use when:** Every payoff.
- **Avoid when:** Holding so long the video loses energy at the end.
- **How:** Hold the result for long enough to see and feel it (often 1–3 s, [O]); let a reaction or sound mark it; cut before the energy drops.
- **Effect:** Emotion first (Murch); satisfying payoff. [O] (EDT-01).
- **Mistakes:** Cutting away from the payoff as fast as from setup shots.

---

## 11. Polish and finishing

### ET-63: Colour correction and shot matching
- **What:** Correcting exposure and white balance and matching shots so they look like one scene.
- **Use when:** Multi-camera, multi-location or mixed-source edits.
- **Avoid when:** —
- **How:** Correct each shot to neutral (exposure, white balance) with scopes; then match shots to a reference shot; skin tones first.
- **Effect:** Inconsistent colour makes related cuts feel unrelated. [O]; [H] for attention cost.
- **Mistakes:** Grading on an uncalibrated laptop only; orange or green skin.

### ET-64: Consistent look (grade) and visual identity
- **What:** A stable look (contrast, colour palette, fonts, caption style) across a channel's videos.
- **Use when:** Series and channels that want recognisability.
- **Avoid when:** A video needs a deliberate break in look for story reasons.
- **How:** Save presets/LUTs and caption templates; apply the same fonts and highlight colours.
- **Effect:** Recognition across videos. [O]; [H] for any feed effect.
- **Mistakes:** Heavy stylised LUTs that crush skin tones and reduce caption contrast.

### ET-65: Export settings
- **What:** Encoding the final master for upload.
- **Use when:** Every export.
- **Avoid when:** —
- **How:** 1080×1920, source frame rate, H.264 in MP4, progressive, 4:2:0 (see the spec below); high
  enough bitrate (YouTube recommends 8 Mbps for 1080p at 24–30 fps, 12 Mbps at 48–60 fps);
  e.g. FFmpeg `-c:v libx264 -pix_fmt yuv420p -r <source fps>`.
- **Effect:** Avoids blocky re-encodes and frame-rate stutter. [V] for YouTube recommendations (dated 2026-12) / [O] other platforms.
- **Mistakes:** Converting 30 fps footage to 24 or 60 fps; exporting 4:4:4 or 10-bit files some apps handle poorly.

### ET-66: Phone-preview QC pass
- **What:** Watching the export on a real phone, with a safe-zone overlay, muted and with sound.
- **Use when:** Before every publish.
- **Avoid when:** —
- **How:** Check: first frame, caption legibility at arm's length, nothing under UI, voice intelligible on the phone speaker at low volume, the video makes sense muted.
- **Effect:** Catches the most common short-form failures. [O].
- **Mistakes:** Reviewing only on a desktop monitor with studio headphones.

### ET-67: Cover frame selection
- **What:** Choosing or designing the frame shown on the profile grid and in some feeds.
- **Use when:** Every upload where the platform offers a cover choice.
- **Avoid when:** —
- **How:** Pick a sharp frame with the subject and a short title inside the centre of the frame (profile grids crop differently per platform — check the platform files).
- **Effect:** Affects profile browsing and series navigation. [O].
- **Mistakes:** Blurry mid-motion frames; covers whose text is cropped by the grid.

### ET-68: Final sync and drift check
- **What:** Checking that audio, captions and SFX stay in sync to the end of the video.
- **Use when:** After speed changes, frame-rate conversions, or long timelines.
- **Avoid when:** —
- **How:** Scrub key sync points (claps, plosives, impacts) at the start, middle and end; re-check caption timing after any re-edit.
- **Effect:** Out-of-sync SFX lose the binding effect; drifting lips reduce fluency. [M] mechanism (EDT-22, EDT-25).
- **Mistakes:** Re-timing the video without re-timing the captions.

---

## 12. Default edit spec for a 9:16 short

A single master that can be posted to all five platforms. Every number is sourced or tagged. Check
the platform files ([tiktok](../research/tiktok.md), [youtube-shorts](../research/youtube-shorts.md),
[instagram-reels](../research/instagram-reels.md), [facebook-reels](../research/facebook-reels.md),
[snapchat-spotlight](../research/snapchat-spotlight.md)) for length limits and anything platform-specific.

| Setting | Default | Evidence / source |
|---|---|---|
| Canvas | 1080 × 1920 px, 9:16 | [O] widely used; third-party Spotlight specs list 1080×1920; YouTube says it prefers the highest resolution available and re-encodes uploads [V] |
| Capture | 4K vertical (2160 × 3840) when punch-ins are planned | [O] |
| Frame rate | Match capture. 30 fps talking heads; 60 fps gameplay, sport, fast screen motion; 24/25 fps filmic | YouTube lists 24, 25, 30, 48, 50, 60 as common and says to upload at the recorded rate [V]; per-genre choice [O] |
| Codec / container | H.264, MP4, progressive scan, 4:2:0 chroma, SDR Rec.709 | YouTube recommended upload settings [V] (Rec.709 [O]) |
| Video bitrate | ≥ 8 Mbps (24–30 fps) or ≥ 12 Mbps (48–60 fps) at 1080p | YouTube recommendation for 1080p SDR [V] (dated 2026-12; cached page versions differ) |
| Audio format | Stereo, 48 kHz, AAC | [O] (not verified against platform docs this session) |
| Safe core box | x 120–888, y 288–1248; below y 840 keep x ≤ 780 | [H] derived from third-party templates [O] (EDT-21) |
| TikTok ads with anchor / long caption | Keep essentials above about y 900 | [O] third-party anchor template (EDT-18) |
| First content frame | 0.0 s (no black, logo sting or pre-roll) | [O] |
| Caption font | Bold sans-serif, ≥ 66 px (range 66–80 px) on 1080 width | [H] WCAG large-text size (24 CSS px) scaled to a ~390 CSS px phone viewport (EDT-33) |
| Caption lines | 1–2 lines, about 12–20 characters per line, broken at phrase boundaries | [H] width calculation; [M] segmentation research (EDT-30) |
| Caption position | Block within y ≈ 1000–1240 and x 120–780 (centre on x ≈ 450), or centred on x 540 within x 300–780 | [H] from the core box (EDT-21) |
| Caption reading speed | ≤ 17 characters/second default; ≤ 20 cps hard ceiling for adult English | Netflix non-English adult limits 17 cps [V]; English 20 cps via third party [O] (EDT-29) |
| Caption duration | ≥ 5/6 s and ≤ 7 s per caption event (phrase captions) | Netflix general requirements [V] (EDT-29) |
| Caption contrast | ≥ 4.5:1 against the worst background frame; outline 4–8 px or box 60–80% opacity | WCAG 2.2 SC 1.4.3 [V]; treatment values [O] (EDT-32) |
| Hook text | 3–7 words, about 90–120 px, in y 288–700 | [O]; position [H] |
| Integrated loudness | −14 LUFS (acceptable −16 to −13) | [O] — matches the measured YouTube reference; no official target for any short-form platform (EDT-28) |
| True peak | ≤ −1 dBTP | EBU R 128 production limit [V]; AES streaming guidance [O] (EDT-27) |
| Music under speech | Ducked so the voice is clearly on top; roughly 12–18 LU below the voice in short-term loudness | [O]/[H] — check by ear on a phone speaker (EDT-23) |
| Unrelated scene changes | Fewer than about 10 per 30 s unless montage is the point | [M] Lang et al. 1999 via secondary citation (EDT-05) |
| Transitions | Straight cuts; motivated transitions only; generic transitions ≤ about 0.3 s | [O] (EDT-12) |

---

## Sources

All accessed 2026-12-20; all read via search-result summaries (page fetching was blocked in the
research session). Full annotated list: [research/editing.md](../research/editing.md#sources).

- [YouTube recommended upload encoding settings](https://support.google.com/youtube/answer/1722171) — YouTube Help (official), n.d. (via search summary).
- [YouTube video and audio formatting specifications](https://support.google.com/youtube/answer/4603579?hl=en) — YouTube Help (official), n.d. (via search summary).
- [Timed Text Style Guide: General Requirements](https://backlothelp.netflix.com/hc/en-us/articles/215758617) — Netflix (official), n.d. (via search summary).
- [Portuguese Timed Text Style Guide](https://backlothelp.netflix.com/hc/en-us/articles/216787938-Portuguese-Timed-Text-Style-Guide) — Netflix (official), n.d. (via search summary).
- [Subtitle reading speed CPS statistics 2026](https://voxbooster.com/blog/subtitle-reading-speed-characters-per-second-statistics-2026) — Voxbooster (third-party), 2026 (via search summary).
- [Understanding SC 1.4.3 Contrast (Minimum), WCAG 2.2](https://www.w3.org/wai/wcag22/understanding/contrast-minimum.html) — W3C (official), n.d. (via search summary).
- [EBU R 128 (2014)](https://tech.ebu.ch/docs/r/r128-2014.pdf) — EBU (official), 2014 (via search summary).
- [AES TD1008 explained](https://productionadvice.co.uk/td1008/) — Production Advice, n.d. (via search summary).
- [Production Advice: Stats for nerds](https://productionadvice.co.uk/stats-for-nerds/) — n.d. (via search summary).
- [TikTok TopView ad specifications](https://ads.tiktok.com/help/article/tiktok-reservation-topview?lang=en) — TikTok (official), n.d. (via search summary).
- [ManyPixels TikTok ad specs with measured safe zones](https://www.manypixels.co/blog/social-media-design/tiktok-ad-specs) — third-party, 2026 (via search summary).
- [Billo Meta ads safe zones](https://billo.app/blog/meta-ads-safe-zones) — third-party, 2026 (via search summary).
- [Revid YouTube Shorts safe zone](https://www.revid.ai/youtube-shorts-safe-zone) — third-party, n.d. (via search summary).
- [Moda Snapchat Spotlight sizes](https://moda.app/resources/sizes/snapchat-spotlight) — third-party, n.d. (via search summary).
- [Smith (2012) AToCC](https://ualresearchonline.arts.ac.uk/id/eprint/21187/) — *Projections* (via search summary).
- [Lang et al. (2000)](https://scholars.cityu.edu.hk/en/publications/the-effects-of-edits-on-arousal-attention-and-memory-for-televisi/) — *J. Broadcasting & Electronic Media* (via search summary).
- [Niederdeppe et al. (2005)](https://www.uky.edu/~ngrant/CJT780/readings/Day%2010/Niederdeppe2005.pdf) — cites Lang et al. 1999 (via search summary).
- [Cutting et al. (2010)](https://www.psychologicalscience.org/journals/psychological-science/0956797610361679/) — *Psychological Science* (via search summary).
- [Caruso et al. (2016) slow motion and intent](https://www.batten.virginia.edu/slow-motion-increased-perceived-intent) — UVA Batten (via search summary).
- [Moreno & Mayer (2000)](https://tecfa.unige.ch/tecfa/teaching/methodo/Moreno_Mayer00.pdf) — *J. Educational Psychology* (via search summary).
- [Husain et al. (2002)](https://sites.utm.utoronto.ca/sites/sites.utm.utoronto.ca.glenn_website/files/download/Husain.pdf) — *Music Perception* (via search summary).
- [Newman & Schwarz (2018)](https://openresearch-repository.anu.edu.au/items/67350c38-062b-4837-84c9-81419829d59d) — *Science Communication* (via search summary).
- [Pip-and-pop literature (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3393717) — describes Van der Burg et al. 2008 (via search summary).
- [Signalling meta-analysis summary](https://inspire.acu.edu.au/articles/signalling) — ACU (via search summary).
- [Gerber-Morón & Szarkowska (2018)](https://ddd.uab.cat/pub/artpub/2018/238546/joueyemov_a2018v11n3p2.pdf) — *JEMR* (via search summary).

## Open questions / gaps

1. **Almost every retention effect in this catalogue is untested on short-form.** Highest-value
   A/B tests: punch-in frequency (ET-03), word-by-word vs phrase captions (ET-41/42), keyword
   highlight (ET-43), SFX density (ET-53 – ET-55), flash-forward tease (ET-61), unrelated-scene
   count (ET-58). Log them in `experiments/`.
2. **Official safe zones** for TikTok (zip), Meta (Ads Guide) and any YouTube/Snapchat organic
   guidance were not opened; the core box (ET-20) is derived from third-party templates.
3. **Platform loudness**: no official targets found for any short-form platform; −14 LUFS is a
   working default, not a spec. Run the multi-loudness upload test described in
   [research/editing.md](../research/editing.md).
4. **Platform upload specs** other than YouTube (TikTok, Meta, Snapchat frame rates, bitrates,
   audio formats) were not verified this session; the audio format row is [O].
5. **Caption size**: the 66 px minimum is a calculation from WCAG large-text size and an assumed
   ~390 CSS px phone viewport; no legibility study on phone video captions was found.
6. **Many practical values** (punch-in percentages, J-cut lead times, dissolve lengths, riser
   lengths, room-tone duration, ducking amounts) are practitioner defaults ([O]) without a
   retrieved source. Add sourced craft references (editing textbooks, professional editor
   interviews) to upgrade them.
7. **Platform-specific features** (native caption tools, sound libraries and licensing, cover
   frame behaviour, replay counting) belong in the platform files and were not researched here.
