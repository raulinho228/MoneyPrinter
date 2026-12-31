"""Part 7: voice, synthesised room ambience, effects and a quiet dark score (all generated here)."""
import json, numpy as np, soundfile as sf
vo, sr = sf.read("vo.wav"); tl = json.load(open("timeline.json")); L = {l["key"]: l for l in tl["lines"]}
N = int(tl["duration"] * sr); fx = np.zeros(N); rng = np.random.default_rng(8); T = lambda d: np.arange(int(d * sr)) / sr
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
tt = np.arange(N) / sr; S0 = lambda k: L[k]["start"] - .06
env = lambda a, b, r=.08: np.clip((tt - a) / r, 0, 1) * np.clip((b - tt) / r, 0, 1)
def step(m=1): t = T(.2); return (np.sin(2 * np.pi * 82 * t) * np.exp(-t * 36) + .55 * filt(nz(.2), 300, 2600) * np.exp(-t * 42) + .25 * filt(nz(.2), 2500, 8000) * np.sin(np.pi * t / .2) ** 2) * m
def tick(f=2400): t = T(.05); return (np.sin(2 * np.pi * f * t) + .6 * filt(nz(.05), 2000, 7000)) * np.exp(-t * 130)
def rattle(): t = T(.09); return (sum(np.sin(2 * np.pi * f * t) for f in (1310, 2170, 3420)) / 3 + .8 * filt(nz(.09), 900, 5000)) * np.exp(-t * 46)
def creak(d, f=330, g=1): # rusty hinge: a wandering tone broken into small slips
    t = T(d); p = 2 * np.pi * np.cumsum(f + .35 * f * np.sin(2 * np.pi * .9 * t / d ** .5) + 28 * np.sin(2 * np.pi * 9 * t)) / sr; return (np.sin(p) + .5 * np.sin(2.02 * p) + .4 * np.sin(3.1 * p)) * (.3 + .7 * (np.sin(2 * np.pi * (24 * t + 3 * np.sin(5 * t))) > -.1)) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .7 * g
def walk(a, b, k, g, z0=0., s=None):
    n0 = int(np.ceil(((a - z0) * k - np.pi / 2) / np.pi))
    while (n0 * np.pi + np.pi / 2) / k + z0 < b: add(step() if s is None else s(), (n0 * np.pi + np.pi / 2) / k + z0, g); n0 += 1
def heavy(): t = T(.45); return np.sin(2 * np.pi * (52 * t + 1.2 * (1 - np.exp(-t * 30)))) * np.exp(-t * 13) + .3 * filt(nz(.45), 120, 900) * np.exp(-t * 26)
noise = lambda lo, hi: filt(nz(N / sr + .01)[:N], lo, hi)
def page(d=.55): t = T(d); return filt(nz(d), 700, 7000) * np.sin(np.pi * t / d) ** 1.6 * (.6 + .4 * np.sin(2 * np.pi * 31 * t))
sting = lambda: (lambda t: sum(np.sin(2 * np.pi * f * t * (1 + .009 * np.sin(30 * t))) for f in (277, 415, 587, 831)) / 4 * np.minimum(1, t / .02) * np.exp(-t * 2.0))(T(1.8))
def clank(f=620): t = T(.5); return sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (9 + 5 * k)) / k for k in (1, 2.76, 5.4)) + .5 * filt(nz(.5), 500, 4000) * np.exp(-t * 50)
def crt(d=.28): t = T(d); return np.sin(2 * np.pi * (1500 * t - 2300 * t * t)) * np.exp(-t * 13) + .8 * filt(nz(d), 1200, 8000) * np.exp(-t * 34)
def horn(d=2.6, k=1.): # a diesel-and-steam chord, slightly out of tune, with breath noise
    t = T(d); a = np.minimum(1, t / .07) * np.minimum(1, (d - t) / .5); bend = 1 - .012 * np.exp(-t * 9) - .02 * np.clip((t - d + .5) / .5, 0, 1); p = np.cumsum(bend) / sr
    x = sum(np.tanh(1.7 * sum(np.sin(2 * np.pi * f * h * p + h) / h for h in range(1, 7))) * g_ for f, g_ in ((185 * k, 1), (220 * k, .8), (277.2 * k, .7), (329.6 * k, .5))) / 3; return (x + .14 * filt(nz(d), 500, 5000)) * a
