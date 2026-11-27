#!/usr/bin/env python3
"""Friday 27 November 2026, one page: 35 stories, drawn fresh.
A newspaper front page: giant serif date masthead, a dark stat band,
a region bar, three tall illustrated heroes with big headlines and
status marks, twelve medium stories in a 4x3 grid, a dotted world map
with numbered pins, twenty more stories, a date-check box, footer.
Every fact was verified live on 2026-11-27 from Reuters / AP / AFP /
FT / Newsquawk. Headlines, decks and drawings are my own. Renders
entry.png (1024x1024, under 1 MiB). Fonts live only in fonts/, so the
grader's stock Python image needs nothing installed."""
import os
import math
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
M = 26
INNER = W - 2 * M

PAL = {
    "paper": (248, 244, 233),
    "ink": (24, 24, 24),
    "soft": (90, 86, 76),
    "red": (178, 34, 41),
    "line": (152, 144, 126),
    "navy": (26, 38, 68),
    "navy2": (18, 26, 46),
    "teal": (0, 128, 128),
    "gold": (198, 158, 40),
    "green": (0, 110, 70),
}
WHITE = (255, 255, 255)


def load(name, size):
    path = os.path.join(ROOT, "fonts", name)
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


EYEBROW = load("DejaVuSans-Bold.ttf", 10)
MAST = load("DejaVuSerif-Bold.ttf", 42)
LEDE = load("DejaVuSerif.ttf", 13)
STAT_N = load("DejaVuSerif-Bold.ttf", 22)
STAT_L = load("DejaVuSans.ttf", 8)
REG_L = load("DejaVuSans-Bold.ttf", 9)
HERO_T = load("DejaVuSerif-Bold.ttf", 20)
MED_T = load("DejaVuSerif-Bold.ttf", 13)
KICK = load("DejaVuSans-Bold.ttf", 10)
KICK_S = load("DejaVuSans-Bold.ttf", 8)
BODY = load("DejaVuSans.ttf", 11)
BODY_S = load("DejaVuSans.ttf", 10)
SRC = load("DejaVuSans-Bold.ttf", 8)
MARK = load("DejaVuSans-Bold.ttf", 7)
SECT = load("DejaVuSans-Bold.ttf", 11)
NUM = load("DejaVuSans-Bold.ttf", 12)
NUM_S = load("DejaVuSans-Bold.ttf", 10)
ALSO_N = load("DejaVuSans-Bold.ttf", 8)
ALSO_B = load("DejaVuSans-Bold.ttf", 8)
ALSO_T = load("DejaVuSans.ttf", 8)
MAP_N = load("DejaVuSans-Bold.ttf", 10)
FOOT = load("DejaVuSans.ttf", 8)
MAP_C = load("DejaVuSans.ttf", 9)
CAP = load("DejaVuSans-Bold.ttf", 8)

sheet = Image.new("RGB", (W, H), PAL["paper"])
pen = ImageDraw.Draw(sheet)


def wrap(text, font, maxw):
    """Split text into lines that fit maxw in font."""
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if pen.textlength(trial, font=font) <= maxw:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def draw_lines(x, y, lines, font, fill, leading):
    """Draw lines top to bottom, return the y after the last."""
    for line in lines:
        pen.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def disc(cx, cy, r, label, font):
    """A red numbered disc with a white number."""
    pen.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PAL["red"])
    box = pen.textbbox((0, 0), label, font=font)
    tw = box[2] - box[0]
    th = box[3] - box[1]
    pen.text((cx - tw / 2 - box[0], cy - th / 2 - box[1]), label,
             font=font, fill=WHITE)


def hline(y, weight=1, color=None):
    pen.line([M, y, W - M, y], fill=color or PAL["line"], width=weight)


def mark(x, y, text):
    """Small outlined status mark (CONFIRMED / REPORTED / CLAIM)."""
    col = {"CONFIRMED": PAL["green"], "REPORTED": PAL["navy"],
           "CLAIM": PAL["red"]}.get(text, PAL["navy"])
    tw = pen.textlength(text, font=MARK)
    pen.rectangle([x, y, x + tw + 8, y + 11], outline=col, width=1)
    pen.text((x + 4, y + 2), text, font=MARK, fill=col)
    return tw + 8


def masthead():
    pen.text((M, 10), "THE WORLD IN ONE DAY", font=EYEBROW,
             fill=PAL["ink"])
    right = "35 STORIES \u00b7 FRIDAY'S NEWS, ONE PAGE"
    pen.text((W - M - pen.textlength(right, font=EYEBROW), 10),
             right, font=EYEBROW, fill=PAL["ink"])
    hline(28, weight=2, color=PAL["ink"])
    title = "Friday 27 November 2026"
    tw = pen.textlength(title, font=MAST)
    pen.text(((W - tw) / 2, 34), title, font=MAST, fill=PAL["ink"])
    lede = ("Mines hit tankers near Hormuz \u00b7 Houthis strike Saudi "
            "ports \u00b7 Kushner flags halted Ukraine talks")
    lw = pen.textlength(lede, font=LEDE)
    pen.text(((W - lw) / 2, 84), lede, font=LEDE, fill=PAL["red"])
    hline(102)


