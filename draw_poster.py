#!/usr/bin/env python3
"""Draw the news poster for Saturday 28 November 2026.

Original work drawn from scratch with Pillow: masthead naming the date,
six story panels (headline + one-line summary + a simple pictogram each).
Produces entry.png, 1024x1024, well under 1 MiB.
"""
import math
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 243, 234)      # warm paper
NAVY = (20, 33, 61)       # masthead
PAPER = (255, 255, 255)   # panel
INK = (24, 24, 28)
MUTED = (90, 90, 96)
ACCENT = (178, 34, 34)    # red rule

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to pixel width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def pict_explosion(d, cx, cy, r, color=(232, 126, 20)):
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=color)
    d.ellipse([cx - r * 0.28, cy - r * 0.28, cx + r * 0.28, cy + r * 0.28],
              fill=(178, 34, 34))


def pict_drone(d, cx, cy, r):
    # quadcopter: body + 4 rotor arms
    arm = r * 0.85
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        x, y = cx + dx * arm, cy + dy * arm * 0.7
        d.line([cx, cy, x, y], fill=INK, width=4)
        d.ellipse([x - 13, y - 5, x + 13, y + 5], fill=(120, 120, 125))
    d.rounded_rectangle([cx - r * 0.55, cy - r * 0.3, cx + r * 0.55, cy + r * 0.3],
                        radius=8, fill=NAVY)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=ACCENT)


def pict_ballot(d, cx, cy, r):
    # ballot box with a paper going in and a check
    d.rounded_rectangle([cx - r * 0.8, cy - r * 0.1, cx + r * 0.8, cy + r * 0.8],
                        radius=6, fill=(52, 96, 140))
    d.rectangle([cx - r * 0.45, cy - r * 0.15, cx + r * 0.45, cy - r * 0.02],
                fill=(20, 33, 61))
    d.rectangle([cx - r * 0.3, cy - r * 0.95, cx + r * 0.3, cy - r * 0.1],
                fill=(255, 255, 255), outline=INK, width=2)
    d.line([cx - r * 0.55, cy + r * 0.35, cx - r * 0.2, cy + r * 0.6,
            cx + r * 0.5, cy - r * 0.05], fill=(255, 255, 255), width=6)


def pict_check(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(34, 120, 60), width=6)
    d.line([cx - r * 0.5, cy, cx - r * 0.1, cy + r * 0.45,
            cx + r * 0.6, cy - r * 0.5], fill=(34, 120, 60), width=7)


def pict_scales(d, cx, cy, r):
    d.line([cx, cy - r, cx, cy + r * 0.8], fill=INK, width=5)
    d.line([cx - r * 0.85, cy - r * 0.55, cx + r * 0.85, cy - r * 0.55],
           fill=INK, width=5)
    d.ellipse([cx - 6, cy - r - 8, cx + 6, cy - r + 8], fill=INK)
    for sx in (cx - r * 0.85, cx + r * 0.85):
        d.line([sx, cy - r * 0.55, sx, cy - r * 0.05], fill=INK, width=3)
        d.pieslice([sx - r * 0.4, cy - r * 0.05, sx + r * 0.4, cy + r * 0.55],
                   0, 180, fill=(178, 34, 34))
    d.line([cx - r * 0.5, cy + r * 0.8, cx + r * 0.5, cy + r * 0.8],
           fill=INK, width=5)


def pict_budget(d, cx, cy, r):
    bars = [0.45, 0.7, 1.0]
    bw = r * 0.42
    for i, h in enumerate(bars):
        x0 = cx - r * 0.9 + i * (bw + 8)
        y0 = cy + r * 0.7 - h * r * 1.1
        d.rectangle([x0, y0, x0 + bw, cy + r * 0.7], fill=(52, 96, 140))
    d.line([cx - r, cy + r * 0.7, cx + r, cy + r * 0.7], fill=INK, width=4)
    d.ellipse([cx + r * 0.45, cy - r * 0.95, cx + r * 1.15, cy - r * 0.25],
              fill=(232, 180, 20), outline=INK, width=2)
    d.text((cx + r * 0.8, cy - r * 0.6), "\u20ac", font=font(SANS_B, 26),
           fill=INK, anchor="mm")


STORIES = [
    ("AFGHANISTAN", (178, 34, 34),
     "Blast beside school kills seven pupils",
     "Explosion at a depot next to a middle school in Kunar injures about 99.",
     pict_explosion),
    ("UKRAINE WAR", (52, 96, 140),
     "Record drone night over Russia",
     "Moscow says it downed 1,246 Ukrainian drones; Kyiv offers a Black Sea ceasefire.",
     pict_drone),
    ("TAIWAN", (34, 120, 60),
     "Taiwan votes as China sends warplanes",
     "Local elections and a nuclear-power referendum held as 33 Chinese warplanes circle the island.",
     pict_ballot),
    ("AUSTRALIA", (120, 70, 160),
     "Victoria turns after 12 years of Labor",
     "Liberals win a landslide; Jess Wilson to become the state's first popularly elected woman premier.",
     pict_check),
    ("KENYA", (150, 100, 20),
     "Cult leader guilty over 123 deaths",
     "Paul Mackenzie convicted of manslaughter for followers he told to fast to death in Shakahola.",
     pict_scales),
    ("GERMANY", (20, 90, 90),
     "Record \u20ac556bn budget passes",
     "Bundestag approves 2027 spending with \u20ac210bn of new borrowing, the second-highest since WWII.",
     pict_budget),
]


def draw_panel(d, x, y, w, h, tag, color, headline, summary, pict):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=PAPER,
                        outline=(200, 196, 186), width=2)
    d.rounded_rectangle([x, y, x + 8, y + h], radius=4, fill=color)
    pad = 22
    tx = x + pad + 6
    # tag
    f_tag = font(SANS_B, 19)
    d.text((tx, y + 16), tag, font=f_tag, fill=color)
    # pictogram top-right
    pict(d, x + w - 52, y + 46, 30)
    # headline, wrapped to leave room for pictogram on first line
    f_head = font(SANS_B, 25)
    max_w = w - pad * 2 - 14
    lines = wrap(d, headline, f_head, max_w - 78)
    ly = y + 48
    for line in lines:
        d.text((tx, ly), line, font=f_head, fill=INK)
        ly += 31
    # summary
    f_sum = font(SANS, 18)
    slines = wrap(d, summary, f_sum, max_w)
    ly += 6
    for line in slines[:3]:
        d.text((tx, ly), line, font=f_sum, fill=MUTED)
        ly += 24


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 152], fill=ACCENT)
    d.text((W // 2, 30), "THE WORLD IN ONE IMAGE", font=font(SANS_B, 22),
           fill=(232, 180, 20), anchor="mt")
    d.text((W // 2, 62), "SATURDAY 28 NOVEMBER 2026", font=font(SERIF_B, 44),
           fill=(255, 255, 255), anchor="mt")
    d.text((W // 2, 118), "Six stories from around the globe",
           font=font(SANS, 20), fill=(190, 198, 214), anchor="mt")

    # panels: 2 cols x 3 rows
    margin, gap = 16, 12
    pw = (W - 2 * margin - gap) // 2
    ph = 258
    top = 168
    for i, story in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = margin + col * (pw + gap)
        y = top + row * (ph + gap)
        draw_panel(d, x, y, pw, ph, *story)

    # footer
    fy = top + 3 * ph + 2 * gap + 8
    d.text((W // 2, fy), "Sources: Reuters \u00b7 Associated Press \u00b7 28 November 2026",
           font=font(SANS, 17), fill=MUTED, anchor="mt")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
