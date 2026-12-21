"""Stick-figure cartoon style: 'Day in the Life: Construction Worker' dialogue short.
Usage: python render_sk.py TIMELINE FONT_DIR OUT.mp4 [--preview t ...]
World is 1080x1920 units. Backgrounds are pre-drawn at 3x; frames are drawn at 2x and downsampled.
"""
import json, math, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
S = 2                      # frame supersampling
BS = 3                     # background scale
BLACK, WHITE = (20, 20, 22), (255, 255, 255)
HAT, HAT_L, HAT_D = (240, 150, 40), (250, 200, 120), (200, 110, 20)
LIME, STRIPE, STRIPE_L = (180, 240, 60), (235, 120, 40), (200, 200, 205)
FLOOR = (232, 205, 160)
FONT_DIR = "."
_fonts = {}


def font(size):
    key = int(size)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(FONT_DIR + "/CourierPrime-BoldItalic.ttf", key)
    return _fonts[key]


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def lerp(a, b, x):
    return a + (b - a) * x


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_back(x):
    x = clamp(x)
    return 1 + 2.70158 * (x - 1) ** 3 + 1.70158 * (x - 1) ** 2


# ------------------------------------------------------------------ hand-drawn helpers (background, 3x)
def jline(d, pts, width, fill=BLACK, sc=BS, jitter=2.0, seed=0):
    rnd = random.Random(seed)
    out = []
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 40))
        for k in range(n + (1 if i == len(pts) - 2 else 0)):
            f = k / n
            out.append(((lerp(x0, x1, f) + rnd.uniform(-jitter, jitter)) * sc, (lerp(y0, y1, f) + rnd.uniform(-jitter, jitter)) * sc))
    d.line(out, fill=fill, width=int(width * sc), joint="curve")


def bb(x0, y0, x1, y1, sc):
    return [x0 * sc, y0 * sc, x1 * sc, y1 * sc]


def block_wall(d, x0, y0, x1, y1, base, seed, sc=BS, bw=270, bh=135):
    rnd = random.Random(seed)
    d.rectangle(bb(x0, y0, x1, y1, sc), fill=base)
    row = 0
    y = y1
    while y > y0 - bh:
        off = (row % 2) * bw / 2
        x = x0 - off
        while x < x1:
            shade = rnd.randint(-6, 6)
            col = tuple(clamp(c + shade, 0, 255) for c in base)
            rx0, ry0, rx1, ry1 = max(x, x0) + 3, max(y - bh, y0) + 3, min(x + bw, x1) - 3, y - 3
            if rx1 > rx0 and ry1 > ry0:
                d.rectangle(bb(rx0, ry0, rx1, ry1, sc), fill=tuple(int(c) for c in col))
            x += bw
        jline(d, [(x0, y), (x1, y)], 4, fill=(150, 150, 150), sc=sc, seed=seed + row)
        x = x0 - off
        while x < x1:
            if x > x0:
                jline(d, [(x, max(y - bh, y0)), (x, y)], 4, fill=(150, 150, 150), sc=sc, seed=seed + row * 31 + int(x))
            x += bw
        y -= bh
        row += 1


def shadow(img, poly, alpha=60, sc=BS):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).polygon([(x * sc, y * sc) for x, y in poly], fill=(60, 60, 70, alpha))
    layer = layer.filter(ImageFilter.GaussianBlur(10 * sc))
    img.paste(layer, (0, 0), layer)


def floor(d, y, sc=BS, col=FLOOR, seed=3):
    rnd = random.Random(seed)
    d.rectangle(bb(0, y, W, H + 200, sc), fill=col)
    for _ in range(40):
        x, yy = rnd.uniform(0, W), rnd.uniform(y + 30, H + 150)
        r = rnd.uniform(20, 80)
        d.ellipse(bb(x - r, yy - r * 0.3, x + r, yy + r * 0.3, sc), fill=tuple(c - rnd.randint(6, 18) for c in col))
    jline(d, [(0, y), (W, y)], 6, sc=sc, seed=seed)