def stat_band():
    pen.rectangle([M, 110, W - M, 162], fill=PAL["navy2"])
    stats = [
        ("2", "tankers hit by mines near Hormuz"),
        ("$96", "Brent crude after Hormuz and Houthi hits"),
        ("14", "dead in the Bogor mine flood"),
        ("8", "days of London Tube strikes ahead"),
        ("12,000", "Congo Ebola cases and counting"),
        ("98.1%", "chance of a Fed hike priced for December"),
    ]
    xs = [M + 10, 186, 348, 510, 672, 834]
    for (num, lab), x in zip(stats, xs):
        pen.text((x, 116), num, font=STAT_N, fill=(255, 204, 0))
        draw_lines(x, 142, wrap(lab, STAT_L, 146), STAT_L,
                   (220, 220, 220), 10)
    return 168


def region_bar(y):
    regions = [
        ("ASIA", 9, (122, 63, 146)),
        ("MIDDLE EAST", 9, (180, 132, 26)),
        ("EUROPE", 7, (0, 74, 137)),
        ("AFRICA", 2, (122, 74, 26)),
        ("AMERICAS", 7, (0, 128, 128)),
        ("OCEANIA", 1, (46, 125, 90)),
    ]
    seg = INNER / len(regions)
    for i, (name, n, col) in enumerate(regions):
        x0 = M + i * seg
        pen.rectangle([x0, y, x0 + seg - 1, y + 16], fill=col)
        label = "%s %d" % (name, n)
        tw = pen.textlength(label, font=REG_L)
        pen.text((x0 + (seg - tw) / 2, y + 3), label, font=REG_L,
                 fill=WHITE)
    return y + 16


# ---- tall hero art, 312x92, fresh flat-vector scenes ----

def art_hormuz(d, x, y):
    d.rectangle([x, y, x + 312, y + 92], fill=(10, 30, 60))
    for gy in (30, 52, 74):
        d.line([x, y + gy, x + 312, y + gy], fill=(30, 60, 100),
               width=2)
    # two tankers: long hull + bridge tower
    d.polygon([(x + 18, y + 62), (x + 128, y + 62), (x + 118, y + 74),
               (x + 26, y + 74)], fill=(8, 12, 20))
    d.rectangle([x + 96, y + 44, x + 118, y + 62], fill=(200, 40, 40))
    d.polygon([(x + 168, y + 62), (x + 292, y + 62), (x + 282, y + 74),
               (x + 176, y + 74)], fill=(8, 12, 20))
    d.rectangle([x + 240, y + 44, x + 262, y + 62], fill=(200, 40, 40))
    # spiked mine between them + orange blast star on the first tanker
    mx, my = x + 152, y + 46
    for ang in range(0, 360, 45):
        rad = math.radians(ang)
        d.line([mx + 10 * math.cos(rad), my + 10 * math.sin(rad),
                mx + 17 * math.cos(rad), my + 17 * math.sin(rad)],
               fill=(255, 204, 0), width=2)
    d.ellipse([mx - 10, my - 10, mx + 10, my + 10], fill=(40, 40, 40))
    for ang in range(0, 360, 30):
        rad = math.radians(ang)
        d.line([x + 108 + 8 * math.cos(rad), y + 52 + 8 * math.sin(rad),
                x + 108 + 15 * math.cos(rad), y + 52 + 15 * math.sin(rad)],
               fill=(255, 150, 0), width=3)
    d.text((x + 226, y + 12), "$96", font=load("DejaVuSerif-Bold.ttf", 26),
           fill=(255, 204, 0))
    d.text((x + 226, y + 42), "BRENT", font=EYEBROW, fill=WHITE)
    d.rectangle([x, y, x + 138, y + 15], fill=PAL["red"])
    d.text((x + 6, y + 3), "MINES IN THE STRAIT", font=CAP, fill=WHITE)


def art_houthi(d, x, y):
    d.rectangle([x, y, x + 312, y + 92], fill=(52, 30, 18))
    d.rectangle([x, y + 58, x + 312, y + 92], fill=(30, 18, 12))
    for tx in (42, 110, 178, 246):
        d.rectangle([x + tx, y + 34, x + tx + 14, y + 92],
                    fill=(20, 12, 8))
        d.polygon([(x + tx + 4, y + 30), (x + tx + 10, y + 30),
                   (x + tx + 7, y + 20)], fill=(255, 150, 0))
    d.polygon([(x + 262, y + 92), (x + 262, y + 40), (x + 300, y + 56),
               (x + 300, y + 92)], fill=(15, 10, 6))
    d.ellipse([x + 218, y + 12, x + 238, y + 32], fill=(255, 120, 0))
    d.polygon([(x + 218, y + 22), (x + 228, y + 4), (x + 238, y + 22)],
              fill=(255, 190, 0))
    d.rectangle([x, y, x + 122, y + 15], fill=PAL["red"])
    d.text((x + 6, y + 3), "JIZAN + JEDDAH", font=CAP, fill=WHITE)


