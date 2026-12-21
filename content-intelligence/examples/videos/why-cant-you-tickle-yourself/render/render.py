"""Render the animated 'Why you can't tickle yourself' short (1080x1920, 30 fps).

Usage: python render.py TIMELINE_JSON OUT_MP4_NO_AUDIO [--preview SECONDS...]
Draws at 2x and downsamples for clean edges. Frames are piped to ffmpeg.
"""
import json, math, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, S = 1080, 1920, 30, 2
SW, SH = W * S, H * S

# ------------------------------------------------------------------ palette & fonts
BG_TOP, BG_BOT = (14, 20, 44), (32, 22, 70)
WHITE, INK = (255, 255, 255), (24, 22, 40)
CORAL, YELLOW, MINT, PINK, LILAC = (255, 107, 87), (255, 210, 63), (79, 227, 193), (255, 140, 180), (167, 139, 250)
SKIN, SKIN_D = (255, 205, 168), (226, 160, 120)
SHIRT, SHIRT_D = (79, 140, 255), (52, 100, 205)
FONT_BLACK = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
FONT_BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
_fonts = {}


def font(path, size):
    key = (path, size)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(path, int(size * S))
    return _fonts[key]


# ------------------------------------------------------------------ easing
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_in_out(x):
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_back(x):
    x = clamp(x)
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def lerp(a, b, x):
    return a + (b - a) * x


def P(x, y):
    return (x * S, y * S)


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


# ------------------------------------------------------------------ background
def make_bg():
    bg = Image.new("RGB", (SW, SH))
    d = ImageDraw.Draw(bg)
    for y in range(SH):
        k = y / SH
        d.line([(0, y), (SW, y)], fill=tuple(int(lerp(BG_TOP[i], BG_BOT[i], k)) for i in range(3)))
    return bg


BG = None


def draw_bg(img, t):
    img.paste(BG)
    glow = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    for i, (cx, cy, r, col) in enumerate([(200, 500, 260, LILAC), (900, 1300, 320, CORAL), (540, 1750, 240, MINT)]):
        ox = 40 * math.sin(t * 0.4 + i * 2)
        oy = 30 * math.cos(t * 0.33 + i)
        g.ellipse(box(cx + ox - r, cy + oy - r, cx + ox + r, cy + oy + r), fill=col + (34,))
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    img.paste(glow, (0, 0), glow)


# ------------------------------------------------------------------ text helpers
def text_center(d, cx, cy, text, size, fill=WHITE, path=FONT_BLACK, stroke=0, stroke_fill=INK):
    f = font(path, size)
    l, t, r, b = d.textbbox((0, 0), text, font=f, stroke_width=int(stroke * S))
    d.text((cx * S - (r - l) / 2 - l, cy * S - (b - t) / 2 - t), text, font=f, fill=fill,
           stroke_width=int(stroke * S), stroke_fill=stroke_fill)


def headline(img, text, p, y=330, size=74, color=WHITE, accent=None):
    """Two-line max headline that pops in (scale + fade)."""
    if p <= 0:
        return
    layer = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    lines = text.split("\n")
    for i, line in enumerate(lines):
        col = accent if (accent and i == len(lines) - 1) else color
        text_center(d, 540, y + i * size * 1.12, line, size, fill=col, stroke=7, stroke_fill=INK)
    a = ease_out(p * 2.5)
    sc = lerp(0.82, 1.0, ease_back(p * 2.5))
    paste_scaled(img, layer, sc, (540, y + (len(lines) - 1) * size * 0.56), a)


def paste_scaled(img, layer, sc, center, alpha):
    if alpha <= 0:
        return
    if abs(sc - 1) > 0.002:
        cx, cy = center[0] * S, center[1] * S
        nw, nh = int(SW * sc), int(SH * sc)
        layer = layer.resize((nw, nh), Image.BILINEAR)
        off = (int(cx - cx * sc), int(cy - cy * sc))
        canvas = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
        canvas.paste(layer, off, layer)
        layer = canvas
    if alpha < 1:
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * alpha)))
    img.paste(layer, (0, 0), layer)


