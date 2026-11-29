#!/usr/bin/env python3
"""Draw the front page for Sunday 29 November 2026.

Deterministic, standard library + Pillow only, no network access.
Every picture is a simple vector-style drawing built from PIL
primitives (rectangles, polygons, ellipses, lines). Run from the
repository root:

    python3 tools/render.py

writes assets/entry.png (1024x1024, under 1 MiB).
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
EDGE = 28

PAPER = (248, 244, 232)
NAVY = (20, 38, 74)
NAVY_DARK = (13, 26, 52)
GOLD = (212, 175, 70)
RED = (178, 34, 34)
INK = (24, 24, 24)
BODY = (52, 52, 52)
GREY = (96, 96, 92)
RULE = (180, 172, 150)
FAINT = (220, 214, 196)

FONTS = "/usr/share/fonts/truetype/dejavu"


def load(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def serif_b(size):
    return load("DejaVuSerif-Bold.ttf", size)


def sans_b(size):
    return load("DejaVuSans-Bold.ttf", size)


def sans(size):
    return load("DejaVuSans.ttf", size)


def wrap_text(draw, text, fnt, width):
    """Greedy word wrap measured with the real font metrics."""
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def put_lines(draw, lines, fnt, x, y, fill, step):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def rule(draw, x0, x1, y, fill=RULE, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def burst(draw, cx, cy, r, colours):
    """A spiky explosion burst in concentric colours."""
    for rad, col in colours:
        pts = []
        for k in range(12):
            rr = rad if k % 2 == 0 else rad * 0.55
            ang = math.radians(k * 30)
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        draw.polygon(pts, fill=col)


# ---------------------------------------------------------------- pictures

def pic_spain(d, x, y, w, h):
    """Ballot box in Spanish red and gold, parliament behind it."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 240))
    # parliament block
    d.rectangle([x + w * 0.10, y + h * 0.52, x + w * 0.90, y + h * 0.90],
                fill=(232, 226, 210), outline=NAVY_DARK, width=2)
    d.polygon([(x + w * 0.06, y + h * 0.52), (x + w * 0.50, y + h * 0.36),
               (x + w * 0.94, y + h * 0.52)], fill=(150, 140, 118))
    for i in range(6):
        cx = x + w * (0.15 + i * 0.125)
        d.rectangle([cx, y + h * 0.60, cx + w * 0.06, y + h * 0.86],
                    fill=(140, 160, 185))
    # Spanish flag stripes, top left
    d.rectangle([x + w * 0.06, y + h * 0.07, x + w * 0.34, y + h * 0.12],
                fill=(200, 40, 40))
    d.rectangle([x + w * 0.06, y + h * 0.12, x + w * 0.34, y + h * 0.19],
                fill=(255, 206, 0))
    d.rectangle([x + w * 0.06, y + h * 0.19, x + w * 0.34, y + h * 0.24],
                fill=(200, 40, 40))
    # ballot box, front right
    d.rectangle([x + w * 0.52, y + h * 0.44, x + w * 0.94, y + h * 0.94],
                fill=(200, 50, 50), outline=NAVY_DARK, width=2)
    d.rectangle([x + w * 0.58, y + h * 0.38, x + w * 0.88, y + h * 0.44],
                fill=(170, 35, 35), outline=NAVY_DARK, width=2)
    d.rectangle([x + w * 0.68, y + h * 0.395, x + w * 0.78, y + h * 0.425],
                fill=(20, 20, 20))
    d.polygon([(x + w * 0.69, y + h * 0.20), (x + w * 0.79, y + h * 0.20),
               (x + w * 0.78, y + h * 0.39), (x + w * 0.68, y + h * 0.39)],
              fill=(255, 255, 255), outline=INK)
    d.line([(x + w * 0.70, y + h * 0.29), (x + w * 0.73, y + h * 0.33),
            (x + w * 0.78, y + h * 0.24)], fill=RED, width=3)
    d.text((x + w * 0.60, y + h * 0.70), "VOTA", font=sans_b(26),
           fill=(255, 255, 255))


