# Who keeps stealing my lunch? (3D mystery short)

A 77 s first-person mystery in the low-poly 3D style. The narrator swears in the audio, and the captions star the words out. No music, only voice and sound effects.

## Story and retention devices

| Time | Beat | Why it is there |
|---|---|---|
| 0:00 | "Somebody at my job keeps stealing my lunch!" | Conflict in the first sentence, face already mid-scream on frame 1 |
| 0:03 | "When I found out who it was, I wanted to quit" | Opens the question the video answers at the end |
| 0:07–0:40 | Days 1–4 | Day tag and STOLEN counter show progress; each day repeats with a new escalation |
| 0:40 | Hidden camera | The plan that should settle it |
| 0:51 | Fridge is empty, but the live feed still shows the sandwich | The contradiction, placed about two thirds in |
| 0:55 | "There's two break rooms" | First twist |
| 1:12 | "Whose lunch have I been eating?" | Second twist: the narrator is the thief |
| 1:14 | Kevin repeats the opening line in the opening shot | Loops back into the start |

Fair clues for rewatching: KEVIN is written on every item Dave eats, and Dave's earlier sandwiches are already in the fridge during the morning shots.

These are design choices, not measured results. Nothing here has been tested on an audience.

## Rebuild

Run `make_vo.py` (Kokoro voices, WORLD pitch and roughness shaping, PocketSphinx forced alignment for word timings), `mix.py`, a loudnorm pass to `mix_norm.wav`, then `render_all.sh`. The scripts expect `fonts/`, `node_modules/three` and the Kokoro model from the original workspace. The MP4 is git-ignored.
