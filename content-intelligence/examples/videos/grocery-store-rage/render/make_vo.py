"""Angry narrator VO: phrase-level synthesis, per-word timings, intensity FX via ffmpeg."""
import json, re, subprocess, sys, os
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
MD = "/tmp/claude-0/s/422059031020/scratchpad/tts/model"
k = Kokoro(MD + "/kokoro-v1.0.onnx", MD + "/voices-v1.0.bin")
SR = 24000
VOICE = sys.argv[1] if len(sys.argv) > 1 else "am_fenrir"
SPEED = {"loud": 1.2, "scream": 1.25, "max": 1.12, "robot": 0.95}
FX = {
 "loud":   "rubberband=pitch=1.06,highpass=f=90,equalizer=f=2800:t=q:w=1:g=5,acompressor=threshold=0.08:ratio=6:attack=3:release=60:makeup=2,volume=5dB,asoftclip=type=tanh",
 "scream": "rubberband=pitch=1.14,highpass=f=120,equalizer=f=3000:t=q:w=1:g=8,acompressor=threshold=0.05:ratio=10:attack=2:release=50:makeup=3,volume=11dB,asoftclip=type=tanh,aecho=0.8:0.5:22:0.25",
 "max":    "rubberband=pitch=1.2,highpass=f=140,equalizer=f=3200:t=q:w=1:g=9,acompressor=threshold=0.04:ratio=12:attack=1:release=50:makeup=3,volume=14dB,asoftclip=type=tanh,aecho=0.8:0.6:28:0.3",
 "robot":  "rubberband=pitch=0.92,highpass=f=350,lowpass=f=3400,acrusher=bits=6:mode=log:aa=1,flanger=delay=2:depth=2:speed=3,volume=2dB",
}
CURSE = {"fucking": "F*CKING", "fuck": "F*CK", "shit": "SH*T", "shitting": "SH*TTING", "asshole": "A**HOLE", "goddamn": "GODD*MN"}

def synth(text, voice, speed):
    a, _ = k.create(text, voice=voice, speed=speed, lang="en-us")
    a = a.astype(np.float32)
    idx = np.where(np.abs(a) > 0.012)[0]
    return a[max(0, idx[0] - 300): idx[-1] + 600] if len(idx) else a

def fx(a, chain):
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", chain,
                        "-f", "f32le", "-ar", str(SR), "-ac", "1", "-"], input=a.tobytes(), capture_output=True, check=True)
    b = np.frombuffer(p.stdout, dtype=np.float32)
    if len(b) < len(a): b = np.pad(b, (0, len(a) - len(b)))
    return b[:len(a)]

lines = json.load(open("lines.json"))
t = 0.25
chunks = [np.zeros(int(0.25 * SR), np.float32)]
out = []
for key, text, inten, gap in lines:
    voice = "af_sky" if inten == "robot" else VOICE
    phrases = [p for p in re.split(r"(?<=[.!?])\s+", text) if p.strip()]
    line_audio, words = [], []
    lt = 0.0
    for ph in phrases:
        clean = ph.replace("^", "")
        a = synth(clean, voice, SPEED[inten])
        toks = ph.split()
        solo = []
        for w in toks:
            ww = re.sub(r"[^\w']", "", w.replace("^", "")) or w
            solo.append(len(synth(ww, voice, SPEED[inten])) / SR)
        dur = len(a) / SR
        scale = dur / sum(solo)
        acc = lt
        for w, s in zip(toks, solo):
            raw = w.replace("^", "")
            base = re.sub(r"[^\w']", "", raw).lower()
            cap = CURSE.get(base, re.sub(r"[^\w'*?!]", "", raw).upper().rstrip("!?") or raw.upper())
            if base in CURSE: cap = CURSE[base]
            words.append({"w": cap, "y": w.startswith("^"), "s": round(t + acc, 3), "e": round(t + acc + s * scale, 3)})
            acc += s * scale
        pause = 0.06 if inten in ("scream", "max") else 0.09
        line_audio += [a, np.zeros(int(pause * SR), np.float32)]
        lt += dur + pause
    la = fx(np.concatenate(line_audio), FX[inten])
    dur = len(la) / SR
    out.append({"key": key, "text": text.replace("^", ""), "int": inten, "start": round(t, 3), "end": round(t + dur, 3), "words": words})
    chunks += [la, np.zeros(int(gap * SR), np.float32)]
    t += dur + gap
vo = np.concatenate(chunks)
vo = vo / max(1e-6, np.abs(vo).max()) * 0.95
sf.write("vo.wav", vo, SR)
json.dump({"duration": round(len(vo) / SR + 0.6, 3), "lines": out}, open("timeline.json", "w"), indent=1)
print("total", round(len(vo) / SR, 2))
for l in out: print(f"{l['start']:6.2f}-{l['end']:6.2f} {l['key']:9s} " + " ".join(w['w'] for w in l['words']))
