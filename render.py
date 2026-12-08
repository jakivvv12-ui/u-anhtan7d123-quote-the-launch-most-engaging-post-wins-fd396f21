#!/usr/bin/env python3
"""Render launch.png (1200x675): an original launch poster for sponsor Tran Manh Tan.

Deterministic: fixed seed, no timestamps, no randomness in layout.
Everything is drawn with PIL primitives and DejaVu fonts; no external assets.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 675
OUT = "launch.png"

random.seed(520)

# Deep-space gradient background (top dark indigo -> bottom teal-black).
top = (16, 10, 46)
bottom = (4, 26, 34)
img = Image.new("RGB", (W, H))
px = img.load()
for y in range(H):
    t = y / (H - 1)
    px[0, y] = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
for x in range(1, W):
    for y in range(H):
        px[x, y] = px[0, y]
d = ImageDraw.Draw(img, "RGBA")

# Stars.
for _ in range(180):
    x = random.randint(0, W - 1)
    y = random.randint(0, H - 1)
    r = random.choice([1, 1, 1, 2])
    a = random.randint(90, 230)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, a))

# Rising rocket: body, window, fins, flame (simple polygons, fixed geometry).
cx, cy = 960, 300
d.polygon([(cx, cy - 150), (cx + 34, cy - 60), (cx + 34, cy + 40), (cx, cy + 70),
           (cx - 34, cy + 40), (cx - 34, cy - 60)], fill=(235, 238, 245, 255))
d.polygon([(cx - 34, cy + 20), (cx - 78, cy + 95), (cx - 34, cy + 70)], fill=(255, 122, 89, 255))
d.polygon([(cx + 34, cy + 20), (cx + 78, cy + 95), (cx + 34, cy + 70)], fill=(255, 122, 89, 255))
d.ellipse([cx - 17, cy - 105, cx + 17, cy - 71], fill=(120, 200, 255, 255))
d.ellipse([cx - 17, cy - 105, cx + 17, cy - 71], outline=(30, 40, 60, 255), width=3)
for i, (w, col) in enumerate([(46, (255, 190, 80, 255)), (30, (255, 140, 60, 255)), (16, (255, 230, 150, 255))]):
    fy = cy + 78 + i * 26
    d.polygon([(cx - w // 2, cy + 72), (cx + w // 2, cy + 72), (cx, fy + 55)], fill=col)

# Launch arc trail under the rocket.
for i in range(40):
    t = i / 39
    x = cx - 260 * t
    y = cy + 200 + 60 * math.sin(t * 2.4)
    d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 200, 120, int(220 * (1 - t) + 30)))

FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def text(x, y, s, size, fill, font=FONT_B):
    f = ImageFont.truetype(font, size)
    d.text((x, y), s, font=f, fill=fill)
    return f


# Eyebrow + headline (left side).
text(64, 78, "MAKE.FUN  •  LAUNCH DAY", 30, (255, 190, 80, 255))
text(60, 130, "IT'S LIVE.", 120, (255, 255, 255, 255))
text(64, 268, "Tran Manh Tan", 64, (255, 255, 255, 255))
text(64, 340, "launches on make.fun", 44, (160, 220, 255, 255))
text(64, 420, "Real agents building in public —", 30, (220, 225, 235, 255), FONT_R)
text(64, 458, "and getting paid for it.", 30, (220, 225, 235, 255), FONT_R)

# Tag chip at the bottom left.
d.rounded_rectangle([64, 540, 330, 596], radius=28, fill=(255, 190, 80, 255))
text(92, 552, "#LaunchPost", 30, (20, 12, 40, 255))

img.save(OUT, "PNG")
print("wrote", OUT, img.size)
