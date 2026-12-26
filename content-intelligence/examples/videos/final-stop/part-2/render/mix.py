"""Part 2: voice, synthesised station ambience, effects and a quiet dark score (all generated here)."""
import json, numpy as np, soundfile as sf
vo, sr = sf.read("vo.wav"); tl = json.load(open("timeline.json")); L = {l["key"]: l for l in tl["lines"]}
N = int(tl["duration"] * sr); fx = np.zeros(N); rng = np.random.default_rng(4); T = lambda d: np.arange(int(d * sr)) / sr
W = lambda k, i=0: L[k]["words"][i]["s"]; E = lambda k: L[k]["end"]
def add(s, t, g):
    i = max(0, int(t * sr)); j = min(N, i + len(s)); fx[i:j] += s[:max(0, j - i)] * g
def filt(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / sr); X *= np.clip((f - lo) / (lo * .3 + 1), 0, 1) * np.clip((hi - f) / (hi * .3), 0, 1); y = np.fft.irfft(X, len(x)); return y / (np.abs(y).max() + 1e-9)
nz = lambda d: rng.standard_normal(int(d * sr))
def zap(d=.5): t = T(d); g = (np.sin(2 * np.pi * 120 * t) + .7 * np.sign(np.sin(2 * np.pi * 240 * t))) * .5 + .6 * filt(nz(d), 2500, 8000); gate = rng.random(int(d * 22) + 2) > .45; return g * gate[(t * 22).astype(int)]
def boom(d=1.6, f=46): t = T(d); return np.sin(2 * np.pi * (f * t + 4 * (1 - np.exp(-t * 16)))) * np.exp(-t * 3.4) + .3 * filt(nz(d), 50, 700) * np.exp(-t * 18)
def chime(f, d=1.3): t = T(d); return (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * 2.01 * f * t) + .12 * np.sin(2 * np.pi * 3.9 * f * t)) * np.exp(-t * 3.2)
def rustle(d=.4): t = T(d); return filt(nz(d), 1800, 9000) * (.3 + .7 * np.abs(np.sin(2 * np.pi * 9 * t + 2 * np.sin(23 * t)))) * np.sin(np.pi * t / d)
def beat(): t = T(.5); th = lambda o, a: a * np.sin(2 * np.pi * 50 * (t - o)) * np.exp(-np.clip(t - o, 0, 9) * 20) * (t >= o); return th(0, 1) + th(.17, .7)
def whoosh(d=.35): t = T(d); return filt(nz(d), 250, 3000) * np.sin(np.pi * t / d) ** 2.5
e = E("end"); stop = W("stop", 5) + .9; o = [e + .75, e + 1.35, e + 1.95]; black = e + 2.7; tt = np.arange(N) / sr
env = lambda a, b, r=.08: np.clip((tt - a) / r, 0, 1) * np.clip((b - tt) / r, 0, 1)
room0 = W("inside", 1); out0 = L["pa2"]["start"] - .06; insd = env(room0, W("end") - .06) # inside the control room
# station air: low wind that breathes, a thin draught, quieter indoors
base = filt(nz(N / sr + .01)[:N], 40, 260); air = filt(nz(N / sr + .01)[:N], 300, 1400); br = .6 + .4 * np.sin(2 * np.pi * .13 * tt + 1) * np.sin(2 * np.pi * .057 * tt)
fx += (base * .13 + air * .032 * br) * (1 - .55 * insd) * np.minimum(1, tt / .5)
# arriving train: rumble, brake squeal, air
v0 = np.clip(1 - tt / stop, 0, 1); fx += filt(nz(N / sr + .01)[:N], 32, 180) * .34 * v0 ** .6 * np.minimum(1, tt / .15)
d = stop; t = T(d); f = 1750 - 560 * (t / d) ** 1.4; p = 2 * np.pi * np.cumsum(f + 20 * np.sin(2 * np.pi * 6 * t)) / sr; sq = np.sin(p) + .5 * np.sin(1.503 * p) + .4 * np.sin(.747 * p) + .5 * filt(nz(d), 1500, 6000)[:len(t)]; add(sq * np.minimum(1, t / .5) * np.minimum(1, (d - t) / .3), 0, .04)
add(boom(1.0, 55), stop, .4); t = T(1.0); hiss = filt(nz(1.0), 1500, 9000) * np.exp(-t * 4); add(hiss, stop + .05, .15)
dr = W("doors", 2) - .05; add(hiss, dr - .05, .16); t = T(.75); add(filt(nz(.75), 80, 600) * np.sin(np.pi * t / .75), dr, .2); add(boom(.5, 95), dr + .74, .4)
def step(m=1): t = T(.2); return (np.sin(2 * np.pi * 82 * t) * np.exp(-t * 36) + .55 * filt(nz(.2), 300, 2600) * np.exp(-t * 42) + .25 * filt(nz(.2), 2500, 8000) * np.sin(np.pi * t / .2) ** 2) * m
def walk(a, b, k, g): # foot lands each half cycle of the stride phase
    n0 = int(np.ceil((a * k - np.pi / 2) / np.pi))
    while (n0 * np.pi + np.pi / 2) / k < b: add(step(), (n0 * np.pi + np.pi / 2) / k, g); n0 += 1
