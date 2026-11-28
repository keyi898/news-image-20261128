#!/usr/bin/env python3
"""Draw entry.png: a one-image summary of world news on 28 November 2026.

Written fresh for this entry. Uses only Pillow (PIL) drawing primitives and
system fonts. Output is deterministic: fixed layout, fixed colours, no
randomness, no network.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (247, 243, 234)        # warm paper
INK = (20, 33, 61)          # deep navy ink
NAVY = (16, 36, 68)         # header band
GOLD = (201, 162, 39)
WHITE = (255, 255, 255)
MUTED = (90, 100, 120)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=True):
    return ImageFont.truetype(BOLD if bold else REG, size)


def text_w(draw, s, f):
    box = draw.textbbox((0, 0), s, font=f)
    return box[2] - box[0]


def fit_font(draw, s, size, max_w, bold=True, min_size=20):
    """Largest font at or below `size` whose rendered width fits max_w."""
    while size > min_size:
        f = font(size, bold=bold)
        if text_w(draw, s, f) <= max_w:
            return f
        size -= 2
    return font(min_size, bold=bold)


def centred(draw, cx, y, s, f, fill):
    draw.text((cx - text_w(draw, s, f) / 2, y), s, font=f, fill=fill)


# ---------- small pictograms, drawn inside a circle badge ----------

def icon_burst(d, cx, cy, r, colour):
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=colour)


def icon_ballot(d, cx, cy, r, colour):
    d.rectangle([cx - r * 0.85, cy - r * 0.1, cx + r * 0.85, cy + r * 0.8],
                outline=colour, width=5)
    d.rectangle([cx - r * 0.55, cy - r * 0.85, cx + r * 0.55, cy - r * 0.1],
                fill=colour)
    d.line([cx - r * 0.35, cy + r * 0.3, cx - r * 0.05, cy + r * 0.6],
           fill=colour, width=6)
    d.line([cx - r * 0.05, cy + r * 0.6, cx + r * 0.45, cy + r * 0.05],
           fill=colour, width=6)


def icon_flag(d, cx, cy, r, colour):
    d.line([cx - r * 0.6, cy - r * 0.9, cx - r * 0.6, cy + r * 0.9],
           fill=colour, width=6)
    d.polygon([(cx - r * 0.6, cy - r * 0.9), (cx + r * 0.85, cy - r * 0.5),
               (cx - r * 0.6, cy - r * 0.1)], fill=colour)


def icon_drone(d, cx, cy, r, colour):
    for dx, dy in [(-0.7, -0.7), (0.7, -0.7), (-0.7, 0.7), (0.7, 0.7)]:
        d.ellipse([cx + dx * r - r * 0.28, cy + dy * r - r * 0.28,
                   cx + dx * r + r * 0.28, cy + dy * r + r * 0.28],
                  outline=colour, width=5)
    d.line([cx - r * 0.7, cy - r * 0.7, cx + r * 0.7, cy + r * 0.7],
           fill=colour, width=5)
    d.line([cx + r * 0.7, cy - r * 0.7, cx - r * 0.7, cy + r * 0.7],
           fill=colour, width=5)
    d.ellipse([cx - r * 0.22, cy - r * 0.22, cx + r * 0.22, cy + r * 0.22],
              fill=colour)


def icon_ship(d, cx, cy, r, colour):
    # container ship: stacked boxes on a hull, waves below
    d.rectangle([cx - r * 0.75, cy - r * 0.55, cx - r * 0.1, cy - r * 0.15],
                fill=colour)
    d.rectangle([cx + r * 0.0, cy - r * 0.55, cx + r * 0.6, cy - r * 0.15],
                outline=colour, width=5)
    d.rectangle([cx - r * 0.45, cy - r * 0.95, cx + r * 0.25, cy - r * 0.6],
                fill=colour)
    d.polygon([(cx - r * 0.95, cy - r * 0.05), (cx + r * 0.95, cy - r * 0.05),
               (cx + r * 0.6, cy + r * 0.45), (cx - r * 0.6, cy + r * 0.45)],
              fill=colour)
    for k in range(3):
        x0 = cx - r * 0.9 + k * r * 0.65
        d.arc([x0, cy + r * 0.5, x0 + r * 0.55, cy + r * 0.9], 180, 360,
              fill=colour, width=5)


def icon_bank(d, cx, cy, r, colour):
    d.polygon([(cx - r * 0.95, cy - r * 0.35), (cx, cy - r * 0.95),
               (cx + r * 0.95, cy - r * 0.35)], fill=colour)
    for k in range(4):
        x = cx - r * 0.75 + k * r * 0.5
        d.rectangle([x, cy - r * 0.2, x + r * 0.22, cy + r * 0.55],
                    fill=colour)
    d.rectangle([cx - r * 0.95, cy + r * 0.65, cx + r * 0.95, cy + r * 0.85],
                fill=colour)


STORIES = [
    # region, headline lines, subline, colour, icon
    ("AFGHANISTAN · KUNAR", ["School blast"], "At least 7 killed, 90+ hurt",
     (192, 57, 43), icon_burst),
    ("TAIWAN", ["Local elections"], "Opposition holds Taipei",
     (0, 128, 128), icon_ballot),
    ("SPAIN", ["Snap election", "Sunday"], "Right leads the polls",
     (211, 84, 0), icon_flag),
    ("UKRAINE WAR", ["Drone barrage"], "Russia says 1,246 downed",
     (41, 76, 140), icon_drone),
    ("GULF OF OMAN", ["US disables ship"], "Near Iran blockade",
     (108, 52, 131), icon_ship),
    ("UNITED STATES", ["Bank seized"], "Biggest failure since 2024",
     (30, 120, 70), icon_bank),
]


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # header band
    d.rectangle([0, 0, W, 196], fill=NAVY)
    d.rectangle([0, 196, W, 204], fill=GOLD)
    centred(d, W / 2, 26, "T H E   W O R L D   I N   O N E   D A Y",
            font(30), GOLD)
    centred(d, W / 2, 66, "28 NOVEMBER 2026", font(72), WHITE)
    centred(d, W / 2, 152, "Saturday · six stories that mattered",
            font(30, bold=False), (200, 210, 230))

    # story grid: 2 columns x 3 rows
    margin, gap = 32, 20
    top = 228
    panel_w = (W - 2 * margin - gap) // 2
    panel_h = 202
    for i, (region, head, sub, colour, icon) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = margin + col * (panel_w + gap)
        y = top + row * (panel_h + gap)
        d.rounded_rectangle([x, y, x + panel_w, y + panel_h], radius=18,
                            fill=WHITE, outline=(215, 208, 190), width=2)
        d.rounded_rectangle([x, y, x + panel_w, y + 14], radius=7,
                            fill=colour)
        d.rectangle([x, y + 7, x + panel_w, y + 14], fill=colour)
        # badge + icon
        bcx, bcy, br = x + 66, y + 104, 42
        d.ellipse([bcx - br, bcy - br, bcx + br, bcy + br],
                  fill=(240, 237, 228), outline=colour, width=4)
        icon(d, bcx, bcy, 30, colour)
        # texts, auto-fitted so nothing can overflow the panel
        tx = x + 128
        inner_w = panel_w - 128 - 22
        d.text((tx, y + 30), region,
               font=fit_font(d, region, 25, inner_w), fill=colour)
        hy = y + 62
        for line in head:
            d.text((tx, hy), line,
                   font=fit_font(d, line, 37, inner_w), fill=INK)
            hy += 44
        d.text((tx, hy + 4), sub,
               font=fit_font(d, sub, 26, inner_w, bold=False), fill=MUTED)

    # footer strip
    fy = top + 3 * panel_h + 2 * gap + 24
    d.rectangle([0, fy, W, H], fill=NAVY)
    centred(d, W / 2, fy + 14, "ALSO TODAY", font(23), GOLD)
    foot = "Victoria ends 12 years of Labor · WHO: measles is back"
    centred(d, W / 2, fy + 48, foot,
            fit_font(d, foot, 29, W - 80), WHITE)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
