"""Build the soundtrack: VO + synthesized music bed (ducked) + SFX. All sounds are generated here
(no third-party music), so there are no licensing issues.
Usage: python mix_audio.py TIMELINE_JSON VO_WAV OUT_WAV
"""
import json, sys
import numpy as np, soundfile as sf

SR = 48000
timeline = json.load(open(sys.argv[1]))
vo, vsr = sf.read(sys.argv[2], dtype="float32")
# resample VO 24k -> 48k (linear; voice is band-limited so this is fine)
x_old = np.arange(len(vo)) / vsr
x_new = np.arange(int(len(vo) * SR / vsr)) / SR
vo = np.interp(x_new, x_old, vo).astype(np.float32)
total = len(vo) / SR + 0.4
N = int(total * SR)
t_all = np.arange(N) / SR


def note_freq(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


def pluck(freq, dur, vol):
    t = np.arange(int(dur * SR)) / SR
    tri = 2 * np.abs(2 * ((t * freq) % 1) - 1) - 1
    sine = np.sin(2 * np.pi * freq * t)
    env = np.exp(-t * 7) * np.minimum(1, t * 400)
    return ((0.55 * tri + 0.45 * sine) * env * vol).astype(np.float32)


def add(buf, sig, start):
    i = int(start * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(sig))
    buf[i:j] += sig[: j - i]


# ---------------------------------------------------------------- music bed (C - Am - F - G, 104 bpm)
music = np.zeros(N, dtype=np.float32)
beat = 60 / 104
chords = [[60, 64, 67, 72], [57, 60, 64, 69], [53, 57, 60, 65], [55, 59, 62, 67]]
bass = [36, 33, 29, 31]
pattern = [0, 2, 1, 3, 2, 1, 3, 2]
t = 0.0
bar = 0
while t < total:
    ch = chords[bar % 4]
    for k, step in enumerate(pattern):
        add(music, pluck(note_freq(ch[step] + 12), 0.5, 0.11), t + k * beat / 2)
    for k in range(4):
        b = np.sin(2 * np.pi * note_freq(bass[bar % 4] + 12) * np.arange(int(beat * SR)) / SR)
        env = np.exp(-np.arange(len(b)) / SR * 4)
        add(music, (b * env * 0.16).astype(np.float32), t + k * beat)
    # soft hi-hat ticks on offbeats
    for k in range(4):
        n = np.random.default_rng(bar * 10 + k).standard_normal(int(0.03 * SR)).astype(np.float32)
        n = np.diff(n, prepend=0) * np.exp(-np.arange(len(n)) / SR * 120)
        add(music, n * 0.03, t + k * beat + beat / 2)
    t += 4 * beat
    bar += 1

# ducking under the voice + silence for the dramatic pause before the reveal
env = np.zeros(N, dtype=np.float32)
env[: len(vo)] = np.abs(vo)
win = int(0.15 * SR)
smooth = np.convolve(env, np.ones(win) / win, mode="same")
duck = np.where(smooth > 0.01, 0.42, 1.0).astype(np.float32)
duck = np.convolve(duck, np.ones(win) / win, mode="same").astype(np.float32)
lines = {l["key"]: l for l in timeline["lines"]}
gate = np.ones(N, dtype=np.float32)
if "delay" in lines and "tickles" in lines:
    pause_a, pause_b = lines["delay"]["end"], lines["tickles"]["start"]
    gate[(t_all > pause_a - 0.6) & (t_all < pause_b)] = 0.0
gate = np.convolve(gate, np.ones(int(0.12 * SR)) / int(0.12 * SR), mode="same").astype(np.float32)
fade_in = np.clip(t_all / 0.3, 0, 1)
fade_out = np.clip((total - t_all) / 1.2, 0, 1)
music *= duck * gate * fade_in * fade_out * (0.35 if "l00" in lines else 0.55)

# ---------------------------------------------------------------- SFX
sfx = np.zeros(N, dtype=np.float32)
rng = np.random.default_rng(7)


def whoosh(dur=0.28, vol=0.12):
    n = rng.standard_normal(int(dur * SR)).astype(np.float32)
    # simple low-pass by cumulative averaging, swelling envelope
    n = np.convolve(n, np.ones(24) / 24, mode="same")
    e = np.sin(np.linspace(0, np.pi, len(n))) ** 2
    return n * e * vol


def tick(vol=0.25):
    tt = np.arange(int(0.04 * SR)) / SR
    return (np.sin(2 * np.pi * 2400 * tt) * np.exp(-tt * 160) * vol).astype(np.float32)


def boing(vol=0.35):
    tt = np.arange(int(0.45 * SR)) / SR
    f = 220 + 520 * np.exp(-tt * 9)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * np.exp(-tt * 6) * vol).astype(np.float32)


def pop(vol=0.3):
    tt = np.arange(int(0.12 * SR)) / SR
    f = 900 * np.exp(-tt * 25) + 300
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 30) * vol).astype(np.float32)


prev_scene = None
for key, l in lines.items():
    sc_ = l.get("scene", key)
    if key != "hook" and sc_ != prev_scene and prev_scene is not None:
        add(sfx, whoosh(), l["start"] - 0.25)
    prev_scene = sc_
if "l04" in lines:  # hard hat drops onto the new guy
    add(sfx, pop(0.3), lines["l04"]["end"] - 0.25)
if "delay" in lines:
    for k in range(5):
        add(sfx, tick(), lines["delay"]["start"] + 0.15 + k * 0.3)
if "tickles" in lines:
    add(sfx, boing(), lines["tickles"]["start"] - 0.02)
if "nothing" in lines:
    add(sfx, pop(0.22), lines["nothing"]["start"] + 0.95)
if "friends" in lines:
    add(sfx, pop(0.2), lines["friends"]["start"] + 0.3)
if "alarm" in lines:  # alarm beeps over the opening
    for k in range(6):
        tt = np.arange(int(0.09 * SR)) / SR
        add(sfx, (np.sign(np.sin(2 * np.pi * 1800 * tt)) * 0.06).astype(np.float32), 0.05 + k * 0.22)
if "gear" in lines:
    for k, dt in enumerate((0.9, 1.6, 2.3)):
        add(sfx, pop(0.2), lines["gear"]["start"] - 0.12 + dt)
if "nopause" in lines:
    add(sfx, boing(0.25), lines["nopause"]["start"] + 0.3)
if "next" in lines:
    for k in range(3):
        add(sfx, pop(0.2), lines["next"]["start"] - 0.12 + 0.5 + k * 0.45)
    add(sfx, boing(0.2), lines["next"]["start"] - 0.12 + 2.6)

# ---------------------------------------------------------------- mix
voice = np.zeros(N, dtype=np.float32)
voice[: len(vo)] = vo
mix = voice * 1.0 + music + sfx
mix /= max(1.0, np.max(np.abs(mix)) / 0.95)
stereo = np.stack([mix, mix], axis=1)
sf.write(sys.argv[3], stereo, SR)
print("mix", round(total, 2), "s")
