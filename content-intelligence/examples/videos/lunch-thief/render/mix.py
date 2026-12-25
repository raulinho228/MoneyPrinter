"""Voice + synthesised sound effects. No music."""
import json, numpy as np, soundfile as sf
vo, sr = sf.read("vo.wav"); tl = json.load(open("timeline.json")); L = {l["key"]: l for l in tl["lines"]}
N = int((tl["duration"] + 0.05) * sr); fx = np.zeros(N); rng = np.random.default_rng(9)
T = lambda d: np.arange(int(d * sr)) / sr
def add(s, t, g):
    i = max(0, int(t * sr)); j = min(N, i + len(s)); fx[i:j] += s[:j - i] * g
def filt(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / sr); X *= np.clip((f - lo) / (lo * .3 + 1), 0, 1) * np.clip((hi - f) / (hi * .3), 0, 1); y = np.fft.irfft(X, len(x)); return y / (np.abs(y).max() + 1e-9)
nz = lambda d: rng.standard_normal(int(d * sr))
def whoosh(d=.32): t = T(d); return filt(nz(d), 300, 3800) * np.sin(np.pi * t / d) ** 2.5
def boom(d=.9, f=52): t = T(d); return np.sin(2 * np.pi * (f * t + 14 * (1 - np.exp(-t * 18)) / 3)) * np.exp(-t * 5.5) + .35 * filt(nz(d), 60, 900) * np.exp(-t * 30)
def pop(f=520): t = T(.09); return np.sin(2 * np.pi * (f * t + 900 * t * t)) * np.exp(-t * 38)
def fridge(): t = T(.5); return .8 * filt(nz(.5), 200, 1800) * np.exp(-t * 22) + .4 * np.sin(2 * np.pi * 95 * t) * np.exp(-t * 14) + .25 * filt(nz(.5), 900, 5000) * np.exp(-((t - .12) / .06) ** 2)
def beat(): t = T(.5); th = lambda o, a: a * np.sin(2 * np.pi * 50 * (t - o)) * np.exp(-np.clip(t - o, 0, 9) * 20) * (t >= o); return th(0, 1) + th(.17, .7)
def tick(f=2300): t = T(.03); return np.sin(2 * np.pi * f * t) * np.exp(-t * 190)
def step(): t = T(.09); return np.sin(2 * np.pi * 85 * t) * np.exp(-t * 45) + .4 * filt(nz(.09), 700, 3500) * np.exp(-t * 70)
def crunch(): d = .13; t = T(d); return filt(nz(d) * (rng.random(int(d * sr)) > .8), 900, 6500) * np.exp(-t * 20)
def bell(f): t = T(.5); return (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 9)) * np.exp(-t * 8)
def rise(d): t = T(d); return filt(nz(d), 150, 2500) * (t / d) ** 3
W = lambda k, i: L[k]["words"][i]["s"]
for k in ("mon", "tue", "wed", "thu", "fri"): add(whoosh(), L[k]["start"] - .16, .16)
for k, i in (("gone1", 2), ("gone2", 0), ("gone3", 7), ("empty", 2)): add(boom(), W(k, i) - .02, .42 if k != "empty" else .6)
add(boom(), W("thu", 1), .25)
for t in (W("mon", 9) - .2, W("noon", 1) + .42, W("run", 7) + .4, L["promise"]["start"]): add(fridge(), t, .3)
for i in range(6): add(pop(380 + 60 * i), W("mon", 0) + .42 + i * .3 + .1, .2)     # sandwich layers landing
add(pop(700), W("tue", 6), .25); add(pop(300), W("wed", 4) + .12, .3)
for k in ("sus1", "sus2", "sus3"): add(boom(.5, 70), L[k]["start"] - .02, .25); add(whoosh(.2), L[k]["start"] - .12, .12)
t = L["sus2"]["start"]                                                                   # Greg's chewing
while t < L["sus2"]["end"]: add(crunch(), t, .16 + .05 * rng.random()); t += .299
t = L["watch"]["start"]; i = 0
while t < L["watch"]["end"]: add(tick(2300 if i % 2 else 1900), t, .16); t += .25; i += 1
t = L["run"]["start"]
while t < W("run", 7): add(step(), t, .34); t += .185
add(rise(W("empty", 2) - W("run", 7)), W("run", 7), .14)
t = L["phone"]["start"] - .3; gap = .78                                                    # heartbeat up to the reveal
while t < L["five"]["start"] - .25:
    if not (L["newguy"]["start"] - .1 < t < L["newguy"]["end"]): add(beat(), t, .5)
    t += gap
d0 = L["phone"]["start"] - .3; d = L["newguy"]["start"] - d0 - .05; tt = T(d); add((np.sin(2 * np.pi * 55 * tt) + .6 * np.sin(2 * np.pi * 58.3 * tt)) * np.minimum(1, tt / .6) * np.minimum(1, (d - tt) / .05), d0, .06)
add(boom(1.2, 44), L["two"]["start"] - .03, .4)
for a in np.arange(L["hall"]["start"], W("hall", 5) - .2, .52): add(step(), a, .2)
d1 = W("hall", 5); d = L["five"]["start"] - d1; add(rise(d), d1, .2); add(fridge(), L["five"]["start"] - .02, .4)
for i in range(3): add(boom(1.0, 48 + 4 * i), W("five", i), .5)
for i in range(6): add(bell([523, 587, 659, 784, 880, 1047][i]), W("five", 2) + i * .11, .1)
add(boom(1.3, 40), W("wait", 6) - .02, .35); add(boom(1.0, 46), W("wait", 11) - .22, .4)
add(fridge(), L["kevin"]["start"] - .25, .3); add(pop(600), W("kevin", 8) + .28, .2)
v = np.zeros(N); v[:len(vo)] = vo[:N]
env = np.convolve(np.abs(v), np.ones(1200) / 1200, "same"); duck = 1 - .35 * np.clip(env / .12, 0, 1)
out = v + fx * duck * .75 + filt(nz(N / sr), 80, 500)[:N] * .0025
sf.write("mix.wav", (out / np.abs(out).max() * .92).astype(np.float32), sr); print("mix", round(N / sr, 2), "s")
