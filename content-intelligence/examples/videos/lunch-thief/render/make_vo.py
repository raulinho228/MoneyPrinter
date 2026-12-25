"""Narration: phrase synthesis (Kokoro), scream shaping (WORLD), forced-aligned word timings (PocketSphinx)."""
import hashlib, json, os, re, subprocess
import numpy as np, soundfile as sf, pyworld as pw
from kokoro_onnx import Kokoro
from pocketsphinx import Decoder
MD = "/tmp/claude-0/s/422059031020/scratchpad/tts/model"
k = Kokoro(MD + "/kokoro-v1.0.onnx", MD + "/voices-v1.0.bin")
SR = 24000
rng = np.random.default_rng(5); os.makedirs('cache', exist_ok=True)
# voice, speed, f0 multiplier, f0 range expansion, roughness, ffmpeg chain, level (rms dBFS)
T = {
 "quiet":  ("am_fenrir", 1.02, 0.96, 0.9, 0.0,  "highpass=f=70,acompressor=threshold=0.06:ratio=3:attack=5:release=80", -23),
 "normal": ("am_fenrir", 1.13, 1.02, 1.15, 0.0, "highpass=f=80,equalizer=f=2800:t=q:w=1:g=3,acompressor=threshold=0.08:ratio=4:attack=4:release=70", -20),
 "loud":   ("am_fenrir", 1.18, 1.14, 1.35, 0.10, "highpass=f=95,equalizer=f=2800:t=q:w=1:g=5,acompressor=threshold=0.07:ratio=6:attack=3:release=60,volume=4dB,asoftclip=type=tanh", -17.5),
 "scream": ("am_fenrir", 1.16, 1.36, 1.6, 0.32, "highpass=f=130,equalizer=f=1500:t=q:w=1:g=4,equalizer=f=3000:t=q:w=1:g=6,acompressor=threshold=0.05:ratio=8:attack=2:release=50,volume=8dB,asoftclip=type=tanh,aecho=0.8:0.4:24:0.18", -14.5),
 "max":    ("am_fenrir", 0.98, 1.5, 1.7, 0.42, "highpass=f=150,equalizer=f=1500:t=q:w=1:g=5,equalizer=f=3100:t=q:w=1:g=7,acompressor=threshold=0.05:ratio=10:attack=1:release=50,volume=10dB,asoftclip=type=tanh,aecho=0.8:0.5:30|70:0.25|0.12", -13),
 "puck":   ("am_puck", 1.05, 1.0, 1.1, 0.0, "highpass=f=90", -20),
 "kevin":  ("am_michael", 1.14, 1.4, 1.6, 0.30, "highpass=f=130,equalizer=f=1500:t=q:w=1:g=4,equalizer=f=3000:t=q:w=1:g=6,acompressor=threshold=0.05:ratio=8:attack=2:release=50,volume=8dB,asoftclip=type=tanh,aecho=0.8:0.4:24:0.18", -14.5),
}
CURSE = {"fucking": "F*CKING", "fuck": "F*CK", "shit": "SH*T", "shitting": "SH*TTING", "goddamn": "GODD*MN"}

def ff(a, chain, rate_in=SR, rate_out=SR):
    p = subprocess.run(["ffmpeg","-v","error","-f","f32le","-ar",str(rate_in),"-ac","1","-i","-","-af",chain,"-f","f32le","-ar",str(rate_out),"-ac","1","-"], input=a.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype=np.float32).copy()

def synth(text, tier):
    v, sp = T[tier][:2]
    f = "cache/" + hashlib.md5(f"{text}|{v}|{sp}".encode()).hexdigest() + ".npy"
    if os.path.exists(f): a = np.load(f)
    else: a, _ = k.create(text, voice=v, speed=sp, lang="en-us"); np.save(f, a)
    i = np.where(np.abs(a) > 0.012)[0]
    return a[max(0, i[0] - 400): i[-1] + 900].astype(np.float32)

def shape(a, tier):
    _, _, mul, rngx, rough, *_ = T[tier]
    if tier in ("quiet", "puck"): return a
    x = a.astype(np.float64); f0, t = pw.harvest(x, SR, f0_floor=60, f0_ceil=400); f0 = pw.stonemask(x, f0, t, SR)
    s = pw.cheaptrick(x, f0, t, SR); ap = pw.d4c(x, f0, t, SR)
    v = f0 > 0
    if v.sum() > 5:
        m = np.exp(np.mean(np.log(f0[v]))); f0[v] = np.clip(m * (f0[v] / m) ** rngx * mul, 60, 420)
    if rough:  # flatter spectral tilt = pressed voice
        fr = np.linspace(0, SR / 2, s.shape[1]); s = s * (1 + rough * 3 * np.clip((fr - 800) / 2500, 0, 1)) ** 2
        ap = np.clip(ap + rough * 0.25 * (1 - ap), 0, 1)
    y = pw.synthesize(f0, s, ap, SR)[:len(x)]; y = np.pad(y, (0, len(x) - len(y)))
    if rough:  # 40-90 Hz amplitude roughness, the cue listeners hear as a scream
        n = np.arange(len(y)); jit = np.cumsum(rng.normal(0, 0.012, len(y))); jit -= np.linspace(0, jit[-1], len(y))
        y *= 1 - rough * (0.5 + 0.5 * np.sin(2 * np.pi * 68 * n / SR + jit))
    return y.astype(np.float32)