KEYWORDS = {"tickle", "tickles", "robot", "predict", "predicts", "muted", "palm", "delay", "surprise",
            "brain", "touch", "nothing.", "friends", "absolutely", "london,", "missed,"}


def captions(img, line, t):
    """Word-by-word captions in 2-4 word groups; current word highlighted."""
    words = line["text"].split()
    start, end = line["start"], line["end"]
    if not (start <= t <= end + 0.15):
        return
    weights = [len(w) + 2 for w in words]
    total = sum(weights)
    times, acc = [], start
    for wgt in weights:
        times.append(acc)
        acc += (end - start) * wgt / total
    cur = max(i for i, s in enumerate(times) if s <= t) if t >= start else 0
    # group words into chunks of up to 3 words, breaking after punctuation
    groups, g = [], []
    for i, w in enumerate(words):
        g.append(i)
        if len(g) == 3 or w[-1] in ".,?!":
            groups.append(g)
            g = []
    if g:
        groups.append(g)
    grp = next(gr for gr in groups if cur in gr)
    d = ImageDraw.Draw(img)
    f = font(FONT_BLACK, 70)
    parts = [words[i].upper() for i in grp]
    gap = d.textlength(" ", font=f) * 1.1
    widths = [d.textlength(p, font=f) for p in parts]
    x = 540 * S - (sum(widths) + gap * (len(parts) - 1)) / 2
    y = 1450 * S
    for i, (word_i, part, wdt) in enumerate(zip(grp, parts, widths)):
        is_cur = word_i == cur
        key = words[word_i].lower().strip(".,?!") in {k.strip(".,") for k in KEYWORDS}
        fill = YELLOW if (is_cur or key) else WHITE
        pop = 1.0
        if is_cur:
            pop = 1.0 + 0.08 * (1 - clamp((t - times[word_i]) / 0.12))
        fz = font(FONT_BLACK, 70 * pop)
        wz = d.textlength(part, font=fz)
        d.text((x - (wz - wdt) / 2, y - (pop - 1) * 35 * S), part, font=fz, fill=fill, stroke_width=8 * S, stroke_fill=INK)
        x += wdt + gap


# ------------------------------------------------------------------ characters & props
def character(d, cx, cy, mood="flat", shake=0.0, t=0.0):
    """Front-view kid character. mood: flat, laugh, wide."""
    cx += shake
    # body
    d.rounded_rectangle(box(cx - 170, cy + 60, cx + 170, cy + 520), radius=150 * S, fill=SHIRT)
    d.rounded_rectangle(box(cx - 170, cy + 60, cx + 170, cy + 140), radius=60 * S, fill=SHIRT_D)
    # neck & head
    d.rectangle(box(cx - 38, cy - 10, cx + 38, cy + 80), fill=SKIN_D)
    d.ellipse(box(cx - 150, cy - 290, cx + 150, cy + 30), fill=SKIN)
    # hair
    d.chord(box(cx - 160, cy - 305, cx + 160, cy - 40), 180, 360, fill=(60, 40, 40))
    # eyes
    if mood == "laugh":
        for ex in (-58, 58):
            d.arc(box(cx + ex - 30, cy - 150, cx + ex + 30, cy - 100), 200, 340, fill=INK, width=9 * S)
        d.chord(box(cx - 70, cy - 90, cx + 70, cy - 5), 0, 180, fill=(120, 30, 50))
        d.chord(box(cx - 50, cy - 60, cx + 50, cy - 10), 0, 180, fill=(255, 120, 140))
    else:
        r = 22 if mood == "wide" else 15
        for ex in (-58, 58):
            d.ellipse(box(cx + ex - r, cy - 140 - r, cx + ex + r, cy - 140 + r), fill=INK)
            d.ellipse(box(cx + ex - r * 0.35 + 4, cy - 146 - r * 0.35, cx + ex + r * 0.35 + 4, cy - 146 + r * 0.35), fill=WHITE)
        if mood == "wide":
            d.ellipse(box(cx - 28, cy - 75, cx + 28, cy - 25), fill=(120, 30, 50))
        else:
            d.line([P(cx - 45, cy - 55), P(cx + 45, cy - 55)], fill=INK, width=9 * S)
    # cheeks
    for ex in (-95, 95):
        d.ellipse(box(cx + ex - 24, cy - 100, cx + ex + 24, cy - 70), fill=(255, 160, 150))


