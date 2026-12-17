"""Original sample cover designs for Books Worldwide. Titles are invented; no author or brand names."""
import math
import random
from lib import *


def R(b):
    return g(b, filter="url(#rough)")


def K(b):
    return g(b, filter="url(#ink)")


def sub(x, y, s, fill, anchor="middle", size=24, ls=9):
    return text(x, y, s, size, "Josefin Sans", fill=fill, anchor=anchor, ls=ls, weight=600)


# ---------------------------------------------------------------- fiction
def harbor():
    b = rays(400, 660, 250, 1000, 18, "#27385e", spread=180, start=180, duty=0.5)
    rnd = random.Random(1)
    for _ in range(26):
        b += circ(rnd.uniform(20, 780), rnd.uniform(30, 380), rnd.uniform(1.5, 3.5), CREAM, opacity=".8")
    b += circ(400, 660, 235, GOLD) + circ(400, 660, 188, "#e8c468") + circ(400, 660, 138, "#f1dc9a")
    b += path(wave(660, 10, 220, 0.0, 830), TEAL) + path(wave(702, 9, 180, 1.2, 830), "#2f6a73") + path(wave(748, 8, 150, 2.4, 830), "#235963")
    b += path("M50,770 Q110,640 200,652 Q280,640 345,770 Z", INK)
    b += poly([(162, 660), (238, 660), (224, 420), (176, 420)], CREAM)
    b += poly([(166, 600), (234, 600), (231, 545), (169, 545)], RED) + poly([(172, 490), (228, 490), (226, 440), (174, 440)], RED)
    b += rect(168, 394, 64, 28, INK) + rect(180, 360, 40, 36, GOLD) + poly([(170, 362), (230, 362), (200, 326)], INK)
    b += poly([(222, 378), (830, 240), (830, 470)], "#f7e6a8", opacity=".26")
    t = rect(0, 820, 800, 380, CREAM) + rect(0, 820, 800, 10, RED)
    t += lines(62, 932, ["Harbor of", "Borrowed", "Light"], 86, "Playfair Display", anchor="start", weight=900, fill=NAVY, lh=1.0)
    t += sub(66, 1156, "A NOVEL", RED, "start")
    return NAVY, R(b) + K(t)


def orchard():
    b = frame(34, GREEN, 4, 12)
    i = ell(400, 908, 200, 22, "#dccfb2")
    i += path("M383,905 C388,820 370,760 380,690 L420,690 C430,760 412,820 417,905 Z", "#6b4a35")
    i += path("M400,720 C360,690 330,660 300,640 M400,720 C440,690 470,660 500,640", stroke="#6b4a35", stroke_width=14, stroke_linecap="round")
    for cx, cy, r in [(400, 560, 150), (290, 600, 96), (510, 600, 96), (330, 490, 96), (470, 490, 96), (400, 450, 92)]:
        i += circ(cx, cy, r, GREEN)
    for cx, cy, r in [(360, 520, 62), (455, 565, 56), (300, 592, 40), (508, 612, 42)]:
        i += circ(cx, cy, r, MOSS, opacity=".6")
    for x, y in [(300, 560), (350, 470), (440, 455), (505, 545), (402, 562), (455, 632), (345, 640), (270, 640), (530, 652)]:
        i += circ(x, y, 17, RED) + circ(x - 5, y - 6, 4.5, "#f2a08f")
    t = text(400, 172, "THE ORCHARD", 62, "Cinzel", weight=700, fill=GREEN, ls=6)
    t += text(400, 228, "at", 46, "Cormorant Garamond", style="italic", weight=500, fill=REDD)
    t += text(400, 296, "NUMBER NINE", 62, "Cinzel", weight=700, fill=GREEN, ls=6)
    t += rule(400, 338, 120, REDD) + sub(400, 1040, "A NOVEL", REDD) + rule(400, 1078, 60, GREEN, dot=False)
    return PAPER, b + R(i) + K(t)


def ferry():
    b = circ(545, 400, 205, "#f6dfb9") + circ(545, 400, 152, CREAM)
    for x, y in [(170, 250), (236, 304), (120, 336)]:
        b += path(f"M{x - 24},{y} Q{x - 11},{y - 17} {x},{y} Q{x + 11},{y - 17} {x + 24},{y}", stroke=NAVY, stroke_width=5, stroke_linecap="round")
    b += path(wave(640, 12, 240, 0.5, 820), "#2f6a73")
    b += poly([(150, 640), (650, 640), (612, 722), (188, 722)], INK) + rect(150, 628, 500, 16, RED)
    b += rect(220, 560, 360, 70, CREAM) + rect(262, 505, 250, 58, "#f1e0c5")
    for k in range(7):
        b += rect(242 + k * 46, 580, 28, 28, NAVY)
    for k in range(5):
        b += rect(280 + k * 46, 521, 26, 24, NAVY)
    b += rect(360, 430, 54, 78, RED) + rect(360, 446, 54, 14, CREAM) + rect(432, 452, 40, 56, RED) + rect(432, 464, 40, 10, CREAM)
    for cx, cy, r in [(392, 396, 22), (424, 360, 28), (470, 322, 35)]:
        b += circ(cx, cy, r, CREAM, opacity=".88")
    b += path(wave(702, 10, 200, 2.0, 820), TEAL) + path(wave(748, 9, 170, 3.5, 820), "#2f6a73")
    t = rect(0, 792, 800, 408, NAVY) + rect(0, 792, 800, 10, GOLD)
    t += lines(62, 908, ["A Ferry", "Called", "Tomorrow"], 90, "Fraunces", anchor="start", weight=800, fill=CREAM, lh=1.0)
    t += sub(66, 1144, "A NOVEL", GOLD, "start")
    return CORAL, R(b) + K(t)


