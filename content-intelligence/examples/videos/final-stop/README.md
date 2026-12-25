# The Final Stop (Roblox-style horror series)

A second-person story about waking up on an empty train. Vertical, about one minute per part.

**Style: a cinematic film set in a blocky Roblox-like world, not gameplay.** No game interface (no chat, player list, item bar or button prompts). Black bars, shallow focus, slow camera moves, warm lamp light against cold dark, light haze, film grain, sentence-case subtitles. Characters and sets are original; no Roblox logo, asset or sound is used.

"The Final Stop" is a working title taken from the station announcement in the concept.

## Part 1: The Train

The narration is the author's script, unchanged. Voices: narrator, train announcer, and a whisper for the note. Sound: train ambience, effects and a quiet dark score, all generated in `mix.py`.

Added visually, not in the script:

- A tall dark figure with white eyes stands at the end of the carriage for under half a second, just after "Nobody else is there".
- After the train stops and the lights go out, focus shifts from the player to the same figure outside the window.
- End card: "Would you get off? Part Two: The Station".

## Continuity for later parts

- Player: brown hair, orange hoodie, blue jeans, white shoes. Has the phone (9% battery, no signal) and the note.
- Train: dark red outside with a cream stripe, red patterned seats, green and cream walls, wooden trim, amber destination sign.
- Station: broken "STATION" sign, dim green platform lights, platform on the window side of the player's seat.

## Rebuild

In `part-1/render`: `make_vo.py`, then `mix.py`, a loudnorm pass to `mix_norm.wav`, then `render_all.sh`. The scripts expect `fonts/`, `node_modules/three` and the Kokoro model from the original workspace. MP4 files are git-ignored.
