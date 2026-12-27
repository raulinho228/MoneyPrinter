"""Part 4: voice, synthesised room ambience, effects and a quiet dark score (all generated here)."""
import json, numpy as np, soundfile as sf
vo, sr = sf.read("vo.wav"); tl = json.load(open("timeline.json")); L = {l["key"]: l for l in tl["lines"]}
N = int(tl["duration"] * sr); fx = np.zeros(N); rng = np.random.default_rng(5); T = lambda d: np.arange(int(d * sr)) / sr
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
tt = np.arange(N) / sr; e = E("quote")
go = W("doors", 8) - .35; miss = W("news", 11) + .1; look = e + .3; eyes = look + 1.15; black = eyes + 1.35
S0 = lambda k: L[k]["start"] - .06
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
st0, of0, lab0, tr2, fin = S0("older"), S0("news"), W("machine", 8) - .05, W("affect", 5) - .05, S0("final")
stopT = S0("stops") + .86 * (st0 - S0("stops"))
wob = .6 + .4 * np.sin(2 * np.pi * .13 * tt + 1) * np.sin(2 * np.pi * .057 * tt)
fx += noise(40, 260) * .12 * np.minimum(1, tt / .5) * (1 - .5 * env(of0, 99)) + noise(300, 1400) * .03 * wob
# the train: motor, rumble and rail joints that speed up, then brake
sp = np.clip((tt - go) / 2.2, 0, 1) * (1 - np.clip((tt - S0("stops")) / (stopT - S0("stops")), 0, 1) ** 1.3); sp2 = env(tr2, fin, .1) * .9; run = np.maximum(sp, sp2)
ph = np.cumsum(38 + 34 * run) / sr; fx += (np.sin(2 * np.pi * ph) + .5 * np.sin(4 * np.pi * ph) + .3 * np.sin(6.02 * np.pi * ph)) * .06 * run ** .6 + noise(50, 420) * .16 * run + noise(900, 2600) * .018 * run
pj = np.cumsum(1.75 * run) / sr
for i in np.where(np.diff(np.floor(pj)) > 0)[0]:
    for o, a in ((0, 1), (.13, .75)): t = T(.16); add((np.sin(2 * np.pi * 96 * t) * np.exp(-t * 34) + .4 * filt(nz(.16), 500, 3000) * np.exp(-t * 60)) * a, i / sr + o, .34)