def art_kushner(d, x, y):
    d.rectangle([x, y, x + 312, y + 92], fill=(20, 30, 60))
    # Kremlin towers: onion domes on brighter spires
    for tx, th in ((36, 46), (96, 46), (168, 46)):
        d.rectangle([x + tx, y + 92 - th, x + tx + 18, y + 92],
                    fill=(70, 95, 140))
        d.ellipse([x + tx - 3, y + 92 - th - 22, x + tx + 21,
                   y + 92 - th + 2], fill=(255, 204, 0))
    # a drone silhouette crossed out in red
    dx, dy = x + 252, y + 34
    d.line([dx - 16, dy - 8, dx + 16, dy + 8], fill=(220, 220, 220),
           width=3)
    d.line([dx - 16, dy + 8, dx + 16, dy - 8], fill=(220, 220, 220),
           width=3)
    d.ellipse([dx - 26, dy - 26, dx + 26, dy + 26], outline=(255, 60, 60),
              width=4)
    d.line([dx - 19, dy - 19, dx + 19, dy + 19], fill=(255, 60, 60),
           width=4)
    d.rectangle([x, y + 76, x + 156, y + 91], fill=PAL["red"])
    d.text((x + 6, y + 79), "PUTIN HOME CLAIM", font=CAP, fill=WHITE)


HERO_ART = [art_hormuz, art_houthi, art_kushner]

# ---- medium scenes, 232x56, flat illustrations like the top-5 refs ----

def stag(d, x, y, text, fill=PAL["red"]):
    w = d.textlength(text, font=CAP) + 12
    d.rectangle([x, y, x + w, y + 14], fill=fill)
    d.text((x + 6, y + 2), text, font=CAP, fill=WHITE)


