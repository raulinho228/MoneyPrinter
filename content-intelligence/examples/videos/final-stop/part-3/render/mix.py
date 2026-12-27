"""Part 3: voice, synthesised room ambience, effects and a quiet dark score (all generated here)."""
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
e = E("close"); WK = 3.5; tt = np.arange(N) / sr
dark = W("step", 9) - .05; on = W("back", 4) - .05; off = W("hide", 2) + .05; tin = W("enters") - .15; go = tin + .55; halt = W("stop", 2) - .05; halt = go + round((halt - go) * WK / np.pi) * np.pi / WK; shut = e + .45; flash = e + 1.3; black = e + 3.55; rin = L["inside"]["start"] - .06
env = lambda a, b, r=.08: np.clip((tt - a) / r, 0, 1) * np.clip((b - tt) / r, 0, 1)
def step(m=1): t = T(.2); return (np.sin(2 * np.pi * 82 * t) * np.exp(-t * 36) + .55 * filt(nz(.2), 300, 2600) * np.exp(-t * 42) + .25 * filt(nz(.2), 2500, 8000) * np.sin(np.pi * t / .2) ** 2) * m
def tick(f=2400): t = T(.05); return (np.sin(2 * np.pi * f * t) + .6 * filt(nz(.05), 2000, 7000)) * np.exp(-t * 130)
def rattle(): t = T(.09); return (sum(np.sin(2 * np.pi * f * t) for f in (1310, 2170, 3420)) / 3 + .8 * filt(nz(.09), 900, 5000)) * np.exp(-t * 46)
def creak(d, f=330, g=1): # rusty hinge: a wandering tone broken into small slips
    t = T(d); p = 2 * np.pi * np.cumsum(f + .35 * f * np.sin(2 * np.pi * .9 * t / d ** .5) + 28 * np.sin(2 * np.pi * 9 * t)) / sr; return (np.sin(p) + .5 * np.sin(2.02 * p) + .4 * np.sin(3.1 * p)) * (.3 + .7 * (np.sin(2 * np.pi * (24 * t + 3 * np.sin(5 * t))) > -.1)) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .7 * g
insd = env(rin, N / sr + 1); base = filt(nz(N / sr + .01)[:N], 40, 260); air = filt(nz(N / sr + .01)[:N], 300, 1400); br = .6 + .4 * np.sin(2 * np.pi * .13 * tt + 1) * np.sin(2 * np.pi * .057 * tt)
fx += (base * .13 + air * .032 * br) * (1 - .6 * insd) * np.minimum(1, tt / .5); fx += filt(nz(N / sr + .01)[:N], 90, 130) * .05 * insd # pipes hum
lamp = np.sin(2 * np.pi * 120 * tt) * .018 + np.sin(2 * np.pi * 240 * tt) * .008; fx += lamp * (env(.1, dark, .02) + env(on, rin, .02)) # lamp buzz, silent in the dark
def walk(a, b, k, g, z0=0., s=None):
    n0 = int(np.ceil(((a - z0) * k - np.pi / 2) / np.pi))
    while (n0 * np.pi + np.pi / 2) / k + z0 < b: add(step() if s is None else s(), (n0 * np.pi + np.pi / 2) / k + z0, g); n0 += 1
