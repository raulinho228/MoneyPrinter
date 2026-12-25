"""Voice, synthesised train ambience, effects and a quiet dark score (all generated here)."""
import json, numpy as np, soundfile as sf
vo, sr = sf.read("vo.wav"); tl = json.load(open("timeline.json")); L = {l["key"]: l for l in tl["lines"]}
N = int(tl["duration"] * sr); fx = np.zeros(N); rng = np.random.default_rng(4); T = lambda d: np.arange(int(d * sr)) / sr
W = lambda k, i=0: L[k]["words"][i]["s"]; E = lambda k: L[k]["end"]
brake = W("slow", 8) - .05; stop = E("slow") + 1.7; dark = E("slow") + 2.0; black = tl["duration"] - 1.8; ghost = W("look", 6) + .55; pick = E("paper") + .25
def add(s, t, g):
    i = max(0, int(t * sr)); j = min(N, i + len(s)); fx[i:j] += s[:max(0, j - i)] * g
def filt(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / sr); X *= np.clip((f - lo) / (lo * .3 + 1), 0, 1) * np.clip((hi - f) / (hi * .3), 0, 1); y = np.fft.irfft(X, len(x)); return y / (np.abs(y).max() + 1e-9)
nz = lambda d: rng.standard_normal(int(d * sr))
tt = np.arange(N) / sr; spd = np.where(tt < brake, 1, np.clip(1 - (tt - brake) / (stop - brake), 0, 1))
# train bed: rumble + wheel hiss, gone when it stops
fx += (filt(nz(N / sr + .01)[:N], 32, 170) * .30 + filt(nz(N / sr + .01)[:N], 500, 2200) * .035) * (spd ** .7) * np.minimum(1, tt / .4)
def clack(): t = T(.16); return np.sin(2 * np.pi * 78 * t) * np.exp(-t * 34) + .45 * filt(nz(.16), 500, 2600) * np.exp(-t * 60)
ph = np.cumsum(spd) / sr * 1.55; k = np.where(np.diff(np.floor(ph)) > 0)[0] / sr
for a in k: add(clack(), a, .26); add(clack(), a + .15 / max(.25, spd[int(a * sr)]), .2)
def zap(d=.5): t = T(d); g = (np.sin(2 * np.pi * 120 * t) + .7 * np.sign(np.sin(2 * np.pi * 240 * t))) * .5 + .6 * filt(nz(d), 2500, 8000); gate = rng.random(int(d * 22) + 2) > .45; return g * gate[(t * 22).astype(int)]
def boom(d=1.6, f=46): t = T(d); return np.sin(2 * np.pi * (f * t + 4 * (1 - np.exp(-t * 16)))) * np.exp(-t * 3.4) + .3 * filt(nz(d), 50, 700) * np.exp(-t * 18)
def pop(f=620): t = T(.1); return np.sin(2 * np.pi * (f * t + 1100 * t * t)) * np.exp(-t * 34)
def blip(): t = T(.12); return (np.sin(2 * np.pi * 880 * t) * (t < .05) + np.sin(2 * np.pi * 1175 * t) * (t >= .05)) * np.exp(-t * 14)
def err(): t = T(.3); return np.sign(np.sin(2 * np.pi * 196 * t)) * ((t % .15) < .1) * np.exp(-t * 4) * .5
def chime(f, d=1.3): t = T(d); return (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * 2.01 * f * t) + .12 * np.sin(2 * np.pi * 3.9 * f * t)) * np.exp(-t * 3.2)
def rustle(d=.4): t = T(d); return filt(nz(d), 1800, 9000) * (.3 + .7 * np.abs(np.sin(2 * np.pi * 9 * t + 2 * np.sin(23 * t)))) * np.sin(np.pi * t / d)
def beat(): t = T(.5); th = lambda o, a: a * np.sin(2 * np.pi * 50 * (t - o)) * np.exp(-np.clip(t - o, 0, 9) * 20) * (t >= o); return th(0, 1) + th(.17, .7)
def whoosh(d=.35): t = T(d); return filt(nz(d), 250, 3000) * np.sin(np.pi * t / d) ** 2.5
add(boom(2.0, 40), 0, .35); add(whoosh(.5), W("wake", 2), .12); add(whoosh(.5), W("train") - .1, .14)
for t0, d in ((.5, .25), (W("lights", 4) - .05, .8), (W("lights", 14), .7), (ghost - .1, .25), (W("note", 4), .8), (stop - .1, .35)): add(zap(d), t0, .13)
add(boom(1.6, 38), ghost, .6); rs = T(.8); add(filt(nz(.8), 200, 2600) * (rs / .8) ** 3, ghost - .8, .12)
add(rustle(.35), W("phone", 1), .1)
cr = W("crackle", 3); d = L["pa"]["start"] - cr; t = T(d); add(filt(nz(d), 700, 5000) * (rng.random(int(d * 30) + 2)[(t * 30).astype(int)] > .4) * np.minimum(1, (d - t) / .3), cr, .22)
for i, f in enumerate((659, 523, 392)): add(chime(f), L["pa"]["start"] - 1.25 + i * .36, .13)
d = L["pa"]["end"] - L["pa"]["start"] + .3; add(filt(nz(d), 900, 4000), L["pa"]["start"], .025)
add(np.sin(2 * np.pi * 1000 * T(.12)) * .5, L["pa"]["end"] + .25, .05)
add(rustle(), W("paper", 4), .1); add(rustle(.5), pick + .05, .22); add(boom(1.4, 44), W("note", 4) - .03, .5)
t0 = E("note") + .15; 
while t0 < brake - .3: add(beat(), t0, .45); t0 += .72
# brakes: harsh squeal sliding down with the speed, then an air hiss
d = stop - brake; t = T(d); f = 2350 - 700 * (t / d) ** 1.5; p = 2 * np.pi * np.cumsum(f + 25 * np.sin(2 * np.pi * 6.3 * t)) / sr; sq = (np.sin(p) + .6 * np.sin(1.503 * p) + .4 * np.sin(.747 * p)) * (.7 + .3 * filt(nz(d), 5, 40)) + .5 * filt(nz(d), 1500, 6000); add(sq * np.minimum(1, t / .3) * np.minimum(1, (d - t) / .25) * (1 - .5 * t / d), brake, .085)
add(boom(1.0, 55), stop, .4); d = .9; t = T(d); add(filt(nz(d), 1500, 9000) * np.exp(-t * 4), stop + .06, .16)
clunk = lambda: boom(.6, 90); add(clunk(), dark, .45)
add(boom(2.6, 34), dark + .36, .95); d = 1.4; t = T(d); add(sum(np.sin(2 * np.pi * f * t * (1 + .01 * np.sin(31 * t))) for f in (311, 466, 622, 831, 1175)) / 5 * np.minimum(1, t / .015) * np.exp(-t * 2.6), dark + .36, .33)
add(boom(3, 30), black, .5)
for i in range(3): add(beat(), black + .35 + i * .5, .4 - .1 * i)
# score: detuned low strings, a few soft piano notes, a riser into the last reveal
score = np.zeros(N)
def sadd(s, t, g):
    i = max(0, int(t * sr)); j = min(N, i + len(s)); score[i:j] += s[:max(0, j - i)] * g
