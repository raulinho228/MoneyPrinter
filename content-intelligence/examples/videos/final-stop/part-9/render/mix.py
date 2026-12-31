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

RW = [(E("a10") + 1.55, L["b1"]["start"] - .32, E("a10") + 1.55, 2.3), (E("b8") + 1.5, L["c1"]["start"] - .32, E("b8") + 1.5, L["b1"]["start"] - .3)]; black = E("c14") + 1.75
QUIET = (("a1", .55), ("b1", .8), ("c1", .72), ("c2", .72), ("a2", .8), ("a8", .85), ("b2", .85), ("b8", .8), ("c3", .8), ("c11", .7), ("c12", .85))
st = lambda: echoed(step(), ((.21, .3), (.47, .18), (.9, .1)))
def choice(t0, tp, i): add(boom(2.6, 34), t0, .5); beats(t0 + .1, tp, .6, .5, .3, .4); add(lever(), tp, .8); add(orb((330, 440, 587)[i], 1.3), tp + .25, .06)
# A: home
boo, van, shut, go = E("a1") + .28, W("a2", 10) - .15, W("a7", 2) - .1, E("a7") + .15; choice(.15, W("a1", 1) + .02, 0); hallA = env(-1, S0("a4") - .25, .2); fx += cave(hallA) + machine(env(-1, boo, .05))
t = T(1.1); add(np.sin(2 * np.pi * (120 * t + 260 * t ** 3)) * (t / 1.1) ** 2, boo - 1.1, .1); add(boom(3.4, 30), boo, 1.7); add(filt(nz(2.), 120, 8000) * np.exp(-T(2.) * 2.6), boo, .5); add(shatter(1.8), boo + .04, .3); add(zap(.7), boo + .3, .2); [add(orb([784, 988, 880, 1175, 659][i % 5], 1.5), boo + .5 + .22 * i, .03) for i in range(14)]
[add(echoed(clunk() + .4 * clank(300)), W("a2", 1) + .24 * i, .4) for i in range(6)]; fx += np.sin(2 * np.pi * 100 * tt) * .012 * env(W("a2", 1), S0("a4") - .3, .5); add(shatter(1.5), van, .22); add(whoosh(1.1), van, .25); add(boom(2.4, 40), van, .6)
a3s = S0("a3") - .24; a3e = W("a3", 5) + .25; add(train_by(a3e - a3s, 0), a3s, .3); add(squeal(a3e - a3s), a3s, .03); add(clunk(), a3e, .9); add(hiss(1.4), a3e + .03, .2)
add(whoosh(.6), S0("a4") - .4, .25); walk(S0("a4"), S0("a5"), 5.6, .26); add(bigdoor(1.1), S0("a4") + .5, .16); add(hiss(1.), S0("a4") + .5, .12)
day = env(S0("a4") + .7, RW[0][0], .8); fx += noise(300, 1600) * .012 * day * (1 + .4 * np.sin(2 * np.pi * .17 * tt))
def bird(f, n): return np.concatenate([np.concatenate([np.sin(2 * np.pi * np.cumsum(f + 700 * np.sin(np.pi * T(.07) / .07) * (1 if j % 2 else -.6)) / sr) * np.sin(np.pi * T(.07) / .07), np.zeros(int(.05 * sr))]) for j in range(n)])
x = S0("a5") + .1; k = 0
while x < RW[0][0] - .4: add(bird((3100, 3900, 2700, 3500)[k % 4], 3 + k % 4), x, .022 if k % 3 else .034); x += .55 + .8 * rng.random(); k += 1
walk(S0("a6"), S0("a6") + 1.0, 5.6, .3); add(bigdoor(.8), shut, .16); add(clunk(), shut + .78, .7); add(horn(1.5, 1.12), go + .1, .045); add(train_by(4.6, 0) * np.minimum(1, T(4.6) / 1.2), go, .32)
x, p = go + .3, .62
while x < go + 4.6: add(clunk(), x, .10 * np.exp(-(x - go) / 2.2)); x += p; p = max(.2, p * .86)
a9 = S0("a9"); [add(tick(1700), x, .10) for x in np.arange(a9, E("a10"), .5)]; [add(chime(f, 1.8), E("a9") - .16 + i * .17, .10) for i, f in enumerate((784, 988, 1175))]; walk(E("a10") + .12, RW[0][0], 6, .2)
# B: the next conductor
t1 = S0("b1") - .24; tp, v2, chg = W("b1", 4) - .1, W("b2", 2) - .1, W("b3", 7) - .4; choice(t1, tp, 1); hallB = env(t1, W("b5", 4) - .05, .1); fx += cave(hallB) * (1 - .75 * env(W("b2", 3), S0("b3"), .8)) + machine(env(t1, S0("b5"), .1) * (1 - .8 * np.clip((tt - W("b2", 3)) / 1.5, 0, 1)))
add(shatter(1.6), v2, .2); add(whoosh(1.3), v2 + .1, .4); add(boom(3, 30), v2 + .9, 1.1); t = T(1.8); add(np.sin(2 * np.pi * (110 * t - 26 * t * t)) * np.exp(-t * 1.2), W("b2", 3), .10)
add(rustle(.8), chg - .5, .12); add(shatter(1.3), chg - .4, .16); add(boom(2.6, 32), chg + .3, 1.0); add(sting(), chg + .35, .16); beats(chg + .6, S0("b4") + 1.8, .9, .8, .25, .3); add(clank(700), S0("b4") + .5, .1)
walk(S0("b5"), W("b5", 4) - .1, 5.2, .5, s=heavy); inB = env(W("b5", 4) - .05, RW[1][0], .1); add(rustle(.5), W("b5", 4) + .1, .1); add(creak(.5, 260), W("b5", 4) + .45, .03)
add(breath(.9), W("b6", 3), .2); add(rustle(.4), W("b6", 3) + .6, .06); walk(S0("b7"), S0("b8") - .15, 5.0, .6, s=heavy); [add(creak(.35, 700), S0("b7") + .2 + .7 * i, .02) for i in range(3)]
eye, fr = W("b8") - .5, E("b8") + .3; add(boom(3, 28), eye, 1.0); add(sting(), eye, .13); add(sting(), fr, .28); add(boom(2.6, 34), fr, 1.1); add(zap(.15), fr + .5, .25)
# C: the loop
t2 = S0("c1") - .24; tp3, out_, op, fl, last = W("c1", 3) - .1, W("c2", 3) - .05, W("c4", 2) - .1, W("c6", 2) - .05, E("c14") + .1; choice(t2, tp3, 2); add(crt(.4), tp3 + .6, .3); add(boom(2.6, 28), tp3 + .6, 1.0)
wh = S0("c4") - .44; fx += cave(env(t2, wh, .05)) * 1.2 + machine(env(t2, out_, .05)); [(add(echoed(clunk()), out_ + .26 * i, .8 - .1 * i), add(crt(.3), out_ + .26 * i, .14)) for i in range(4)]
c3 = S0("c3"); d = wh - c3 + .3; add(train_by(d), c3 - .3, 1.0); add(horn(1.6, .84) , wh - 1.75, .16); x, p = c3, .42
while x < wh: add(clunk(), x, .06 + .3 * ((x - c3) / (wh - c3)) ** 2); x += p; p = max(.12, p * .9)
add(boom(2.2, 26), wh, 1.2); inC = env(wh + .1, last, .15); rail(np.clip(inB + inC, 0, 1), .85); add(breath(.7), op, .45); add(breath(.6, 0), op + .75, .3); beats(op, S0("c5"), .5, .6, .45, .3)
for i in range(2): add(zap(.22), fl + .5 * i, .22)
fx += noise(300, 1200) * .03 * env(S0("c7"), S0("c8"), .3); add(rustle(.3), S0("c8") + .4, .05); add(boom(2, 38), W("c9", 1), .6); add(page(.5), S0("c10") + .05, .16); c11 = S0("c11"); add(sting(), c11 + .02, .22); add(boom(3, 30), c11, 1.1)
beats(E("c11") + .05, S0("c12"), .5, .45, .4, .4); ck = W("c12", 2) - .05; add(crackle(.8), ck, .2); add(zap(.3), ck, .12); [add(chime(f, 1.6), S0("c13") - .4 + i * .2, .10) for i, f in enumerate((659, 523))]; fx += noise(1200, 6000) * .008 * env(ck, E("c13") + .2)
gh = W("c13", 2) - .06; add(boom(3, 28), gh + .5, .9); add(train_by(2.4), S0("c14") - .5, .3); add(horn(2.2, .92), last - .1, .10); add(train_by(2.6, 0), last, .4); [add(clunk(), last + .22 * i, .3 * np.exp(-i * .25)) for i in range(9)]
bk = env(black, 999, .1); fx *= 1 - .9 * env(black, black + .1, .02); add(boom(3.4, 27), black, 1.2); [add(echoed(tick(1500 if i % 2 else 1200)), black + .5 + .5 * i, .22) for i in range(5)]
score = np.zeros(N); pad(0, S0("a3"), ((38, 45, 50), (37, 44, 52), (38, 50, 57)), .06); pad(S0("a3"), RW[0][0], ((43, 50, 59, 62), (45, 52, 61, 64), (50, 57, 62, 66), (43, 55, 59, 67), (45, 57, 61, 69), (50, 62, 66, 74)), .055, 760)
pad(t1, RW[1][0], ((36, 43, 51), (35, 42, 50), (34, 41, 49), (33, 40, 48), (32, 39, 47), (31, 38, 46)), .068); pad(t2, wh, ((38, 45, 50), (37, 44, 52)), .07); pad(wh + .4, black, ((38, 45, 50), (37, 44, 52), (38, 45, 53), (36, 43, 51), (34, 41, 50), (33, 40, 49), (30, 37, 48)), .066)
score *= 1 - .9 * env(W("b2", 3) + .2, S0("b3"), .5) - .95 * env(wh, wh + .5, .05) - .95 * env(black - .05, 999, .1)
keysP(((E("a3") + .05, 67), (E("a4") + .05, 69), (S0("a5") + .4, 74), (E("a5") + .05, 78), (E("a6") + .1, 81), (E("a7") + .1, 78), (E("a8") + .1, 74), (E("a10") + .1, 86), (E("b1") + .1, 60), (E("b4") + .1, 63), (E("b5") + .1, 58), (E("b6") + .1, 62), (E("b7") + .1, 61), (E("c1") + .1, 61), (E("c5") + .05, 62), (E("c7") + .05, 57), (E("c9") + .03, 65), (E("c10") + .1, 61), (E("c14") + .1, 56)))
rise(.3, boo, (61, 62, 68), .13); rise(S0("b2"), chg + .3, (55, 56, 62), .08); rise(S0("b7"), fr, (62, 63, 69), .15); rise(c3, wh, (61, 62, 68, 74), .17); rise(S0("c8"), c11, (62, 63, 69), .15); rise(S0("c12"), black, (50, 51, 57), .14)
band0 = lambda x, lo, hi: (lambda X, f: np.fft.irfft(X * (f > lo) * (f < hi), len(x)))(np.fft.rfft(x), np.fft.rfftfreq(len(x), 1 / sr))
w = np.zeros(int(1.6 * sr)); w[(rng.random(500) ** 2 * len(w)).astype(int)] = rng.normal(0, 1, 500); w *= np.exp(-np.arange(len(w)) / sr * 3.2); nn = 2 ** int(np.ceil(np.log2(N + len(w)))); wet = np.fft.irfft(np.fft.rfft(score, nn) * np.fft.rfft(w, nn), nn)[:N]; score = score + .10 * wet
fx += score * .8
v = np.zeros(N); v[:min(N, len(vo))] = vo[:N]; env2 = np.convolve(np.abs(v), np.ones(2400) / 2400, "same"); duck = 1 - .64 * np.clip(env2 / .1, 0, 1)
for k_, g_ in QUIET: duck *= 1 - (1 - g_) * env(L[k_]["start"] - .1, L[k_]["end"] + .05, .15)
out = v + fx * duck * .6
# rewind: the sound of the ending itself, backwards and fast like a tape, plus motor whine and buttons
for a, b, f0, t0 in RW:
    n = int((b - a) * sr); t = np.arange(n) / sr; u = np.clip((t - .16) / (b - a - .16), 0, 1); m_ = f0 + (t0 - f0) * np.where(u < .5, 2 * u * u, 1 - 2 * (1 - u) ** 2); src = band0(out.copy(), 60, 6000); cs = np.concatenate([[0], np.cumsum(src)]); sp_ = np.abs(np.gradient(m_)) * sr; w_ = np.maximum(1, sp_ * .35); p1 = m_ * sr; hi_ = np.clip(p1 + w_ / 2, 1, N - 1); lo_ = np.clip(hi_ - w_, 0, N - 1); x = (np.interp(hi_, np.arange(N + 1), cs) - np.interp(lo_, np.arange(N + 1), cs)) / np.maximum(1, hi_ - lo_)
    x *= 1 + .8 * np.sqrt(np.maximum(0, sp_ - 1)) ; wh_ = np.sin(2 * np.pi * np.cumsum(300 + 75 * sp_ + 30 * np.sin(2 * np.pi * 11 * t)) / sr); ff = filt(nz(n / sr + .01)[:n], 900, 7000) * (.5 + .5 * np.sin(2 * np.pi * np.cumsum(6 + 1.6 * sp_) / sr)); y = np.tanh(1.6 * x) * .55 + .045 * wh_ * np.minimum(1, sp_ / 6) + .055 * ff
    e = np.minimum(1, t / .02) * np.minimum(1, (b - a - t) / .06); i0 = int(a * sr); out[i0:i0 + n] = out[i0:i0 + n] * (1 - np.minimum(1, t / .03)) + y * e
    for c0, g_ in ((a - .02, .5), (b - .07, .6)): c_ = clunk() + .6 * tick(1800)[:1].sum(); i1 = int(c0 * sr); out[i1:i1 + len(c_)] += c_ * g_ * .5
    print("rewind rms", round(20 * np.log10(np.sqrt(np.mean(y ** 2))), 1), "voice rms", round(20 * np.log10(np.sqrt(np.mean(v[env2 > .02] ** 2))), 1), "max speed", round(sp_.max(), 1))
fade = int(.12 * sr); out[-fade:] *= np.linspace(1, .0, fade)
sf.write("mix.wav", (out / np.abs(out).max() * .92).astype(np.float32), sr); print("speech/bed dB", round(20 * np.log10(np.sqrt(np.mean(v[env2 > .02] ** 2)) / np.sqrt(np.mean((fx * duck * .6)[env2 > .02] ** 2))), 1), "black", round(black,2))
vb = filt(v, 300, 4000) ; bb = fx * duck * .6
def band(x): X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / sr); X[(f < 300) | (f > 4000)] = 0; return np.fft.irfft(X, len(x))
vb, bb = band(v), band(bb)
for k_ in L:
    a, z = int(L[k_]["start"] * sr), int(L[k_]["end"] * sr); print(k_, round(20 * np.log10(np.sqrt(np.mean(vb[a:z] ** 2)) / np.sqrt(np.mean(bb[a:z] ** 2))), 1), end="; ")