def side_hand(d, x, y, sc=1.0, wiggle=0.0, sleeve=SHIRT, flip=False):
    """Hand pointing left (or right if flip), arm extending to the right edge."""
    sgn = -1 if not flip else 1

    def X(v):
        return x + sgn * v * sc

    # arm
    arm_end = X(-900) if True else 0
    d.line([P(X(-60), y), P(arm_end, y + 60 * sc)], fill=sleeve, width=int(110 * sc * S))
    # palm
    d.ellipse(box(min(X(-90), X(40)), y - 70 * sc, max(X(-90), X(40)), y + 70 * sc), fill=SKIN)
    # fingers
    for i in range(4):
        fy = y - 52 * sc + i * 34 * sc
        ln = (120 - abs(i - 1.3) * 18) * sc
        wig = math.sin(wiggle * 18 + i * 1.3) * 16 * sc
        tip = X(ln + 40) + sgn * wig
        d.line([P(X(20), fy), P(tip, fy + wig * 0.3)], fill=SKIN, width=int(30 * sc * S))
        d.ellipse(box(tip - 15 * sc, fy + wig * 0.3 - 15 * sc, tip + 15 * sc, fy + wig * 0.3 + 15 * sc), fill=SKIN)
    # thumb
    d.line([P(X(0), y + 50 * sc), P(X(60), y + 85 * sc)], fill=SKIN_D, width=int(32 * sc * S))


def palm_up(d, cx, cy, sc=1.0, jerk=0.0):
    cy -= jerk * 60
    cx += jerk * 25 * math.sin(jerk * 30)
    d.line([P(cx, cy + 120 * sc), P(cx, cy + 330 * sc)], fill=SHIRT, width=int(170 * sc * S))
    d.ellipse(box(cx - 130 * sc, cy - 110 * sc, cx + 130 * sc, cy + 150 * sc), fill=SKIN)
    for i, (dx, ln) in enumerate([(-95, 150), (-35, 190), (25, 185), (85, 150)]):
        fx = cx + dx * sc
        spread = jerk * (dx / 95) * 30
        d.line([P(fx, cy - 60 * sc), P(fx + spread * sc, cy - (60 + ln) * sc)], fill=SKIN, width=int(46 * sc * S))
        d.ellipse(box(fx + spread * sc - 23 * sc, cy - (60 + ln) * sc - 23 * sc, fx + spread * sc + 23 * sc,
                      cy - (60 + ln) * sc + 23 * sc), fill=SKIN)
    d.line([P(cx + 115 * sc, cy + 40 * sc), P(cx + 200 * sc, cy - 50 * sc)], fill=SKIN, width=int(50 * sc * S))
    # palm lines
    d.arc(box(cx - 80 * sc, cy - 40 * sc, cx + 70 * sc, cy + 90 * sc), 200, 320, fill=SKIN_D, width=6 * S)