def letters():
    b = ""
    pm = circ(606, 240, 105, stroke=RED, stroke_width=5) + circ(606, 240, 82, stroke=RED, stroke_width=3)
    for k in range(5):
        pm += path(f"M700,{200 + k * 20} q20,-10 40,0 t40,0 t40,0", stroke=RED, stroke_width=4)
    pm += text(606, 234, "NORTH", 26, "Josefin Sans", fill=RED, weight=700, ls=4) + text(606, 268, "· POST ·", 20, "Josefin Sans", fill=RED, weight=600, ls=3)
    b += g(pm, opacity=".82", transform="rotate(-12 606 240)")
    base = 905
    for x, col, w, h in [(55, RED, 150, 210), (212, NAVY, 130, 262), (348, GOLD, 160, 190), (514, TEAL, 126, 240), (646, REDD, 140, 206)]:
        b += rect(x, base - h, w, h, col) + poly([(x - 10, base - h), (x + w / 2, base - h - 90), (x + w + 10, base - h)], INK)
        b += rect(x + w * 0.16, base - h + 40, w * 0.26, w * 0.32, CREAM) + rect(x + w * 0.58, base - h + 40, w * 0.26, w * 0.32, CREAM)
        b += rect(x + w * 0.38, base - 72, w * 0.24, 72, INK) + rect(x + w * 0.7, base - h - 74, 18, 52, INK)
    b += path(wave(900, 6, 300, 0.4, 1200), CREAM)
    rnd = random.Random(4)
    for _ in range(80):
        b += circ(rnd.uniform(20, 780), rnd.uniform(500, 890), rnd.uniform(2.5, 5), CREAM)
    t = lines(62, 190, ["Letters", "to a", "Northern", "Town"], 92, "IM Fell English", anchor="start", fill=NAVY, lh=0.97)
    t += sub(400, 1020, "A NOVEL", RED) + rule(400, 1060, 70, NAVY)
    return "#dfe6e1", R(b) + K(t)


def rivers():
    bg = "#1f3f45"
    b = circ(640, 420, 72, GOLD) + circ(668, 404, 64, bg)
    rnd = random.Random(5)
    for _ in range(46):
        b += circ(rnd.uniform(20, 780), rnd.uniform(30, 560), rnd.uniform(1.5, 3.6), CREAM, opacity=".85")
    b += path("M-20,640 Q150,520 330,600 T820,560 L820,1220 L-20,1220 Z", "#2e5f63")
    b += path("M-20,730 Q200,630 420,705 T820,690 L820,1220 L-20,1220 Z", TEAL)
    b += path("M-20,840 Q220,760 460,825 T820,815 L820,1220 L-20,1220 Z", GREEN)
    b += path("M436,612 C390,690 520,760 440,850 C340,950 560,1010 370,1220 L640,1220 C720,1040 500,960 560,860 C610,780 468,712 462,612 Z", "#f1e6cc")
    b += path("M446,700 C470,740 430,790 470,850", stroke="#c9d8cf", stroke_width=5, stroke_linecap="round")
    for x, y, s in [(120, 700, 1), (190, 730, 0.8), (700, 740, 1.1), (640, 765, 0.8), (90, 900, 1.3), (720, 930, 1.4)]:
        b += poly([(x, y - 60 * s), (x + 22 * s, y), (x - 22 * s, y)], "#173338") + rect(x - 3 * s, y, 6 * s, 12 * s, "#173338")
    t = lines(400, 160, ["SMALL HOURS,", "WIDE RIVERS"], 64, "Cormorant Garamond", weight=700, fill="#f1e6cc", ls=5, lh=1.2)
    t += rule(400, 280, 110, GOLD) + text(400, 334, "a novel", 36, "Cormorant Garamond", style="italic", weight=500, fill=GOLD)
    return bg, R(b) + K(t)


def boats():
    b = ""
    for row in range(11):
        for col in range(7):
            x = -30 + col * 150 + (75 if row % 2 else 0)
            y = 70 + row * 112
            b += poly([(x - 40, y), (x + 40, y), (x + 24, y + 22), (x - 24, y + 22)], CREAM)
            b += poly([(x, y - 44), (x, y), (x - 26, y)], CREAM) + poly([(x, y - 44), (x + 26, y), (x, y)], "#ebd5b6")
            b += path(f"M{x - 52},{y + 36} q13,-8 26,0 t26,0 t26,0 t26,0", stroke="#e98a78", stroke_width=3)
    p = rect(112, 396, 576, 408, CREAM) + rect(130, 414, 540, 372, stroke=INK, stroke_width=3) + rect(140, 424, 520, 352, stroke=INK, stroke_width=1.2)
    t = text(400, 528, "Paper Boats", 72, "Abril Fatface", fill=INK) + text(400, 588, "on", 42, "Cormorant Garamond", style="italic", weight=500, fill=RED)
    t += text(400, 662, "Mill Street", 72, "Abril Fatface", fill=INK) + rule(400, 706, 90, RED) + sub(400, 750, "A NOVEL", INK, size=22)
    return RED, R(b) + R(p) + K(t)


def rain():
    rnd = random.Random(7)
    b = ""
    for _ in range(170):
        x = rnd.uniform(-40, 860); y = rnd.uniform(-60, 1180); L = rnd.uniform(40, 120)
        b += line(x, y, x - L * 0.28, y + L, BLUE, rnd.choice([2, 3, 4]), opacity=rnd.choice([".3", ".5", ".78"]), stroke_linecap="round")
    b += circ(580, 290, 180, BLUE) + circ(470, 392, 78, RED) + path("M420,300 q40,-26 80,0 t80,0 t80,0 t80,0", stroke=PAPER, stroke_width=7, stroke_linecap="round") + path("M440,250 q40,-26 80,0 t80,0 t80,0", stroke=PAPER, stroke_width=7, stroke_linecap="round")
    b += rect(40, 520, 640, 380, PAPER)
    t = lines(60, 640, ["The Quiet", "Arithmetic", "of Rain"], 98, "DM Serif Display", anchor="start", fill=INK, lh=1.0)
    t += rect(40, 932, 470, 90, PAPER) + text(62, 1000, "+  −  ×  ÷  =", 64, "Playfair Display", anchor="start", fill=RED, weight=700, ls=4)
    t += rect(40, 1082, 210, 54, PAPER) + sub(62, 1120, "A NOVEL", BLUE, "start")
    return PAPER, R(b) + K(t)


def orchestra():
    bone = "#f3e6d2"
    b = circ(650, 452, 78, bone)
    for k in range(5):
        b += line(0, 580 + k * 34, 800, 580 + k * 34, "#e9d7c3", 2.5, opacity=".85")
    rnd = random.Random(8)
    for x in [86, 226, 356, 520, 676, 768]:
        h = rnd.uniform(380, 520)
        b += line(x, 1210, x, 1200 - h, "#26121f", rnd.uniform(11, 18), stroke_linecap="round")
        for k in range(5):
            yy = 1200 - h * (0.36 + k * 0.13); L = rnd.uniform(50, 110); s = 1 if k % 2 else -1
            b += line(x, yy, x + s * L, yy - L * 0.7, "#26121f", rnd.uniform(4, 7), stroke_linecap="round")
    for x, row in [(120, 0), (200, 2), (300, 1), (410, 3), (486, 0), (600, 2), (706, 4), (560, 1)]:
        y = 580 + row * 34
        b += ell(x, y - 9, 13, 9, GOLD, transform=f"rotate(-20 {x} {y - 9})") + line(x + 11, y - 12, x + 11, y - 64, GOLD, 3)
    t = lines(400, 176, ["THE WINTER", "ORCHESTRA"], 70, "Cinzel", weight=700, fill=bone, ls=5, lh=1.16)
    t += rule(400, 300, 110, GOLD) + sub(400, 352, "A NOVEL", GOLD)
    return PLUM, R(b) + K(t)


