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
items, eyes, tally = W("exact", 10) - .1, W("up", 2) - .05, W("expl", 9) - .1; stop, take, blank = W("every", 4), W("every", 5) + .1, W("every", 8) - .1; wipe = W("q2", 5) + .05; fl = W("flash", 2) - .02; back = E("first") + .35; black = back + 2.75
QUIET = (("its", .62), ("tell", .85), ("mem", .8), ("every", .8), ("name", .7), ("first", .8), ("flash", .75))
lab_ = env(S0("lab"), S0("ord"), .06) + env(S0("exp"), back, .06); inT = 1 - lab_ - env(black, 999, .1); mem = env(S0("mem") - .04, S0("every"), .2)
rail(inT * (1 - .85 * env(stop, S0("why"), .2)) * (1 - .4 * mem) * (1 - .5 * env(S0("sil"), S0("rem"), .4)), .9); fx += noise(40, 240) * .05
# somebody breathing at the far end, slow and even, until they speak
x = .25; k = 0
while x < S0("up"): add(breath(1.35 if k % 2 == 0 else 1.6, k % 2 == 0), x, .10 + .10 * min(1, x / 6)); x += 1.55 if k % 2 == 0 else 2.0; k += 1
add(boom(2, 38), W("breath", 10), .5); tu = W("turn", 1) - .1; add(whoosh(.5), tu, .3); add(step(), tu + .15, .3); add(step(), tu + .42, .25)
add(boom(2.2, 36), W("some", 2), .5); its = S0("its"); add(sting(), its + .02, .32); add(boom(2.6, 32), its + .02, 1.1); beats(its + .6, S0("up"), .95, .75, .2, .32)
add(rustle(.4), items, .06); walk(S0("app"), S0("up") - .1, 5.4, .24); add(creak(.5, 420), S0("app") + .7, .02)
add(rustle(.3), eyes, .08); add(sting(), eyes + .42, .16); add(boom(1.8, 40), eyes + .42, .6)
add(filt(nz(1.2), 1500, 7000) * (np.sin(2 * np.pi * 3.2 * T(1.2)) > .2) * np.sin(np.pi * T(1.2) / 1.2), tally, .05); add(boom(1.8, 40), tally, .4)
wind = env(S0("tell"), S0("every"), .5); fx += noise(250, 1100) * .05 * wind
for i, x in enumerate(np.arange(S0("tell") + .3, S0("every") + .2, .42)): add(orb([659, 784, 587, 880, 698, 988][i % 6], 1.4), x, .018)
for f, a in ((196, .5), (246.9, .35), (293.7, .3), (370, .2)): fx += np.sin(2 * np.pi * f * tt + .6 * np.sin(2 * np.pi * .5 * tt + f)) * a * .05 * mem
t = T(.9); add(sum(np.sin(2 * np.pi * (f - 260 * t) * t) for f in (1900, 2340, 2790)) / 3 * np.sin(np.pi * t / .9), stop - .5, .035); add(clunk(), stop, .7); add(hiss(1.), stop + .05, .12)
for i in range(4): add(orb([988, 880, 784, 698][i], 1.3), take + i * .06, .05)
add(whoosh(1.), take, .16); add(orb(587, 1.6), blank + .1, .08); add(boom(1.8, 36), blank + .55, .7); add(sting(), blank + .55, .13)
beats(S0("sil"), S0("q2"), 1.05, .85, .2, .34); add(zap(.17), S0("sil") + 1.55, .22)
t = T(1.1); add(filt(nz(1.1), 1200, 8000) * (t / 1.1) ** 1.5, wipe, .07); add(boom(2.8, 30), wipe + .85, 1.1); add(sting(), wipe + .5, .2)
re_ = W("rem", 1); t = T(1.8); add(np.sin(2 * np.pi * 2900 * t) * np.sin(np.pi * t / 1.8) ** 2, re_, .022); beats(re_, S0("lab"), .5, .36, .3, .5); t = T(.9); add(filt(nz(.9), 300, 5000) * (t / .9) ** 3, S0("lab") - .9, .32); add(boom(2.4, 40), S0("lab"), .9)
fx += (np.sin(2 * np.pi * 50 * tt) * .035 + np.sin(2 * np.pi * 100 * tt + np.sin(2 * np.pi * 1.7 * tt)) * .025 + noise(100, 700) * .035) * lab_
t = T(1.6); add(np.sin(2 * np.pi * (180 * t + 420 * t ** 3)) * (t / 1.6) ** 2, fl - 1.6, .10); add(boom(3, 32), fl, 1.5); add(filt(nz(1.6), 200, 9000) * np.exp(-T(1.6) * 3.2), fl, .55); add(zap(.6), fl + .1, .3)
nm = S0("name"); t = T(3.4); add(np.sin(2 * np.pi * 3300 * t) * np.exp(-t * .9), fl + .2, .035) # ears ringing
def shout(d, f): t = T(d); p = 2 * np.pi * np.cumsum(f * (1 + .18 * np.sin(np.pi * t / d)) + 5 * np.sin(2 * np.pi * 6 * t)) / sr; x = sum(np.sin(h * p) / h ** .7 * np.exp(-((h * f - 620) / 520) ** 2) for h in range(1, 12)); return x / np.abs(x).max() * np.sin(np.pi * t / d) ** .5
for x, d, f in ((nm + .1, .32, 205), (nm + .42, .6, 236), (nm + 1.12, .30, 214), (nm + 1.42, .55, 252)): add(echoed(filt(shout(d, f), 150, 900), ((.13, .4), (.31, .25), (.6, .14))), x, .12) # a shout with no words, through the ringing
walk(nm, nm + 1.2, 10, .3); al = env(nm, S0("ord"), .1) * (np.sin(2 * np.pi * 1.43 * tt) > 0); fx += np.sin(2 * np.pi * 415 * tt) * .012 * al
add(page(.5), S0("ord") + .1, .12); add(boom(2, 38), S0("ord") + .45, .7); fi = W("first", 4)
for i, x in enumerate(np.arange(S0("exp") + .2, fi, .3)): add(orb([523, 622, 784, 466][i % 4], 1.1), x, .016)
t = T(1.2); add(np.sin(2 * np.pi * (90 * t + 160 * t * t)) * (t / 1.2), fi, .1); beats(fi - .6, back, .5, .36, .3, .5); add(zap(.4), back - .3, .35); add(boom(2.8, 30), back, 1.2); add(sting(), back + .55, .3)
for i in range(2): add(breath(.6, i == 0), back + .5 + i * .62, .2)
add(tick(420), back + 1.3, .5); add(clunk(), black - .06, .7); t = T(.12); add(tick(1100), black + .28, 1.1); add(clank(900), black + .3, .28); add(boom(3, 30), black + .28, .8) # the ticket punch again
# score: detuned low strings, a few soft piano notes, a riser into the last reveal
score = np.zeros(N)
def sadd(s, t, g):
    i = max(0, int(t * sr)); j = min(N, i + len(s)); score[i:j] += s[:max(0, j - i)] * g