def pach(a, b, seq=(659, 523, 392)):
    for i, f in enumerate(seq): add(chime(f), a - .98 + i * .3, .13)
    add(filt(nz(b - a + .3), 900, 4000), a, .025); add(np.sin(2 * np.pi * 1000 * T(.1)) * .5, b + .2, .04)
pach(L["pa"]["start"], E("pa")); add(step(1.3), W("pa", 5) + .62, .6); add(rustle(.5), W("pa", 5) + .66, .08)
walk(L["step"]["start"], W("step", 3), 7.2, .42); walk(W("step", 3), L["step"]["end"] + .2, 5.76, .3)
def tick(f=2400): t = T(.05); return (np.sin(2 * np.pi * f * t) + .6 * filt(nz(.05), 2000, 7000)) * np.exp(-t * 130)
a = L["clocks"]["start"]; i = 0
while a < L["room"]["start"] - .1: add(tick(2400 if i % 2 else 1900), a, .2); a += .5; i += 1
add(boom(1.5, 44), W("clocks", 7) - .25, .55); t = T(.12); add(filt(nz(.12), 600, 5000) * np.exp(-t * 60), W("clocks", 7) - .25, .3)
for a in (12.4, 20.9, 25.9, 36.6): t = T(.5); add(np.sin(2 * np.pi * (900 * t + 500 * t * t)) * np.exp(-t * 16), a, .05) # drips
add(whoosh(.5), W("room", 6) - .2, .1)
def rattle(): t = T(.09); return (sum(np.sin(2 * np.pi * f * t) for f in (1310, 2170, 3420)) / 3 + .8 * filt(nz(.09), 900, 5000)) * np.exp(-t * 46)
a = L["key"]["start"] + .28
while a < W("key", 4) - .1: add(rattle(), a, .22 + .08 * rng.random()); a += .115 + .05 * rng.random()
walk(W("key", 4), W("key", 10), 8.28, .4)
def jingle(): t = T(.7); return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * (7 + i)) * (t > i * .05) for i, f in enumerate((3120, 4210, 5230, 2790))) / 4
add(jingle(), W("key", 12) + .25, .22); add(rustle(.4), W("key", 10), .06)
a = L["inside"]["start"] - .06; add(rattle(), a - .1, .4); add(boom(.3, 130), a - .06, .3); d = .9; t = T(d); p = 2 * np.pi * np.cumsum(330 + 130 * np.sin(2 * np.pi * 1.1 * t) + 30 * np.sin(2 * np.pi * 9 * t)) / sr; add((np.sin(p) + .5 * np.sin(2.02 * p) + .4 * np.sin(3.1 * p)) * (.4 + .6 * (np.sin(2 * np.pi * 27 * t) > -.2)) * np.sin(np.pi * t / d), a + .02, .035); walk(a + .5, a + 1.3, 7.2, .3)
on = W("inside", 9); add(tick(700), on - .1, .7); add(boom(.8, 70), on, .4); t = T(.7); add(np.sin(2 * np.pi * (300 * t + 5200 * t * t * np.exp(-t * 2))) * np.exp(-t * 6) + .5 * filt(nz(.7), 2000, 9000) * np.exp(-t * 7), on, .07)
tv = env(on + .1, out0); fx += (filt(nz(N / sr + .01)[:N], 1500, 7000) * .016 + np.sin(2 * np.pi * 60 * tt) * .012 + np.sin(2 * np.pi * 120 * tt) * .008) * tv
yo = W("you", 1) - .12; walk(W("normal", 8), yo - .6, 10, .08); add(boom(2.2, 38), yo, .95); t = T(1.6); sting = sum(np.sin(2 * np.pi * f * t * (1 + .008 * np.sin(29 * t))) for f in (277, 415, 587, 831)) / 4 * np.minimum(1, t / .02) * np.exp(-t * 2.2); add(sting, yo, .2)
for i in range(3): add(beat(), E("you") + .15 + i * .62, .42)
add(boom(1.2, 48), W("dated", 4) - .05, .35)
a = L["rewind"]["start"]; b = W("rewind", 5) - .05; d = b - a; t = T(d); add(tick(700), a - .02, .6); p = 2 * np.pi * np.cumsum(900 + 700 * (t / d) + 260 * np.sin(2 * np.pi * 13 * t)) / sr; add((np.sin(p) * (.5 + .5 * np.sin(2 * np.pi * 21 * t)) + .8 * filt(nz(d), 900, 6000)) * np.minimum(1, t / .1) * np.minimum(1, (d - t) / .06), a, .05); add(tick(600), b, .7)
add(boom(1.8, 40), W("rewind", 14) - .03, .6)
a = W("sudden", 3); d = L["pa2"]["start"] - a - 1.0; t = T(max(.3, d)); add(filt(nz(max(.3, d)), 700, 5000) * (rng.random(60)[(t * 30).astype(int)] > .4), a, .2); add(zap(.45), a, .1); t = T(.5); add(np.sin(2 * np.pi * (1500 * t + 200 * t * t)) * np.sin(np.pi * t / .5), a + .1, .05)
pach(L["pa2"]["start"], E("pa2"), (622, 494, 370))
add(whoosh(.7), W("turn", 1), .2); add(step(), W("turn", 1) + .25, .4); add(step(), W("turn", 2) + .1, .4)
a = E("turn") + .1
while a < W("end", 7) - .2: add(beat(), a, .45); a += .66
add(boom(2.4, 36), W("end", 7) - .06, .8)
for i, a in enumerate(o): add(boom(1.0, 88), a, .55 + .1 * i); add(tick(500), a, .8); add(boom(1.8, 34 - i), a + .02, .5 + .2 * i)
a = o[2]; d = black - a; t = T(d); add(sum(np.sin(2 * np.pi * f * t * (1 + .01 * np.sin(31 * t))) for f in (311, 466, 622, 831, 1175)) / 5 * np.minimum(1, t / .02) * (.5 + .5 * t / d), a, .33)
add(boom(3, 30), black, .6)
for i in range(3): add(beat(), black + .35 + i * .5, .4 - .1 * i)
# score: detuned low strings, a few soft piano notes, a riser into the last reveal
score = np.zeros(N)
def sadd(s, t, g):
    i = max(0, int(t * sr)); j = min(N, i + len(s)); score[i:j] += s[:max(0, j - i)] * g
