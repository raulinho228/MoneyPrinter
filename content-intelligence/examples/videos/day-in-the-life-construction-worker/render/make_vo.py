"""Generate one VO clip per line and a timeline JSON from actual durations."""
import json, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
model_dir, out_dir = sys.argv[1], sys.argv[2]
_LINES_DEFAULT = [
    ("hook",     "Try to tickle yourself. Right now.", 0.25),
    ("nothing",  "Nothing. Scientists built a robot to find out why.", 0.2),
    ("someone",  "When someone else does it, you can't predict the exact touch.", 0.2),
    ("predict",  "But when you move, your brain predicts the feeling before it lands.", 0.2),
    ("muted",    "So it turns that feeling down. Your own touch arrives already muted.", 0.25),
    ("london",   "In London, researchers let people tickle their own palm through a robot.", 0.2),
    ("stroke",   "You move a handle, the robot strokes your palm. Barely tickles.", 0.25),
    ("delay",    "Then they added a tiny delay.", 0.55),
    ("tickles",  "And it started to tickle. The prediction missed, so the touch got through.", 0.3),
    ("surprise", "You can't tickle yourself, because you can't surprise yourself.", 0.25),
    ("friends",  "Your friends, though? Absolutely can.", 0.9),
]
LINES = [tuple(x) for x in json.load(open(sys.argv[3]))] if len(sys.argv) > 3 else _LINES_DEFAULT
k = Kokoro(model_dir + "/kokoro-v1.0.onnx", model_dir + "/voices-v1.0.bin")
sr = 24000
t = 0.3  # tiny lead-in so frame 1 shows the hook image before the first word
timeline, chunks = [], [np.zeros(int(0.3 * sr), dtype=np.float32)]
for key, text, gap in LINES:
    audio, sr = k.create(text, voice=(sys.argv[4] if len(sys.argv) > 4 else "af_heart"), speed=1.12, lang="en-us")
    audio = audio.astype(np.float32)
    # trim leading/trailing near-silence
    idx = np.where(np.abs(audio) > 0.01)[0]
    audio = audio[max(0, idx[0] - 600): idx[-1] + 1200]
    dur = len(audio) / sr
    timeline.append({"key": key, "text": text, "start": round(t, 3), "end": round(t + dur, 3)})
    chunks += [audio, np.zeros(int(gap * sr), dtype=np.float32)]
    t += dur + gap
vo = np.concatenate(chunks)
sf.write(out_dir + "/vo.wav", vo, sr)
json.dump({"sr": sr, "duration": round(len(vo) / sr, 3), "lines": timeline}, open(out_dir + "/timeline.json", "w"), indent=1)
print("total", round(len(vo) / sr, 2), "s")
for l in timeline: print(f"{l['start']:6.2f}-{l['end']:6.2f} {l['key']}")