def strings(f, d, bright=700):
    t = T(d); x = sum(np.sin(2 * np.pi * f * h * (1 + dt) * t + rng.random() * 6 + .25 * np.sin(2 * np.pi * (4.3 + rng.random()) * t)) / h ** 1.35 * np.exp(-(f * h / bright) ** 2 / 2) for h in range(1, 9) for dt in (-.0035, 0, .0029)); return x / 4 * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .6
def piano(f, d=3.6): t = T(d); return sum(np.sin(2 * np.pi * f * h * (1 + .0004 * h * h) * t) * np.exp(-t * (1.1 + .75 * h)) / h ** 1.5 for h in range(1, 7)) * np.minimum(1, t / .006)
hz = lambda n: 440 * 2 ** ((n - 69) / 12); seg = black / 9
for i, ch in enumerate(((38, 45, 50), (37, 44, 52), (38, 45, 53), (36, 43, 51), (34, 41, 50), (33, 40, 49), (32, 39, 49), (31, 38, 46), (30, 37, 48))):
    for n in ch: sadd(strings(hz(n), seg * 1.35, 480 + 45 * i), i * seg - .3, .055 + .006 * i)
def rise(a, b, ns, g): d = b - a; t = T(d); sadd(sum(strings(hz(n), d, 1300) for n in ns) * (t / d) ** 2, a, g)
def keysP(l):
    for t0, n in l: sadd(piano(hz(n)), t0, .16); sadd(piano(hz(n - 12)), t0, .1)
score *= 1 - .8 * env(E("q2") + .1, S0("rem"), .2) - .95 * env(black - .1, 999, .1)
keysP(((E("breath") + .05, 62), (E("some") + .05, 57), (E("exact") + .02, 65), (E("say") + .02, 61), (E("ask") + .02, 63), (E("expl") + .03, 60), (E("mem") + .05, 69), (E("every") + .05, 56), (E("why") + .03, 61), (E("ord") + .04, 63), (E("exp") + .04, 62)))
rise(S0("turn"), its, (61, 62), .13); rise(S0("up"), eyes + .42, (63, 64), .1); rise(S0("every"), blank + .55, (58, 59, 65), .11); rise(S0("sil"), wipe + .85, (61, 62, 68), .13); rise(S0("rem"), fl, (62, 63, 69), .14); rise(S0("exp"), back, (62, 63, 69), .15); rise(back, black, (50, 51, 57), .16)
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