def heavy(): t = T(.45); return np.sin(2 * np.pi * (52 * t + 1.2 * (1 - np.exp(-t * 30)))) * np.exp(-t * 13) + .3 * filt(nz(.45), 120, 900) * np.exp(-t * 26) + .06 * filt(nz(.45), 1500, 5000) * np.exp(-((t - .16) / .05) ** 2)
walk(.12, E("still") - 1, 4.6, .34); add(step(1.3), W("step", 2) + .55, .55)
add(boom(1.9, 40), W("still") - .06, .55); add(boom(1.1, 88), dark, .75); add(tick(500), dark, .9); add(boom(2.0, 33), dark + .03, .7); d = .7; t = T(d); add(np.sin(2 * np.pi * (240 * t - 130 * t * t)) * np.exp(-t * 6), dark, .12)
a = dark + .5
while a < on - .2: add(beat(), a, .5); a += .64
add(whoosh(.8), dark + .7, .16) # something moves in the dark
for i, x in enumerate((0, .24, .48)): add(boom(.7, 100), on + x, .5 - .1 * i); add(tick(620), on + x, .7); add(zap(.16), on + x, .1)
add(boom(1.8, 42), W("back", 7) - .05, .6)
s0 = L["search"]["start"]; walk(s0 - .06, s0 + 1.0, 6, .3); add(tick(1900), s0 + .24, .5); add(rattle(), W("search", 7) - .1, .4); add(creak(1.1, 300), W("search", 7), .035)
add(creak(.6, 380), rin, .03); walk(rin + .1, rin + 1.2, 6, .32); add(whoosh(.6), W("inside", 2) - .15, .1)
for k_, i in (("every", 1), ("some", 0), ("some", 3), ("one", 3)): add(rustle(.3), W(k_, i) - .06, .05); add(boom(.8, 60), W(k_, i) - .06, .18)
yo = L["you"]["start"] - .06; add(boom(2.2, 38), yo, .85); t = T(1.6); add(sum(np.sin(2 * np.pi * f * t * (1 + .008 * np.sin(29 * t))) for f in (277, 415, 587, 831)) / 4 * np.minimum(1, t / .02) * np.exp(-t * 2.2), yo, .18)
add(boom(1.5, 44), W("under", 6) - .05, .45)
h0 = L["hear"]["start"]; walk(h0 - .55, h0 + 2.5, 5, .3, 0, heavy)
add(tick(1500), off, .8); add(boom(1.2, 48), off, .35); m0 = W("hide", 5) - .05; walk(m0, m0 + .75, 11, .26, m0); add(rustle(.4), m0 + .6, .08)
t = T(go - m0 + 9); bre = filt(nz(len(t) / sr + .001)[:len(t)], 500, 3200) * np.clip(np.sin(2 * np.pi * .62 * t), 0, 1) ** 1.5; add(bre, m0 + 1.1, .028) # held breath, close to the ear
add(rattle(), tin - .12, .45); add(boom(.3, 130), tin - .08, .35); add(creak(1.3, 250), tin, .05); add(boom(2.0, 36), W("enters", 1), .55)
walk(go, halt - .1, WK, .85, go, heavy)
for x in (go + 2.3, go + 5.1, go + 7.6): add(creak(.35, 190), x, .018) # floor
for i in range(int((L["whisper"]["start"] - go) / .7)): add(beat(), go + .3 + i * .7, .22 + .012 * i)
add(boom(1.6, 34), L["whisper"]["start"] - .05, .35); add(heavy(), halt, .9)
c0 = W("close"); add(creak(shut - c0, 270), c0, .055); add(boom(.9, 80), shut, .8); add(rattle(), shut + .02, .5); add(boom(1.8, 34), shut + .03, .5)
add(tick(2600), flash, 1.); add(filt(nz(.09), 1500, 9000) * np.exp(-T(.09) * 40), flash + .05, .5); t = T(1.5); add(np.sin(2 * np.pi * (2600 * t + 2100 * t * t * .5)) * np.minimum(1, t / .1) * np.exp(-t * 1.6), flash + .08, .025); add(boom(2.4, 38), flash, .9)
t = T(2.2); add(sum(np.sin(2 * np.pi * f * t * (1 + .01 * np.sin(31 * t))) for f in (311, 466, 622, 831, 1175)) / 5 * np.minimum(1, t / .015) * np.exp(-t * 1.5), flash, .32); add(rustle(.35), flash + .52, .16); add(step(), flash + .84, .22)
add(boom(3, 30), black, .6)
for i in range(3): add(beat(), black + .35 + i * .5, .4 - .1 * i)
# score: detuned low strings, a few soft piano notes, a riser into the last reveal
score = np.zeros(N)
def sadd(s, t, g):
    i = max(0, int(t * sr)); j = min(N, i + len(s)); score[i:j] += s[:max(0, j - i)] * g