def bridges():
    b = rays(400, 420, 130, 520, 16, "#f0d9a3", spread=180, start=180, duty=0.5) + circ(400, 420, 112, GOLD)
    y = 455
    for k in range(7):
        r = 16 + k * 9.5
        hgt = r * 1.75
        col = RED if k % 2 == 0 else REDD
        water = BLUE if k % 2 == 0 else "#356dbf"
        b += rect(0, y, 800, hgt, col)
        x = -r * 0.5 + (r if k % 2 else 0)
        while x < 800 + r:
            b += path(f"M{x - r:.1f},{y + hgt:.1f} A{r:.1f},{r:.1f} 0 0 1 {x + r:.1f},{y + hgt:.1f} Z", water)
            x += r * 2.7
        b += rect(0, y - 4, 800, 6, INK)
        y += hgt
        gap = 10 + k * 5
        b += rect(0, y, 800, gap, water)
        y += gap
    b += rect(0, y, 800, 1200 - y, BLUE)
    t = text(400, 168, "Seven Bridges", 78, "Abril Fatface", fill=NAVY) + text(400, 252, "to Morning", 78, "Abril Fatface", fill=RED)
    t += rect(280, 1118, 240, 52, CREAM) + sub(400, 1154, "A NOVEL", NAVY)
    return CREAM, R(b) + K(t)


def postcards():
    b = ""
    cols = [RED, CREAM, "#3f6fc0", CREAM]
    for k in range(-2, 30):
        c = cols[k % 4]
        x = k * 30
        b += poly([(x, 0), (x + 30, 0), (x + 12, 30), (x - 18, 30)], c) + poly([(x, 1170), (x + 30, 1170), (x + 12, 1200), (x - 18, 1200)], c)
    for k in range(-2, 44):
        c = cols[k % 4]
        y = k * 30
        b += poly([(0, y), (30, y - 18), (30, y + 12), (0, y + 30)], c) + poly([(770, y), (800, y - 18), (800, y + 12), (770, y + 30)], c)
    s = rect(170, 356, 460, 440, CREAM)
    for k in range(13):
        s += circ(170 + k * 38.3, 356, 11, DUSK) + circ(170 + k * 38.3, 796, 11, DUSK)
    for k in range(12):
        s += circ(170, 356 + k * 40, 11, DUSK) + circ(630, 356 + k * 40, 11, DUSK)
    s += rect(204, 390, 392, 372, "#e98f6b") + rect(204, 390, 392, 110, "#35508a") + rect(204, 500, 392, 70, "#c9627a")
    s += circ(400, 690, 96, "#f4cf7a")
    sky = [(204, 120, 46), (250, 190, 40), (290, 150, 52), (342, 230, 44), (386, 170, 38), (424, 210, 50), (474, 140, 42), (516, 200, 40), (556, 160, 40)]
    rnd = random.Random(22)
    for x, h, w in sky:
        s += rect(x, 762 - h, w, h, NAVY)
        for _ in range(int(h / 26)):
            s += rect(x + rnd.uniform(6, w - 12), 762 - rnd.uniform(14, h - 10), 6, 8, "#f4cf7a")
    c = ""
    for k in range(4):
        c += path(f"M470,{330 + k * 22} q24,-12 48,0 t48,0 t48,0 t48,0", stroke=CREAM, stroke_width=4, opacity=".9")
    t = lines(400, 172, ["BLUE HOUR", "POSTCARDS"], 66, "Special Elite", fill=CREAM, ls=3, lh=1.28)
    for k in range(3):
        t += line(250, 960 + k * 46, 550, 960 + k * 46, CREAM, 2, opacity=".55")
    t += sub(400, 900, "STORIES", GOLD)
    return DUSK, R(b) + R(s) + c + K(t)


# ---------------------------------------------------------------- nonfiction
def almanac():
    b = ""
    for x, y in [(86, 420), (414, 420), (86, 752), (414, 752)]:
        b += rect(x, y, 300, 310, "#f6f5e8", stroke=GREEN, stroke_width=3)
    i = path("M236,690 C236,620 236,540 236,470", stroke=GREEN, stroke_width=6, stroke_linecap="round")
    for k in range(5):
        yy = 660 - k * 40
        i += ell(206, yy - 14, 34, 13, GREEN, transform=f"rotate(-32 206 {yy - 14})") + ell(266, yy - 14, 34, 13, MOSS, transform=f"rotate(32 266 {yy - 14})")
    i += ell(236, 462, 13, 30, GREEN)
    i += path("M564,700 C564,650 560,610 564,560", stroke=GREEN, stroke_width=6, stroke_linecap="round")
    for k in range(8):
        a = math.radians(k * 45)
        i += ell(564 + 46 * math.cos(a), 520 + 46 * math.sin(a), 30, 17, RED, transform=f"rotate({k * 45} {564 + 46 * math.cos(a):.1f} {520 + 46 * math.sin(a):.1f})")
    i += circ(564, 520, 24, GOLD) + ell(530, 650, 34, 13, GREEN, transform="rotate(-28 530 650)") + ell(598, 630, 34, 13, MOSS, transform="rotate(28 598 630)")
    i += path("M236,1030 C240,960 230,900 236,800", stroke=OLIVE, stroke_width=5, stroke_linecap="round")
    for k in range(9):
        yy = 1000 - k * 22; L = 58 - k * 4
        i += path(f"M236,{yy} q{-L * 0.6},{-L * 0.5} {-L},{-L * 0.25}", stroke=OLIVE, stroke_width=5, stroke_linecap="round")
        i += path(f"M236,{yy} q{L * 0.6},{-L * 0.5} {L},{-L * 0.25}", stroke=OLIVE, stroke_width=5, stroke_linecap="round")
    i += path("M564,930 C514,930 500,990 564,1040 C628,990 614,930 564,930 Z", REDD) + path("M564,1034 q4,20 -6,30", stroke=REDD, stroke_width=4, stroke_linecap="round")
    for dx, rot in [(-34, -24), (0, 0), (34, 24)]:
        i += path(f"M564,934 q{dx * 0.5},-50 {dx},-104", stroke=GREEN, stroke_width=6, stroke_linecap="round")
        i += ell(564 + dx * 1.05, 818, 20, 36, GREEN if dx else MOSS, transform=f"rotate({rot} {564 + dx * 1.05} 818)")
    t = text(400, 168, "The Slow Garden", 70, "Fraunces", weight=600, fill=GREEN)
    t += text(400, 276, "Almanac", 104, "Fraunces", weight=800, style="italic", fill=REDD)
    t += sub(400, 344, "NOTES FOR FOUR SEASONS", GREEN, size=22, ls=7)
    t += rule(400, 1124, 80, GREEN)
    return "#edf0e1", R(b) + R(i) + K(t)