def echoed(x, ds=((.19, .34), (.43, .22), (.81, .13), (1.3, .07))): y = np.concatenate([x, np.zeros(int(2 * sr))]); z = y.copy(); [z.__setitem__(slice(int(d * sr), None), z[int(d * sr):] + g_ * y[:len(y) - int(d * sr)]) for d, g_ in ds]; return z
def breath(d=1.5, inn=1): t = T(d); c = filt(nz(d), 350, 2100) + .5 * filt(nz(d), 2600, 6500); return c * np.sin(np.pi * np.clip(t / d, 0, 1) ** (.75 if inn else 1.25)) ** 1.6 * (.85 + .15 * np.sin(2 * np.pi * 21 * t))
def clunk(): t = T(.5); return np.sin(2 * np.pi * (70 * t + 2 * (1 - np.exp(-t * 40)))) * np.exp(-t * 14) + .5 * filt(nz(.5), 200, 2500) * np.exp(-t * 30) + .25 * sum(np.sin(2 * np.pi * f * t) for f in (410, 1130)) * np.exp(-t * 18)
def hiss(d=1.): t = T(d); return filt(nz(d), 1500, 9000) * np.minimum(1, t / .03) * np.exp(-t * 2.6)
def orb(f=880, d=1.6): t = T(d); return sum(np.sin(2 * np.pi * f * k * t * (1 + .002 * np.sin(9 * t))) / k for k in (1, 1.5, 2.01)) * np.sin(np.pi * t / d) ** 1.4
def rail(on, lvl=1.): # carriage: rumble and paired wheel clicks
    global fx; ph = np.sin(2 * np.pi * 43 * tt) + .5 * np.sin(2 * np.pi * 61.3 * tt + np.sin(2 * np.pi * .7 * tt)); fx = fx + (ph * .03 + noise(40, 330) * .10 + noise(300, 1500) * .012) * on * lvl
    for x in np.arange(0, N / sr, 1.02):
        k = on[min(N - 1, int(x * sr))] * lvl
        if k > .2: add(clunk(), x, .07 * k); add(clunk(), x + .17, .05 * k)
def beats(a, b, p0=.8, p1=.5, g0=.18, g1=.42):
    x = a
    while x < b: q = (x - a) / (b - a); add(beat(), x, g0 + (g1 - g0) * q); x += p0 + (p1 - p0) * q
# score: detuned low strings, a few soft piano notes, a riser into the last reveal
score = np.zeros(N)
def sadd(s, t, g):
    i = max(0, int(t * sr)); j = min(N, i + len(s)); score[i:j] += s[:max(0, j - i)] * g
def strings(f, d, bright=700):
    t = T(d); x = sum(np.sin(2 * np.pi * f * h * (1 + dt) * t + rng.random() * 6 + .25 * np.sin(2 * np.pi * (4.3 + rng.random()) * t)) / h ** 1.35 * np.exp(-(f * h / bright) ** 2 / 2) for h in range(1, 9) for dt in (-.0035, 0, .0029)); return x / 4 * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .6
def piano(f, d=3.6): t = T(d); return sum(np.sin(2 * np.pi * f * h * (1 + .0004 * h * h) * t) * np.exp(-t * (1.1 + .75 * h)) / h ** 1.5 for h in range(1, 7)) * np.minimum(1, t / .006)
hz = lambda n: 440 * 2 ** ((n - 69) / 12)
def rise(a, b, ns, g): d = b - a; t = T(d); sadd(sum(strings(hz(n), d, 1300) for n in ns) * (t / d) ** 2, a, g)
def keysP(l):
    for t0, n in l: sadd(piano(hz(n)), t0, .16); sadd(piano(hz(n - 12)), t0, .1)
def pad(a, b, chords, g=.06, br=520):
    s_ = (b - a) / len(chords)
    for i, ch in enumerate(chords):
        for n in ch: sadd(strings(hz(n), s_ * 1.35, br + 30 * i), a + i * s_ - .2, g)