def pic_taiwan(d, x, y, w, h):
    """Green ballot box with a big 10/22 score, island hills behind."""
    d.rectangle([x, y, x + w, y + h], fill=(206, 228, 214))
    # hills
    d.polygon([(x, y + h), (x + w * 0.28, y + h * 0.42),
               (x + w * 0.55, y + h)], fill=(120, 165, 120))
    d.polygon([(x + w * 0.40, y + h), (x + w * 0.72, y + h * 0.34),
               (x + w, y + h)], fill=(95, 145, 100))
    d.rectangle([x, y + h * 0.80, x + w, y + h], fill=(170, 200, 170))
    # ballot box
    d.rectangle([x + w * 0.18, y + h * 0.44, x + w * 0.82, y + h * 0.92],
                fill=(30, 130, 70), outline=NAVY_DARK, width=2)
    d.rectangle([x + w * 0.26, y + h * 0.37, x + w * 0.74, y + h * 0.44],
                fill=(20, 100, 55), outline=NAVY_DARK, width=2)
    d.rectangle([x + w * 0.44, y + h * 0.39, x + w * 0.56, y + h * 0.42],
                fill=(20, 20, 20))
    score = "10/22"
    sf = sans_b(24)
    d.text((x + w * 0.50 - d.textlength(score, font=sf) / 2, y + h * 0.56),
           score, font=sf, fill=(255, 255, 255))
    sub = "SEATS WON"
    uf = sans_b(12)
    d.text((x + w * 0.50 - d.textlength(sub, font=uf) / 2, y + h * 0.78),
           sub, font=uf, fill=(220, 255, 230))


def pic_ship(d, x, y, w, h):
    """Night sea: a warship listing and sinking, drone boat, blast."""
    d.rectangle([x, y, x + w, y + h], fill=(18, 30, 58))
    for sx, sy in ((0.10, 0.12), (0.32, 0.07), (0.55, 0.16), (0.78, 0.09),
                   (0.90, 0.20), (0.22, 0.24), (0.65, 0.26)):
        d.ellipse([x + w * sx - 2, y + h * sy - 2,
                   x + w * sx + 2, y + h * sy + 2], fill=(240, 240, 220))
    # moon
    d.ellipse([x + w * 0.78, y + h * 0.06, x + w * 0.93, y + h * 0.21],
              fill=(235, 230, 200))
    # sea
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(28, 70, 110))
    for i in range(4):
        wy = y + h * (0.68 + i * 0.08)
        d.line([(x + w * 0.05, wy), (x + w * 0.95, wy)],
               fill=(90, 140, 180), width=2)
    # listing warship
    d.polygon([(x + w * 0.12, y + h * 0.52), (x + w * 0.58, y + h * 0.44),
               (x + w * 0.52, y + h * 0.62), (x + w * 0.14, y + h * 0.66)],
              fill=(90, 95, 105), outline=(200, 200, 200), width=1)
    d.rectangle([x + w * 0.20, y + h * 0.40, x + w * 0.30, y + h * 0.52],
                fill=(70, 75, 85))
    d.line([(x + w * 0.24, y + h * 0.40), (x + w * 0.24, y + h * 0.28)],
           fill=(180, 180, 180), width=2)
    # blast on the ship
    burst(d, x + w * 0.55, y + h * 0.38, 30,
          [(30, (255, 140, 0)), (21, (255, 190, 40)), (12, (255, 230, 120))])
    # small drone boat speeding in
    bx, by = x + w * 0.78, y + h * 0.72
    d.polygon([(bx - 18, by), (bx + 18, by - 6), (bx + 18, by + 6)],
              fill=(40, 40, 44), outline=(220, 220, 220), width=1)
    d.line([(bx - 18, by + 8), (bx - 34, by + 12)], fill=(220, 220, 220), width=2)
    d.ellipse([bx - 2, by - 2, bx + 2, by + 2], fill=(255, 60, 60))


