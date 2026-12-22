import json, numpy as np, soundfile as sf
vo, sr = sf.read("vo.wav"); tl = json.load(open("timeline.json"))
N = int(tl["duration"] * sr) + sr
out = np.zeros(N); out[:len(vo)] += vo
L = {l["key"]: l for l in tl["lines"]}
rng = np.random.default_rng(3)
def add(sig, t, g):
    i = int(t * sr); j = min(N, i + len(sig)); out[i:j] += sig[:j - i] * g
def tt(d): return np.arange(int(d * sr)) / sr
def squeak():
    t = tt(0.09); f = np.linspace(2100, 2700, len(t)) + 120 * np.sin(2 * np.pi * 40 * t)
    ph = 2 * np.pi * np.cumsum(f) / sr
    return (np.sin(ph) + 0.4 * np.sin(2 * ph)) * np.sin(np.pi * t / t[-1]) ** 2
def clink():
    t = tt(0.18); return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in [(3150, 1, 30), (5230, 0.6, 40), (7890, 0.4, 55)])
def buzz():
    t = tt(0.22); s = np.sign(np.sin(2 * np.pi * 330 * t)) * 0.6 + np.sign(np.sin(2 * np.pi * 220 * t)) * 0.4
    return s * np.minimum(1, (0.22 - t) * 40) * np.minimum(1, t * 200)
def beep():
    t = tt(0.12); return np.sin(2 * np.pi * 1850 * t) * np.minimum(1, (0.12 - t) * 60)
def thud():
    t = tt(0.25); return np.sin(2 * np.pi * 70 * t) * np.exp(-t * 18) + 0.2 * rng.standard_normal(len(t)) * np.exp(-t * 40)
def dur(k): return L[k]["end"] - L[k]["start"]
# cart squeaks: close-up half of "cart" and all of "cart2"
c = L["cart"]; s0 = c["start"] + 0.5 * dur("cart")
t = s0
while t < L["cart2"]["end"] + 0.1:
    add(squeak(), t, 0.10 + 0.03 * rng.random()); t += 0.16 + 0.04 * rng.random()
# coin clinks every 0.32 s
c = L["coins"]; t = c["start"] - 0.06 + 0.32
while t < c["end"] + 0.15: add(clink(), t, 0.16); t += 0.32
# self-checkout beeps + error buzzer
add(beep(), L["self"]["end"] - 0.1, 0.18)
for i in range(3): add(buzz(), L["robot"]["start"] - 0.05 + i * 0.75, 0.10)
add(beep(), L["employee"]["start"] + 0.45 * dur("employee"), 0.2)
add(beep(), L["employee"]["start"] + 0.45 * dur("employee") + 0.15, 0.2)
# bag drop and fridge
add(thud(), L["home"]["start"] + 1.5, 0.5)
add(thud(), L["nomilk"]["start"] + 0.05, 0.35)
out = out / np.abs(out).max() * 0.9
sf.write("mix.wav", out.astype(np.float32), sr)
print("ok", len(out) / sr)