def squeal(d): t = T(d); return sum(np.sin(2 * np.pi * (f - 320 * t) * t) for f in (1900, 2340, 2790)) / 3 * np.sin(np.pi * t / d) ** 1.3
def bigdoor(d=1.4): t = T(d); return filt(nz(d), 80, 900) * np.minimum(1, t / .2) * np.minimum(1, (d - t) / .15) + .3 * filt(nz(d), 1500, 6000) * np.exp(-t * 4)
def lever(): return np.concatenate([.5 * rattle(), np.zeros(int(.12 * sr)), clank(340) * .8 + clunk()])
def shatter(d=1.6): t = T(d); x = filt(nz(d), 1500, 9000) * np.exp(-t * 4) * .5; [x.__setitem__(slice(int(o * sr), int(o * sr) + int(.05 * sr)), x[int(o * sr):int(o * sr) + int(.05 * sr)] + .5 * tick(700 + 2200 * rng.random())) for o in rng.random(46) ** 1.5 * (d - .1)]; return x
def train_by(d, up=1): t = T(d); e = (t / d) ** 2.2 if up else np.exp(-t / d * 3.2) * np.minimum(1, t / .3); return (filt(nz(d), 40, 500) + .35 * filt(nz(d), 500, 3000)) * e
def crackle(d=.8): t = T(d); return filt(nz(d), 900, 7000) * (np.repeat(rng.random(int(d * 60) + 1), int(sr / 60) + 1)[:len(t)] > .62) * .8 + .2 * np.sin(2 * np.pi * 400 * t)
machine = lambda on, g=1.: (np.sin(2 * np.pi * 50 * tt) * .03 + np.sin(2 * np.pi * 100 * tt + np.sin(2 * np.pi * 1.7 * tt)) * .02 + noise(100, 700) * .02) * on * g
cave = lambda on: (noise(40, 200) * .06 + noise(250, 900) * .014) * on

