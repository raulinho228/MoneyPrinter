"""Dialogue VO: one Kokoro voice per speaker; timeline with per-frame mouth envelope.
Usage: make_dialogue.py MODEL_DIR OUT_DIR DIALOGUE_JSON"""
import json, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
model_dir, out_dir, spec = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3]))
VOICES = {"vet": ("am_onyx", 1.0), "new": ("am_puck", 1.12)}
k = Kokoro(model_dir + "/kokoro-v1.0.onnx", model_dir + "/voices-v1.0.bin")
sr, fps, t = 24000, 30, 0.25
chunks, lines = [np.zeros(int(0.25 * sr), dtype=np.float32)], []
for i, (spk, text, gap, scene, shot, clock) in enumerate(spec):
    voice, speed = VOICES[spk]
    a, sr = k.create(text, voice=voice, speed=speed, lang="en-us")
    a = a.astype(np.float32)
    idx = np.where(np.abs(a) > 0.01)[0]
    a = a[max(0, idx[0] - 600): idx[-1] + 1200]
    hop = sr // fps
    env = [float(np.sqrt(np.mean(a[j:j + hop] ** 2))) for j in range(0, len(a), hop)]
    m = max(env) or 1
    env = [round(min(1.0, e / (0.6 * m)), 3) for e in env]
    lines.append({"key": f"l{i:02d}", "speaker": spk, "text": text, "scene": scene, "shot": shot, "clock": clock,
                  "start": round(t, 3), "end": round(t + len(a) / sr, 3), "env": env})
    chunks += [a, np.zeros(int(gap * sr), dtype=np.float32)]
    t += len(a) / sr + gap
vo = np.concatenate(chunks)
sf.write(out_dir + "/vo.wav", vo, sr)
json.dump({"sr": sr, "duration": round(len(vo) / sr, 3), "lines": lines}, open(out_dir + "/timeline.json", "w"))
print("total", round(len(vo) / sr, 2))