def strip(d, x, y, kind, accent):
    # accent is kept for the caller; each scene picks its own palette
    if kind == "trefoil":
        d.rectangle([x, y, x + 232, y + 56], fill=(28, 32, 46))
        for sx, sy in ((18, 10), (52, 6), (96, 12), (150, 8), (200, 10),
                       (222, 6)):
            d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2],
                      fill=(220, 220, 220))
        d.polygon([(x, y + 56), (x, y + 44), (x + 70, y + 38),
                   (x + 130, y + 46), (x + 232, y + 40), (x + 232, y + 56)],
                  fill=(40, 48, 36))
        d.line([x + 58, y + 48, x + 150, y + 12], fill=(180, 180, 180),
               width=7)
        d.polygon([(x + 150, y + 12), (x + 168, y + 6), (x + 162, y + 20)],
                  fill=(220, 220, 220))
        d.polygon([(x + 58, y + 48), (x + 74, y + 52), (x + 66, y + 40)],
                  fill=(150, 150, 150))
        d.polygon([(x + 52, y + 50), (x + 62, y + 56), (x + 44, y + 56)],
                  fill=(255, 150, 0))
        d.line([x + 62, y + 48, x + 48, y + 56], fill=(120, 120, 120),
               width=3)
        d.line([x + 62, y + 48, x + 78, y + 56], fill=(120, 120, 120),
               width=3)
    elif kind == "stars":
        d.rectangle([x, y, x + 232, y + 56], fill=(18, 44, 92))
        cx, cy = x + 56, y + 28
        for k in range(12):
            rad = math.radians(360 * k / 12 - 90)
            d.ellipse([cx + 18 * math.cos(rad) - 2,
                       cy + 18 * math.sin(rad) - 2,
                       cx + 18 * math.cos(rad) + 2,
                       cy + 18 * math.sin(rad) + 2], fill=(255, 204, 0))
        d.rectangle([x + 120, y + 16, x + 222, y + 56],
                    fill=(200, 200, 200))
        d.polygon([(x + 112, y + 16), (x + 230, y + 16), (x + 171, y + 4)],
                  fill=(220, 220, 220))
        for bx in (132, 152, 172, 192, 212):
            d.rectangle([x + bx - 3, y + 22, x + bx + 3, y + 50],
                        fill=(120, 120, 120))
        d.rectangle([x + 120, y + 50, x + 222, y + 56], fill=(90, 90, 90))
        d.ellipse([x + 196, y + 2, x + 224, y + 30], fill=(255, 204, 0))
        d.text((x + 203, y + 8), "€",
               font=load("DejaVuSerif-Bold.ttf", 18), fill=(0, 0, 0))
    elif kind == "chip":
        d.rectangle([x, y, x + 232, y + 56], fill=(0, 70, 50))
        d.line([x + 8, y + 12, x + 60, y + 12, x + 60, y + 28],
               fill=(255, 204, 0), width=2)
        d.line([x + 8, y + 44, x + 40, y + 44, x + 40, y + 30],
               fill=(255, 204, 0), width=2)
        d.rectangle([x + 84, y + 10, x + 148, y + 46], fill=(20, 20, 20))
        d.rectangle([x + 96, y + 18, x + 136, y + 38], fill=(0, 110, 70))
        for px in range(90, 144, 9):
            d.line([x + px, y + 6, x + px, y + 10], fill=(255, 204, 0),
                   width=2)
            d.line([x + px, y + 46, x + px, y + 50], fill=(255, 204, 0),
                   width=2)
        for py in range(16, 44, 9):
            d.line([x + 80, y + py, x + 84, y + py], fill=(255, 204, 0),
                   width=2)
            d.line([x + 148, y + py, x + 152, y + py], fill=(255, 204, 0),
                   width=2)
        d.rectangle([x + 168, y + 20, x + 196, y + 48], fill=(40, 40, 40))
        d.rectangle([x + 200, y + 28, x + 224, y + 48], fill=(60, 60, 60))
    elif kind == "mine":
        d.rectangle([x, y, x + 232, y + 56], fill=(150, 110, 50))
        d.line([x + 60, y + 52, x + 76, y + 10], fill=(60, 40, 20), width=4)
        d.line([x + 96, y + 52, x + 80, y + 10], fill=(60, 40, 20), width=4)
        d.line([x + 66, y + 34, x + 90, y + 34], fill=(60, 40, 20), width=3)
        d.ellipse([x + 72, y + 6, x + 84, y + 18], fill=(255, 204, 0))
        d.polygon([(x + 100, y + 52), (x + 130, y + 34), (x + 160, y + 52)],
                  fill=(90, 60, 30))
        d.rectangle([x, y + 42, x + 232, y + 56], fill=(30, 90, 140))
        d.line([x + 8, y + 47, x + 60, y + 47, x + 90, y + 50, x + 150,
                y + 47, x + 224, y + 50], fill=(150, 200, 240), width=2)
        stag(d, x + 158, y + 4, "14 DEAD")
    elif kind == "roundel":
        d.rectangle([x, y, x + 232, y + 56], fill=(210, 210, 210))
        d.ellipse([x + 18, y + 8, x + 66, y + 48], outline=(200, 0, 0),
                  width=5)
        d.rectangle([x + 8, y + 24, x + 76, y + 32], fill=(0, 40, 160))
        d.rectangle([x + 100, y + 10, x + 200, y + 52], fill=(200, 0, 0))
        d.rectangle([x + 100, y + 38, x + 200, y + 52],
                    fill=(240, 240, 240))
        d.rectangle([x + 112, y + 18, x + 140, y + 32],
                    fill=(180, 220, 240))
        d.rectangle([x + 160, y + 18, x + 188, y + 32],
                    fill=(180, 220, 240))
        d.rectangle([x, y + 52, x + 232, y + 56], fill=(60, 60, 60))
    elif kind == "drone":
        d.rectangle([x, y, x + 232, y + 56], fill=(96, 104, 122))
        for bx, bh in ((8, 22), (40, 30), (76, 18), (108, 26), (144, 20),
                       (176, 28), (208, 16)):
            d.rectangle([x + bx, y + 56 - bh, x + bx + 28, y + 56],
                        fill=(50, 54, 64))
        d.ellipse([x + 48, y + 8, x + 62, y + 20], fill=(200, 200, 200))
        d.ellipse([x + 54, y + 2, x + 66, y + 12], fill=(220, 220, 220))
        d.ellipse([x + 168, y + 12, x + 196, y + 26], fill=(220, 220, 220))
        for ox, oy in ((-16, -8), (16, -8), (-16, 8), (16, 8)):
            d.ellipse([x + 182 + ox - 7, y + 19 + oy - 2,
                       x + 182 + ox + 7, y + 19 + oy + 2],
                      fill=(180, 180, 180))
    elif kind == "jet":
        d.rectangle([x, y, x + 232, y + 56], fill=(40, 90, 160))
        d.ellipse([x + 12, y + 8, x + 52, y + 20], fill=(240, 240, 240))
        d.ellipse([x + 180, y + 38, x + 224, y + 50], fill=(220, 220, 240))
        d.polygon([(x + 70, y + 30), (x + 150, y + 18), (x + 168, y + 28),
                   (x + 150, y + 38)], fill=(230, 230, 230))
        d.polygon([(x + 96, y + 28), (x + 112, y + 10), (x + 120, y + 28)],
                  fill=(200, 200, 200))
        d.polygon([(x + 96, y + 32), (x + 112, y + 50), (x + 120, y + 32)],
                  fill=(200, 200, 200))
        d.polygon([(x + 150, y + 22), (x + 164, y + 12), (x + 166, y + 26)],
                  fill=(180, 180, 180))
        stag(d, x + 8, y + 38, "$622M", fill=(20, 30, 60))
    elif kind == "virus":
        d.rectangle([x, y, x + 232, y + 56], fill=(90, 20, 20))
        cx, cy = x + 62, y + 28
        for ang in range(0, 360, 30):
            rad = math.radians(ang)
            d.line([cx + 13 * math.cos(rad), cy + 13 * math.sin(rad),
                    cx + 20 * math.cos(rad), cy + 20 * math.sin(rad)],
                   fill=(255, 120, 120), width=3)
        d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(200, 40, 40))
        for vx, vy, r in ((150, 18, 8), (196, 36, 10)):
            for ang in range(0, 360, 45):
                rad = math.radians(ang)
                d.line([x + vx + r * math.cos(rad),
                        y + vy + r * math.sin(rad),
                        x + vx + (r + 6) * math.cos(rad),
                        y + vy + (r + 6) * math.sin(rad)],
                       fill=(255, 120, 120), width=2)
            d.ellipse([x + vx - r, y + vy - r, x + vx + r, y + vy + r],
                      fill=(200, 40, 40))
        stag(d, x + 168, y + 4, "12,000", fill=(20, 20, 20))
    elif kind == "warn":
        d.rectangle([x, y, x + 232, y + 56], fill=(40, 40, 50))
        d.polygon([(x + 34, y + 6), (x + 62, y + 50), (x + 6, y + 50)],
                  fill=(255, 204, 0))
        d.text((x + 30, y + 26), "!", font=EYEBROW, fill=(0, 0, 0))
        d.polygon([(x + 96, y + 16), (x + 108, y + 16), (x + 116, y + 44),
                   (x + 88, y + 44)], fill=(200, 220, 230))
        d.rectangle([x + 96, y + 34, x + 108, y + 44], fill=(80, 200, 80))
        d.polygon([(x + 140, y + 22), (x + 150, y + 22), (x + 156, y + 44),
                   (x + 134, y + 44)], fill=(200, 220, 230))
        d.rectangle([x + 138, y + 36, x + 152, y + 44], fill=(80, 200, 80))
        d.rectangle([x + 176, y + 28, x + 198, y + 52], fill=(90, 140, 60))
        d.rectangle([x + 202, y + 34, x + 222, y + 52], fill=(120, 90, 40))
        d.ellipse([x + 180, y + 6, x + 206, y + 20], fill=(180, 220, 180))
        d.ellipse([x + 196, y + 2, x + 216, y + 14], fill=(200, 230, 200))
    elif kind == "flame":
        d.rectangle([x, y, x + 232, y + 56], fill=(50, 30, 20))
        for tx, th in ((16, 34), (48, 44), (84, 30), (180, 38), (208, 28)):
            d.rectangle([x + tx, y + 56 - th, x + tx + 14, y + 56],
                        fill=(20, 16, 12))
            d.ellipse([x + tx + 4, y + 56 - th - 6, x + tx + 10,
                       y + 56 - th], fill=(255, 190, 0))
        d.polygon([(x + 120, y + 52), (x + 136, y + 10), (x + 152, y + 52)],
                  fill=(255, 120, 0))
        d.polygon([(x + 128, y + 52), (x + 136, y + 24), (x + 144, y + 52)],
                  fill=(255, 190, 0))
        d.ellipse([x + 130, y + 2, x + 146, y + 12], fill=(120, 120, 120))
        d.ellipse([x + 140, y + 6, x + 154, y + 14], fill=(140, 140, 140))
        stag(d, x + 8, y + 4, "7 INJURED")
    elif kind == "bank":
        d.rectangle([x, y, x + 232, y + 56], fill=(18, 26, 46))
        d.polygon([(x + 12, y + 22), (x + 108, y + 22), (x + 60, y + 8)],
                  fill=(220, 220, 220))
        for cx in (24, 44, 64, 84, 100):
            d.rectangle([x + cx - 3, y + 24, x + cx + 3, y + 50],
                        fill=(200, 200, 200))
        d.rectangle([x + 12, y + 50, x + 108, y + 56], fill=(160, 160, 160))
        d.line([x + 128, y + 44, x + 156, y + 36, x + 180, y + 40,
                x + 208, y + 18, x + 226, y + 10], fill=(255, 204, 0),
               width=3)
        d.polygon([(x + 226, y + 10), (x + 218, y + 10), (x + 226, y + 18)],
                  fill=(255, 204, 0))
        stag(d, x + 150, y + 2, "98.1%", fill=(0, 80, 50))
    elif kind == "pct":
        d.rectangle([x, y, x + 232, y + 56], fill=(200, 180, 140))
        d.rectangle([x + 12, y + 30, x + 76, y + 52], fill=(180, 50, 40))
        d.rectangle([x + 12, y + 10, x + 60, y + 28], fill=(40, 90, 160))
        d.rectangle([x + 164, y + 30, x + 224, y + 52], fill=(60, 140, 60))
        d.rectangle([x + 176, y + 10, x + 224, y + 28], fill=(200, 140, 40))
        for cx in (20, 36, 52, 68):
            d.line([x + cx, y + 32, x + cx, y + 50], fill=(140, 30, 25),
                   width=1)
        d.ellipse([x + 96, y + 6, x + 136, y + 50], fill=WHITE)
        d.text((x + 102, y + 12), "%",
               font=load("DejaVuSerif-Bold.ttf", 26), fill=PAL["red"])


