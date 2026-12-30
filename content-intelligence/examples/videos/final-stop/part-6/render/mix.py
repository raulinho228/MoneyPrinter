"""Part 6: voice, synthesised room ambience, effects and a quiet dark score (all generated here)."""
import json, numpy as np, soundfile as sf
vo, sr = sf.read("vo.wav"); tl = json.load(open("timeline.json")); L = {l["key"]: l for l in tl["lines"]}
N = int(tl["duration"] * sr); fx = np.zeros(N); rng = np.random.default_rng(7); T = lambda d: np.arange(int(d * sr)) / sr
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
fx += noise(40, 240) * .10 * np.minimum(1, tt / .4) + noise(300, 1400) * .018
out_, nose, jump, dcl, tin = .62, 1.15, W("close", 2) - .02, W("doors", 7) - .05, W("barely", 1) - .1; slam = W("barely", 4) + .12; up = W("raise", 2) - .1; go = W("dark", 0) - .4; rear = W("dark", 3) - .1; black = E("dark") + 1.9
QUIET = (("horn", .7), ("steps", .75), ("doors", .75), ("barely", .8), ("never", .75), ("dark", .75))
add(zap(.3), out_ - .12, .4); add(boom(1.4, 42), out_, .8); add(sting(), .02, .14)
add(echoed(horn(1.0)), nose - .35, .42); add(echoed(horn(2.0)), nose + .95, .34)
hs_ = env(nose, S0("run"), .2); fx += (noise(700, 6000) * .035 + np.sin(2 * np.pi * 48 * tt) * .05) * hs_
r0 = S0("run"); add(creak(.5, 260), r0, .07); add(clunk(), r0 + .05, .5); walk(r0, S0("tall") + .5, 11, .34)
tl_ = S0("tall"); add(boom(2.4, 34), tl_ + .75, .8); add(sting(), W("tall", 6) - .1, .12); add(creak(.8, 640), W("tall", 8), .03); add(clank(210), W("tall", 11), .05); add(boom(2, 38), S0("face") + .1, .5)
fx += noise(300, 900) * .03 * env(tl_, jump, .4) # wind through the broken roof
beats(S0("still"), jump, .9, .62, .16, .4); add(step(), W("back", 3) + .1, .5); add(rustle(.35), W("back", 3) + .05, .12)
add(zap(.18), jump - .16, .45); add(boom(2.6, 32), jump, 1.2); add(sting(), jump, .45); add(whoosh(.4), jump - .2, .4); beats(jump + .5, S0("route"), .5, .42, .3, .42)
add(echoed(horn(.5)), W("need", 7), .1)
ro = S0("route"); walk(ro, S0("steps") - .45, 11, .5); fx += (np.sin(2 * np.pi * 100 * tt) * .012 + noise(2000, 6000) * .005) * env(ro, S0("doors"), .1); hit = W("route", 6) - .1 + .75
for k in range(5): add(clank(150 + 30 * (k % 2)), hit + .05 + k * .21, .22); add(boom(.4, 90), hit + .05 + k * .21, .3)
st0 = S0("steps") - .29; c2 = W("steps", 2) - .05
n0 = int(np.ceil((st0 * 4.6 - np.pi / 2) / np.pi)); x = (n0 * np.pi + np.pi / 2) / 4.6
while x < S0("doors") + 1.6: q = np.clip((x - st0) / (S0("doors") - st0), 0, 1); add(echoed(heavy(), ((.09, .4), (.21, .25), (.4, .12))), x, .45 + .75 * q); add(clank(520), x + .12, .03); x += np.pi / 4.6
for x in np.arange(c2, S0("doors"), .42): add(zap(.12), x, .14); add(tick(420), x, .5)
walk(c2, S0("doors"), 12, .4); walk(S0("doors"), tin + .1, 12, .42)
add(chime(659.3, .9), dcl - .3, .14); add(chime(523.3, 1.1), dcl - .02, .14); add(hiss(1.2), dcl, .16); t = T(1.4); add(filt(nz(1.4), 120, 900) * np.sin(np.pi * t / 1.4) ** .5, dcl, .16); add(creak(1.2, 190), dcl + .05, .035)
add(whoosh(.5), tin - .1, .5); add(heavy(), tin + .3, 1.); add(clunk(), slam, 1.3); add(boom(1.6, 44), slam, .9); add(hiss(.8), slam + .05, .14)
for k in range(4): add(breath(.42, k % 2), slam + .5 + k * .46, .13)
fx *= 1 - .55 * env(S0("window"), S0("raise") + .1, .3)
beats(S0("window"), S0("never"), 1.0, .7, .2, .42); add(boom(2.4, 34), W("window", 5), .7); add(creak(1.7, 150), up + .05, .035); add(sting(), up + 1.0, .34); add(boom(2.4, 32), up + 1.0, 1.)
fx += (np.sin(2 * np.pi * 55 * tt) + .7 * np.sin(2 * np.pi * 58.3 * tt)) * .05 * env(up, go, .5); add(sting(), S0("never"), .12); add(boom(2.8, 30), E("never") + .06, .9)
mv = np.clip((tt - go) / 2.6, 0, 1) * np.clip((black - tt + .1) / 1.4, 0, 1); add(clunk(), go - .05, .8); add(hiss(1.3), go - .3, .14); fx += (noise(40, 420) * .22 + noise(400, 2600) * .035) * mv
x = go + .5; p = .62
while x < black - .3: q = mv[int(x * sr)]; add(clunk(), x, .3 * q); add(clunk(), x + .13, .22 * q); x += p; p = max(.34, p * .88)
add(echoed(horn(1.3, .94)), rear + .2, .12)
add(tick(500), black + .02, .3); add(breath(1.5, 1), black + .5, .34); add(breath(1.9, 0), black + 2.05, .36); add(breath(1.2, 1), black + 3.75, .3); add(boom(2.6, 32), black + 1.0, .6)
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
score *= 1 - .9 * env(E("never"), go, .15) - .95 * env(black - .3, 999, .3)
keysP(((E("run") + .05, 62), (E("face") + .05, 57), (E("still") + .1, 56), (E("window") + .05, 61), (E("voice") + .02, 63)))
rise(S0("back"), jump, (61, 62), .14); rise(ro, S0("doors"), (57, 58, 64), .12); rise(S0("doors"), slam, (60, 61, 67), .16); rise(S0("raise"), up + 1.0, (62, 63, 69), .14); rise(rear - .5, black, (50, 51, 57), .14)
for i, x in enumerate(np.arange(ro, slam, .21)): sadd(strings(hz((38, 38, 39, 38, 41, 38, 39, 37)[i % 8]), .2, 900), x, .12) # running pulse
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