def align(a, words):
    """Word start/end in seconds from forced alignment; None if it fails."""
    d = Decoder(lm=None, samprate=16000, loglevel="FATAL")
    pad = 3200
    x = ff(a, "anull", SR, 16000); x = np.concatenate([np.zeros(pad), x / max(1e-6, np.abs(x).max()) * 0.8, np.zeros(pad)])
    pcm = (x * 32000 + rng.normal(0, 8, len(x))).astype(np.int16).tobytes()
    missing = [w for w in words if d.lookup_word(w) is None]
    if missing: print("   not in dictionary:", missing); return None
    try:
        d.set_align_text(" ".join(words)); d.start_utt(); d.process_raw(pcm, full_utt=True); d.end_utt()
        segs = [(re.sub(r"\(\d+\)", "", s.word), s.start_frame / 100 - 0.2, s.end_frame / 100 + 0.01 - 0.2) for s in d.seg() if not s.word.startswith("<") and not s.word.startswith("[")]
    except Exception as e: print("   align error", e); return None
    return segs if [s[0] for s in segs] == words else None

def level(a, db):
    fr = 480; r = np.array([np.sqrt(np.mean(a[i:i+fr]**2)) for i in range(0, max(1, len(a) - fr), fr)]); r = r[r > 0.01] if (r > 0.01).any() else r
    return a * (10 ** (db / 20) / max(1e-6, np.sqrt(np.mean(r**2))))

t = 0.12; chunks = [np.zeros(int(t * SR), np.float32)]; out = []; fails = 0
for key, text, tier, gap in json.load(open("lines.json")):
    parts, words, lt = [], [], 0.0
    phrases = [p for p in re.split(r"(?<=[.!?])\s+", text) if p.strip()]
    for pi, ph in enumerate(phrases):
        a = synth(ph.replace("^", ""), tier); toks = ph.split()
        plain = [re.sub(r"[^\w']", "", w).lower() for w in toks]
        seg = align(a, plain)
        if seg is None:
            fails += 1; tot = sum(len(p) + 1 for p in plain); acc = 0; seg = []
            for p in plain: d = len(a) / SR * (len(p) + 1) / tot; seg.append((p, acc, acc + d)); acc += d
        for w, p, (_, s, e) in zip(toks, plain, seg):
            words.append({"w": CURSE.get(p, re.sub(r"[^\w']", "", w).upper()), "y": w.startswith("^"), "s": round(t + lt + max(0, s), 3), "e": round(t + lt + e, 3)})
        parts.append(shape(a, tier)); lt += len(a) / SR
        if pi < len(phrases) - 1:
            pz = {"quiet": 0.26, "normal": 0.12, "loud": 0.08, "puck": 0.1}.get(tier, 0.05)
            parts.append(np.zeros(int(pz * SR), np.float32)); lt += int(pz * SR) / SR
    raw = np.concatenate(parts); la = ff(raw, T[tier][5])
    la = np.pad(la, (0, max(0, len(raw) - len(la))))[:len(raw)]; la = level(la, T[tier][6])
    la = np.where(np.abs(la) > 0.8, np.sign(la) * (0.8 + 0.19 * np.tanh((np.abs(la) - 0.8) / 0.19)), la)
    dur = len(la) / SR
    out.append({"key": key, "text": text.replace("^", ""), "int": tier, "start": round(t, 3), "end": round(t + dur, 3), "words": words})
    chunks += [la.astype(np.float32), np.zeros(int(gap * SR), np.float32)]; t += dur + int(gap * SR) / SR
vo = np.concatenate(chunks); sf.write("vo.wav", vo, SR)
hop = SR // 30; dur = round(len(vo) / SR, 3)
env = [float(np.sqrt(np.mean(vo[i*hop:(i+1)*hop]**2))) if len(vo[i*hop:(i+1)*hop]) else 0. for i in range(int(dur * 30) + 3)]
m = np.percentile([e for e in env if e > .01], 92)
json.dump({"duration": dur, "lines": out, "env": [round(min(1, e / m), 3) for e in env]}, open("timeline.json", "w"))
print("total", dur, "| words", sum(len(l["words"]) for l in out), "| phrases without alignment:", fails)
for l in out: print(f"{l['start']:6.2f}-{l['end']:6.2f} {l['key']:8s}", " ".join(f"{w['w']}@{w['s']:.2f}" for w in l["words"]))