def bread():
    def wheat(x, y, lean):
        out = path(f"M{x},{y} q{lean * 0.4},-150 {lean},-330", stroke=INK, stroke_width=6, stroke_linecap="round")
        for k in range(7):
            t_ = 0.52 + k * 0.07
            px = x + lean * t_ * (0.8 + 0.2 * t_); py = y - 330 * t_
            out += ell(px - 15, py - 6, 20, 9, INK, transform=f"rotate(-50 {px - 15:.1f} {py - 6:.1f})") + ell(px + 15, py - 6, 20, 9, INK, transform=f"rotate(50 {px + 15:.1f} {py - 6:.1f})")
        out += ell(x + lean, y - 348, 9, 22, INK)
        return out
    b = wheat(110, 1010, 26) + wheat(690, 1010, -26) + wheat(52, 1060, 40) + wheat(748, 1060, -40)
    b += circ(400, 700, 222, "#7b4a22") + circ(400, 694, 206, "#b9783a") + circ(388, 676, 168, "#c98a47")
    for dx in [-96, -32, 32, 96]:
        b += path(f"M{400 + dx - 34},{600} q34,90 0,186", stroke="#f6e7c8", stroke_width=11, stroke_linecap="round")
    rnd = random.Random(10)
    for _ in range(40):
        a = rnd.uniform(0, 6.28); r_ = rnd.uniform(40, 190)
        b += circ(400 + r_ * math.cos(a), 694 + r_ * math.sin(a), rnd.uniform(1.5, 3.5), "#f6e7c8", opacity=".7")
    t = lines(400, 176, ["BREAD,", "STONE &", "WEATHER"], 86, "Alfa Slab One", fill=INK, lh=1.02)
    t += sub(400, 1092, "A KITCHEN JOURNAL", INK) + rule(400, 1128, 80, INK)
    return "#d8aa45", R(b) + K(t)


def tide():
    b = circ(640, 440, 84, CORAL)
    b += path("M150,720 A150,150 0 0 1 450,720 L326,760 L274,760 Z", "#f4e9d2", stroke=NAVY, stroke_width=5)
    for k in range(9):
        a = math.radians(180 + k * 22.5)
        b += line(300, 748, 300 + 148 * math.cos(a), 722 + 150 * math.sin(a), NAVY, 3.5)
    b += rect(270, 750, 60, 20, "#f4e9d2", stroke=NAVY, stroke_width=5)
    for k, r in enumerate([78, 58, 40, 24, 11]):
        b += circ(560 - k * 9, 720 + k * 5, r, "#e9b9a0" if k % 2 == 0 else "#f4e9d2", stroke=NAVY, stroke_width=4)
    b += star(470, 580, 40, CORAL, inner=0.45, rot=-70)
    rows = [(840, "#5a9aa0"), (900, TEAL), (960, "#2f6a73"), (1020, "#235963"), (1080, "#1c4a53"), (1140, "#173d45"), (1200, "#12333a")]
    for n, (yy, col) in enumerate(rows):
        b += rect(0, yy, 800, 80, col)
        off = 0 if n % 2 else 50
        for k in range(-1, 9):
            b += circ(off + k * 100, yy, 50, col, stroke="#f4e9d2", stroke_width=2.5)
    t = lines(62, 186, ["Notes from", "the Tide Line"], 82, "Playfair Display", anchor="start", style="italic", weight=700, fill=NAVY, lh=1.1)
    t += sub(66, 340, "ESSAYS", RED, "start") + line(66, 362, 236, 362, RED, 3)
    return SAND, R(b) + K(t)


def kitchen():
    def band(y):
        out = ""
        cols = [RED, GOLD, TEAL, GOLD]
        for k in range(8):
            x = k * 100
            c = cols[k % 4]
            out += rect(x, y, 100, 100, "#f5e6c8", stroke=INK, stroke_width=2)
            out += path(f"M{x},{y} L{x + 100},{y} A100,100 0 0 1 {x},{y + 100} Z" if k % 2 == 0 else f"M{x + 100},{y} L{x + 100},{y + 100} A100,100 0 0 1 {x},{y} Z", c)
            out += circ(x + (72 if k % 2 == 0 else 28), y + 72, 14, INK)
        return out

    def bowl(cx, cy, w, col):
        out = path(f"M{cx - w},{cy} A{w},{w * 0.82} 0 0 0 {cx + w},{cy} Z", col) + ell(cx, cy, w, w * 0.16, "#f5e6c8", stroke=col, stroke_width=6)
        out += rect(cx - w * 0.36, cy + w * 0.74, w * 0.72, w * 0.16, col)
        out += path(f"M{cx - w * 0.6},{cy + w * 0.3} q{w * 0.6},{w * 0.28} {w * 1.2},0", stroke="#f5e6c8", stroke_width=4)
        for dx in (-w * 0.35, 0, w * 0.35):
            out += path(f"M{cx + dx},{cy - 26} q-16,-22 0,-44 t0,-44", stroke=col, stroke_width=5, stroke_linecap="round", opacity=".7")
        return out
    b = band(40) + band(1060)
    b += bowl(214, 770, 104, RED) + bowl(410, 742, 138, TEAL) + bowl(604, 776, 100, "#c98f2c")
    b += line(80, 902, 720, 902, INK, 3)
    t = lines(400, 290, ["A Kitchen", "of Many", "Rivers"], 94, "Fraunces", weight=800, fill=RED, lh=0.98)
    t += sub(400, 980, "RECIPES & STORIES", INK)
    return CREAM, R(b) + K(t)