def brain(d, cx, cy, sc=1.0, glow=0.0):
    if glow > 0:
        r = (230 + 40 * glow) * sc
        d.ellipse(box(cx - r, cy - r * 0.8, cx + r, cy + r * 0.8), fill=(255, 140, 180, 0) if False else None,
                  outline=PINK, width=int(6 * S))
    for dx, dy, r in [(-110, -10, 95), (-40, -70, 105), (50, -70, 105), (120, -5, 95), (-60, 50, 95), (60, 50, 95), (0, 0, 110)]:
        d.ellipse(box(cx + (dx - r) * sc, cy + (dy - r) * sc, cx + (dx + r) * sc, cy + (dy + r) * sc), fill=PINK)
    d.line([P(cx, cy - 160 * sc), P(cx, cy + 130 * sc)], fill=(220, 90, 140), width=int(8 * S))
    for i, (dx, dy) in enumerate([(-120, -40), (-70, 30), (90, -50), (110, 40), (-20, -110), (40, 90)]):
        d.arc(box(cx + (dx - 45) * sc, cy + (dy - 30) * sc, cx + (dx + 45) * sc, cy + (dy + 30) * sc),
              20 + i * 30, 200 + i * 30, fill=(220, 90, 140), width=int(8 * S))


def robot_reach(d, bx, by, tx, ty, sc=1.0, tip_col=YELLOW):
    """Two-link arm whose foam tip touches (tx, ty) (elbow up)."""
    j1 = (bx, by - 30 * sc)
    l1, l2 = 330 * sc, 300 * sc
    dx, dy = tx - j1[0], j1[1] - ty
    dist = clamp(math.hypot(dx, dy), abs(l1 - l2) + 1, l1 + l2 - 1)
    cos_e = (dist ** 2 - l1 ** 2 - l2 ** 2) / (2 * l1 * l2)
    e = math.acos(clamp(cos_e, -1, 1))
    base_ang = math.atan2(dy, dx)
    a1 = base_ang + math.atan2(l2 * math.sin(e), l1 + l2 * math.cos(e)) * (1 if dx < 0 else -1)
    # choose elbow-up solution
    j2 = (j1[0] + l1 * math.cos(a1), j1[1] - l1 * math.sin(a1))
    a2 = math.atan2(j1[1] - ty - (j1[1] - j2[1]), tx - j2[0])
    a2 = math.atan2(-(ty - j2[1]), tx - j2[0])
    return robot_arm(d, bx, by, a1, a2, sc, tip_col)


def robot_arm(d, bx, by, a1, a2, sc=1.0, tip_col=YELLOW):
    d.rounded_rectangle(box(bx - 110 * sc, by - 30 * sc, bx + 110 * sc, by + 60 * sc), radius=20 * S, fill=(150, 160, 190))
    j1 = (bx, by - 30 * sc)
    l1, l2 = 330 * sc, 300 * sc
    j2 = (j1[0] + l1 * math.cos(a1), j1[1] - l1 * math.sin(a1))
    tip = (j2[0] + l2 * math.cos(a2), j2[1] - l2 * math.sin(a2))
    for a, b, w in [(j1, j2, 60), (j2, tip, 48)]:
        d.line([P(*a), P(*b)], fill=(200, 208, 230), width=int(w * sc * S))
    for j, r in [(j1, 42), (j2, 36)]:
        d.ellipse(box(j[0] - r * sc, j[1] - r * sc, j[0] + r * sc, j[1] + r * sc), fill=(110, 118, 150))
    d.ellipse(box(tip[0] - 44 * sc, tip[1] - 44 * sc, tip[0] + 44 * sc, tip[1] + 44 * sc), fill=tip_col)
    return tip


def meter(d, x, y, level, label="TICKLE", hot=False):
    d.rounded_rectangle(box(x - 45, y - 300, x + 45, y + 300), radius=45 * S, outline=WHITE, width=6 * S)
    h = 580 * clamp(level)
    col = CORAL if hot else MINT
    if h > 10:
        d.rounded_rectangle(box(x - 33, y + 290 - h, x + 33, y + 290), radius=33 * S, fill=col)
    text_center(d, x, y - 345, label, 34, fill=WHITE, path=FONT_BOLD)


def wave(d, x0, x1, y, amp, freq, phase, color, width=10, dashed=False):
    pts = []
    n = 160
    for i in range(n + 1):
        x = lerp(x0, x1, i / n)
        pts.append(P(x, y + amp * math.sin(freq * (x - x0) / (x1 - x0) * 2 * math.pi + phase)))
    if dashed:
        for i in range(0, n, 8):
            d.line(pts[i:i + 5], fill=color, width=int(width * S), joint="curve")
    else:
        d.line(pts, fill=color, width=int(width * S), joint="curve")


