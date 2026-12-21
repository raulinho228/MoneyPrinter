import sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
src, font_path, out = sys.argv[1], sys.argv[2], sys.argv[3]
W, H = 1080, 1920
img = Image.open(src).convert("RGB").resize((W, H))
img = ImageEnhance.Contrast(ImageEnhance.Color(img).enhance(1.25)).enhance(1.12)
# darken top for text legibility
grad = Image.new("L", (1, H))
for y in range(H):
    grad.putpixel((0, y), int(max(0, 170 * (1 - y / 900))) if y < 900 else 0)
shade = Image.new("RGB", (W, H), (0, 0, 0))
img = Image.composite(shade, img, grad.resize((W, H)))
d = ImageDraw.Draw(img)

def font(size, wght=700):
    f = ImageFont.truetype(font_path, size)
    try:
        f.set_variation_by_axes([wght])
    except Exception:
        pass
    return f

def centered(y, text, size, fill, stroke=12, max_w=960):
    while True:
        f = font(size)
        l, t, r, b = d.textbbox((0, 0), text, font=f, stroke_width=stroke)
        if r - l <= max_w or size < 60:
            break
        size -= 4
    l, t, r, b = d.textbbox((0, 0), text, font=f, stroke_width=stroke)
    x = (W - (r - l)) / 2 - l
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).text((x + 8, y + 12 - t), text, font=f, fill=(0, 0, 0, 170), stroke_width=stroke, stroke_fill=(0, 0, 0, 170))
    img.paste(shadow.filter(ImageFilter.GaussianBlur(8)), (0, 0), shadow.filter(ImageFilter.GaussianBlur(8)))
    d.text((x, y - t), text, font=f, fill=fill, stroke_width=stroke, stroke_fill=(10, 10, 12))
    return b - t

# tag
tag_f = font(54)
tag = "DAY IN THE LIFE: CONSTRUCTION"
l, t, r, b = d.textbbox((0, 0), tag, font=tag_f)
tw = r - l
d.rounded_rectangle([(W - tw) / 2 - 34, 210, (W + tw) / 2 + 34, 300], radius=45, fill=(255, 138, 31))
d.text(((W - tw) / 2 - l, 255 - (b - t) / 2 - t), tag, font=tag_f, fill=(20, 20, 22))
centered(350, "THE HARDEST PART", 150, (255, 255, 255))
centered(520, "ISN'T LIFTING", 168, (255, 214, 50))
# arrow + circle on the pour
cx, cy = 460, 1170
d.ellipse([cx - 230, cy - 150, cx + 230, cy + 150], outline=(255, 50, 50), width=16)
d.line([(820, 800), (650, 1000)], fill=(255, 50, 50), width=26)
d.polygon([(610, 1050), (700, 990), (640, 960)], fill=(255, 50, 50))
img.save(out, quality=95)
print("saved", out)