def heroes(top):
    cols = [
        {
            "n": "1", "art": 0, "cap": "STRAIT OF HORMUZ \u00b7 MINES HIT TANKERS",
            "kick": "HORMUZ \u00b7 SHIPPING",
            "title": "Mines strike tankers near Hormuz; Brent jumps",
            "body": "Iran says naval mines set two tankers ablaze near Oman's "
                    "Khasab port; Brent crude jumps past $96 a barrel.",
            "src": "Reuters, UKMTO", "mark": "CLAIM",
        },
        {
            "n": "2", "art": 1, "cap": "SAUDI ARABIA \u00b7 PORTS AND REFINERY HIT",
            "kick": "JIZAN + JEDDAH \u00b7 WAR",
            "title": "Houthis hit Saudi ports and refinery",
            "body": "Houthis say they struck Jeddah and Jizan ports; a blast at "
                    "the Jizan refinery disrupts output and kills one worker.",
            "src": "Reuters, AFP", "mark": "REPORTED",
        },
        {
            "n": "3", "art": 2, "cap": "WASHINGTON \u00b7 TALKS STALLED",
            "kick": "WASHINGTON \u00b7 DIPLOMACY",
            "title": "Kushner: talks halted over alleged Putin-home strike",
            "body": "Kushner says Ukraine talks stalled after an alleged strike "
                    "on Putin's residence; US intelligence and Trump say it "
                    "never happened.",
            "src": "Reports", "mark": "CLAIM",
        },
    ]
    cw = (INNER - 24) // 3
    img = Image.new("RGB", (312, 92))
    idraw = ImageDraw.Draw(img)
    for c in cols:
        HERO_ART[c["art"]](idraw, 0, 0)
        c["img"] = img.copy()
    tops = []
    for i, c in enumerate(cols):
        x = M + i * (cw + 12)
        sheet.paste(c["img"], (x, top))
        pen.rectangle([x, top + 92 - 16, x + 312, top + 92],
                      fill=(10, 10, 14))
        pen.text((x + 6, top + 92 - 13), c["cap"], font=CAP, fill=WHITE)
        ky = top + 92 + 6
        disc(x + 9, ky + 8, 9, c["n"], NUM)
        pen.text((x + 24, ky), c["kick"], font=KICK, fill=PAL["red"])
        tl = wrap(c["title"], HERO_T, cw)
        hy = ky + 22
        draw_lines(x, hy, tl, HERO_T, PAL["ink"], 22)
        bl = wrap(c["body"], BODY, cw)
        dy = hy + len(tl) * 22 + 6
        draw_lines(x, dy, bl, BODY, PAL["soft"], 12)
        sy = dy + len(bl) * 12 + 6
        pen.text((x, sy), "SOURCE: " + c["src"], font=SRC,
                 fill=PAL["soft"])
        mark(x + 150, sy - 1, c["mark"])
        tops.append(sy + 12)
    end = max(tops)
    hline(end + 8)
    return end + 8