def pic_hormuz(d, x, y, w, h):
    """A cargo ship in a narrow strait, a drone overhead, warning sky."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 200, 140))
    d.ellipse([x + w * 0.76, y + h * 0.06, x + w * 0.94, y + h * 0.24],
              fill=(250, 230, 170))
    # cliffs on both sides of the strait
    d.polygon([(x, y + h * 0.30), (x + w * 0.18, y + h * 0.45),
               (x, y + h * 0.75)], fill=(150, 120, 90))
    d.polygon([(x + w, y + h * 0.28), (x + w * 0.84, y + h * 0.44),
               (x + w, y + h * 0.72)], fill=(140, 112, 84))
    # sea
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(60, 120, 165))
    # cargo ship
    d.polygon([(x + w * 0.18, y + h * 0.62), (x + w * 0.82, y + h * 0.62),
               (x + w * 0.76, y + h * 0.82), (x + w * 0.24, y + h * 0.82)],
              fill=(120, 60, 50), outline=NAVY_DARK, width=1)
    for i, col in enumerate(((220, 90, 60), (60, 120, 180), (220, 170, 60))):
        cx = x + w * (0.30 + i * 0.16)
        d.rectangle([cx, y + h * 0.48, cx + w * 0.12, y + h * 0.62], fill=col,
                    outline=NAVY_DARK, width=1)
    d.rectangle([x + w * 0.72, y + h * 0.42, x + w * 0.80, y + h * 0.62],
                fill=(230, 230, 220), outline=NAVY_DARK, width=1)
    # drone above the ship
    cx, cy = x + w * 0.50, y + h * 0.22
    d.ellipse([cx - 12, cy - 5, cx + 12, cy + 5],
              fill=(40, 40, 44), outline=(220, 220, 220), width=1)
    d.line([(cx - 18, cy - 7), (cx + 18, cy - 7)], fill=(220, 220, 220), width=2)
    d.line([(cx - 18, cy + 7), (cx + 18, cy + 7)], fill=(220, 220, 220), width=2)
    d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(255, 60, 60))


def pic_cyber(d, x, y, w, h):
    """A desktop screen flashing a warning, padlock, pound sign."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 238))
    # monitor
    d.rectangle([x + w * 0.10, y + h * 0.12, x + w * 0.90, y + h * 0.72],
                fill=(24, 30, 46), outline=NAVY_DARK, width=2)
    d.rectangle([x + w * 0.44, y + h * 0.72, x + w * 0.56, y + h * 0.84],
                fill=(120, 120, 120))
    d.rectangle([x + w * 0.32, y + h * 0.84, x + w * 0.68, y + h * 0.88],
                fill=(90, 90, 90))
    # warning triangle on screen
    d.polygon([(x + w * 0.50, y + h * 0.20), (x + w * 0.70, y + h * 0.55),
               (x + w * 0.30, y + h * 0.55)], fill=(255, 200, 40),
              outline=(255, 255, 255), width=2)
    d.text((x + w * 0.465, y + h * 0.30), "!", font=sans_b(34), fill=(24, 24, 24))
    warn = "SYSTEM OFFLINE"
    wf = sans_b(12)
    d.text((x + w * 0.50 - d.textlength(warn, font=wf) / 2, y + h * 0.58),
           warn, font=wf, fill=(255, 120, 120))
    # padlock at the corner
    px, py = x + w * 0.80, y + h * 0.84
    d.rectangle([px - 14, py - 4, px + 14, py + 18], fill=GOLD,
                outline=NAVY_DARK, width=2)
    d.arc([px - 10, py - 18, px + 10, py + 2], 180, 360, fill=NAVY_DARK, width=3)
    # pound coin
    d.ellipse([x + w * 0.06, y + h * 0.72, x + w * 0.28, y + h * 0.96],
              fill=(212, 175, 70), outline=(150, 110, 30), width=2)
    d.text((x + w * 0.125, y + h * 0.76), "£", font=serif_b(26),
           fill=(120, 84, 16))


def pic_myanmar(d, x, y, w, h):
    """Village hall and school under a smoke plume, mountains behind."""
    d.rectangle([x, y, x + w, y + h], fill=(216, 226, 238))
    d.polygon([(x, y + h), (x + w * 0.25, y + h * 0.40),
               (x + w * 0.50, y + h)], fill=(150, 172, 190))
    d.polygon([(x + w * 0.45, y + h), (x + w * 0.72, y + h * 0.32),
               (x + w, y + h)], fill=(128, 154, 176))
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(196, 178, 140))
    # village hall, left
    d.rectangle([x + w * 0.06, y + h * 0.56, x + w * 0.44, y + h * 0.82],
                fill=(240, 232, 210), outline=NAVY_DARK, width=2)
    d.polygon([(x + w * 0.03, y + h * 0.56), (x + w * 0.25, y + h * 0.43),
               (x + w * 0.47, y + h * 0.56)], fill=(178, 60, 48))
    for i in range(3):
        wx = x + w * (0.11 + i * 0.11)
        d.rectangle([wx, y + h * 0.63, wx + w * 0.05, y + h * 0.74],
                    fill=(90, 130, 170))
    # school, right, roof torn
    d.rectangle([x + w * 0.58, y + h * 0.60, x + w * 0.94, y + h * 0.82],
                fill=(235, 228, 200), outline=NAVY_DARK, width=2)
    d.polygon([(x + w * 0.56, y + h * 0.60), (x + w * 0.68, y + h * 0.50),
               (x + w * 0.80, y + h * 0.60)], fill=(150, 140, 120))
    d.polygon([(x + w * 0.80, y + h * 0.60), (x + w * 0.88, y + h * 0.53),
               (x + w * 0.96, y + h * 0.60)], fill=(110, 100, 84))
    # smoke plume above the school
    for sx, sy, sr in ((0.72, 0.30, 14), (0.78, 0.20, 18), (0.85, 0.28, 12)):
        d.ellipse([x + w * sx - sr, y + h * sy - sr * 0.7,
                   x + w * sx + sr, y + h * sy + sr * 0.7],
                  fill=(110, 110, 108))
    burst(d, x + w * 0.76, y + h * 0.44, 16,
          [(16, (255, 140, 0)), (11, (255, 190, 40))])


