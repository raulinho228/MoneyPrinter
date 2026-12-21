# Stick-figure dialogue version

Two-character dialogue skit (veteran + new guy), hand-drawn-style backgrounds, typewriter captions (Courier Prime, OFL), fixed title. 46 s, 1080x1920. Voices: Kokoro am_onyx (veteran), am_puck (new guy).

```bash
venv/bin/python make_dialogue.py model out dialogue.json
python3 render_sk.py out/timeline.json FONT_DIR out/video_noaudio.mp4   # FONT_DIR holds CourierPrime-BoldItalic.ttf
venv/bin/python mix_audio.py out/timeline.json out/vo.wav out/mix.wav
```

Call-out at 39-46 s: the veteran asks viewers to comment the next job; ideas used get the commenter named in the next episode.