def mediums(top):
    items = [
        ("4", "trefoil", (20, 20, 26), "SEOUL \u00b7 NUCLEAR",
         "Kim calls for more warheads on plant tour",
         "Kim calls for more warheads on a nuclear plant tour; vows to "
         "expand the programme.",
         "KCNA, Reuters", "REPORTED"),
        ("5", "stars", (0, 40, 90), "BRUSSELS \u00b7 EUROPE",
         "EU leaders chase deal on $1.7tn budget",
         "EU leaders push for a unified $1.7tn budget and Ukraine aid "
         "deal by December.",
         "Reuters", "REPORTED"),
        ("6", "chip", (0, 80, 50), "WASHINGTON \u00b7 TECH",
         "Nvidia halts server shipments to Asia",
         "Nvidia tells Dell and Supermicro to halt server shipments "
         "under new US rules.",
         "FT, Reuters", "REPORTED"),
        ("7", "mine", (90, 60, 20), "BOGOR \u00b7 DISASTER",
         "Bogor mine flood toll hits 14 dead",
         "The toll from the flooded illegal gold mine rises to 14 dead "
         "and 12 missing.",
         "Reports", "REPORTED"),
        ("8", "roundel", (240, 240, 240), "LONDON \u00b7 TRANSPORT",
         "Tube drivers begin eight days of strikes",
         "London Tube drivers start the first of eight straight days of "
         "winter strikes.",
         "Reports", "CONFIRMED"),
        ("9", "drone", (60, 60, 60), "GAZA \u00b7 WAR",
         "Israeli drone strike kills three in Gaza City",
         "An Israeli drone strike kills three Palestinians in Gaza City.",
         "Reports", "REPORTED"),
        ("10", "jet", (0, 90, 160), "WASHINGTON \u00b7 DEFENCE",
         "US clears $622m F-16 sale to Ukraine",
         "The State Department authorises a $622m sale of F-16 "
         "equipment to Ukraine.",
         "Reports", "CONFIRMED"),
        ("11", "virus", (70, 10, 10), "KINSHASA \u00b7 HEALTH",
         "Congo Ebola cases pass 12,000",
         "Congo's Ebola outbreak passes 12,000 cases; fighting in Ituri "
         "drives aid out.",
         "Reports", "REPORTED"),
        ("12", "warn", (255, 240, 180), "JERUSALEM \u00b7 WAR",
         "Israel warns Iran is building chemical arms",
         "Israel cautions that Iran is developing a chemical weapons "
         "programme.",
         "Reports", "CLAIM"),
        ("13", "flame", (30, 18, 12), "BANGKOK \u00b7 DISASTER",
         "Thai refinery blast injures seven",
         "A blast at a Thai oil refinery injures seven workers, four of "
         "them seriously.",
         "Reports", "REPORTED"),
        ("14", "bank", (18, 26, 46), "NEW YORK \u00b7 MARKETS",
         "Markets price a near-certain Fed hike",
         "Traders now price a 98.1% chance of a Fed hike in December "
         "after hot inflation.",
         "Reports", "REPORTED"),
        ("15", "pct", (248, 244, 233), "WASHINGTON \u00b7 TRADE",
         "Trump stands by tariffs despite backlash",
         "Trump reaffirms his tariff stance despite voter backlash over "
         "higher prices.",
         "Reports", "REPORTED"),
    ]
    cw = 232
    gap = 12
    y = top
    for row in range(3):
        row_items = items[row * 4:(row + 1) * 4]
        im = Image.new("RGB", (232, 56))
        idr = ImageDraw.Draw(im)
        heights = []
        # body is kept in the item data but not drawn: the reference
        # format is scene + kicker + headline + source only
        for j, (n, kind, acc, kick, title, body, src, mk) in enumerate(row_items):
            strip(idr, 0, 0, kind, acc)
            x = M + j * (cw + gap)
            sheet.paste(im, (x, y))
            ky = y + 62
            disc(x + 8, ky + 7, 8, n, NUM_S)
            pen.text((x + 22, ky), kick, font=KICK_S, fill=PAL["red"])
            tl = wrap(title, MED_T, cw)
            hy = ky + 14
            draw_lines(x, hy, tl, MED_T, PAL["ink"], 14)
            sy = hy + len(tl) * 14 + 3
            pen.text((x, sy), "SOURCE: " + src, font=SRC,
                     fill=PAL["soft"])
            mark(x + 120, sy - 1, mk)
            heights.append(sy + 10)
        y = max(heights) + 6
    hline(y)
    return y