def stopwatch(d, cx, cy, ang, r=230):
    d.ellipse(box(cx - r, cy - r, cx + r, cy + r), fill=WHITE)
    d.ellipse(box(cx - r + 24, cy - r + 24, cx + r - 24, cy + r - 24), fill=(235, 238, 250))
    d.rounded_rectangle(box(cx - 40, cy - r - 70, cx + 40, cy - r + 5), radius=12 * S, fill=WHITE)
    for i in range(12):
        a = i / 12 * 2 * math.pi
        d.line([P(cx + (r - 60) * math.sin(a), cy - (r - 60) * math.cos(a)),
                P(cx + (r - 35) * math.sin(a), cy - (r - 35) * math.cos(a))], fill=INK, width=6 * S)
    d.pieslice(box(cx - r + 45, cy - r + 45, cx + r - 45, cy + r - 45), -90, -90 + math.degrees(ang), fill=CORAL + (255,))
    d.line([P(cx, cy), P(cx + (r - 70) * math.sin(ang), cy - (r - 70) * math.cos(ang))], fill=INK, width=12 * S)
    d.ellipse(box(cx - 18, cy - 18, cx + 18, cy + 18), fill=INK)


def motion_lines(d, cx, cy, p, col=YELLOW):
    for i in range(8):
        a = i / 8 * 2 * math.pi + 0.3
        r0, r1 = 230 + 40 * p, 300 + 90 * p
        d.line([P(cx + r0 * math.cos(a), cy + r0 * math.sin(a)), P(cx + r1 * math.cos(a), cy + r1 * math.sin(a))],
               fill=col, width=12 * S)


def ha(d, x, y, s, p):
    if p > 0:
        text_center(d, x, y - 40 * p, "HA", s, fill=YELLOW, stroke=6, stroke_fill=INK)