def pic_quake(d, x, y, w, h):
    """Volcano and cracked ground under a seismograph zigzag."""
    d.rectangle([x, y, x + w, y + h], fill=(222, 228, 232))
    # volcano
    d.polygon([(x + w * 0.18, y + h * 0.88), (x + w * 0.42, y + h * 0.28),
               (x + w * 0.58, y + h * 0.28), (x + w * 0.82, y + h * 0.88)],
              fill=(120, 110, 105))
    d.polygon([(x + w * 0.42, y + h * 0.28), (x + w * 0.58, y + h * 0.28),
               (x + w * 0.52, y + h * 0.42), (x + w * 0.48, y + h * 0.42)],
              fill=(255, 240, 220))
    # lava trickle
    d.line([(x + w * 0.50, y + h * 0.40), (x + w * 0.48, y + h * 0.62),
            (x + w * 0.52, y + h * 0.70)], fill=(230, 90, 30), width=4)
    # smoke
    for sx, sy, sr in ((0.46, 0.16, 12), (0.52, 0.10, 15), (0.58, 0.17, 11)):
        d.ellipse([x + w * sx - sr, y + h * sy - sr * 0.7,
                   x + w * sx + sr, y + h * sy + sr * 0.7],
                  fill=(140, 140, 138))
    # cracked ground
    d.rectangle([x, y + h * 0.88, x + w, y + h], fill=(170, 150, 120))
    d.line([(x + w * 0.15, y + h * 0.88), (x + w * 0.30, y + h * 0.95),
            (x + w * 0.22, y + h), (x + w * 0.45, y + h * 0.92),
            (x + w * 0.60, y + h)], fill=(70, 55, 40), width=3)
    # seismograph strip across the sky
    d.rectangle([x + w * 0.05, y + h * 0.52, x + w * 0.95, y + h * 0.66],
                fill=(255, 255, 255), outline=NAVY_DARK, width=1)
    pts = []
    for i, dy in enumerate((0, -8, 10, -14, 6, -4, 16, -18, 8, -6, 2, 0)):
        pts.append((x + w * (0.07 + i * 0.075), y + h * 0.59 + dy))
    d.line(pts, fill=RED, width=2)
    d.text((x + w * 0.68, y + h * 0.05), "6.2", font=sans_b(18), fill=RED)