# ---- dotted world map, 20 more stories, date check, footer ----

def world_map(top):
    from PIL import Image as _Image
    land = _Image.open(os.path.join(ROOT, "worldmap.png")).convert("L")
    land = land.resize((300, 92))
    base = _Image.new("RGB", (300, 92), PAL["navy"])
    bd = ImageDraw.Draw(base)
    for px in range(300):
        for py in range(92):
            if land.getpixel((px, py)) > 128 and px % 3 == 0 and py % 3 == 0:
                bd.ellipse([px - 1, py - 1, px + 1, py + 1],
                           fill=(200, 210, 230))
    pins = [
        (56.2, 26.2, "1", (0, 0)),
        (42.55, 16.9, "2", (0, 0)),
        (-77.0, 38.9, "3", (0, 0)),
        (125.7, 39.0, "4", (0, 0)),
        (4.35, 50.85, "5", (0, 0)),
        (-77.0, 38.9, "6", (22, -16)),
        (106.8, -6.6, "7", (0, 0)),
        (-0.1, 51.5, "8", (0, 0)),
        (34.45, 31.5, "9", (0, 0)),
        (-77.0, 38.9, "10", (-24, 12)),
        (15.3, -4.3, "11", (0, 0)),
        (35.2, 31.8, "12", (0, 0)),
        (100.5, 13.75, "13", (0, 0)),
        (-74.0, 40.7, "14", (0, 0)),
        (-77.0, 38.9, "15", (24, 18)),
    ]
    for lon, lat, label, (ox, oy) in pins:
        px = int((lon + 180) / 360 * 300) + ox
        py = int((90 - lat) / 180 * 92) + oy
        bd.ellipse([px - 6, py - 6, px + 6, py + 6], fill=PAL["red"])
        box = bd.textbbox((0, 0), label, font=MAP_N)
        tw = box[2] - box[0]
        th = box[3] - box[1]
        bd.text((px - tw / 2 - box[0], py - th / 2 - box[1]), label,
                font=MAP_N, fill=WHITE)
    return base