def props_bucket(d, x, y, sc=BS):
    d.rounded_rectangle(bb(x - 80, y - 120, x + 80, y, sc), radius=20 * sc, fill=(175, 178, 182), outline=BLACK, width=6 * sc)
    d.ellipse(bb(x - 80, y - 140, x + 80, y - 100, sc), fill=(130, 132, 136), outline=BLACK, width=6 * sc)


def props_cone(d, x, y, sc=BS):
    d.polygon([((x - 70) * sc, y * sc), ((x + 70) * sc, y * sc), ((x + 18) * sc, (y - 190) * sc), ((x - 18) * sc, (y - 190) * sc)], fill=HAT, outline=BLACK, width=6 * sc)
    d.polygon([((x - 45) * sc, (y - 70) * sc), ((x + 45) * sc, (y - 70) * sc), ((x + 34) * sc, (y - 110) * sc), ((x - 34) * sc, (y - 110) * sc)], fill=WHITE)
    d.rectangle(bb(x - 90, y - 15, x + 90, y + 10, sc), fill=HAT_D, outline=BLACK, width=5 * sc)


def props_paper(d, x, y, sc=BS):
    d.polygon([((x - 120) * sc, y * sc), ((x + 110) * sc, (y - 30) * sc), ((x + 140) * sc, (y + 50) * sc), ((x - 90) * sc, (y + 80) * sc)], fill=(245, 245, 240), outline=BLACK, width=4 * sc)
    for i in range(3):
        d.line([((x - 70 + i * 10) * sc, (y + 15 + i * 18) * sc), ((x + 80 + i * 10) * sc, (y - 5 + i * 18) * sc)], fill=(120, 150, 200), width=3 * sc)


def props_bricks(d, x, y, sc=BS):
    for i, (dx, dy) in enumerate([(0, 0), (90, 0), (45, -50)]):
        d.rectangle(bb(x + dx - 40, y + dy - 45, x + dx + 40, y + dy, sc), fill=(190, 80, 60), outline=BLACK, width=5 * sc)


def sky(d, top, bot, y1, sc=BS):
    for y in range(0, int(y1 * sc), 6):
        k = y / (y1 * sc)
        d.rectangle([0, y, W * sc, y + 6], fill=tuple(int(lerp(top[i], bot[i], k)) for i in range(3)))


def crane(d, x, y, sc=BS, col=(245, 195, 40)):
    jline(d, [(x, y), (x, y - 700)], 22, fill=col, sc=sc, seed=11)
    jline(d, [(x - 160, y - 700), (x + 520, y - 700)], 18, fill=col, sc=sc, seed=12)
    for i in range(8):
        jline(d, [(x - 15, y - i * 85), (x + 15, y - i * 85 - 60)], 6, fill=col, sc=sc, seed=20 + i)
    jline(d, [(x + 420, y - 700), (x + 420, y - 520)], 4, fill=BLACK, sc=sc, seed=30)


