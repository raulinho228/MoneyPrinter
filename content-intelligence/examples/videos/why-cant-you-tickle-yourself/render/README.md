# Rendering the animated version

The animated video (35.8 s, 1080×1920, 30 fps, −14 LUFS) was produced with these scripts. Everything is
generated locally: Kokoro TTS voice (`af_heart`), Pillow-drawn animation, synthesized music and sound
effects — no stock footage or licensed music.

```bash
python -m venv venv && venv/bin/pip install kokoro-onnx soundfile
# model files: https://github.com/thewh1teagle/kokoro-onnx/releases (kokoro-v1.0.onnx, voices-v1.0.bin) -> model/
venv/bin/python make_vo.py model out            # out/vo.wav + out/timeline.json (timing from real VO)
python3 render.py out/timeline.json out/video_noaudio.mp4    # ~1,075 frames
venv/bin/python mix_audio.py out/timeline.json out/vo.wav out/mix.wav
ffmpeg -i out/mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 out/mix_norm.wav
ffmpeg -i out/video_noaudio.mp4 -i out/mix_norm.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k \
       -shortest -movflags +faststart why-cant-you-tickle-yourself.mp4
```

Preview single frames: `python3 render.py out/timeline.json out/f --preview 0 7 26.3`.
The MP4 itself is not committed (the repo ignores `*.mp4`).