# ------------------------------------------------------------------ scenes
def scene(img, key, t, st, en, nxt):
    d = ImageDraw.Draw(img, "RGBA")
    p = (t - st) / max(0.01, en - st)  # 0..1 over the voice line
    lt = t - st
    if key == "hook":
        character(d, 470, 820)
        reach = ease_in_out(lt / 1.6)
        side_hand(d, lerp(900, 700, reach), 1080, sc=1.0, wiggle=t * (1 if reach > 0.9 else 0.3))
        headline(img, "TRY TO TICKLE\nYOURSELF", 1.0, accent=YELLOW)
    elif key == "nothing":
        character(d, 470, 820, mood="flat")
        side_hand(d, 700, 1080, wiggle=t)
        if lt < 0.9:
            headline(img, "...NOTHING", lt / 0.5 + 0.2, accent=WHITE)
        else:
            k = ease_back((lt - 0.9) / 0.6)
            robot_arm(d, 880, 820, math.radians(95 - 10 * math.sin(t * 4)), math.radians(170), sc=0.5 * k)
            headline(img, "SO SCIENTISTS\nBUILT A ROBOT", (lt - 0.9) / 0.6 + 0.2, accent=MINT)
    elif key == "someone":
        shake = 10 * math.sin(t * 40) * clamp((lt - 0.8) * 2)
        laugh = lt > 0.8
        character(d, 470, 820, mood="laugh" if laugh else "wide", shake=shake)
        come = ease_out(lt / 0.8)
        side_hand(d, lerp(1150, 710, come), 1090, wiggle=t, sleeve=CORAL)
        ha(d, 760, 600, 70, clamp((lt - 0.9) * 2))
        ha(d, 240, 560, 56, clamp((lt - 1.3) * 2))
        headline(img, "SOMEONE ELSE?\nIT TICKLES", lt / 0.6 + 0.2, accent=CORAL)
    elif key == "predict":
        brain(d, 540, 720, sc=0.95)
        # dashed forecast arrow from brain to hand
        prog = ease_in_out(lt / 1.8)
        y0, y1 = 860, 1180
        yy = lerp(y0, y1, prog)
        for y in range(y0, int(yy), 36):
            d.line([P(540, y), P(540, y + 18)], fill=MINT, width=10 * S)
        d.polygon([P(510, yy), P(570, yy), P(540, yy + 40)], fill=MINT)
        side_hand(d, 640, 1230, sc=0.8, wiggle=t * 0.5, flip=False)
        if prog > 0.95:
            text_center(d, 830, 1020, "FORECAST:", 38, fill=MINT, path=FONT_BOLD)
            text_center(d, 830, 1068, "\"TOUCH INCOMING\"", 38, fill=WHITE, path=FONT_BOLD)
        headline(img, "YOUR BRAIN\nPREDICTS IT", lt / 0.6 + 0.2, accent=PINK)
    elif key == "muted":
        k = ease_in_out(lt / 2.6)
        text_center(ImageDraw.Draw(img), 260, 560, "PREDICTED", 36, fill=MINT, path=FONT_BOLD)
        text_center(ImageDraw.Draw(img), 260, 1010, "FELT", 36, fill=CORAL, path=FONT_BOLD)
        wave(d, 120, 960, 680, 90, 3, t * 4, MINT, dashed=True)
        wave(d, 120, 960, 1130, 110 * (1 - k) + 4, 3, t * 4, CORAL)
        # volume knob turning down
        ang = lerp(math.radians(120), math.radians(-120), k)
        d.ellipse(box(820, 820, 980, 980), fill=(60, 60, 100), outline=WHITE, width=6 * S)
        d.line([P(900, 900), P(900 + 62 * math.sin(ang), 900 - 62 * math.cos(ang))], fill=YELLOW, width=12 * S)
        headline(img, "SO IT GETS\nTURNED DOWN", lt / 0.6 + 0.2, accent=CORAL)
    elif key in ("london", "stroke", "delay", "tickles"):
        draw_lab(img, d, key, t, lt)
    elif key == "surprise":
        character(d, 470, 820, mood="flat")
        side_hand(d, 700 + 8 * math.sin(t * 3), 1080, wiggle=t * 0.4)
        headline(img, "YOU CAN'T\nSURPRISE\nYOURSELF", lt / 0.7 + 0.2, y=260, size=82, accent=YELLOW)
    elif key == "friends":
        wide = lt > 0.9
        character(d, 470, 820, mood="wide" if wide else "flat")
        side_hand(d, 700, 1080, wiggle=t * 0.4)
        come = ease_out((lt - 0.3) / 1.0)
        side_hand(d, lerp(-260, 250, come), 1180, sc=0.95, wiggle=t, sleeve=CORAL, flip=True)
        headline(img, "BUT YOUR\nFRIENDS CAN", lt / 0.6 + 0.2, accent=CORAL)