def make_backgrounds():
    bgs = {}
    # wall corner (main)
    img = Image.new("RGB", (W * BS, (H + 200) * BS))
    d = ImageDraw.Draw(img)
    block_wall(d, 0, -100, 800, 1440, (226, 226, 223), 1)
    block_wall(d, 800, -100, W, 1440, (205, 205, 203), 2, bw=200)
    jline(d, [(800, -100), (800, 1440)], 7, seed=5)
    floor(d, 1440)
    shadow(img, [(1080, -100), (1080, 1440), (250, 1440), (900, -100)], alpha=70)
    d = ImageDraw.Draw(img)
    props_bucket(d, 110, 1700)
    props_paper(d, 820, 1620)
    props_cone(d, 1010, 1640)
    props_bricks(d, 300, 1540)
    bgs["wall"] = img
    # slab day (rebar), sky + crane
    img = Image.new("RGB", (W * BS, (H + 200) * BS))
    d = ImageDraw.Draw(img)
    sky(d, (120, 180, 240), (205, 228, 248), 1150)
    crane(d, 820, 1150)
    block_wall(d, 0, 900, 1080, 1150, (210, 210, 206), 7)
    jline(d, [(0, 900), (1080, 900)], 6, seed=8)
    floor(d, 1150, col=(200, 175, 140), seed=9)
    for i in range(11):
        x = 40 + i * 100
        jline(d, [(x, 1200), (x - 60 + i * 12, 2100)], 9, fill=(160, 85, 50), seed=40 + i)
    for j in range(8):
        y = 1230 + j * 110
        jline(d, [(0, y), (W, y)], 9, fill=(160, 85, 50), seed=60 + j)
    bgs["slab"] = img
    # tailgate
    img = Image.new("RGB", (W * BS, (H + 200) * BS))
    d = ImageDraw.Draw(img)
    sky(d, (100, 170, 240), (200, 228, 250), 1250)
    crane(d, 150, 1250)
    floor(d, 1250, col=(215, 190, 150), seed=13)
    d.rounded_rectangle(bb(60, 1150, 1020, 1430, BS), radius=30 * BS, fill=(60, 110, 190), outline=BLACK, width=8 * BS)
    d.rectangle(bb(60, 1150, 1020, 1200, BS), fill=(40, 80, 150), outline=BLACK, width=6 * BS)
    for wx in (220, 860):
        d.ellipse(bb(wx - 110, 1360, wx + 110, 1580, BS), fill=(40, 40, 45), outline=BLACK, width=8 * BS)
        d.ellipse(bb(wx - 45, 1425, wx + 45, 1515, BS), fill=(170, 170, 175), outline=BLACK, width=5 * BS)
    bgs["tailgate"] = img
    # sunset, finished slab
    img = Image.new("RGB", (W * BS, (H + 200) * BS))
    d = ImageDraw.Draw(img)
    sky(d, (90, 70, 150), (255, 160, 110), 1150)
    d.ellipse(bb(380, 900, 700, 1220, BS), fill=(255, 210, 120))
    crane(d, 860, 1150, col=(70, 50, 80))
    block_wall(d, 0, 820, 300, 1150, (190, 170, 170), 15)
    jline(d, [(0, 820), (300, 820), (300, 1150)], 6, seed=16)
    floor(d, 1150, col=(175, 175, 182), seed=17)
    for y in (1350, 1600, 1850):
        jline(d, [(0, y), (W, y + 30)], 4, fill=(140, 140, 150), seed=y)
    bgs["sunset"] = img
    return bgs


# ------------------------------------------------------------------ camera
class Cam:
    def __init__(self, cx, cy, z):
        self.cx, self.cy, self.z = cx, cy, z

    def p(self, x, y):
        return ((x - self.cx) * self.z + W / 2) * S, ((y - self.cy) * self.z + H / 2) * S

    def r(self, v):
        return v * self.z * S


def draw_bg(img, bg, cam):
    # world rect visible
    wx0 = cam.cx - W / 2 / cam.z
    wy0 = cam.cy - H / 2 / cam.z
    crop = bg.crop((int(wx0 * BS), int(wy0 * BS), int((wx0 + W / cam.z) * BS), int((wy0 + H / cam.z) * BS)))
    img.paste(crop.resize((W * S, H * S), Image.BILINEAR))