# running for the doors
walk(.05, S0("doors") + .1, 11, .5); t = T(2.1); add(filt(nz(2.1), 500, 3200) * np.clip(np.sin(2 * np.pi * 2.2 * t), 0, 1) ** 1.5, .2, .06)
for i in range(4): add(beat(), .1 + i * .52, .35)
d0 = W("doors", 1); add(chime(660, .8), d0 - .3, .09); add(chime(523, .9), d0 - .06, .09); t = T(.62); add(filt(nz(.62), 200, 1500) * np.sin(np.pi * t / .62) ** .7, d0, .22); add(boom(.6, 95), d0 + .6, .7); add(rattle(), d0 + .61, .5); add(boom(1.8, 40), d0 + .75, .45)
t = T(1.6); add(np.sin(2 * np.pi * (90 * t + 60 * t * t)) * np.sin(np.pi * t / 1.6) ** .8, go, .05); add(creak(.8, 210), go + .1, .03)
add(zap(.22), S0("feels") + .76, .12); add(boom(1.6, 42), W("feels", 3) - .05, .5)
t = T(1.2); add((filt(nz(1.2), 400, 2400) * (t / 1.2) ** 3)[::1], W("rev", 4) - 1.2, .12); add(boom(2.2, 36), W("rev", 10) - .1, .75) # swelling "backwards" sound
bq = stopT - 1.5; t = T(1.6); add(sum(np.sin(2 * np.pi * (f * t - 40 * t * t) + 2 * np.sin(2 * np.pi * 11 * t)) for f in (1720, 2480, 3110)) * np.sin(np.pi * t / 1.6) ** 1.5, bq, .022); add(filt(nz(.9), 1500, 8000) * np.exp(-T(.9) * 4), stopT, .1); add(boom(.8, 70), stopT, .5)
add(filt(nz(.6), 200, 1500) * np.sin(np.pi * T(.6) / .6), st0 - .05, .16)
# the old station: wind through the roof, drips, chains, leaves
oldE = env(S0("stops") + .4, of0, .4); gust = .5 + .5 * np.sin(2 * np.pi * .21 * tt) * np.sin(2 * np.pi * .083 * tt + 1); fx += noise(220, 760) * .06 * oldE * gust + noise(2600, 7500) * .012 * oldE * gust
for x in (13.1, 14.5, 15.9, 17.0, 18.8, 20.3, 22.1): t = T(.35); add(np.sin(2 * np.pi * (1250 * t + 900 * t * t)) * np.exp(-t * 22), x, .06); add(np.sin(2 * np.pi * (1250 * t + 900 * t * t)) * np.exp(-t * 22), x + .21, .02)
walk(st0 + .4, st0 + 1.5, 6.4, .3); g0 = W("older", 5) - .05; walk(g0, g0 + 1.5, 5.2, .24)
for i in range(5): add(rustle(.28), g0 + .1 + i * .32, .05)
for x, f in ((W("older", 11), 410), (W("older", 14), 300), (W("older", 15) + .2, 350)): add(creak(.75, f), x, .035); add(rattle(), x + .1, .1)
o0 = S0("office"); walk(o0, o0 + 1.4, 6, .3); add(boom(1.4, 46), W("office", 3), .35); dr = W("office", 9) - .1; add(tick(1500), dr - .05, .5); add(creak(1.0, 260), dr, .06)
# the office
walk(of0, of0 + .6, 5, .25); p0 = W("news", 2) - .05; p1 = W("news", 7) - .05
for i in range(4): add(rustle(.24), p0 + (i + .7) / 4 * (p1 - p0) - (0 if i < 3 else .02), .1); add(boom(.7, 62), p0 + i / 4 * (p1 - p0) + .02, .2)
add(boom(1.4, 44), p1, .4); add(zap(.2), miss - .2, .2)
sting = lambda: (lambda t: sum(np.sin(2 * np.pi * f * t * (1 + .009 * np.sin(30 * t))) for f in (277, 415, 587, 831)) / 4 * np.minimum(1, t / .02) * np.exp(-t * 2.0))(T(1.8))
add(sting(), miss, .26); add(boom(2, 38), miss, .7)
y0 = S0("diary"); walk(y0, y0 + .8, 6, .24); add(boom(.4, 110), W("diary", 5) - .12, .35); add(filt(nz(.7), 300, 2600) * np.sin(np.pi * T(.7) / .7) ** 1.4, W("diary", 10) - .1, .1); add(tick(700), W("diary", 10) + .6, .4)
add(page(), S0("machine") - .05, .14)
# the machine: a warm glassy hum that later turns sour
wr = W("wrong", 1); wm = env(lab0, wr, .25)
for f, a in ((110, .5), (165, .35), (220, .3), (277.2, .2), (330, .2), (554.4, .08)): fx += np.sin(2 * np.pi * f * tt + .4 * np.sin(2 * np.pi * .7 * tt + f)) * a * .075 * wm
k = lab0 + .1
while k < wr - .2: add(tick(900), k, .12); add(boom(.25, 120), k, .06); k += .5
for i, x in enumerate(np.arange(W("machine", 13), wr - .3, .38)): add(chime([1318.5, 1661.2, 1975.5, 2217.5, 2637][i * 2 % 5], 1.1), x, .022)
bad = env(wr, tr2, .05); al = np.sin(2 * np.pi * np.cumsum(330 + 60 * np.sign(np.sin(2 * np.pi * 1.1 * tt))) / sr); fx += (al * .03 + np.sign(np.sin(2 * np.pi * 73 * tt)) * .035 + np.sin(2 * np.pi * 77.5 * tt) * .06) * bad
add(boom(2.4, 36), wr, 1.); add(zap(.5), wr, .3); add(zap(.4), wr + .75, .2); add(filt(nz(.5), 1500, 9000) * np.exp(-T(.5) * 9), wr, .35)
for i in range(4): add(whoosh(.35), S0("affect") + .1 + i * .28, .12)
add(whoosh(.7), tr2 - .25, .25); add(boom(1.6, 44), tr2, .5); tp = W("affect", 7) - .05
for i in range(4): t = T(1.1); add(filt(nz(1.1), 700, 2300) * (t / 1.1) ** 2 * (t < 1.08), tp + i * .52 - .5, .05) # breaths running backwards
al2 = W("affect", 12); add(boom(1.9, 40), al2, .75); add(sting(), al2, .16)
# the last page
add(page(.8), W("final", 2) - .1, .2); add(boom(1.6, 40), W("final", 2) + .7, .35)
def pen(a, b):
    d = b - a; t = T(d); add(filt(nz(d), 1800, 6500) * np.clip(np.sin(2 * np.pi * 6.5 * t) + .35 * np.sin(2 * np.pi * 10.7 * t), 0, 1) * np.minimum(1, (d - t) / .04), a, .075)