def fieldguide():
    b = circ(180, 340, 74, CORAL)
    b += poly([(-40, 900), (190, 430), (420, 900)], "#5a6a70") + poly([(190, 430), (238, 528), (204, 512), (176, 540), (146, 520)], CREAM)
    b += poly([(260, 900), (520, 360), (800, 900)], OLIVE) + poly([(520, 360), (578, 482), (540, 462), (512, 500), (470, 464)], CREAM)
    b += poly([(540, 900), (720, 560), (900, 900)], GREEN) + poly([(-80, 900), (90, 640), (300, 900)], GREEN)
    for x, s in [(60, 1.0), (118, 0.8), (330, 0.9), (392, 1.15), (450, 0.85), (640, 1.0), (706, 1.2), (762, 0.9)]:
        b += poly([(x, 900 - 96 * s), (x + 30 * s, 900 - 40 * s), (x - 30 * s, 900 - 40 * s)], "#1f3a2c") + poly([(x, 900 - 64 * s), (x + 38 * s, 900), (x - 38 * s, 900)], "#1f3a2c")
    b += path("M140,900 C220,860 300,880 380,840 S520,800 600,760", stroke=CREAM, stroke_width=5, stroke_dasharray="4 16", stroke_linecap="round")
    c = circ(640, 250, 84, stroke=INK, stroke_width=4) + circ(640, 250, 70, stroke=INK, stroke_width=1.5)
    c += star(640, 250, 78, INK, points=4, inner=0.2, rot=-90) + star(640, 250, 50, RED, points=4, inner=0.25, rot=-45)
    c += text(640, 150, "N", 26, "Josefin Sans", weight=700, fill=INK)
    t = rect(0, 900, 800, 300, INK) + rect(0, 900, 800, 8, GOLD)
    t += text(400, 1024, "FIELD GUIDE", 104, "Oswald", weight=600, fill=CREAM, ls=4)
    t += text(400, 1108, "to Quiet Places", 62, "Cormorant Garamond", style="italic", weight=600, fill=GOLD)
    return "#e9e3cc", R(b) + R(c) + K(t)