# ------------------------------------------------------------------ characters
def stick(d, cam, x, foot_y, who, t, talk=0.0, hat=True, mood="flat", pose="stand", look=0.0, arms=None, h=1.0):
    """who: 'vet' (mustache) or 'new'. mood: flat, worried, happy, tired, shout. pose: stand, lean, slump."""
    P, R = cam.p, cam.r
    lw = 9
    bob = math.sin(t * 2.2 + (0 if who == "vet" else 1.3)) * 4 + talk * 6 * math.sin(t * 18)
    hip = (x, foot_y - 300 * h)
    neck = (x + (12 if pose == "lean" else 0), foot_y - 560 * h + bob)
    if pose == "slump":
        neck = (x + 20, foot_y - 500 * h + bob)
    head_c = (neck[0] + look * 10, neck[1] - 125 * h)
    hr = 125 * h
    # legs
    lk = 8 * math.sin(t * 1.5) if pose == "stand" else 0
    for side in (-1, 1):
        knee = (hip[0] + side * 30, hip[1] + 150 * h)
        foot = (hip[0] + side * 55 + lk * side, foot_y)
        d.line([P(*hip), P(*knee), P(*foot)], fill=BLACK, width=int(R(lw)), joint="curve")
        d.line([P(foot[0], foot[1]), P(foot[0] + side * 40, foot[1])], fill=BLACK, width=int(R(lw + 3)))
    # arms (shoulder -> elbow -> hand); arms param: (left_angle, right_angle) in degrees of upper arm from down
    sh_y = neck[1] + 45 * h
    gest = talk * 25 * math.sin(t * 6)
    la, ra = arms if arms else (20 + gest, -20 - gest * 0.5)
    hands = []
    for side, ang in ((-1, la), (1, ra)):
        sh = (neck[0] + side * 45 * h, sh_y)
        a = math.radians(ang) * side * -1
        el = (sh[0] + side * 30 * h + math.sin(math.radians(ang)) * -side * 0, sh[1] + 130 * h)
        el = (sh[0] - math.sin(a) * 130 * h * side * -1 + side * 25 * h, sh[1] + math.cos(math.radians(ang)) * 130 * h)
        hand = (el[0] + side * 20 * h - math.sin(math.radians(ang)) * 40 * side, el[1] + 120 * h * math.cos(math.radians(ang * 1.4)))
        hands.append(hand)
        d.line([P(*sh), P(*el), P(*hand)], fill=BLACK, width=int(R(lw)), joint="curve")
    # vest (long, lime) over torso
    vt = neck[1] + 20 * h
    vb = hip[1] + 110 * h
    vx = neck[0]
    vest = [(vx - 70 * h, vt), (vx + 70 * h, vt), (vx + 85 * h, vb), (vx - 85 * h, vb)]
    d.polygon([P(*p) for p in vest], fill=LIME, outline=BLACK, width=int(R(6)))
    for yy in (vt + 0.45 * (vb - vt), vt + 0.75 * (vb - vt)):
        d.line([P(vx - 80 * h, yy), P(vx + 80 * h, yy)], fill=STRIPE, width=int(R(24 * h)))
        d.line([P(vx - 80 * h, yy), P(vx + 80 * h, yy)], fill=STRIPE_L, width=int(R(8 * h)))
    for side in (-1, 1):
        d.line([P(vx + side * 40 * h, vt), P(vx + side * 50 * h, vb)], fill=STRIPE, width=int(R(22 * h)))
        d.line([P(vx + side * 40 * h, vt), P(vx + side * 50 * h, vb)], fill=STRIPE_L, width=int(R(7 * h)))
    d.line([P(vx - 70 * h, vt), P(vx, vt + 70 * h), P(vx + 70 * h, vt)], fill=BLACK, width=int(R(6)))
    # hands on top (dots)
    for hx, hy in hands:
        d.ellipse([*P(hx - 13, hy - 13), *P(hx + 13, hy + 13)], fill=BLACK)
    # head
    cx, cy = head_c
    d.ellipse([*P(cx - hr, cy - hr), *P(cx + hr, cy + hr)], fill=WHITE, outline=BLACK, width=int(R(9)))
    # eyes
    blink = (t * 0.37 + (0.5 if who == "new" else 0)) % 1 < 0.035
    ex_off = look * 14
    for side in (-1, 1):
        ex, ey = cx + side * 42 * h + ex_off, cy - 5 * h
        if blink or mood == "tired":
            d.line([P(ex - 20, ey), P(ex + 20, ey)], fill=BLACK, width=int(R(7)))
        else:
            rx, ry = 22 * h, (34 if mood != "shout" else 38) * h
            d.ellipse([*P(ex - rx, ey - ry), *P(ex + rx, ey + ry)], fill=BLACK)
            d.ellipse([*P(ex - rx * 0.1 + 6, ey - ry * 0.55), *P(ex + rx * 0.45 + 6, ey - ry * 0.1)], fill=WHITE)
        # eyebrows
        tilt = {"flat": 6, "worried": -14, "happy": 0, "tired": 10, "shout": 18}[mood] * side
        d.line([P(ex - 26, ey - 52 * h + tilt * 0.3 * side * -1 - tilt * 0.5), P(ex + 26, ey - 52 * h + tilt * 0.5 * -1 + tilt * 0.3 * side)],
               fill=BLACK, width=int(R(9)))
    # mouth
    my = cy + 62 * h
    open_ = talk
    if mood == "happy" and open_ < 0.2:
        d.arc([*P(cx - 32, my - 25), *P(cx + 32, my + 15)], 20, 160, fill=BLACK, width=int(R(6)))
    elif open_ > 0.12:
        d.ellipse([*P(cx - 18 - 8 * open_, my - 14 * open_ - 4), *P(cx + 18 + 8 * open_, my + 18 * open_ + 4)], fill=BLACK)
    else:
        d.line([P(cx - 18, my), P(cx + 18, my + (4 if mood == "worried" else 0))], fill=BLACK, width=int(R(6)))
    if who == "vet":
        mx, myy = cx, cy + 38 * h
        d.polygon([P(mx - 58, myy + 18), P(mx - 30, myy - 6), P(mx, myy + 4), P(mx + 30, myy - 6), P(mx + 58, myy + 18),
                   P(mx + 20, myy + 14), P(mx, myy + 20), P(mx - 20, myy + 14)], fill=BLACK)
    # hard hat
    if hat:
        hy = cy - hr * 0.35 if hat is True else hat
        d.chord([*P(cx - hr * 1.0, hy - hr * 0.95), *P(cx + hr * 1.0, hy + hr * 0.95)], 180, 360, fill=HAT, outline=BLACK, width=int(R(8)))
        d.line([P(cx - hr * 0.15, hy - hr * 0.9), P(cx - hr * 0.15, hy)], fill=HAT_L, width=int(R(20)))
        d.line([P(cx + hr * 0.25, hy - hr * 0.85), P(cx + hr * 0.25, hy)], fill=HAT_L, width=int(R(14)))
        d.rounded_rectangle([*P(cx - hr * 1.15, hy - 8), *P(cx + hr * 1.15, hy + 16)], radius=int(R(10)), fill=HAT_D, outline=BLACK, width=int(R(6)))
    return hands


