"""Animated 'A day in the life of a construction worker' (1080x1920, 30 fps).
Reuses helpers from render.py. Usage: python render_cw.py TIMELINE OUT.mp4 [--preview t ...]
"""
import json, math, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter
import render as R
from render import (P, box, clamp, ease_back, ease_in_out, ease_out, lerp, text_center, headline,
                    paste_scaled, captions, font, FONT_BLACK, FONT_BOLD, WHITE, INK, CORAL, YELLOW, MINT,
                    SKIN, SKIN_D, W, H, FPS, S, SW, SH)

ORANGE, HIVIS, GREY, GREY_D, STEEL, DIRT = (255, 140, 40), (255, 120, 20), (170, 172, 180), (120, 122, 132), (150, 90, 60), (120, 90, 70)
R.KEYWORDS = {"alarm.", "hardest", "hat,", "high-vis,", "toes.", "safety", "slab.", "steel", "concrete.", "concrete",
              "truck", "pause", "set.", "lunch", "comment", "name", "next?", "idea,"}

# time of day per scene -> sky colours (top, bottom)
SKY = {
    "alarm": ((8, 10, 28), (22, 20, 50)), "notlift": ((8, 10, 28), (22, 20, 50)),
    "gear": ((40, 40, 90), (240, 140, 110)), "talk": ((70, 110, 180), (250, 190, 140)),
    "rebar": ((80, 150, 220), (200, 225, 245)), "truck": ((70, 150, 230), (190, 225, 250)),
    "nopause": ((70, 150, 230), (190, 225, 250)), "finish": ((60, 140, 225), (185, 220, 250)),
    "lunch": ((50, 130, 225), (170, 215, 250)), "future": ((60, 40, 110), (250, 130, 90)),
    "next": ((22, 20, 60), (60, 30, 90)),
}
CLOCK = {"alarm": "5:30 AM", "notlift": "5:31 AM", "gear": "6:45 AM", "talk": "7:00 AM", "rebar": "7:20 AM",
         "truck": "9:00 AM", "nopause": "9:05 AM", "finish": "10:30 AM", "lunch": "12:30 PM", "future": "6:15 PM",
         "next": "NEXT?"}
SUN = {"gear": 0.08, "talk": 0.18, "rebar": 0.3, "truck": 0.42, "nopause": 0.45, "finish": 0.55, "lunch": 0.65, "future": 0.95}


def sky(img, key, prev_key, k):
    a, b = SKY[key], SKY.get(prev_key, SKY[key])
    top = tuple(int(lerp(b[0][i], a[0][i], k)) for i in range(3))
    bot = tuple(int(lerp(b[1][i], a[1][i], k)) for i in range(3))
    small = Image.new("RGB", (1, 64))
    for y in range(64):
        small.putpixel((0, y), tuple(int(lerp(top[i], bot[i], y / 63)) for i in range(3)))
    img.paste(small.resize((SW, SH), Image.BILINEAR))
    d = ImageDraw.Draw(img, "RGBA")
    if key in SUN:
        s0, s1 = SUN.get(prev_key, SUN[key]), SUN[key]
        sp = lerp(s0, s1, k)
        sx, sy = lerp(-60, 1140, sp), 880 - 620 * math.sin(math.pi * sp)
        for r, al in [(150, 40), (110, 80)]:
            d.ellipse(box(sx - r, sy - r, sx + r, sy + r), fill=(255, 230, 150, al))
        d.ellipse(box(sx - 75, sy - 75, sx + 75, sy + 75), fill=(255, 225, 120))
    elif key in ("alarm", "notlift"):
        d.ellipse(box(110, 600, 200, 690), fill=(240, 240, 220))
        for i, (x, y) in enumerate([(150, 300), (300, 200), (700, 180), (960, 420), (480, 260)]):
            d.ellipse(box(x - 4, y - 4, x + 4, y + 4), fill=(255, 255, 255, 180))


def ground(d, y=1250, col=(110, 96, 84)):
    d.rectangle(box(0, y, W, H), fill=col)
    d.rectangle(box(0, y, W, y + 14), fill=(90, 78, 68))


