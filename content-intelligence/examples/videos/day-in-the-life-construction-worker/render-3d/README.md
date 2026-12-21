# 3D version

Fast-cut 3D style (three.js rendered in headless Chromium), narrator VO (Kokoro am_michael), condensed Title Case captions (Oswald, OFL), ~1-2 s shots. 32.6 s, 1080x1920, 30 fps.

```bash
npm install three@0.170.0   # plus fonts/Oswald.ttf next to scene.html
node capture.js timeline.json video_noaudio.mp4
```
Then mix audio with ../render/mix_audio.py and mux with ffmpeg.