def strings(f, d, bright=700):
    t = T(d); x = sum(np.sin(2 * np.pi * f * h * (1 + dt) * t + rng.random() * 6 + .25 * np.sin(2 * np.pi * (4.3 + rng.random()) * t)) / h ** 1.35 * np.exp(-(f * h / bright) ** 2 / 2) for h in range(1, 9) for dt in (-.0035, 0, .0029)); return x / 4 * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .6
def piano(f, d=3.6): t = T(d); return sum(np.sin(2 * np.pi * f * h * (1 + .0004 * h * h) * t) * np.exp(-t * (1.1 + .75 * h)) / h ** 1.5 for h in range(1, 7)) * np.minimum(1, t / .006)
hz = lambda n: 440 * 2 ** ((n - 69) / 12); seg = shut / 9
for i, ch in enumerate(((38, 45, 50), (37, 44, 52), (38, 45, 53), (36, 43, 51), (34, 41, 50), (33, 40, 49), (32, 39, 49), (31, 38, 46), (30, 37, 48))):
    for n in ch: sadd(strings(hz(n), seg * 1.35, 480 + 45 * i), i * seg - .3, .055 + .006 * i)
score *= 1 - .75 * env(dark, on, .05) # the music drops away with the lights
for t0, n in ((E("slow") + .05, 62), (E("still") + .05, 56), (E("back") + .05, 65), (E("search") + .05, 57), (W("inside", 7), 69), (E("every") + .05, 62), (E("some") + .05, 63), (E("you") + .1, 56), (E("under") + .05, 61)): sadd(piano(hz(n)), t0, .16); sadd(piano(hz(n - 12)), t0, .1)
def rise(a, b, ns, g): d = b - a; t = T(d); sadd(sum(strings(hz(n), d, 1300) for n in ns) * (t / d) ** 2, a, g)
rise(.6, dark, (61, 62), .11); rise(W("one", 3), yo, (60, 61), .1); rise(W("walk"), L["whisper"]["start"] - .1, (61, 62, 68), .1); rise(c0, shut, (62, 63), .12)
w = np.zeros(int(1.6 * sr)); w[(rng.random(500) ** 2 * len(w)).astype(int)] = rng.normal(0, 1, 500); w *= np.exp(-np.arange(len(w)) / sr * 3.2); nn = 2 ** int(np.ceil(np.log2(N + len(w)))); wet = np.fft.irfft(np.fft.rfft(score, nn) * np.fft.rfft(w, nn), nn)[:N]; score = score + .10 * wet
fx += score * .8
v = np.zeros(N); v[:min(N, len(vo))] = vo[:N]; env2 = np.convolve(np.abs(v), np.ones(2400) / 2400, "same"); duck = 1 - .64 * np.clip(env2 / .1, 0, 1)
for k_, g_ in (("whisper", .55), ("enters", .75)):
    duck *= 1 - (1 - g_) * env(L[k_]["start"] - .1, L[k_]["end"] + .05, .15)
out = v + fx * duck * .6; fade = int(.12 * sr); out[-fade:] *= np.linspace(1, .0, fade)
sf.write("mix.wav", (out / np.abs(out).max() * .92).astype(np.float32), sr); print("speech/bed dB", round(20 * np.log10(np.sqrt(np.mean(v[env2 > .02] ** 2)) / np.sqrt(np.mean((fx * duck * .6)[env2 > .02] ** 2))), 1), "dark", round(dark,2), "on", round(on,2), "halt", round(halt,2), "flash", round(flash,2), "black", round(black,2))
vb = filt(v, 300, 4000) ; bb = fx * duck * .6
def band(x): X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / sr); X[(f < 300) | (f > 4000)] = 0; return np.fft.irfft(X, len(x))
vb, bb = band(v), band(bb)
for k_ in L:
    a, z = int(L[k_]["start"] * sr), int(L[k_]["end"] * sr); print(k_, round(20 * np.log10(np.sqrt(np.mean(vb[a:z] ** 2)) / np.sqrt(np.mean(bb[a:z] ** 2))), 1), end="; ")
