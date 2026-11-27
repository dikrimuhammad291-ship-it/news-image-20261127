#!/usr/bin/env python3
"""Draw the world-news front page for Friday 27 November 2026.

Every scene is drawn with PIL primitives (no photos, no network).
Stories were checked against Reuters / Al Jazeera / 10 Things briefings
for 27 November 2026 in the builder's session:
  lead  - tankers hit mines in the Strait of Hormuz; Houthi strikes on
          Saudi energy sites; oil near a month high (Brent ~$96).
  Kyiv  - Russia hits Kyiv with ballistic missiles, 7 wounded;
          Ukraine says its "Blysk" laser downed a drone, a first.
  UK    - net migration falls to 77,000, lowest since 1997.
  Congo - Ebola cases pass 12,000 as fighting disrupts aid.
  USA   - severe storms and floods hit much of America on Thanksgiving.
Output: entry.png, 1024x1024, well under 1 MiB.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


img = Image.new("RGB", (W, H), (250, 247, 238))
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 108], fill=(18, 32, 62))
d.text((32, 16), "THE WORLD TODAY", font=font(SERIFB, 54), fill=(255, 255, 255))
d.text((32, 76), "Friday 27 November 2026", font=font(BOLD, 26), fill=(255, 205, 60))
d.text((700, 78), "WORLD NEWS", font=font(BOLD, 24), fill=(180, 200, 230))

# ---- lead headline ----
y = 126
for line in wrap(d, "GULF IN FLAMES: TANKERS HIT BY MINES AS OIL SURGES", font(BOLD, 40), 960):
    d.text((32, y), line, font=font(BOLD, 40), fill=(18, 32, 62))
    y += 48

# ---- lead scene: Strait of Hormuz ----
x0, y0, x1, y1 = 32, 232, 992, 500
d.rectangle([x0, y0, x1, y1], fill=(135, 180, 210))          # sky
d.ellipse([880, 248, 950, 310], fill=(255, 220, 120))        # sun
d.rectangle([x0, 380, x1, y1], fill=(28, 80, 130))           # sea
for i in range(5):                                            # waves
    d.arc([x0 + 40 + i * 190, 420, x0 + 150 + i * 190, 460], 0, 180, fill=(200, 230, 245), width=4)
    d.arc([x0 + 90 + i * 190, 455, x0 + 200 + i * 190, 490], 0, 180, fill=(200, 230, 245), width=4)
# tanker
d.rectangle([180, 330, 700, 385], fill=(140, 30, 30))
d.rectangle([180, 330, 700, 348], fill=(90, 20, 20))
d.rectangle([560, 285, 640, 332], fill=(220, 220, 220))
d.rectangle([300, 300, 330, 332], fill=(60, 60, 60))
d.text((330, 345), "OIL TANKER", font=font(BOLD, 22), fill=(255, 255, 255))
# mines (spiked circles) + explosion
for cx, cy in [(820, 430), (880, 465)]:
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(30, 30, 30))
    for ang in range(0, 360, 45):
        import math
        dx, dy = math.cos(math.radians(ang)) * 22, math.sin(math.radians(ang)) * 22
        d.line([cx, cy, cx + dx, cy + dy], fill=(30, 30, 30), width=4)
d.ellipse([740, 250, 830, 320], fill=(255, 140, 30))
d.ellipse([760, 265, 815, 315], fill=(255, 220, 60))
for sx, sy, r in [(700, 240, 26), (850, 235, 30), (800, 215, 22)]:
    d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(90, 90, 90))
d.text((40, 386), "STRAIT OF HORMUZ", font=font(BOLD, 20), fill=(255, 255, 255))

# ---- lead standfirst ----
y = 512
for line in wrap(d, "Two tankers struck mines in the Strait of Hormuz and Houthi missiles hit Saudi oil sites, pushing Brent crude near a month high. A drone strike in Kuwait killed two Italians.", font(REG, 22), 960):
    d.text((32, y), line, font=font(REG, 22), fill=(40, 40, 40))
    y += 28
d.line([32, 600, 992, 600], fill=(18, 32, 62), width=3)

# ---- four stories, 2x2 grid ----
stories = [
    ("KYIV UNDER FIRE", "Russia hits Kyiv with missiles; 7 hurt. Ukraine says its Blysk laser downed a drone — a combat first.", "kyiv"),
    ("UK MIGRATION FALLS", "Net migration drops to 77,000 — the lowest since 1997, down from a record 944,000 in 2023.", "uk"),
    ("EBOLA IN CONGO", "Cases pass 12,000 as fighting disrupts aid deliveries and clinics struggle to cope.", "congo"),
    ("STORMS HIT AMERICA", "Severe rain, storms and floods strike much of the US on Thanksgiving Day.", "usa"),
]
cells = [(32, 618, 496, 802), (528, 618, 992, 802), (32, 820, 496, 1004), (528, 820, 992, 1004)]
for (cx0, cy0, cx1, cy1), (head, body, kind) in zip(cells, stories):
    sx0, sy0, sx1, sy1 = cx0, cy0, cx0 + 168, cy1
    if kind == "kyiv":
        d.rectangle([sx0, sy0, sx1, sy1], fill=(40, 50, 90))
        for bx in range(sx0 + 8, sx1 - 8, 26):
            bh = 40 + ((bx * 7) % 50)
            d.rectangle([bx, sy1 - bh, bx + 20, sy1], fill=(20, 25, 50))
        d.line([sx0 + 20, sy0 + 10, sx1 - 30, sy1 - 60], fill=(255, 120, 40), width=5)
        d.ellipse([sx1 - 40, sy1 - 70, sx1 - 20, sy1 - 50], fill=(255, 200, 60))
        d.line([sx0 + 130, sy1, sx0 + 60, sy0 + 60], fill=(80, 255, 140), width=4)
    elif kind == "uk":
        d.rectangle([sx0, sy0, sx1, sy1], fill=(210, 230, 245))
        bars = [150, 120, 85, 45]
        for i, bh in enumerate(bars):
            d.rectangle([sx0 + 12 + i * 38, sy1 - 12 - bh, sx0 + 42 + i * 38, sy1 - 12], fill=(18, 32, 62) if i < 3 else (200, 40, 40))
        d.polygon([(sx0 + 30, sy0 + 30), (sx0 + 120, sy0 + 18), (sx0 + 140, sy0 + 30), (sx0 + 60, sy0 + 46)], fill=(255, 255, 255), outline=(18, 32, 62))
    elif kind == "congo":
        d.rectangle([sx0, sy0, sx1, sy1], fill=(235, 225, 200))
        d.polygon([(sx0 + 40, sy0 + 30), (sx0 + 130, sy0 + 25), (sx0 + 145, sy0 + 90), (sx0 + 110, sy0 + 150), (sx0 + 55, sy0 + 140), (sx0 + 35, sy0 + 80)], fill=(200, 120, 60))
        d.rectangle([sx0 + 78, sy0 + 60, sx0 + 92, sy0 + 110], fill=(200, 30, 30))
        d.rectangle([sx0 + 60, sy0 + 78, sx0 + 110, sy0 + 92], fill=(200, 30, 30))
    else:
        d.rectangle([sx0, sy0, sx1, sy1], fill=(70, 80, 110))
        d.ellipse([sx0 + 20, sy0 + 18, sx0 + 90, sy0 + 62], fill=(200, 205, 215))
        d.ellipse([sx0 + 70, sy0 + 10, sx0 + 145, sy0 + 58], fill=(170, 175, 190))
        d.polygon([(sx0 + 95, sy0 + 60), (sx0 + 75, sy0 + 110), (sx0 + 95, sy0 + 110), (sx0 + 115, sy0 + 160), (sx0 + 130, sy0 + 110), (sx0 + 112, sy0 + 110)], fill=(255, 220, 60))
        for rx in range(sx0 + 15, sx1 - 10, 22):
            d.line([rx, sy1 - 45, rx - 6, sy1 - 20], fill=(150, 190, 230), width=3)
    tx = cx0 + 182
    ty = cy0 + 4
    for line in wrap(d, head, font(BOLD, 21), cx1 - tx - 4):
        d.text((tx, ty), line, font=font(BOLD, 21), fill=(18, 32, 62))
        ty += 26
    ty += 4
    for line in wrap(d, body, font(REG, 17), cx1 - tx - 4):
        d.text((tx, ty), line, font=font(REG, 17), fill=(50, 50, 50))
        ty += 22

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