# ------------------------------------------------------------------ text
def outlined(d, x, y, text, size, fill=WHITE):
    f = font(size * S)
    lines = text.split("\n")
    for i, line in enumerate(lines):
        l, t_, r, b = d.textbbox((0, 0), line, font=f, stroke_width=int(6 * S))
        d.text((x * S - (r - l) / 2 - l, y * S + i * size * 1.15 * S - (b - t_) / 2 - t_), line, font=f, fill=fill,
               stroke_width=int(6 * S), stroke_fill=BLACK)


def wrap(text, max_chars=22):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > max_chars and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    return lines


def caption(d, line, t):
    if not (line["start"] - 0.05 <= t <= line["end"] + 0.25):
        return
    lines = wrap(line["text"])
    # show two caption lines at a time, advancing through the sentence
    pairs = [lines[i:i + 2] for i in range(0, len(lines), 2)]
    total = sum(len(" ".join(p)) for p in pairs)
    acc, k = 0, 0
    pos = clamp((t - line["start"]) / max(0.1, line["end"] - line["start"])) * total
    for i, p in enumerate(pairs):
        acc += len(" ".join(p))
        if pos <= acc:
            k = i
            break
        k = i
    outlined(d, 540, 1500, "\n".join(pairs[k]), 62)


# ------------------------------------------------------------------ shots
CHAR_X = {"vet": 330, "new": 760}
FOOT = {"wall": 1560, "slab": 1500, "tailgate": 1190, "sunset": 1520}