def draw_lab(img, d, key, t, lt):
    if key == "london":
        # left: hand on a handle; right: robot stroking a palm
        d.rounded_rectangle(box(90, 1000, 330, 1060), radius=20 * S, fill=(150, 160, 190))
        lever = math.radians(90 + 25 * math.sin(t * 3))
        top = (210 + 150 * math.cos(lever), 1000 - 150 * math.sin(lever))
        d.line([P(210, 1000), P(*top)], fill=(200, 208, 230), width=26 * S)
        d.ellipse(box(top[0] - 36, top[1] - 36, top[0] + 36, top[1] + 36), fill=CORAL)
        # wire
        prog = ease_in_out(lt / 1.5)
        pts = [P(330, 1030), P(lerp(330, 620, prog), 1030 + 60 * math.sin(prog * 3))]
        d.line(pts, fill=MINT, width=10 * S)
        palm_up(d, 790, 1130, sc=0.6)
        robot_reach(d, 990, 880, 790 + 45 * math.sin(t * 5), 1120, sc=0.55)
        text_center(d, 210, 1140, "YOU MOVE", 32, fill=WHITE, path=FONT_BOLD)
        text_center(d, 790, 760, "IT TOUCHES", 32, fill=WHITE, path=FONT_BOLD)
        headline(img, "THE TICKLE\nROBOT", lt / 0.6 + 0.2, accent=MINT)
        tag_alpha = clamp((lt - 0.6) * 2)
        if tag_alpha > 0:
            text_center(ImageDraw.Draw(img), 540, 540, "UCL · LONDON · 1999", 40, fill=YELLOW, path=FONT_BOLD)
    else:
        jerk = 0.0
        level, hot = 0.15 + 0.05 * math.sin(t * 6), False
        if key == "tickles":
            j = clamp(lt / 0.25)
            jerk = ease_back(j) * (1 if lt < 1.2 else max(0, 1 - (lt - 1.2)))
            level, hot = lerp(0.2, 1.0, ease_back(clamp(lt / 0.5))), True
        palm_up(d, 450, 1060, sc=0.9, jerk=jerk)
        tx = 450 + 55 * math.sin(t * 5)
        ty = 1060 - jerk * 60
        if key == "tickles" and jerk > 0.3:
            ty -= 40  # palm pulls away from the tip
        robot_reach(d, 760, 760, tx, ty + 10, sc=0.62)
        meter(d, 960, 1000, level, hot=hot)
        if key == "tickles":
            motion_lines(d, 470, 1050, clamp(lt / 0.4))
            headline(img, "IT TICKLES\nAGAIN!", lt / 0.4 + 0.2, accent=CORAL)
        elif key == "stroke":
            headline(img, "BARELY\nTICKLES", lt / 0.6 + 0.2, accent=MINT)
        elif key == "delay":
            sw_k = ease_back(lt / 0.5)
            if sw_k > 0:
                layer = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
                stopwatch(ImageDraw.Draw(layer), 540, 760, ang=clamp(lt / 1.4) * math.radians(70), r=200)
                paste_scaled(img, layer, sw_k, (540, 760), 1.0)
            headline(img, "ADD A TINY\nDELAY...", lt / 0.5 + 0.2, accent=YELLOW)


# ------------------------------------------------------------------ frame assembly
def render_frame(t, lines, total):
    img = Image.new("RGB", (SW, SH))
    draw_bg(img, t)
    # active line: the latest line whose start <= t (holds through gaps)
    idx = 0
    for i, l in enumerate(lines):
        if t >= l["start"] - 0.12:
            idx = i
    line = lines[idx]
    end = lines[idx + 1]["start"] - 0.12 if idx + 1 < len(lines) else total
    layer = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    scene(layer, line["key"], t, line["start"] - 0.12, end, None)
    # transition: quick scale-in on each new scene
    k = clamp((t - (line["start"] - 0.12)) / 0.22)
    sc = lerp(1.06, 1.0, ease_out(k)) if idx > 0 else 1.0
    paste_scaled(img, layer, sc, (540, 960), lerp(0.4, 1.0, ease_out(k)) if idx > 0 else 1.0)
    captions(img, line, t)
    # progress bar (top, thin)
    d = ImageDraw.Draw(img)
    d.rectangle(box(0, 0, W * clamp(t / total), 8), fill=YELLOW)
    return img.resize((W, H), Image.LANCZOS)


def main():
    global BG
    timeline = json.load(open(sys.argv[1]))
    out = sys.argv[2]
    lines, total = timeline["lines"], timeline["duration"]
    BG = make_bg()
    if "--preview" in sys.argv:
        for s in sys.argv[sys.argv.index("--preview") + 1:]:
            render_frame(float(s), lines, total).save(f"{out}_{float(s):05.2f}.png")
        return
    n = int(math.ceil(total * FPS))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(render_frame(i / FPS, lines, total).tobytes())
        if i % 150 == 0:
            print(f"frame {i}/{n}", flush=True)
    ff.stdin.close()
    ff.wait()
    print("done", out)


if __name__ == "__main__":
    main()