side, black = W("slow", 3) - .1, E("dec") + 2.2; door = W("open", 2) - .1; app = W("con", 2) - .05; up = W("first", 5) - .1; stop = E("pa") + .2
QUIET = (("con", .85), ("q", .6), ("first", .8), ("opt", .85))
tr = env(-1, stop, .4) * (1 - .55 * np.clip((tt - side) / (stop - side), 0, 1)); fx += (np.sin(2 * np.pi * 43 * tt) * .03 + noise(40, 330) * .10) * tr
x, p = .15, .8
while x < stop - .1: add(clunk(), x, .07); add(clunk(), x + .17 * p, .05); x += p; p = .8 + 1.9 * max(0, (x - side) / (stop - side)) ** 1.4
add(squeal(stop - side), side, .035); add(clunk(), stop - .05, .8); add(hiss(1.3), stop, .16); add(rustle(.4), 1.9, .06)
sp = W("spk", 2) - .05; add(crackle(.9), sp, .16); add(zap(.3), sp, .1); [add(chime(f, 1.6), S0("pa") - .42 + i * .2, .10) for i, f in enumerate((659, 523))]; fx += noise(1200, 6000) * .008 * env(sp, E("pa") + .2)
add(bigdoor(1.5), door, .2); add(hiss(1.1), door, .15); add(clunk(), door + 1.45, .6); hall = env(door + .3, black, 1.2); fx += cave(hall); near = np.clip((tt - S0("mach")) / 9, 0, 1) * .5 + .7 * np.clip((tt - S0("app")) / 3, 0, 1); fx += machine(hall * near * (1 - .75 * env(app, end_q := E("q") + .4, .3)))
st = lambda: echoed(step(), ((.21, .3), (.47, .18), (.9, .1)))
walk(S0("out"), S0("out") + 2.3, 5.6, .3, s=st); add(boom(3.4, 34), W("out", 6) - .05, 1.0); add(boom(2.6, 30), W("clk", 2), .8)
[add(echoed(tick(1500 - 60 * i)), W("clk", 2) - .1 + .33 * i, .16) for i in range(5)]; add(echoed(tick(700)), W("clk", 2) + 1.62, .5)
walk(S0("mach"), E("mach"), 5.4, .28, s=st); add(boom(3, 32), W("mach", 7), .7); la, lb = W("real", 6) - .05, S0("con"); add(whoosh(.5), la - .35, .3); fx += machine(env(la, lb, .06), 1.1); [add(orb([523, 622, 784, 466][i % 4], 1.1), x, .03) for i, x in enumerate(np.arange(la, lb - .3, .3))]; add(boom(2, 40), la, .6)
add(zap(.25), app - .14, .3); add(boom(3.2, 30), app, 1.3); add(sting(), app + .02, .28); beats(app + .7, S0("first"), .9, .7, .22, .36); add(echoed(heavy()), W("con", 6), .5); add(creak(.6, 300), up, .02); add(boom(2.4, 34), up + .45, .8)
add(boom(3.6, 27), S0("q") + .05, .9); add(boom(3, 30), E("q") + .1, 1.0); add(sting(), E("q") + .35, .16); beats(E("q") + .5, S0("app"), .55, .5, .3, .4)
walk(S0("app"), W("app", 6) - .1, 5.8, .28, s=st); [(add(clunk(), W("opt", j) - .08, .5), add(orb(f, 1.3), W("opt", j) - .05, .07)) for j, f in ((0, 330), (5, 440), (9, 587))]
beats(S0("dec"), black - .1, .85, .42, .25, .55); [add(tick(1500), x, .25) for x in np.arange(E("dec") + .1, black - .1, .5)]; add(boom(3.4, 28), black, 1.3); add(lever(), black + .22, .5)
score = np.zeros(N); pad(0, black, ((38, 45, 50), (37, 44, 52), (38, 45, 53), (36, 43, 51), (34, 41, 50, 58), (33, 40, 49), (32, 39, 49), (31, 38, 46), (30, 37, 48), (29, 36, 47)), .06)
for f0 in (62, 65, 69, 74): sadd(strings(hz(f0), 5.4, 1500), W("out", 5), .05)
score *= 1 - .85 * env(app - .15, app + .02, .05) - .6 * env(S0("q"), E("q") + .1, .2) - .95 * env(black - .05, 999, .1)
keysP(((E("slow") + .05, 62), (E("open") + .1, 57), (E("clk") + .05, 65), (E("mach") + .05, 69), (E("real") + .1, 61), (E("con") + .1, 56), (E("app") + .03, 63), (E("opt") + .05, 60), (E("dec") + .1, 61)))
rise(S0("open"), W("out", 6), (57, 62, 69), .12); rise(la, app - .15, (61, 62, 68), .13); rise(up - .6, S0("q"), (58, 59, 65), .1); rise(S0("app"), S0("opt"), (50, 57, 62), .08); rise(E("dec") - .3, black, (62, 63, 69), .17)
w = np.zeros(int(1.6 * sr)); w[(rng.random(500) ** 2 * len(w)).astype(int)] = rng.normal(0, 1, 500); w *= np.exp(-np.arange(len(w)) / sr * 3.2); nn = 2 ** int(np.ceil(np.log2(N + len(w)))); wet = np.fft.irfft(np.fft.rfft(score, nn) * np.fft.rfft(w, nn), nn)[:N]; score = score + .10 * wet
fx += score * .8
v = np.zeros(N); v[:min(N, len(vo))] = vo[:N]; env2 = np.convolve(np.abs(v), np.ones(2400) / 2400, "same"); duck = 1 - .64 * np.clip(env2 / .1, 0, 1)
for k_, g_ in QUIET: duck *= 1 - (1 - g_) * env(L[k_]["start"] - .1, L[k_]["end"] + .05, .15)
out = v + fx * duck * .6; fade = int(.12 * sr); out[-fade:] *= np.linspace(1, .0, fade)
sf.write("mix.wav", (out / np.abs(out).max() * .92).astype(np.float32), sr); print("speech/bed dB", round(20 * np.log10(np.sqrt(np.mean(v[env2 > .02] ** 2)) / np.sqrt(np.mean((fx * duck * .6)[env2 > .02] ** 2))), 1), "black", round(black,2))
vb = filt(v, 300, 4000) ; bb = fx * duck * .6
def band(x): X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / sr); X[(f < 300) | (f > 4000)] = 0; return np.fft.irfft(X, len(x))
vb, bb = band(v), band(bb)
for k_ in L:
    a, z = int(L[k_]["start"] * sr), int(L[k_]["end"] * sr); print(k_, round(20 * np.log10(np.sqrt(np.mean(vb[a:z] ** 2)) / np.sqrt(np.mean(bb[a:z] ** 2))), 1), end="; ")