def strings(f, d, bright=700):
    t = T(d); x = sum(np.sin(2 * np.pi * f * h * (1 + dt) * t + rng.random() * 6 + .25 * np.sin(2 * np.pi * (4.3 + rng.random()) * t)) / h ** 1.35 * np.exp(-(f * h / bright) ** 2 / 2) for h in range(1, 9) for dt in (-.0035, 0, .0029)); return x / 4 * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .6
def piano(f, d=3.6): t = T(d); return sum(np.sin(2 * np.pi * f * h * (1 + .0004 * h * h) * t) * np.exp(-t * (1.1 + .75 * h)) / h ** 1.5 for h in range(1, 7)) * np.minimum(1, t / .006)
hz = lambda n: 440 * 2 ** ((n - 69) / 12); seg = o[0] / 9
for i, ch in enumerate(((38, 45, 53), (38, 46, 53), (36, 43, 51), (34, 41, 50), (38, 45, 50), (37, 44, 52), (34, 41, 49), (33, 40, 49), (32, 39, 49))):
    for n in ch: sadd(strings(hz(n), seg * 1.35, 500 + 50 * i), i * seg - .3, .055 + .007 * i)
for t0, n in ((E("stop") + .05, 62), (E("pa") + .1, 65), (W("step", 3), 57), (E("clocks") + .1, 69), (W("room", 6), 62), (E("key") + .3, 65), (E("inside") + .05, 57), (E("normal") + .1, 56), (E("dated") + .05, 63), (E("rewind") + .1, 56), (E("turn") + .1, 61)): sadd(piano(hz(n)), t0, .16); sadd(piano(hz(n - 12)), t0, .1)
def rise(a, b, ns, g): d = b - a; t = T(d); sadd(sum(strings(hz(n), d, 1300) for n in ns) * (t / d) ** 2, a, g)
rise(W("normal", 5), yo, (61, 62), .13); rise(W("rewind", 8), W("rewind", 14), (60, 61), .1); rise(L["turn"]["start"], o[2], (61, 62, 68), .12)
w = np.zeros(int(1.6 * sr)); w[(rng.random(500) ** 2 * len(w)).astype(int)] = rng.normal(0, 1, 500); w *= np.exp(-np.arange(len(w)) / sr * 3.2); nn = 2 ** int(np.ceil(np.log2(N + len(w)))); wet = np.fft.irfft(np.fft.rfft(score, nn) * np.fft.rfft(w, nn), nn)[:N]; score = score + .10 * wet
fx += score * .8
v = np.zeros(N); v[:min(N, len(vo))] = vo[:N]; env2 = np.convolve(np.abs(v), np.ones(2400) / 2400, "same"); duck = 1 - .64 * np.clip(env2 / .1, 0, 1)
out = v + fx * duck * .72; fade = int(.12 * sr); out[-fade:] *= np.linspace(1, .0, fade)
sf.write("mix.wav", (out / np.abs(out).max() * .92).astype(np.float32), sr); print("speech/bed dB", round(20 * np.log10(np.sqrt(np.mean(v[env2 > .02] ** 2)) / np.sqrt(np.mean((fx * duck * .72)[env2 > .02] ** 2))), 1), "blackouts", [round(x, 2) for x in o], round(black, 2))