def honey():
    b = ""
    r = 54
    fills = [GOLD, "#e6bf63", "#c7932f", "#e2b450"]
    rnd = random.Random(23)
    for row in range(7):
        for col in range(9):
            cx = col * r * 1.75 + (r * 0.875 if row % 2 else 0) - 20
            cy = 40 + row * r * 1.52
            if row >= 5 and rnd.random() < 0.55:
                continue
            if row == 4 and rnd.random() < 0.25:
                continue
            pts = [(cx + (r - 5) * math.cos(math.radians(30 + 60 * k)), cy + (r - 5) * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
            b += poly(pts, rnd.choice(fills))

    def bee(x, y, rot):
        out = ell(x - 12, y - 24, 26, 14, CREAM, stroke=INK, stroke_width=2.5, transform=f"rotate(-30 {x - 12} {y - 24})")
        out += ell(x + 14, y - 26, 26, 14, CREAM, stroke=INK, stroke_width=2.5, transform=f"rotate(25 {x + 14} {y - 26})")
        out += ell(x, y, 36, 22, INK) + rect(x - 12, y - 21, 9, 42, GOLD) + rect(x + 6, y - 20, 9, 40, GOLD) + circ(x - 38, y, 13, INK)
        return g(out, transform=f"rotate({rot} {x} {y})")
    b += path("M150,700 C260,560 380,760 500,620 S640,560 700,640", stroke=INK, stroke_width=2.5, stroke_dasharray="3 12", stroke_linecap="round")
    b += bee(250, 640, -18) + bee(552, 604, 14) + bee(700, 642, 28)
    l = ""
    for k in range(8):
        l += line(60, 800 + k * 46, 740, 800 + k * 46, "#b79f68", 2)
    l += line(112, 770, 112, 1150, RED, 2.5) + line(120, 770, 120, 1150, RED, 1.2)
    t = lines(146, 892, ["The Honey", "Ledger"], 100, "IM Fell English SC", anchor="start", fill=INK, lh=0.96)
    t += text(148, 1090, "A natural history of the hive", 36, "IM Fell English", anchor="start", style="italic", fill=REDD)
    return "#f1e2b6", R(b) + l + K(t)


# ---------------------------------------------------------------- genre
def lamplight():
    b = poly([(400, 560), (40, 1200), (760, 1200)], "#1b2740")
    for k in range(9):
        tt = (k + 1) / 9
        yy = 560 + 640 * tt ** 1.8
        hw = 360 * tt ** 1.8
        b += line(400 - hw, yy, 400 + hw, yy, "#27365a", 1.5 + 3 * tt)
    lamps = [(0.34, 1), (0.5, 1), (0.68, 1), (0.9, 1)]
    order = []
    for s, _ in lamps:
        order.append((s, -1)); order.append((s, 1))
    b += circ(400, 548, 5, "#ffe9a8") + circ(400, 548, 16, GOLD, opacity=".25")
    for s, side in sorted(order):
        gx = 400 + side * (40 + 330 * s ** 1.4)
        gy = 560 + 600 * s ** 1.6
        top = gy - 430 * s
        b += poly([(gx, top), (gx - 120 * s, gy + 14 * s), (gx + 120 * s, gy + 14 * s)], GOLD, opacity=".10")
        b += ell(gx, gy + 10 * s, 120 * s, 20 * s, GOLD, opacity=".16")
        b += line(gx, gy + 8 * s, gx, top + 10 * s, "#0b0f1a", 9 * s) + rect(gx - 16 * s, gy, 32 * s, 12 * s, "#0b0f1a")
        b += poly([(gx - 18 * s, top + 14 * s), (gx + 18 * s, top + 14 * s), (gx + 26 * s, top - 26 * s), (gx - 26 * s, top - 26 * s)], "#0b0f1a")
        b += circ(gx, top - 4 * s, 70 * s, GOLD, opacity=".12") + circ(gx, top - 4 * s, 40 * s, GOLD, opacity=".22") + circ(gx, top - 4 * s, 15 * s, "#ffe9a8")
    b += rect(0, 830, 800, 60, "#9fb0cc", opacity=".06") + rect(0, 960, 800, 90, "#9fb0cc", opacity=".05")
    t = text(400, 196, "THE NINTH", 124, "Bebas Neue", fill=CREAM, ls=6) + text(400, 316, "LAMPLIGHT", 124, "Bebas Neue", fill=GOLD, ls=6)
    t += sub(400, 376, "A MYSTERY", CREAM, ls=12)
    return MIDNIGHT, R(b) + K(t)


def ironroads():
    b = rays(400, 720, 0, 1200, 24, "#ecd09a", spread=180, start=180, duty=0.5)
    b += circ(400, 720, 160, RUST) + circ(400, 720, 118, "#c96a30")
    b += rect(0, 720, 800, 480, "#c9a04a") + path("M0,720 L800,720 L800,790 Q400,740 0,790 Z", "#b88a3a")
    for k in range(13):
        tt = k / 12
        yy = 736 + 464 * tt ** 1.7
        hw = 12 + 300 * tt ** 1.7
        b += rect(400 - hw * 1.3, yy, hw * 2.6, 5 + 18 * tt, "#3a2a1e")
    b += poly([(394, 722), (399, 722), (118, 1200), (70, 1200)], INK) + poly([(401, 722), (406, 722), (730, 1200), (682, 1200)], INK)
    for s in [1.0, 0.6, 0.36, 0.2]:
        x = 400 - (60 + 300 * s)
        gy = 722 + 300 * s
        b += line(x, gy, x, gy - 330 * s, "#3a2a1e", 9 * s) + line(x - 44 * s, gy - 300 * s, x + 44 * s, gy - 300 * s, "#3a2a1e", 7 * s) + line(x - 34 * s, gy - 262 * s, x + 34 * s, gy - 262 * s, "#3a2a1e", 6 * s)
    p = rect(60, 86, 680, 262, RUST) + rect(76, 102, 648, 230, stroke=CREAM, stroke_width=2.5)
    t = lines(400, 204, ["IRON ROADS,", "OPEN SKY"], 92, "Bebas Neue", fill=CREAM, ls=5, lh=1.04)
    t += rect(180, 366, 440, 46, "#f3e7cf") + sub(400, 398, "A HISTORY OF THE LONG RAIL", RUST, size=20, ls=6)
    return "#f3e7cf", R(b) + R(p) + K(t)


def coppermoon():
    bone = "#f0d9b8"
    b = ""
    rnd = random.Random(16)
    for _ in range(70):
        b += circ(rnd.uniform(20, 780), rnd.uniform(30, 1170), rnd.uniform(1.2, 3.2), bone, opacity=rnd.choice([".5", ".8", "1"]))
    pts = [(110, 150), (190, 110), (270, 170), (250, 250), (150, 240)]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        b += line(x1, y1, x2, y2, bone, 1.5, opacity=".6")
    for x, y in pts:
        b += star(x, y, 9, bone, points=4, inner=0.3)
    for k in range(7):
        a = math.radians(205 + k * 21.67)
        cx = 400 + 318 * math.cos(a); cy = 620 + 318 * math.sin(a)
        b += circ(cx, cy, 27, COPPER)
        if k != 3:
            off = (k if k < 3 else k - 6) * 18
            b += circ(cx + off, cy, 27.5, NAVY)
        b += circ(cx, cy, 27, stroke=bone, stroke_width=1.5)
    b += circ(400, 620, 196, COPPER) + circ(350, 560, 34, "#a0571f", opacity=".5") + circ(470, 690, 48, "#a0571f", opacity=".45") + circ(440, 540, 18, "#a0571f", opacity=".5") + circ(330, 700, 22, "#a0571f", opacity=".45")
    for rx, ry in [(196, 64), (196, 130), (64, 196), (130, 196)]:
        b += ell(400, 620, rx, ry, stroke="#e8b47c", stroke_width=2, opacity=".8")
    b += line(204, 620, 596, 620, "#e8b47c", 2, opacity=".8") + line(400, 424, 400, 816, "#e8b47c", 2, opacity=".8") + circ(400, 620, 196, stroke=bone, stroke_width=3)
    t = lines(400, 962, ["THE COPPER", "MOON ATLAS"], 72, "Cinzel", weight=700, fill=bone, ls=5, lh=1.18)
    t += rule(400, 1086, 110, COPPER) + sub(400, 1134, "A FANTASY", COPPER)
    return NAVY, R(b) + K(t)


# ---------------------------------------------------------------- children's
def kite():
    def cloud(x, y, s):
        return "".join(circ(x + dx * s, y + dy * s, r * s, CREAM) for dx, dy, r in [(-50, 8, 34), (-10, -12, 46), (40, 2, 38), (0, 18, 40), (78, 16, 26)])
    b = cloud(150, 200, 1.0) + cloud(640, 300, 1.2) + cloud(110, 620, 0.8)
    b += path("M-20,930 Q200,820 430,900 T820,860 L820,1220 L-20,1220 Z", GREEN) + path("M-20,1010 Q260,930 520,1000 T820,980 L820,1220 L-20,1220 Z", "#28493a")
    cx, cy = 480, 400
    T_, Rr, B_, L_ = (480, 232), (596, 400), (480, 584), (364, 400)
    b += poly([T_, Rr, (cx, cy)], RED) + poly([Rr, B_, (cx, cy)], GOLD) + poly([B_, L_, (cx, cy)], CREAM) + poly([L_, T_, (cx, cy)], "#3f6fc0")
    b += line(480, 232, 480, 584, INK, 4) + line(364, 400, 596, 400, INK, 4)
    b += path("M480,584 C440,680 560,720 470,800 C400,860 330,820 250,905", stroke=INK, stroke_width=4, stroke_linecap="round")
    for x, y, c, rot in [(468, 660, RED, 20), (520, 730, GOLD, -30), (444, 814, "#3f6fc0", 30), (350, 850, RED, -10)]:
        b += g(poly([(x, y), (x - 26, y - 14), (x - 26, y + 14)], c) + poly([(x, y), (x + 26, y - 14), (x + 26, y + 14)], c), transform=f"rotate({rot} {x} {y})")
    for x, y in [(620, 150), (680, 190)]:
        b += path(f"M{x - 20},{y} Q{x - 9},{y - 14} {x},{y} Q{x + 9},{y - 14} {x + 20},{y}", stroke=NAVY, stroke_width=5, stroke_linecap="round")
    t = lines(400, 1030, ["Pip and the", "Paper Kite"], 84, "Fredoka", weight=700, fill=CREAM, lh=1.08)
    return "#bfe0e6", R(b) + K(t)


def fox():
    bone = "#f3e6d2"; orange = "#e07a2f"
    b = circ(672, 396, 58, bone)
    b += path("M-20,930 Q220,840 460,900 T820,880 L820,1220 L-20,1220 Z", "#131d33")
    f = ""
    f += path("M468,902 C610,902 640,770 548,726 C596,790 566,852 468,860 Z", orange) + ell(556, 742, 26, 20, bone, transform="rotate(40 556 742)")
    f += poly([(330, 902), (474, 902), (452, 690), (356, 690)], orange) + poly([(370, 700), (440, 700), (405, 850)], bone)
    f += poly([(316, 596), (494, 596), (405, 724)], orange)
    f += poly([(316, 596), (362, 596), (330, 520)], orange) + poly([(448, 596), (494, 596), (480, 520)], orange)
    f += poly([(328, 590), (352, 590), (334, 548)], "#7a3a12") + poly([(458, 590), (482, 590), (476, 548)], "#7a3a12")
    f += poly([(350, 646), (460, 646), (405, 724)], bone) + circ(405, 718, 9, INK)
    f += path("M356,634 q12,-10 24,0 M430,634 q12,-10 24,0", stroke=INK, stroke_width=5, stroke_linecap="round")
    b += g(f, transform="translate(405 905) scale(1.42) translate(-405 -905)")
    stars = [(96, 400, 26, "1"), (214, 322, 18, "2"), (120, 610, 16, "3"), (548, 318, 22, "4"), (706, 610, 18, "5"), (680, 520, 12, "6"), (190, 500, 12, "7")]
    for x, y, r, n in stars:
        b += star(x, y, r, GOLD)
        b += text(x + r + 6, y - r + 4, n, 20, "Fredoka", fill=bone, anchor="start", weight=500)
    rnd = random.Random(18)
    for _ in range(30):
        b += circ(rnd.uniform(20, 780), rnd.uniform(280, 800), rnd.uniform(1.5, 3), bone, opacity=".7")
    t = lines(400, 164, ["The Fox Who", "Counted Stars"], 74, "Fredoka", weight=700, fill=bone, lh=1.12)
    return NAVY, R(b) + K(t)


def umbrella():
    bg = "#f1c453"
    b = ""
    rnd = random.Random(19)
    for row in range(13):
        for col in range(9):
            x = 30 + col * 95 + (47 if row % 2 else 0); y = 40 + row * 96
            if 180 < y < 600 and 80 < x < 720:
                continue
            b += path(f"M{x},{y - 16} C{x + 12},{y} {x + 10},{y + 12} {x},{y + 12} C{x - 10},{y + 12} {x - 12},{y} {x},{y - 16} Z", "#3f6fc0", opacity=".55")
    cx, cy, r = 400, 580, 310
    cols = [TEAL, CREAM, RED, CREAM, TEAL, RED]
    for k in range(6):
        a0 = math.radians(180 + k * 30); a1 = math.radians(210 + k * 30)
        b += path(f"M{cx},{cy} L{cx + r * math.cos(a0):.1f},{cy + r * math.sin(a0):.1f} A{r},{r} 0 0 1 {cx + r * math.cos(a1):.1f},{cy + r * math.sin(a1):.1f} Z", cols[k])
    for k in range(6):
        b += circ(cx - 258 + k * 103.3, cy + 4, 52, bg)
    b += rect(cx - 5, cy - r - 30, 10, 36, INK) + path(f"M{cx},{cy - 40} L{cx},{cy + 290} a42,42 0 0 0 84,0", stroke=INK, stroke_width=15, stroke_linecap="round")
    b += ell(400, 1146, 250, 22, "#3f6fc0", opacity=".35")
    t = rect(90, 960, 620, 160, bg) + lines(400, 1024, ["Milo's Marvelous", "Umbrella"], 70, "Fredoka", weight=700, fill=INK, lh=1.12)
    return bg, R(b) + K(t)


# ---------------------------------------------------------------- romance
def juniper():
    b = ""
    for k in range(14):
        b += line(0, 420 + k * 44, 800, 420 + k * 44, "#d9a391", 1.5, opacity=".5")

    def window(x, y, w, h):
        out = path(f"M{x},{y + h} L{x},{y + w / 2} A{w / 2},{w / 2} 0 0 1 {x + w},{y + w / 2} L{x + w},{y + h} Z", "#f8ecdc", stroke=REDD, stroke_width=5)
        out += line(x + w / 2, y, x + w / 2, y + h, REDD, 4) + line(x, y + h * 0.55, x + w, y + h * 0.55, REDD, 4)
        for sx in (x - 62, x + w + 6):
            out += rect(sx, y + w * 0.3, 56, h - w * 0.3, GREEN)
            for k in range(7):
                out += line(sx + 8, y + w * 0.3 + 22 + k * 34, sx + 48, y + w * 0.3 + 22 + k * 34, "#24443a", 3)
        out += rect(x - 16, y + h, w + 32, 34, "#7a4a35")
        for k in range(6):
            fx = x - 4 + k * (w + 8) / 5
            out += circ(fx, y + h - 6, 15, GREEN) + circ(fx, y + h - 20, 11, RED if k % 2 == 0 else GOLD)
        return out
    b += window(150, 452, 170, 350) + window(480, 452, 170, 350)
    b += rect(0, 1000, 800, 200, "#d49a86") + line(0, 1000, 800, 1000, REDD, 4)
    s = rect(262, 338, 276, 72, GREEN) + rect(270, 346, 260, 56, stroke=CREAM, stroke_width=2)
    s += text(400, 386, "JUNIPER ST", 32, "Josefin Sans", weight=700, fill=CREAM, ls=4)
    t = text(400, 150, "Meet Me at", 70, "Playfair Display", style="italic", weight=700, fill=REDD)
    t += text(400, 250, "Juniper Street", 88, "Playfair Display", weight=900, fill=REDD)
    t += text(400, 1124, "a love story", 76, "Sacramento", fill=REDD)
    return BLUSH, R(b) + R(s) + K(t)


def saffron():
    b = circ(400, 520, 262, "#f6d68a")
    b += path("M130,780 C250,400 540,360 440,560 C370,700 570,830 670,500", stroke=PLUM, stroke_width=52, stroke_linecap="round")
    b += path("M110,640 C300,880 520,280 700,650", stroke=RED, stroke_width=30, stroke_linecap="round")
    b += path("M170,820 C300,470 520,430 470,570 C420,700 590,760 650,560", stroke=CREAM, stroke_width=10, stroke_linecap="round")
    b += path("M300,330 C380,250 520,280 500,380", stroke=PLUM, stroke_width=14, stroke_linecap="round")
    rnd = random.Random(21)
    for _ in range(26):
        b += circ(rnd.uniform(60, 740), rnd.uniform(120, 860), rnd.uniform(4, 9), rnd.choice([PLUM, CREAM, RED]), opacity=".85")
    t = lines(400, 984, ["The Last Dance", "in Saffron"], 80, "DM Serif Display", fill=PLUM, lh=1.1)
    t += sub(400, 1140, "A ROMANCE", REDD)
    return SAFFRON, R(b) + K(t)


COVERS = [
    # slug, title, category, format, drawer, spine bg, spine fg, back bg, back fg, back accent, tagline, blurb
    ("harbor-of-borrowed-light", "Harbor of Borrowed Light", "Fiction", "Hardcover", harbor, NAVY, CREAM, CREAM, NAVY, RED,
     "Every keeper leaves a light on for someone.", "A lighthouse family, a town that keeps its secrets at low tide, and one long summer that changes the shape of the coast."),
    ("the-orchard-at-number-nine", "The Orchard at Number Nine", "Fiction", "Paperback", orchard, GREEN, PAPER, PAPER, GREEN, REDD,
     "Nine trees, three generations, one promise.", "A tender family story told through the seasons of a small city orchard and the neighbors who tend it."),
    ("a-ferry-called-tomorrow", "A Ferry Called Tomorrow", "Fiction", "Hardcover", ferry, NAVY, CREAM, CORAL, NAVY, CREAM,
     "The last crossing of the day always runs late.", "Strangers share one evening crossing and discover how closely their separate lives have been traveling together."),
    ("letters-to-a-northern-town", "Letters to a Northern Town", "Fiction", "Paperback", letters, "#dfe6e1", NAVY, NAVY, CREAM, GOLD,
     "Some letters take a whole winter to arrive.", "A postmistress, a stack of undelivered mail and a snowed-in town learning to say what it means."),
    ("small-hours-wide-rivers", "Small Hours, Wide Rivers", "Fiction", "Hardcover", rivers, "#1f3f45", "#f1e6cc", "#1f3f45", "#f1e6cc", GOLD,
     "The river remembers every name it was given.", "Two siblings follow a river home through one sleepless night, trading the stories they never told each other."),
    ("paper-boats-on-mill-street", "Paper Boats on Mill Street", "Fiction", "Paperback", boats, RED, CREAM, CREAM, INK, RED,
     "Small things float further than you think.", "After the spring floods, the children of Mill Street start a tradition that carries their street through the year."),
    ("the-quiet-arithmetic-of-rain", "The Quiet Arithmetic of Rain", "Fiction", "Hardcover", rain, PAPER, INK, BLUE, CREAM, CREAM,
     "Count the days. Then count them again.", "A retired teacher keeps a ledger of the weather and, without meaning to, a record of everyone she has loved."),
    ("the-winter-orchestra", "The Winter Orchestra", "Fiction", "Paperback", orchestra, PLUM, "#f3e6d2", PLUM, "#f3e6d2", GOLD,
     "They rehearsed all season for one cold night.", "A village orchestra with borrowed instruments prepares the concert that might keep its hall from closing."),
    ("the-slow-garden-almanac", "The Slow Garden Almanac", "Nonfiction", "Hardcover", almanac, GREEN, "#edf0e1", "#edf0e1", GREEN, REDD,
     "A year of planting, waiting and noticing.", "Month by month notes on soil, seed and patience for gardeners who would rather grow slowly and well."),
    ("bread-stone-and-weather", "Bread, Stone & Weather", "Nonfiction", "Hardcover", bread, INK, "#d8aa45", "#d8aa45", INK, INK,
     "Flour, water, salt and time.", "A baker's journal of loaves, ovens and the weather that shapes them, with notes for the home kitchen."),
    ("notes-from-the-tide-line", "Notes from the Tide Line", "Nonfiction", "Paperback", tide, NAVY, SAND, SAND, NAVY, RED,
     "What the sea leaves behind each morning.", "Essays from a year of dawn walks along one stretch of shore, and what the tide line has to teach."),
    ("a-kitchen-of-many-rivers", "A Kitchen of Many Rivers", "Nonfiction", "Hardcover", kitchen, RED, CREAM, CREAM, RED, TEAL,
     "Every family recipe begins as a journey.", "Recipes and stories gathered from river towns, with the cooks who keep their traditions on the stove."),
    ("the-ninth-lamplight", "The Ninth Lamplight", "Mystery & Thriller", "Paperback", lamplight, MIDNIGHT, GOLD, MIDNIGHT, CREAM, GOLD,
     "Eight lamps were lit. Someone was waiting at the ninth.", "A night watchman notices a lamp that should not be burning, and a quiet street begins to give up its story."),
    ("iron-roads-open-sky", "Iron Roads, Open Sky", "History & Culture", "Hardcover", ironroads, RUST, CREAM, "#f3e7cf", RUST, INK,
     "How the long rail redrew the map.", "A sweeping account of the railways that crossed the prairie and the communities that grew beside the line."),
    ("the-copper-moon-atlas", "The Copper Moon Atlas", "Fantasy & Sci-Fi", "Paperback", coppermoon, NAVY, "#f0d9b8", NAVY, "#f0d9b8", COPPER,
     "Every map of the moon was drawn by a dreamer.", "An apprentice cartographer inherits an atlas of a moon that should not exist, and the road that leads there."),
    ("pip-and-the-paper-kite", "Pip and the Paper Kite", "Children's", "Hardcover", kite, "#3f6fc0", CREAM, "#bfe0e6", NAVY, RED,
     "Up, up and over the hill!", "Pip builds a kite from yesterday's newspaper and follows it on the windiest adventure of the year."),
    ("the-fox-who-counted-stars", "The Fox Who Counted Stars", "Children's", "Hardcover", fox, NAVY, "#f3e6d2", NAVY, "#f3e6d2", GOLD,
     "One star, two stars, three stars, more.", "A bedtime counting story about a small fox, a very big sky and the comfort of finding your place in it."),
    ("milos-marvelous-umbrella", "Milo's Marvelous Umbrella", "Children's", "Paperback", umbrella, TEAL, CREAM, "#f1c453", INK, RED,
     "Room underneath for everyone.", "When the rain will not stop, Milo's umbrella turns out to be big enough for the whole neighborhood."),
    ("meet-me-at-juniper-street", "Meet Me at Juniper Street", "Romance", "Paperback", juniper, REDD, BLUSH, BLUSH, REDD, GREEN,
     "Two windows, one street, a year of almosts.", "Neighbors across a narrow street keep missing each other until a shared flower box changes everything."),
    ("the-last-dance-in-saffron", "The Last Dance in Saffron", "Romance", "Paperback", saffron, PLUM, SAFFRON, SAFFRON, PLUM, REDD,
     "One more song before the lights come up.", "A dance teacher and a reluctant student find their rhythm in the final weeks before the studio closes."),
    ("field-guide-to-quiet-places", "Field Guide to Quiet Places", "Nonfiction", "Paperback", fieldguide, INK, GOLD, "#e9e3cc", INK, RED,
     "Where to go when you need to hear yourself think.", "An illustrated companion to trails, shorelines and small corners that reward walking slowly."),
    ("the-honey-ledger", "The Honey Ledger", "History & Culture", "Hardcover", honey, INK, GOLD, "#f1e2b6", INK, REDD,
     "An account of bees, keepers and sweetness.", "A natural history of the hive, told through the record books of the people who have kept bees for centuries."),
    ("seven-bridges-to-morning", "Seven Bridges to Morning", "Fiction", "Paperback", bridges, RED, CREAM, CREAM, NAVY, RED,
     "A city crossed on foot before sunrise.", "One night walk across seven bridges, and the seven conversations that carry a young courier into a new life."),
    ("blue-hour-postcards", "Blue Hour Postcards", "Fiction", "Paperback", postcards, DUSK, CREAM, DUSK, CREAM, GOLD,
     "Wish you were here, wherever here is.", "Linked stories written on the backs of postcards from cities seen only at dusk."),
]