def strings(f, d, bright=700):
    t = T(d); x = sum(np.sin(2 * np.pi * f * h * (1 + dt) * t + rng.random() * 6 + .25 * np.sin(2 * np.pi * (4.3 + rng.random()) * t)) / h ** 1.35 * np.exp(-(f * h / bright) ** 2 / 2) for h in range(1, 9) for dt in (-.0035, 0, .0029)); return x / 4 * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .6
def piano(f, d=3.6): t = T(d); return sum(np.sin(2 * np.pi * f * h * (1 + .0004 * h * h) * t) * np.exp(-t * (1.1 + .75 * h)) / h ** 1.5 for h in range(1, 7)) * np.minimum(1, t / .006)
hz = lambda n: 440 * 2 ** ((n - 69) / 12); D0 = stop; seg = D0 / 6
for i, ch in enumerate(((38, 45, 53), (38, 46, 53), (36, 43, 51), (38, 45, 50), (34, 41, 50), (33, 40, 49))):
    for n in ch: sadd(strings(hz(n), seg * 1.35, 520 + 60 * i), i * seg - .3, .06 + .008 * i)
for t0, n in ((.1, 62), (E("wake") + .1, 65), (E("dark") + .1, 57), (E("lights") + .05, 69), (E("look") + .7, 56), (E("memory") + .05, 62), (E("pa") + .2, 65), (E("note") + .1, 57), (E("note") + .8, 56)): sadd(piano(hz(n)), t0, .16); sadd(piano(hz(n - 12)), t0, .1)
d = stop - W("slow"); t = T(d); sadd(strings(hz(61), d, 1200) * (t / d) ** 2 + strings(hz(62), d, 1200) * (t / d) ** 2, W("slow"), .1)
d = black - dark - .36; t = T(d); add((strings(hz(73), d, 2600) + strings(hz(74), d, 2600) + strings(hz(80), d, 2600)) * (.4 + .6 * t / d) / np.maximum(.35, np.sin(np.pi * np.clip(t / d, .03, .97)) ** .6), dark + .36, .12)
w = np.zeros(int(1.6 * sr)); w[(rng.random(500) ** 2 * len(w)).astype(int)] = rng.normal(0, 1, 500); w *= np.exp(-np.arange(len(w)) / sr * 3.2); nn = 2 ** int(np.ceil(np.log2(N + len(w)))); wet = np.fft.irfft(np.fft.rfft(score, nn) * np.fft.rfft(w, nn), nn)[:N]; score = score + .10 * wet
fx += score * .8
v = np.zeros(N); v[:min(N, len(vo))] = vo[:N]; env = np.convolve(np.abs(v), np.ones(2400) / 2400, "same"); duck = 1 - .64 * np.clip(env / .1, 0, 1)
out = v + fx * duck * .72; fade = int(.12 * sr); out[-fade:] *= np.linspace(1, .0, fade)
sf.write("mix.wav", (out / np.abs(out).max() * .92).astype(np.float32), sr); print("speech rms / bed rms (dB):", round(20 * np.log10(np.sqrt(np.mean(v[env > .02] ** 2)) / np.sqrt(np.mean((fx * duck * .72)[env > .02] ** 2))), 1), "| dark", round(dark, 2), "ghost", round(ghost, 2), "brake", round(brake, 2), "stop", round(stop, 2))