def camera_for(line, t, lt):
    scene, shot = line["scene"], line["shot"]
    foot = FOOT[scene]
    if shot == "wide":
        return fit(Cam(545, foot - 470, 1.15 + 0.01 * lt))
    if shot == "camera":
        return fit(Cam(CHAR_X["vet"] + 60, foot - 440, 1.45 + 0.04 * lt))
    who = shot
    return fit(Cam(CHAR_X[who], foot - 430, 1.35 + 0.015 * lt))


def fit(cam):
    hw, hh = W / 2 / cam.z, H / 2 / cam.z
    cam.cx = clamp(cam.cx, hw, W - hw)
    cam.cy = clamp(cam.cy, hh, H + 200 - hh)
    return cam


def env_at(line, t):
    i = int((t - line["start"]) * FPS)
    e = line["env"]
    return e[i] if 0 <= i < len(e) else 0.0


def render_frame(t, lines, total, bgs):
    idx = 0
    for i, l in enumerate(lines):
        if t >= l["start"] - 0.1:
            idx = i
    line = lines[idx]
    lt = t - line["start"]
    cam = camera_for(line, t, lt)
    img = Image.new("RGB", (W * S, H * S))
    draw_bg(img, bgs[line["scene"]], cam)
    d = ImageDraw.Draw(img)
    scene, foot = line["scene"], FOOT[line["scene"]]
    talk = {spk: (env_at(line, t) if line["speaker"] == spk else 0.0) for spk in ("vet", "new")}
    li = idx
    # NEW guy has no hard hat until line 4 ends (hat drops in during line 4)
    new_hat = True
    if li < 4:
        new_hat = False
    elif li == 4:
        drop = clamp((t - (line["end"] - 0.6)) / 0.35)
        if drop <= 0:
            new_hat = False
        else:
            new_hat = foot - 560 - 125 - 125 * 0.35 - (1 - ease_out(drop)) * 700
    moods = {"vet": "flat", "new": "worried"}
    poses = {"vet": "stand", "new": "stand"}
    arms = {"vet": None, "new": None}
    if scene == "tailgate":
        poses["new"] = "slump"
        moods["new"] = "tired"
    if li in (9, 12):
        moods["new"] = "shout"
    if li in (15, 16):
        moods = {"vet": "happy", "new": "happy"}
    if li == 0:
        arms["vet"] = (60, -20)  # finger up: rule one
    if li == 17:
        moods["vet"] = "happy"
        arms["vet"] = (20, -100 + 15 * math.sin(t * 6))
    if scene == "slab" and li >= 9:
        # concrete truck + pour
        k = ease_out((t - lines[9]["start"]) / 1.4)
        tx = lerp(1500, 860, k)
        draw_truck(d, cam, tx, foot - 40, t)
        if li >= 10:
            pour = clamp((t - lines[10]["start"]) / 6.0)
            pts = [(1080, foot - 40), (lerp(1080, 0, pour), foot - 40), (lerp(1080, 0, pour), H + 100), (1080, H + 100)]
            d.polygon([cam.p(*p) for p in pts], fill=(160, 160, 165))
            d.line([cam.p(lerp(1080, 0, pour), foot - 40), cam.p(lerp(1080, 0, pour) - 30, H + 100)], fill=BLACK, width=int(cam.r(6)))
    for who in ("vet", "new"):
        fy = foot
        stick(d, cam, CHAR_X[who] + (0 if not (li == 17 and who == "new") else 0), fy, who, t, talk=talk[who],
              hat=(True if who == "vet" else new_hat), mood=moods[who], pose=poses[who],
              look=(1 if who == "vet" else -1) if line["shot"] != "camera" else 0, arms=arms[who])
    if li == 14 or li == 13:
        # sandwich in vet's hand area
        sx, sy = CHAR_X["vet"] + 120, foot - 300
        d.rounded_rectangle([*cam.p(sx - 50, sy - 20), *cam.p(sx + 50, sy + 20)], radius=int(cam.r(10)), fill=(240, 205, 130), outline=BLACK, width=int(cam.r(5)))
    # title + clock (fixed, like the reference style)
    outlined(d, 540, 215, "Day in the Life:\nConstruction Worker", 66)
    outlined(d, 540, 115, line["clock"], 44, fill=(255, 220, 90))
    if li == 17 and lt > 1.0:
        k = ease_back((lt - 1.0) / 0.4)
        bx0, by0, bx1, by1 = 470, 1060 - 30 * k, 1060, 1330
        d.rounded_rectangle([bx0 * S, by0 * S, bx1 * S, by1 * S], radius=30 * S, fill=WHITE, outline=BLACK, width=7 * S)
        f = font(40 * S)
        for i, txt in enumerate(["Comment the next job", "We use your idea?", "Your name's in it"]):
            l, t_, r, b = d.textbbox((0, 0), txt, font=f)
            d.text((765 * S - (r - l) / 2, (by0 + 35 + i * 75) * S), txt, font=f, fill=BLACK)
    caption(d, line, t)
    return img.resize((W, H), Image.LANCZOS)