q = L["quote"]["words"]
for i, j in ((0, 1), (2, 5), (5, 6), (7, 10), (11, 12)): pen(q[i]["s"], q[j]["e"])
for i in range(int((e - fin) / .72)): add(beat(), fin + .5 + i * .72, .2 + .02 * i)
add(boom(2.2, 34), q[7]["s"] - .1, .6); add(boom(1.6, 40), q[11]["s"], .5)
add(rustle(.5), look, .2); add(sting(), look + .05, .34); add(boom(2, 38), look, .8)
add(tick(500), eyes, .8); on = eyes + .45; add(boom(2.4, 32), on, 1.1); add(tick(620), on, .9); t = T(1.4); add((np.sign(np.sin(2 * np.pi * 73 * t)) * .5 + np.sin(2 * np.pi * 77.5 * t)) * np.minimum(1, t / .1) * np.minimum(1, (1.4 - t) / .5), on, .12); add(sting(), on, .25)
add(boom(3, 30), black, .6)
for i in range(3): add(beat(), black + .35 + i * .5, .4 - .1 * i)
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
for t0, n in ((E("doors") + .02, 62), (E("feels") + .05, 56), (E("rev") + .05, 61), (W("older", 5) - .5, 65), (E("older") + .05, 57), (E("office") + .05, 62), (E("news") + .1, 63), (E("diary") + .05, 61), (E("exper") + .02, 69), (E("affect") + .05, 56)): sadd(piano(hz(n)), t0, .16); sadd(piano(hz(n - 12)), t0, .1)
def rise(a, b, ns, g): d = b - a; t = T(d); sadd(sum(strings(hz(n), d, 1300) for n in ns) * (t / d) ** 2, a, g)
rise(W("rev", 4), W("rev", 10), (61, 62), .1); rise(p1, miss, (60, 61), .11); rise(W("affect"), al2, (61, 62, 68), .09); rise(q[7]["s"], look, (62, 63, 69), .12)
w = np.zeros(int(1.6 * sr)); w[(rng.random(500) ** 2 * len(w)).astype(int)] = rng.normal(0, 1, 500); w *= np.exp(-np.arange(len(w)) / sr * 3.2); nn = 2 ** int(np.ceil(np.log2(N + len(w)))); wet = np.fft.irfft(np.fft.rfft(score, nn) * np.fft.rfft(w, nn), nn)[:N]; score = score + .10 * wet
fx += score * .8
v = np.zeros(N); v[:min(N, len(vo))] = vo[:N]; env2 = np.convolve(np.abs(v), np.ones(2400) / 2400, "same"); duck = 1 - .64 * np.clip(env2 / .1, 0, 1)
for k_, g_ in (("older", .75), ("wrong", .8)): duck *= 1 - (1 - g_) * env(L[k_]["start"] - .1, L[k_]["end"] + .05, .15)
out = v + fx * duck * .6; fade = int(.12 * sr); out[-fade:] *= np.linspace(1, .0, fade)
sf.write("mix.wav", (out / np.abs(out).max() * .92).astype(np.float32), sr); print("speech/bed dB", round(20 * np.log10(np.sqrt(np.mean(v[env2 > .02] ** 2)) / np.sqrt(np.mean((fx * duck * .6)[env2 > .02] ** 2))), 1), "look", round(look,2), "eyes", round(on,2), "black", round(black,2))
vb = filt(v, 300, 4000) ; bb = fx * duck * .6
def band(x): X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / sr); X[(f < 300) | (f > 4000)] = 0; return np.fft.irfft(X, len(x))
vb, bb = band(v), band(bb)
for k_ in L:
    a, z = int(L[k_]["start"] * sr), int(L[k_]["end"] * sr); print(k_, round(20 * np.log10(np.sqrt(np.mean(vb[a:z] ** 2)) / np.sqrt(np.mean(bb[a:z] ** 2))), 1), end="; ")