# ---------------------------------------------------------------- page

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead: title + unmissable date
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 122], fill=GOLD)
    title = "THE WORLD IN ONE PAGE"
    tf = serif_b(58)
    d.text(((W - d.textlength(title, font=tf)) / 2, 12), title,
           font=tf, fill=(255, 255, 255))
    date_line = "SUNDAY  29  NOVEMBER  2026"
    df = sans_b(27)
    d.text(((W - d.textlength(date_line, font=df)) / 2, 74), date_line,
           font=df, fill=GOLD)

    y = 138

    # ---- lead story: Spain votes
    pic_x, pic_w = 600, 368
    pic_y, pic_h = y + 8, 232
    d.rectangle([pic_x - 4, pic_y - 4, pic_x + pic_w + 4, pic_y + pic_h + 4],
                outline=NAVY_DARK, width=2)
    pic_spain(d, pic_x, pic_y, pic_w, pic_h)
    d.text((EDGE, y), "LEAD  —  SPAIN", font=sans_b(19), fill=RED)
    head = "Spain votes in snap election as right leads the polls"
    hl = wrap_text(d, head, serif_b(32), 548)
    y = put_lines(d, hl, serif_b(32), EDGE, y + 26, INK, 39)
    body = ("Spaniards vote on Sunday in a snap general election. The "
            "Socialist prime minister seeks a new term, conservatives lead "
            "the polls, and the far right eyes its first role in government "
            "in half a century.")
    bl = wrap_text(d, body, sans(19), 548)
    put_lines(d, bl, sans(19), EDGE, y + 8, BODY, 25)
    y = 138 + 256
    rule(d, EDGE, W - EDGE, y)
    y += 12

    # ---- six stories, two columns x three rows
    stories = [
        ("TAIWAN — ELECTION", NAVY,
         "DPP wins 10 of 22 races, its best in a decade",
         "The DPP took 10 mayoral and county seats, up from 5 — its best "
         "local result in ten years. China insists on “reunification” "
         "after the vote.",
         pic_taiwan),
        ("UKRAINE — DEEP STRIKE", RED,
         "Ukrainian drones sink Russian warship off Libya",
         "Naval drones struck Benghazi, sinking the warship Merkury and a "
         "helicopter aboard, and hit a cargo ship said to carry weapons. "
         "40 Russian sites hit in 50 days.",
         pic_ship),
        ("IRAN — US STANDOFF", RED,
         "US hits ship breaking Iran blockade; drone downed",
         "Iran says its defences downed a drone over the Strait of Hormuz "
         "as the US hit the cargo ship Pacific Archer. Talks run via Qatar "
         "and Pakistan.",
         pic_hormuz),
        ("BRITAIN — CYBER ATTACK", NAVY,
         "Hackers hit UK’s £340bn benefits system",
         "The Department for Work and Pensions confirms a cyber attack on "
         "its £340 billion benefits system. Pension and benefits systems "
         "were taken offline.",
         pic_cyber),
        ("MYANMAR — AIRSTRIKES", RED,
         "Airstrikes kill 21 at a wedding, 20 at a school",
         "Military airstrikes killed at least 21 people at a wedding in "
         "Shan state and 20 at a school in Magway region, monitors say.",
         pic_myanmar),
        ("EARTHQUAKES", NAVY,
         "6.2 quake hits Kamchatka; 5.0 shakes California",
         "A magnitude 6.2 earthquake struck Russia’s Kamchatka Peninsula. "
         "A magnitude 5.0 quake off California forced a plane to abort "
         "its landing at LAX.",
         pic_quake),
    ]
    col_w = (W - 2 * EDGE - 16) // 2
    row_h = 160
    for i, (kick, kcol, head, body, pic) in enumerate(stories):
        col = i % 2
        row = i // 2
        cx = EDGE + col * (col_w + 16)
        cy = y + row * (row_h + 10)
        px, py, pw, ph = cx, cy + 4, 148, 140
        d.rectangle([px - 2, py - 2, px + pw + 2, py + ph + 2],
                    outline=NAVY_DARK, width=1)
        pic(d, px, py, pw, ph)
        tx = cx + pw + 12
        tw = col_w - pw - 12
        d.text((tx, cy), kick, font=sans_b(14), fill=kcol)
        hl = wrap_text(d, head, serif_b(21), tw)
        yy = put_lines(d, hl[:2], serif_b(21), tx, cy + 20, INK, 25)
        bl = wrap_text(d, body, sans(14), tw)
        put_lines(d, bl[:4], sans(14), tx, yy + 3, (60, 60, 60), 18)
        if row < 2:
            rule(d, cx, cx + col_w, cy + row_h + 2, fill=FAINT, width=1)

    y = y + 3 * row_h + 2 * 10 + 12

    # ---- ALSO TODAY strip
    d.rectangle([EDGE, y, W - EDGE, y + 72], fill=NAVY)
    d.text((EDGE + 14, y + 8), "ALSO TODAY", font=sans_b(16), fill=GOLD)
    also = ("Gaza: Israeli action killed two MSF staff near a clinic; "
            "PM-designate Eisenkot gives Likud 24 hours on a unity deal  •  "
            "OpenAI countersues Apple over vendor pressure  •  "
            "Macy’s 100th Thanksgiving Day Parade marches in New York.")
    al = wrap_text(d, also, sans(15), W - 2 * EDGE - 28)
    put_lines(d, al, sans(15), EDGE + 14, y + 30, (235, 235, 235), 20)

    # ---- source line
    src = "Sources: AP, Reuters, Washington Post — 29 November 2026"
    sf = sans(14)
    d.text(((W - d.textlength(src, font=sf)) / 2, H - 26), src,
           font=sf, fill=GREY)
    return img


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.normpath(os.path.join(here, "..", "assets", "entry.png"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img = build()
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
