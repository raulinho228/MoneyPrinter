"""Part 5: voice, synthesised room ambience, effects and a quiet dark score (all generated here)."""
import json, numpy as np, soundfile as sf
vo, sr = sf.read("vo.wav"); tl = json.load(open("timeline.json")); L = {l["key"]: l for l in tl["lines"]}
N = int(tl["duration"] * sr); fx = np.zeros(N); rng = np.random.default_rng(6); T = lambda d: np.arange(int(d * sr)) / sr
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
tt = np.arange(N) / sr; e = E("pa2"); S0 = lambda k: L[k]["start"] - .06
fdoor = W("behind", 3) - .1; tend = W("ends", 2) + .05; o0, o1 = W("off", 1), E("off") - .1; tick0 = W("pa2", 1); scr = e + .25; real = scr + 1.15; black = real + 2.0; rfd = scr + .55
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
sh, rm_, lab1, lab2 = W("follow", 4) - .05, W("follow", 8) - .05, S0("e2"), S0("ends")
wob = .6 + .4 * np.sin(2 * np.pi * .13 * tt + 1) * np.sin(2 * np.pi * .057 * tt)
fx += noise(40, 260) * .12 * np.minimum(1, tt / .5) + noise(300, 1400) * .02 * wob
add(page(.6), .05, .16); add(creak(.7, 230), sh - .1, .06); add(boom(1.2, 60), sh, .5)
for i in range(4): add(clank(540 + 60 * (i % 2)), sh + .12 + i * .29, .07); add(step(), sh + .12 + i * .29, .22)
# the room: mains hum, fans, static; as strong as the number of screens that are on
keys = sorted(np.random.default_rng(1).random(34)); toff = [o0 + k * (o1 - o0) for k in keys]; litE = np.ones(N)
for x in toff: litE -= (tt > x) / 34
roomE = env(rm_, lab1, .15) + env(lab2, 999, .1); hum = np.sin(2 * np.pi * 100 * tt) * .03 + np.sin(2 * np.pi * 200.4 * tt) * .018 + np.sin(2 * np.pi * 300 * tt) * .008
fx += (hum + noise(1800, 7000) * .014 + noise(120, 500) * .03) * roomE * (.12 + .88 * np.maximum(litE, 0) * (tt < E("off") + .1))
t = T(1.4); add(np.sin(2 * np.pi * (60 * t + 45 * t * t)) * np.sin(np.pi * t / 1.4) ** .8, rm_ - .2, .14); add(boom(2.2, 38), rm_, .8); walk(rm_ + .1, rm_ + 1.5, 5.6, .26)
for x in (rm_ + .1, rm_ + .22, rm_ + .41, W("dozens", 2), W("dozens", 4), W("dozens", 6), W("first", 1), W("carr", 1), W("carr", 1) + .3): add(crt(.2), x, .05)
add(boom(1.6, 44), W("dozens", 2), .4); add(boom(1.2, 50), W("first", 3), .35); add(filt(nz(.4), 900, 6000) * np.sin(np.pi * T(.4) / .4), W("carr") + .15, .05); add(boom(1.6, 42), W("carr", 7), .45)
add(boom(1.8, 40), W("strange", 3), .55); yy = S0("you"); add(sting(), yy + 1.15, .22); add(boom(2.0, 36), yy + 1.15, .7)
for i in range(3): add(tick(1800), W("ahead", 6) + i * .33, .22)
for i in range(int((S0("turn") - yy) / .74)): add(beat(), yy + .5 + i * .74, .2 + .03 * i)
# what comes in on the screen, heard through a small speaker
def tinny(x): return filt(x, 500, 2600) * np.abs(x).max()
add(tinny(creak(.9, 250)), fdoor, .07); add(tinny(heavy()), fdoor + .05, .15)
def steps5(z0, a, b, g, s): walk(a, b, 4.4, g, z0, s)
steps5(fdoor, fdoor + .4, S0("turn") + .1, .32, lambda: tinny(heavy()))
add(sting(), fdoor + .7, .16)
tu = W("turn", 1) - .05; add(whoosh(.45), tu, .4); add(boom(1.6, 38), tu + .3, .8); n0 = S0("nothing"); add(filt(nz(1.4), 200, 900) * np.sin(np.pi * T(1.4) / 1.4), n0, .05); add(tick(1500), n0 + .02, .3)
s0 = S0("search"); walk(s0, s0 + 1.3, 6, .26); d0 = W("search", 6) - .1; add(filt(nz(.5), 200, 2200) * np.sin(np.pi * T(.5) / .5) ** .6, d0, .18); add(clank(380), d0 + .48, .1); add(rattle(), d0 + .5, .25); add(boom(1.4, 44), W("search", 8), .4)
pr = W("press", 2) + .12; add(tick(700), pr, 1.); add(boom(.3, 120), pr, .5); add(clank(300), pr + .06, .1); t = T(.8); add(np.sin(2 * np.pi * (120 * t + 130 * t * t)) * np.sin(np.pi * t / .8), pr + .1, .06); add(filt(nz(.6), 800, 7000) * np.exp(-T(.6) * 4), S0("e1"), .2)
# the engineer's tape
tapeE = env(pr + .3, tend, .1); fx += noise(2500, 8000) * .010 * tapeE + np.sin(2 * np.pi * 50 * tt + .6 * np.sin(2 * np.pi * 1.1 * tt)) * .02 * tapeE
mem = env(lab1, lab2, .2)
for f, a in ((98, .5), (103.8, .4), (147, .3), (155.6, .22), (196, .15)): fx += np.sin(2 * np.pi * f * tt + .5 * np.sin(2 * np.pi * .6 * tt + f)) * a * .07 * mem
for i, x in enumerate(np.arange(lab1 + .1, S0("e3"), .24)): add(chime([1318.5, 1244.5, 1108.7, 987.8, 880, 830.6][i % 6], .9), x, .02)
t = T(2.2); add(filt(nz(2.2), 200, 1800) * (t / 2.2) ** 2, S0("e3") - 2.2, .16)
e3 = S0("e3"); add(boom(2.6, 33), e3, 1.); add(clank(210), e3 + .05, .12); add(sting(), W("e3", 7) - .05, .3); add(boom(2.2, 38), W("e3", 7) - .05, .8)
c1 = W("e4", 1) + .1; add(creak(.35, 520), c1 - .3, .04); add(boom(1.8, 40), c1, .8); t = T(1.6); add(sum(np.sin(2 * np.pi * f * t) for f in (233, 277, 349)) / 3 * np.minimum(1, t / .08) * np.minimum(1, (1.6 - t) / .5), c1 + .05, .10)
tr = env(c1, lab2, .3); ph = np.cumsum(38 + 26 * tr) / sr; fx += (np.sin(2 * np.pi * ph) + .5 * np.sin(4 * np.pi * ph)) * .05 * tr + noise(50, 420) * .11 * tr; ai = W("e4", 4) - .05; walk(ai, lab2, 4.6, .55, 0, heavy)
for i in range(6): add(beat(), ai + i * .42, .2 + .03 * i)
# end of the tape, screens off
add(crt(.4), W("ends") + .1, .06); add(zap(.4), tend - .05, .3); add(filt(nz(.8), 900, 8000) * np.exp(-T(.8) * 3), tend, .2); fx += noise(700, 8000) * .035 * env(tend, E("off") + .05, .03)
for x in toff: add(crt(.26), x, .10); add(tick(420), x, .35)
bo = E("off") + .05; add(crt(.5), bo, .3); add(boom(2.0, 34), bo, .9)
sp = W("spk", 3); add(boom(.5, 100), sp, .8); add(zap(.3), sp, .3); t = T(.7); add(np.sin(2 * np.pi * (2300 * t + 160 * np.sin(5 * t))) * np.sin(np.pi * t / .7) ** 2, sp + .05, .035); fx += np.sin(2 * np.pi * 120 * tt) * .014 * env(sp, black, .05) + noise(1500, 5000) * .008 * env(sp, black, .05)
add(chime(783.99, 1.), E("spk") + .08, .16); add(chime(622.25, 1.2), E("spk") + .36, .16)
for i in range(4): x = tick0 + i * .42; add(tick(900), x, .9); add(clank(700), x, .07); add(boom(.5, 70), x, .3)
add(crt(.5), scr + .12, .3); add(zap(.25), scr + .12, .2)
add(creak(1.1, 240), rfd, .09); add(rattle(), rfd - .05, .4); steps5(rfd, rfd + .4, black - .05, 1., heavy); add(sting(), real, .36); add(boom(2.4, 34), real, 1.); t = T(2.); add(filt(nz(2.), 300, 2600) * (t / 2.) ** 3 * (t < 1.97), black - 2., .22)
t = T(.12); add(tick(1100), black + .1, 1.1); add(clank(900), black + .12, .28); add(boom(3, 30), black + .1, .8); add(tick(800), black + .3, .5) # a ticket punch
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
score *= 1 - .85 * env(bo, scr, .1) # silence once the screens are dark
for t0, n in ((E("follow") + .05, 62), (E("dozens") + .05, 57), (E("first") + .02, 65), (E("carr") + .05, 61), (E("strange") + .05, 56), (E("you") + .05, 63), (E("ahead") + .05, 62), (E("nothing") + .05, 56), (E("search") + .05, 61), (E("e1") + .02, 69), (E("e2") + .05, 63), (E("ends") + .02, 56)): sadd(piano(hz(n)), t0, .16); sadd(piano(hz(n - 12)), t0, .1)
def rise(a, b, ns, g): d = b - a; t = T(d); sadd(sum(strings(hz(n), d, 1300) for n in ns) * (t / d) ** 2, a, g)
rise(W("strange"), yy + 1.15, (61, 62), .1); rise(S0("behind"), tu, (61, 62, 68), .12); rise(S0("e2"), W("e3", 7), (60, 61), .1); rise(ai, lab2, (62, 63, 69), .1); rise(scr, black, (62, 63, 69), .16)
w = np.zeros(int(1.6 * sr)); w[(rng.random(500) ** 2 * len(w)).astype(int)] = rng.normal(0, 1, 500); w *= np.exp(-np.arange(len(w)) / sr * 3.2); nn = 2 ** int(np.ceil(np.log2(N + len(w)))); wet = np.fft.irfft(np.fft.rfft(score, nn) * np.fft.rfft(w, nn), nn)[:N]; score = score + .10 * wet
fx += score * .8
v = np.zeros(N); v[:min(N, len(vo))] = vo[:N]; env2 = np.convolve(np.abs(v), np.ones(2400) / 2400, "same"); duck = 1 - .64 * np.clip(env2 / .1, 0, 1)
for k_, g_ in (("off", .55), ("pa2", .8), ("e2", .8), ("e4", .8), ("behind", .85)): duck *= 1 - (1 - g_) * env(L[k_]["start"] - .1, L[k_]["end"] + .05, .15)
out = v + fx * duck * .6; fade = int(.12 * sr); out[-fade:] *= np.linspace(1, .0, fade)
sf.write("mix.wav", (out / np.abs(out).max() * .92).astype(np.float32), sr); print("speech/bed dB", round(20 * np.log10(np.sqrt(np.mean(v[env2 > .02] ** 2)) / np.sqrt(np.mean((fx * duck * .6)[env2 > .02] ** 2))), 1), "scr", round(scr,2), "real", round(real,2), "black", round(black,2))
vb = filt(v, 300, 4000) ; bb = fx * duck * .6
def band(x): X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / sr); X[(f < 300) | (f > 4000)] = 0; return np.fft.irfft(X, len(x))
vb, bb = band(v), band(bb)
for k_ in L:
    a, z = int(L[k_]["start"] * sr), int(L[k_]["end"] * sr); print(k_, round(20 * np.log10(np.sqrt(np.mean(vb[a:z] ** 2)) / np.sqrt(np.mean(bb[a:z] ** 2))), 1), end="; ")