def bottom(top):
    pen.text((M, top), "WHERE IT HAPPENED", font=SECT, fill=PAL["ink"])
    pen.text((M + 330, top), "ALSO ON FRIDAY 27 NOVEMBER \u2014 20 MORE "
             "STORIES", font=SECT, fill=PAL["ink"])
    sheet.paste(world_map(top), (M, top + 22))
    pen.text((M, top + 122), "Pins 1\u201315 mark the pictured stories.",
             font=MAP_C, fill=PAL["soft"])
    also = [
        ("ANKARA", "Erdogan welcomes Haftar in Ankara.", "Reports"),
        ("BAGHDAD", "Iraq judge to hold national dialogue on Erbil rows.",
         "Reports"),
        ("CAIRO", "Sisi and Qatari emir discuss Gaza ceasefire.",
         "Reports"),
        ("YANGON", "Myanmar rejects parts of genocide ruling.", "Reports"),
        ("HONG KONG", "City marks one year since deadly high-rise fire.",
         "Reports"),
        ("WINDSOR", "Two arrested over burglary at William and Kate's "
         "home.", "Reports"),
        ("TALLINN", "Estonia to shut rail border with Russia.", "Reports"),
        ("PARIS", "French cyber chief warns of 'unprecedented' threat.",
         "Reports"),
        ("NEW DELHI", "India disputes US 'overcapacity' claims.",
         "Reports"),
        ("BEIJING", "China reserves right to answer US tariffs.",
         "Reports"),
        ("SINGAPORE", "Singapore urges US to rethink tariffs.", "Reports"),
        ("HANOI", "Vietnam races to seal US trade deal.", "Reports"),
        ("BRASILIA", "Brazil condemns Trump's tariff plan.", "Reports"),
        ("WELLINGTON", "Final NZ results confirm parliament line-up.",
         "Reports"),
        ("LONDON", "UK wins 'Swiss-like' say in EU deals.", "Reports"),
        ("BAGHDAD", "Iraqi court jails 8 Frenchmen for life over ISIS.",
         "Reports"),
        ("GAZA", "Katz warns of Gaza operation displacing a million.",
         "Reports"),
        ("GENEVA", "UN agency backs Palestinian economic recovery.",
         "Reports"),
        ("WASHINGTON", "US winter weather snarls Thanksgiving travel.",
         "Reports"),
        ("JEDDAH", "Coalition intercepts Houthi drone near Jeddah port.",
         "Reports"),
    ]
    ax = M + 330
    colw = 320
    for i, (city, text, src) in enumerate(also):
        col = i // 10
        row = i % 10
        x = ax + col * colw
        y = top + 22 + row * 10
        pen.text((x, y), "%d. %s \u2014 %s (%s)" % (i + 16, city, text, src),
                 font=ALSO_T, fill=PAL["ink"])
    also_end = top + 22 + 10 * 10
    dc_y = max(top + 140, also_end + 8)
    dc = ("DATE CHECK \u2014 Left out as earlier news, NOT shown as "
          "Friday's: EU \u20ac45bn loan clash \u00b7 Kim's tactical nuclear "
          "deployment \u00b7 Savasleyka airbase hit \u00b7 FCC clears SpaceX "
          "1M satellites \u00b7 LUKOIL $10bn deal \u00b7 Spain snap vote "
          "\u00b7 Taiwan tariffs 15% \u00b7 ISIL attack in Hasakah \u00b7 "
          "Zambia protest ban \u00b7 Sanaa blast \u00b7 Australia tech law "
          "\u00b7 S&P warns Nvidia \u00b7 ABC licence blocked \u00b7 Cairo "
          "fuel fire, 31 killed \u00b7 Macy's parade grounded.")
    pen.rectangle([M, dc_y, W - M, dc_y + 30], outline=PAL["red"], width=2)
    draw_lines(M + 6, dc_y + 5, wrap(dc, ALSO_T, INNER - 12), ALSO_T,
               PAL["red"], 10)
    fy = dc_y + 36
    pen.text((M, fy), "Every story here happened, or was first reported, "
             "on Friday 27 November 2026 in at least one time zone. "
             "Claims are attributed; forecasts are flagged. Original "
             "drawings.", font=FOOT, fill=PAL["soft"])
    pen.text((M, fy + 10), "Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 FT "
             "\u00b7 Newsquawk.", font=FOOT, fill=PAL["soft"])
    return fy + 22


def main():
    masthead()
    after_band = stat_band()
    after_region = region_bar(after_band + 4)
    after_heroes = heroes(after_region + 8)
    after_mediums = mediums(after_heroes + 8)
    final_y = bottom(after_mediums + 8)
    print("final content bottom y:", final_y, "of", H)
    out = os.path.join(ROOT, "entry.png")
    sheet.save(out)
    print("saved", out, sheet.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