def draw_truck(d, cam, x, y, t):
    P, R = cam.p, cam.r
    d.rounded_rectangle([*P(x - 60, y - 160), *P(x + 520, y)], radius=int(R(20)), fill=(230, 232, 238), outline=BLACK, width=int(R(8)))
    d.rounded_rectangle([*P(x - 60, y - 380), *P(x + 150, y - 150)], radius=int(R(30)), fill=(230, 80, 60), outline=BLACK, width=int(R(8)))
    d.rounded_rectangle([*P(x - 30, y - 350), *P(x + 100, y - 250)], radius=int(R(14)), fill=(170, 215, 245), outline=BLACK, width=int(R(6)))
    d.ellipse([*P(x + 170, y - 430), *P(x + 520, y - 140)], fill=(185, 188, 195), outline=BLACK, width=int(R(8)))
    for i in range(3):
        a = t * 3 + i * 2.1
        xx = x + 345 + 140 * math.cos(a)
        d.line([P(xx, y - 420), P(xx - 50, y - 150)], fill=BLACK, width=int(R(6)))
    for wx in (40, 270, 440):
        d.ellipse([*P(x + wx - 60, y - 40), *P(x + wx + 60, y + 80)], fill=(40, 40, 45), outline=BLACK, width=int(R(6)))


def main():
    global FONT_DIR
    tl = json.load(open(sys.argv[1]))
    FONT_DIR = sys.argv[2]
    out = sys.argv[3]
    lines, total = tl["lines"], tl["duration"]
    bgs = make_backgrounds()
    if "--preview" in sys.argv:
        for s in sys.argv[sys.argv.index("--preview") + 1:]:
            render_frame(float(s), lines, total, bgs).save(f"{out}_{float(s):05.2f}.png")
        return
    n = int(math.ceil(total * FPS))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                           "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(render_frame(i / FPS, lines, total, bgs).tobytes())
    ff.stdin.close()
    ff.wait()
    print("done", out)


if __name__ == "__main__":
    main()