def worker(d, cx, cy, mood="flat", hat=True, vest=True, boots=True, wave=0.0, shake=0.0, sc=1.0):
    def B(x0, y0, x1, y1):
        return box(cx + x0 * sc, cy + y0 * sc, cx + x1 * sc, cy + y1 * sc)
    cx += shake
    # legs + boots
    d.rounded_rectangle(B(-95, 470, -15, 720), radius=30 * S, fill=(60, 80, 130))
    d.rounded_rectangle(B(15, 470, 95, 720), radius=30 * S, fill=(60, 80, 130))
    if boots:
        d.rounded_rectangle(B(-115, 690, -5, 760), radius=24 * S, fill=(110, 70, 40))
        d.rounded_rectangle(B(5, 690, 115, 760), radius=24 * S, fill=(110, 70, 40))
    # body
    d.rounded_rectangle(B(-160, 60, 160, 520), radius=int(120 * sc * S), fill=(90, 110, 150))
    if vest:
        d.rounded_rectangle(B(-150, 80, 150, 500), radius=int(110 * sc * S), fill=HIVIS)
        for y in (260, 360):
            d.rectangle(B(-150, y, 150, y + 28), fill=(230, 230, 230))
        d.rectangle(B(-12, 80, 12, 500), fill=(90, 110, 150))
    # arms
    d.line([P(cx - 150 * sc, cy + 130 * sc), P(cx - 200 * sc, cy + 420 * sc)], fill=(90, 110, 150), width=int(70 * sc * S))
    ang = -0.9 - 0.5 * math.sin(wave * 10) if wave else 0
    ex, ey = (cx + 200 * sc, cy + 420 * sc) if not wave else (cx + 150 * sc + 260 * sc * math.cos(ang), cy + 130 * sc + 260 * sc * math.sin(ang))
    d.line([P(cx + 150 * sc, cy + 130 * sc), P(ex, ey)], fill=(90, 110, 150), width=int(70 * sc * S))
    for hx, hy in [(cx - 200 * sc, cy + 420 * sc), (ex, ey)]:
        d.ellipse(box(hx - 38 * sc, hy - 38 * sc, hx + 38 * sc, hy + 38 * sc), fill=SKIN)
    # head
    d.rectangle(B(-36, -10, 36, 80), fill=SKIN_D)
    d.ellipse(B(-140, -270, 140, 30), fill=SKIN)
    # face
    if mood == "happy":
        for ex2 in (-55, 55):
            d.arc(B(ex2 - 26, -150, ex2 + 26, -105), 200, 340, fill=INK, width=int(8 * S))
        d.chord(B(-60, -90, 60, -15), 0, 180, fill=(120, 30, 50))
    elif mood == "tired":
        for ex2 in (-55, 55):
            d.line([P(cx + (ex2 - 22) * sc, cy - 128 * sc), P(cx + (ex2 + 22) * sc, cy - 128 * sc)], fill=INK, width=int(8 * S))
        d.line([P(cx - 35 * sc, cy - 55 * sc), P(cx + 35 * sc, cy - 55 * sc)], fill=INK, width=int(8 * S))
    else:
        for ex2 in (-55, 55):
            d.ellipse(B(ex2 - 15, -145, ex2 + 15, -115), fill=INK)
        d.arc(B(-40, -95, 40, -40), 20, 160, fill=INK, width=int(8 * S))
    d.chord(B(-150, -230, 150, -10), 180, 360, fill=(80, 55, 40))
    for ex2 in (-90, 90):
        d.ellipse(B(ex2 - 22, -100, ex2 + 22, -72), fill=(255, 160, 150))
    if hat:
        d.chord(B(-155, -300, 155, -60), 180, 360, fill=YELLOW)
        d.rounded_rectangle(B(-185, -190, 185, -160), radius=int(14 * sc * S), fill=(235, 190, 40))
        d.rectangle(B(-12, -300, 12, -190), fill=(235, 190, 40))


def clock_badge(img, key, t):
    d = ImageDraw.Draw(img, "RGBA")
    label = CLOCK[key]
    d.rounded_rectangle(box(60, 150, 330, 230), radius=40 * S, fill=(0, 0, 0, 150))
    text_center(d, 195, 190, label, 44, fill=YELLOW if key != "next" else CORAL, path=FONT_BLACK)


def mixer_truck(d, x, y, t, sc=1.0):
    def B(x0, y0, x1, y1):
        return box(x + x0 * sc, y + y0 * sc, x + x1 * sc, y + y1 * sc)
    d.rounded_rectangle(B(-60, -120, 520, 40), radius=int(20 * S), fill=(220, 225, 235))
    d.rounded_rectangle(B(-60, -280, 160, -110), radius=int(30 * S), fill=CORAL)
    d.rounded_rectangle(B(-30, -250, 110, -170), radius=int(14 * S), fill=(170, 210, 240))
    # drum
    d.ellipse(B(180, -330, 520, -100), fill=GREY)
    for i in range(4):
        a = t * 3 + i * math.pi / 2
        x0 = 350 + 150 * math.cos(a)
        d.line([P(x + x0 * sc, y - 320 * sc), P(x + (x0 - 60) * sc, y - 110 * sc)], fill=GREY_D, width=int(18 * sc * S))
    for wx in (40, 260, 430):
        d.ellipse(B(wx - 55, -5, wx + 55, 105), fill=(40, 40, 50))
        d.ellipse(B(wx - 22, 28, wx + 22, 72), fill=(160, 160, 170))


def scene(img, key, prev, t, lt, k):
    sky(img, key, prev, k)
    d = ImageDraw.Draw(img, "RGBA")
    if key in ("alarm", "notlift"):
        # bedroom: bed + alarm clock
        d.rectangle(box(0, 1250, W, H), fill=(30, 28, 55))
        d.rounded_rectangle(box(80, 1050, 1000, 1260), radius=40 * S, fill=(70, 70, 120))
        d.rounded_rectangle(box(80, 980, 330, 1080), radius=40 * S, fill=(220, 220, 240))
        if key == "alarm":
            sh = 14 * math.sin(t * 55) if lt < 1.4 else 0
            d.rounded_rectangle(box(640 + sh, 760, 960 + sh, 1000), radius=40 * S, fill=CORAL)
            d.rounded_rectangle(box(670 + sh, 790, 930 + sh, 970), radius=26 * S, fill=(20, 20, 30))
            text_center(d, 800 + sh, 880, "5:30", 96, fill=(90, 255, 140), path=FONT_BLACK)
            if lt < 1.4:
                for i in (-1, 1):
                    d.arc(box(800 + i * 230 - 60, 760, 800 + i * 230 + 60, 980), 300 if i > 0 else 120, 60 if i > 0 else 240, fill=YELLOW, width=10 * S)
            # coffee + boots appear
            if lt > 1.4:
                kk = ease_back((lt - 1.4) / 0.4)
                d.rounded_rectangle(box(250, 860 - 40 * kk, 370, 1000), radius=16 * S, fill=WHITE)
                for i in range(3):
                    yy = 820 - 50 * ((t * 1.5 + i * 0.33) % 1)
                    d.arc(box(270 + i * 25, yy - 30, 310 + i * 25, yy + 30), 90, 270, fill=(220, 220, 220), width=6 * S)
            headline(img, "A DAY AS A\nCONSTRUCTION\nWORKER", 1.0, y=330, size=80, accent=YELLOW)
        else:
            worker(d, 540, 820, mood="tired", hat=False, vest=False)
            headline(img, "THE HARDEST PART\nISN'T LIFTING", lt / 0.5 + 0.2, accent=CORAL)
    elif key == "gear":
        ground(d)
        worker(d, 540, 740, hat=lt > 0.9, vest=lt > 1.6, boots=lt > 2.3, mood="flat")
        for i, (txt, tt) in enumerate([("HARD HAT", 0.9), ("HI-VIS", 1.6), ("STEEL TOES", 2.3)]):
            if lt > tt:
                kk = ease_back((lt - tt) / 0.3)
                text_center(d, 870, 760 + i * 110, txt, max(8, 44 * kk), fill=WHITE, path=FONT_BLACK, stroke=5, stroke_fill=INK)
        headline(img, "GEAR UP", lt / 0.5 + 0.2, accent=YELLOW)
    elif key == "talk":
        ground(d)
        for i, x in enumerate((200, 880)):
            worker(d, x, 900, sc=0.6, mood="flat")
        worker(d, 540, 900, sc=0.75, mood="happy")
        kk = ease_back((lt - 0.8) / 0.4)
        if kk > 0:
            d.rounded_rectangle(box(330, 440 + 40 * (1 - kk), 750, 620), radius=24 * S, fill=WHITE)
            text_center(d, 540, 495, "TODAY:", 40, fill=INK, path=FONT_BOLD)
            text_center(d, 540, 570, "POUR THE SLAB", 50, fill=CORAL, path=FONT_BLACK)
        headline(img, "SAFETY TALK", lt / 0.5 + 0.2, accent=YELLOW)
    elif key == "rebar":
        ground(d, 1100)
        # rebar grid in perspective
        for i in range(9):
            x = 140 + i * 100
            d.line([P(x, 820), P(lerp(x, 540, -0.4), 1380)], fill=STEEL, width=12 * S)
        for j in range(7):
            y = 840 + j * 85
            spread = 1 + 0.4 * (j / 6)
            d.line([P(540 - 420 * spread, y), P(540 + 420 * spread, y)], fill=STEEL, width=12 * S)
        n = int(clamp(lt / 3.4) * 6)
        for i in range(n):
            x, y = 230 + (i % 3) * 300, 920 + (i // 3) * 250
            d.ellipse(box(x - 45, y - 45, x + 45, y + 45), fill=MINT)
            d.line([P(x - 20, y), P(x - 5, y + 18), P(x + 25, y - 18)], fill=INK, width=10 * S, joint="curve")
        headline(img, "CHECK EVERY\nBAR OF STEEL", lt / 0.5 + 0.2, accent=MINT)
    elif key == "truck":
        ground(d)
        kk = ease_out(lt / 1.6)
        mixer_truck(d, lerp(1150, 420, kk), 1200, t, sc=1.0)
        worker(d, 140, 860, sc=0.5, mood="flat")
        headline(img, "9 AM:\nTHE TRUCK", lt / 0.5 + 0.2, accent=CORAL)
    elif key == "nopause":
        ground(d)
        mixer_truck(d, 300, 1200, t, sc=1.0)
        # chute + concrete stream
        d.line([P(330, 980), P(120, 1120)], fill=GREY_D, width=40 * S)
        flow = clamp(lt / 0.4)
        d.line([P(120, 1120), P(110, lerp(1120, 1250, flow))], fill=(140, 140, 150), width=50 * S)
        # pause button crossed out
        kk = ease_back((lt - 0.4) / 0.4)
        if kk > 0:
            cx, cy, r = 760, 720, 150 * kk
            d.ellipse(box(cx - r, cy - r, cx + r, cy + r), fill=WHITE)
            d.rounded_rectangle(box(cx - 0.45 * r, cy - 0.5 * r, cx - 0.15 * r, cy + 0.5 * r), radius=8 * S, fill=INK)
            d.rounded_rectangle(box(cx + 0.15 * r, cy - 0.5 * r, cx + 0.45 * r, cy + 0.5 * r), radius=8 * S, fill=INK)
            d.line([P(cx - 0.75 * r, cy + 0.75 * r), P(cx + 0.75 * r, cy - 0.75 * r)], fill=CORAL, width=int(26 * S))
        for i, (txt, tt) in enumerate([("RAIN", 3.0), ("HEAT", 3.5), ("LUNCH", 3.9)]):
            if lt > tt:
                text_center(d, 760, 930 + i * 60, txt + " WAITS", 40, fill=WHITE, path=FONT_BLACK, stroke=5, stroke_fill=INK)
        headline(img, "NO PAUSE\nBUTTON", lt / 0.4 + 0.2, accent=CORAL)
    elif key == "finish":
        ground(d)
        d.polygon([P(80, 1300), P(1000, 1300), P(900, 1000), P(180, 1000)], fill=(165, 165, 172))
        prog = clamp(lt / 2.6)
        xs = lerp(160, 920, prog)
        d.polygon([P(80, 1300), P(lerp(80, 1000, prog), 1300), P(lerp(180, 900, prog), 1000), P(180, 1000)], fill=(195, 195, 202))
        d.line([P(xs - 40, 1000), P(xs + 40, 1300)], fill=STEEL, width=22 * S)
        worker(d, min(xs + 140, 860), 620, sc=0.55, mood="flat")
        for i, (txt, tt) in enumerate([("SPREAD", 0.2), ("LEVEL", 0.9), ("SMOOTH", 1.6)]):
            if lt > tt:
                text_center(d, 250 + i * 290, 930, txt, 44, fill=YELLOW, path=FONT_BLACK, stroke=5, stroke_fill=INK)
        headline(img, "BEFORE\nIT SETS", lt / 0.5 + 0.2, accent=YELLOW)
    elif key == "lunch":
        ground(d)
        d.rounded_rectangle(box(80, 1000, 1000, 1180), radius=30 * S, fill=(70, 120, 200))
        for wx in (220, 860):
            d.ellipse(box(wx - 80, 1120, wx + 80, 1280), fill=(40, 40, 50))
        worker(d, 540, 560, sc=0.6, mood="happy")
        d.rounded_rectangle(box(680, 940, 820, 1000), radius=20 * S, fill=(240, 200, 120))
        d.rectangle(box(680, 960, 820, 975), fill=(120, 200, 90))
        headline(img, "LUNCH ON\nTHE TAILGATE", lt / 0.5 + 0.2, accent=YELLOW)
    elif key == "future":
        ground(d, 1150, (90, 80, 90))
        d.polygon([P(60, 1350), P(1020, 1350), P(900, 1120), P(180, 1120)], fill=(200, 200, 208))
        for i in range(4):
            ph = (lt * 0.25 + i * 0.27) % 1
            x = lerp(200, 880, ph)
            y = 1200 + (i % 2) * 70
            d.ellipse(box(x - 22, y - 110, x + 22, y - 66), fill=(40, 40, 60))
            d.rounded_rectangle(box(x - 26, y - 64, x + 26, y + 10), radius=20 * S, fill=(40, 40, 60))
        worker(d, 900, 760, sc=0.5, mood="happy")
        headline(img, "SET. FOR\nYEARS.", lt / 0.5 + 0.2, accent=YELLOW)
    elif key == "next":
        worker(d, 300, 900, sc=0.6, mood="happy", wave=t)
        # comment cards
        cards = [("@you", "electrician!"), ("@you", "crane operator"), ("@you", "deep-sea welder")]
        for i, (u, txt) in enumerate(cards):
            kk = ease_back((lt - 0.5 - i * 0.45) / 0.4)
            if kk <= 0:
                continue
            y = 760 + i * 170
            x0 = lerp(1100, 520, kk)
            d.rounded_rectangle(box(x0, y, x0 + 500, y + 130), radius=30 * S, fill=WHITE)
            d.ellipse(box(x0 + 20, y + 25, x0 + 100, y + 105), fill=[CORAL, MINT, YELLOW][i])
            text_center(d, x0 + 260, y + 45, u, 30, fill=(120, 120, 140), path=FONT_BOLD)
            text_center(d, x0 + 280, y + 90, txt, 40, fill=INK, path=FONT_BLACK)
        if lt > 2.6:
            kk = ease_back((lt - 2.6) / 0.4)
            d.rounded_rectangle(box(160, 1270 - 20 * kk, 920, 1360), radius=30 * S, fill=YELLOW)
            text_center(d, 540, 1315, "YOUR NAME GOES IN THE VIDEO", 40, fill=INK, path=FONT_BLACK)
        headline(img, "WHAT JOB\nIS NEXT?", lt / 0.5 + 0.2, accent=CORAL)
        text_center(ImageDraw.Draw(img), 540, 560, "COMMENT IT ↓" if False else "COMMENT YOUR PICK", 44, fill=WHITE, path=FONT_BLACK, stroke=5, stroke_fill=INK)
        text_center(ImageDraw.Draw(img), 540, 640, "DAY IN THE LIFE · EP 1", 34, fill=YELLOW, path=FONT_BOLD)


def render_frame(t, lines, total):
    img = Image.new("RGB", (SW, SH))
    idx = 0
    for i, l in enumerate(lines):
        if t >= l["start"] - 0.12:
            idx = i
    line = lines[idx]
    prev = lines[idx - 1]["key"] if idx else line["key"]
    st = line["start"] - 0.12
    lt = t - st
    k = ease_in_out(clamp(lt / 0.6))
    layer = Image.new("RGB", (SW, SH))
    scene(layer, line["key"], prev, t, lt, k)
    tk = clamp(lt / 0.22)
    if idx > 0 and tk < 1:
        sc = lerp(1.05, 1.0, ease_out(tk))
        nw, nh = int(SW * sc), int(SH * sc)
        big = layer.resize((nw, nh), Image.BILINEAR)
        layer = big.crop(((nw - SW) // 2, (nh - SH) // 2, (nw - SW) // 2 + SW, (nh - SH) // 2 + SH))
    img.paste(layer)
    clock_badge(img, line["key"], t)
    captions(img, line, t)
    d = ImageDraw.Draw(img)
    d.rectangle(box(0, 0, W * clamp(t / total), 8), fill=YELLOW)
    return img.resize((W, H), Image.LANCZOS)


def main():
    tl = json.load(open(sys.argv[1]))
    out = sys.argv[2]
    lines, total = tl["lines"], tl["duration"]
    if "--preview" in sys.argv:
        for s in sys.argv[sys.argv.index("--preview") + 1:]:
            render_frame(float(s), lines, total).save(f"{out}_{float(s):05.2f}.png")
        return
    n = int(math.ceil(total * FPS))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                           "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(render_frame(i / FPS, lines, total).tobytes())
    ff.stdin.close()
    ff.wait()
    print("done", out)


if __name__ == "__main__":
    main()
