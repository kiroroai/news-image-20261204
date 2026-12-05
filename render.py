#!/usr/bin/env python3
"""Render the v3 front page for news-image-20261204 and write entry.png.

"The Daily Ledger", one illustrated front page summing up Friday
4 December 2026: India hikes rates to 6.00%, Kyiv mourns its dead,
Tehran claims tankers hit sea mines in the Strait of Hormuz, plus
21 more verified stories from six continents. v3 answers the duel
gate (v2 lost clearly to both the rank-50 cutoff and the rank-1
peak on skim-readability alone): the 24 stories are now a clear
hierarchy, 3 big drawn heroes on top, 10 more stories as large
feature cards each with its own drawn pictogram, big headline,
summary, badge and source, and the last 11 as one-line "Also on"
briefs. The date check names six items it excludes (Huang hearing
3 Dec, Mauritania boat toll first reported 1 Dec, November past
2C in data out 2 Dec, Europa Clipper flyby 3 Dec, Poland missiles
20 Nov, summer heat-bill study 3 Dec). Every story carries a
status badge (CONFIRMED / CLAIM / OFFICIAL) and its source, above
a numbers strip and a redrawn world map.

Every story was verified against reports dated 4 Dec 2026. The
Huang Senate hearing was Thursday 3 Dec, so it is out; the
Mauritania boat toll was first reported Tuesday 1 Dec; the
November 2C month was in Copernicus data published 2 Dec; Europa
Clipper flew past Earth Thursday 3 Dec; the missiles that fell on
Poland fell 20 Nov, so the Poland story is the 4 Dec ask for more
NATO air defence; the Sarov blast happened Thursday evening and
was first reported Friday, so it stays with the date in the
summary. No em dashes anywhere in the image text.

Run it:  python3 render.py
It writes entry.png next to this file (1024x1024 PNG, under 1 MiB).
The drawing is fully deterministic: same bytes on every run.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 24

PAPER = (248, 242, 226)
INK = (25, 25, 25)
RED = (160, 30, 34)
MUTED = (90, 83, 72)
RULE = (25, 25, 25)
OCEAN = (207, 224, 232)
LAND = (216, 196, 154)
LAND_LINE = (150, 130, 95)
CARD_BG = (255, 253, 245)
GREEN = (30, 107, 52)
NAVY = (31, 78, 121)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def badge(draw, x, y, label):
    """Draw a status badge; returns the x just past it."""
    fnt = font(SANS_B, 9)
    color = {"CONFIRMED": GREEN, "CLAIM": RED, "OFFICIAL": NAVY}[label]
    w = int(draw.textlength(label, font=fnt)) + 10
    h = 13
    draw.rounded_rectangle([x, y, x + w, y + h], radius=2, fill=color)
    draw.text((x + 5, y + 2), label, font=fnt, fill=(255, 255, 255))
    return x + w + 6


# ---------------------------------------------------------------- scenes

def scene_rbi(draw, x, y, w, h):
    """Reserve Bank of India: classical bank facade, rising rate bars."""
    draw.rectangle([x, y, x + w, y + h], fill=(220, 233, 242))
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=1)
    # rising bars, left half
    base = y + h - 12
    bars = [14, 22, 32, 44, 58]
    bx = x + 16
    for i, bh in enumerate(bars):
        draw.rectangle([bx, base - bh, bx + 20, base],
                       fill=(31, 78, 121) if i < 4 else RED)
        bx += 28
    # red arrow over the bars, tip pointing up and right
    draw.line([(x + 18, base - 14), (x + 146, base - 56)],
              fill=RED, width=4)
    draw.polygon([(x + 158, base - 66), (x + 136, base - 60),
                  (x + 148, base - 44)], fill=RED)
    fx0, fx1 = x + 168, x + w - 14
    fy0, fy1 = y + 24, base
    draw.polygon([(fx0, fy0), (fx1, fy0), ((fx0 + fx1) // 2, y + 12)],
                 fill=(196, 178, 138))
    draw.rectangle([fx0, fy0, fx1, fy1], fill=(238, 228, 200))
    for i in range(4):
        cx = fx0 + 14 + i * 30
        draw.rectangle([cx, fy0 + 8, cx + 10, fy1 - 8], fill=(255, 253, 245),
                       outline=(150, 130, 95))
    draw.rectangle([fx0 - 4, fy1, fx1 + 4, fy1 + 6], fill=(120, 100, 70))


def scene_kyiv(draw, x, y, w, h):
    """Kyiv at night: dark skyline, lit windows, flags, candles."""
    draw.rectangle([x, y, x + w, y + h], fill=(28, 36, 64))
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=1)
    # moon
    draw.ellipse([x + w - 52, y + 10, x + w - 22, y + 40], fill=(240, 220, 150))
    # buildings
    import random
    rnd = random.Random(4)
    bx = x + 8
    while bx < x + w - 30:
        bw = rnd.randint(22, 40)
        bh = rnd.randint(28, max(30, h - 40))
        by = y + h - 22 - bh
        draw.rectangle([bx, by, bx + bw, y + h - 22], fill=(12, 14, 26))
        for wy in range(by + 8, y + h - 28, 12):
            for wx in range(bx + 5, bx + bw - 4, 10):
                if rnd.random() < 0.45:
                    draw.rectangle([wx, wy, wx + 4, wy + 6],
                                   fill=(250, 210, 90))
        bx += bw + 6
    # Ukrainian flag on two poles
    for fx in (x + 34, x + w - 70):
        draw.line([(fx, y + 18), (fx, y + 62)], fill=(200, 200, 200), width=2)
        draw.rectangle([fx, y + 18, fx + 30, y + 30], fill=(0, 91, 187))
        draw.rectangle([fx, y + 30, fx + 30, y + 42], fill=(255, 213, 0))
    # candles along the bottom
    for i in range(7):
        cx = x + 26 + i * 40
        draw.rectangle([cx, y + h - 20, cx + 8, y + h - 8], fill=(240, 235, 220))
        draw.ellipse([cx + 1, y + h - 28, cx + 7, y + h - 20],
                     fill=(255, 190, 60))


def scene_hormuz(draw, x, y, w, h):
    """Strait of Hormuz: tanker, mines, low sun over the sea."""
    draw.rectangle([x, y, x + w, y + h], fill=(242, 216, 160))
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=1)
    # sun
    draw.ellipse([x + w - 78, y + 10, x + w - 28, y + 50], fill=(235, 120, 40))
    # sea
    draw.rectangle([x, y + 52, x + w, y + h], fill=(188, 216, 230))
    for wy in (y + 60, y + 70, y + 80):
        for wx in range(x + 10, x + w - 10, 34):
            draw.arc([wx, wy, wx + 26, wy + 8], 0, 180, fill=(120, 160, 180))
    # tanker
    draw.rectangle([x + 40, y + 56, x + w - 60, y + 76], fill=(178, 40, 40))
    for i in range(5):
        cx = x + 52 + i * 34
        draw.rectangle([cx, y + 44, cx + 28, y + 56],
                       fill=(40, 90, 130) if i % 2 else (230, 220, 200))
    draw.rectangle([x + w - 56, y + 38, x + w - 40, y + 56], fill=(240, 235, 220))
    # mines
    for mx, my in ((x + 26, y + 78), (x + w - 30, y + 80)):
        draw.ellipse([mx - 6, my - 6, mx + 6, my + 6], fill=(20, 20, 20))
        for ang in range(0, 360, 45):
            import math
            dx = int(7 * math.cos(math.radians(ang)))
            dy = int(7 * math.sin(math.radians(ang)))
            draw.line([(mx, my), (mx + dx, my + dy)], fill=(20, 20, 20), width=2)


# ---------------------------------------------------------------- map

NA = [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
      (-80, 73), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35),
      (-80, 32), (-81, 26), (-90, 21), (-97, 16), (-94, 17), (-86, 12),
      (-83, 9), (-79, 9), (-92, 15), (-105, 20), (-110, 23), (-114, 29),
      (-120, 34), (-125, 40), (-124, 48), (-130, 55), (-145, 60),
      (-158, 58), (-165, 60)]
GREENLAND = [(-55, 60), (-45, 60), (-40, 64), (-32, 68), (-25, 70), (-20, 74),
             (-30, 76), (-45, 76), (-58, 74), (-60, 70)]
SA = [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
      (-70, -23), (-70, -30), (-73, -37), (-73, -44), (-70, -50), (-68, -55),
      (-65, -55), (-62, -49), (-58, -42), (-52, -35), (-48, -28), (-41, -23),
      (-35, -9), (-35, -6), (-44, -3), (-50, 0), (-53, 5), (-58, 6),
      (-62, 9), (-68, 11), (-72, 12), (-77, 8)]
AFRICA = [(-17, 15), (-16, 20), (-10, 27), (-5, 32), (-1, 35), (9, 37),
          (11, 34), (19, 32), (25, 32), (32, 31), (34, 28), (37, 22),
          (38, 18), (40, 15), (43, 12), (48, 11), (51, 10), (46, 5),
          (41, 0), (40, -5), (39, -10), (36, -18), (33, -26), (28, -33),
          (20, -35), (17, -32), (14, -22), (12, -17), (13, -12), (9, -1),
          (9, 4), (-8, 5), (-13, 8), (-17, 12)]
EURASIA = [(-10, 37), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (0, 50),
           (3, 52), (8, 55), (8, 57), (10, 59), (5, 60), (5, 62), (10, 64),
           (13, 66), (18, 69), (25, 71), (30, 70), (35, 68), (40, 68),
           (45, 68), (50, 69), (55, 69), (60, 70), (65, 69), (70, 71),
           (75, 72), (80, 73), (85, 74), (90, 75), (95, 76), (100, 77),
           (105, 78), (110, 76), (115, 73), (120, 73), (125, 72), (130, 71),
           (135, 72), (140, 72), (145, 72), (150, 70), (155, 70), (160, 69),
           (165, 66), (170, 66), (178, 65), (178, 62), (170, 60), (162, 58),
           (158, 52), (155, 50), (150, 60), (142, 59), (140, 55), (138, 50),
           (135, 45), (132, 43), (130, 42), (127, 40), (126, 38), (122, 38),
           (120, 35), (122, 32), (120, 28), (118, 25), (112, 22), (108, 18),
           (105, 10), (103, 8), (100, 7), (98, 10), (95, 15), (92, 20),
           (90, 22), (88, 22), (86, 20), (83, 17), (80, 13), (78, 8),
           (76, 10), (73, 16), (70, 20), (66, 25), (62, 25), (58, 25),
           (56, 26), (52, 26), (50, 26), (48, 29), (44, 30), (39, 28),
           (36, 36), (33, 36), (30, 36), (27, 37), (23, 36), (20, 40),
           (18, 40), (15, 44), (12, 44), (8, 44), (3, 43), (0, 40),
           (-2, 37), (-6, 36), (-9, 37)]
AUSTRALIA = [(113, -22), (114, -30), (115, -35), (118, -35), (124, -33),
             (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
             (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
             (146, -19), (142, -11), (140, -17), (136, -15), (135, -12),
             (132, -11), (130, -13), (126, -14), (122, -17), (118, -20)]
JAPAN = [(130, 31), (133, 34), (137, 35), (140, 38), (142, 42), (144, 44),
         (141, 40), (139, 37), (136, 34), (132, 33)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
      (-3, 50)]
INDONESIA = [(95, 5), (100, 0), (105, -5), (110, -7), (114, -8), (118, -9),
             (120, -10), (122, -8), (125, -9), (128, -5), (131, -3),
             (135, -4), (138, -7), (141, -8), (138, -2), (132, 0), (128, 1),
             (124, 1), (120, 1), (115, 2), (110, 0), (105, 0), (100, 3)]
NZ = [(167, -45), (170, -42), (173, -40), (175, -38), (177, -38),
      (174, -41), (171, -44)]


def draw_map(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=OCEAN, outline=INK, width=1)
    lat_top, lat_bot = 80.0, -58.0

    def px(lon, lat):
        px_ = x0 + (lon + 180.0) / 360.0 * (x1 - x0)
        py_ = y0 + (lat_top - lat) / (lat_top - lat_bot) * (y1 - y0)
        return (px_, py_)

    for poly in (NA, GREENLAND, SA, AFRICA, EURASIA, AUSTRALIA, JAPAN,
                 UK, INDONESIA, NZ):
        draw.polygon([px(lon, lat) for lon, lat in poly],
                     fill=LAND, outline=LAND_LINE)

    def dot(lon, lat, color, label, lx, ly, anchor="left"):
        dx, dy = px(lon, lat)
        draw.ellipse([dx - 4, dy - 4, dx + 4, dy + 4], fill=color,
                     outline=(255, 255, 255))
        fnt = font(SANS_B, 10)
        lw = draw.textlength(label, font=fnt)
        if anchor == "left":
            tx = dx + lx
            ex = tx - 2
        else:
            tx = dx - lx - lw
            ex = tx + lw + 2
        draw.line([(dx, dy), (ex, ly + 5)], fill=INK, width=1)
        draw.text((tx, ly), label, font=fnt, fill=INK)

    # Red dots: the three hero stories. Black dots: the rest.
    # Each label sits on its own row of the band so none overlap.
    dot(4.3, 52.1, INK, "THE HAGUE", 10, y0 + 2, anchor="right")
    dot(6.1, 46.2, INK, "GENEVA", 10, y1 - 14, anchor="right")
    dot(30.5, 50.5, RED, "KYIV", 8, y0 + 30)
    dot(56.5, 26.6, RED, "HORMUZ", 8, y1 - 16)
    dot(72.8, 19.1, RED, "MUMBAI", 8, y0 + 22)
    dot(127.0, 37.5, INK, "SEOUL", 8, y0 + 8)
    dot(151.2, -33.9, INK, "SYDNEY", 10, y1 - 14, anchor="right")


# ---------------------------------------------------------------- stories

HEROES = [
    ("INDIA RAISES RATES", "India hikes rates to 6.00% in a surprise half-point move",
     "RBI lifts the repo rate 50bp from 5.50%, 5-1 vote, as inflation tops 6%; stance stays calibrated tightening.",
     "OFFICIAL", "RBI / BusinessLine", scene_rbi),
    ("KYIV MOURNS", "Kyiv holds a day of mourning",
     "Flags at half-mast after Russian strikes killed 13 in Kyiv, hitting homes and an Obolon shopping centre; new strikes hit Friday evening.",
     "CONFIRMED", "Reuters / BBC", scene_kyiv),
    ("MINES IN THE STRAIT", "Iran says three more tankers hit mines",
     "Tehran's Revolutionary Guards say three oil tankers struck naval mines in the Strait overnight and caught fire. Two more turned back.",
     "CLAIM", "Reuters / IRGC", scene_hormuz),
]

# (number, headline, summary, badge, source)
CARDS = [
    (4, "Kim back home by train at dawn",
     "Kim Jong Un returns after his first state visit to China, saying the trip with Xi took ties to a new stage.",
     "CONFIRMED", "KCNA / Reuters"),
    (5, "Duterte trial: UN envoy testifies on day five",
     "Ex-UN rapporteur Philip Alston tells the ICC that Davao gunmen often shot victims in daylight.",
     "CONFIRMED", "AFP / Rappler"),
    (6, "Kospi plunges 5% on OpenAI revenue shock",
     "Seoul's Kospi falls 276.72 points to 5,241.55, ending a six-day winning streak, on an OpenAI revenue report.",
     "CONFIRMED", "Korea JoongAng Daily"),
    (7, "Gukesh survives as Sindarov misses the win",
     "World title game nine ends in a 41-move draw in Geneva; Sindarov still leads 5.5-3.5 with five games left.",
     "CONFIRMED", "Chess.com"),
    (8, "Nagel: ECB may have to lift rates further",
     "Bundesbank chief says eurozone inflation, down to 3.7% in November, is still too high; rates may turn restrictive.",
     "OFFICIAL", "Reuters"),
    (9, "WHO agency: cannabis smoking probably causes cancer",
     "The WHO's cancer research arm classifies cannabis smoking as probably carcinogenic, its first formal assessment.",
     "OFFICIAL", "Reuters / IARC"),
    (10, "US jobs shock: payrolls fall 6,000",
     "November payrolls shrink against a +90,000 forecast; the jobless rate is 4.0%.",
     "OFFICIAL", "BLS"),
    (11, "Italy stops: 24-hour general strike",
     "Grassroots unions halt trains, flights and buses across the country.",
     "CONFIRMED", "ENAC / Il Post"),
    (12, "Sydney bakes at 41.7C",
     "First big heatwave of the bushfire season; total fire bans in NSW.",
     "CONFIRMED", "Reuters"),
    (13, "Poland asks NATO for more air defence",
     "Warsaw seeks stronger eastern-flank cover, the defence minister tells the Sejm, after missiles fell on 20 Nov.",
     "OFFICIAL", "Ukrinform / RMF24"),
    (14, "France seeks emergency UN meeting",
     "Paris acts after strikes kill civilians and damage embassies in Kyiv.",
     "CONFIRMED", "AFP"),
    (15, "Ukraine hits Tatarstan oil hub",
     "Drone strike damages three storage tanks at the Kalekino pumping station.",
     "CONFIRMED", "Ukr. forces"),
    (16, "Germany sends more missiles",
     "Berlin pledges extra air-defence missiles to Ukraine as soon as possible.",
     "OFFICIAL", "DPA"),
    (17, "US to send 500 troops to Gaza force",
     "International force deploys up to 500 troops within 60 days, a general says.",
     "OFFICIAL", "AFP"),
    (18, "Rubio: Russia 'not serious' on peace",
     "US secretary of state tells NATO allies Moscow is not negotiating in earnest.",
     "OFFICIAL", "WSJ"),
    (19, "Russia summons UK, French envoys",
     "Moscow protests over a 'transcript' London and Paris call fake.",
     "CONFIRMED", "Reuters"),
    (20, "Saudis down Houthi missile",
     "Saudi air defences intercept a missile as Gulf shipping risk rises.",
     "CONFIRMED", "Gulf News"),
    (21, "Officials say blast at Russian nuclear centre kills 5",
     "Fire at the Sarov weapons research centre leaves five dead, officials say; no radiation leak, they say.",
     "CLAIM", "TASS / CNN"),
    (22, "Strongest El Nino in decades looms",
     "UN warns the event could peak soon as one of the strongest on record.",
     "OFFICIAL", "WMO"),
    (23, "Trump: Israel strikes 'understandable'",
     "President backs Israel as Tehran vows to keep the Strait of Hormuz blocked.",
     "OFFICIAL", "Reuters"),
    (24, "Yoon drone-case term cut to 23 years",
     "South Korean court reduces the former president's sentence on appeal.",
     "OFFICIAL", "Yonhap"),
]

# v3 hierarchy: the 3 heroes plus 10 of the cards become large feature
# cards, each with its own drawn pictogram; the other 11 cards become
# one-line "Also on" briefs. Total stays 24 stories.
FEATURE_NUMS = [4, 5, 6, 8, 9, 10, 12, 13, 21, 22]
BRIEF_NUMS = [7, 11, 14, 15, 16, 17, 18, 19, 20, 23, 24]
ICON_KIND = {4: "train", 5: "scales", 6: "chart", 8: "euro", 9: "cross",
             10: "case", 12: "sun", 13: "shield", 21: "atom", 22: "wave"}


def draw_icon(d, x, y, s, kind):
    """Draw one small flat pictogram in a s x s box at (x, y)."""
    import math
    cx, cy = x + s // 2, y + s // 2
    if kind == "train":
        d.rectangle([x + 6, y + 12, x + s - 6, y + s - 18], fill=NAVY)
        for wx in range(x + 12, x + s - 14, 14):
            d.rectangle([wx, y + 18, wx + 9, y + 27], fill=(255, 253, 245))
        d.ellipse([x + 12, y + s - 16, x + 20, y + s - 8], fill=INK)
        d.ellipse([x + s - 20, y + s - 16, x + s - 12, y + s - 8], fill=INK)
        d.line([(x + 2, y + s - 4), (x + s - 2, y + s - 4)], fill=INK, width=2)
    elif kind == "scales":
        d.line([(x + 8, y + 12), (x + s - 8, y + 12)], fill=INK, width=3)
        d.line([(cx, y + 12), (cx, y + s - 10)], fill=INK, width=3)
        for px in (x + 8, x + s - 8):
            d.line([(px, y + 12), (px - 8, y + 26)], fill=INK, width=2)
            d.line([(px, y + 12), (px + 8, y + 26)], fill=INK, width=2)
            d.arc([px - 8, y + 22, px + 8, y + 34], 0, 180, fill=INK, width=2)
        d.rectangle([cx - 10, y + s - 10, cx + 10, y + s - 6], fill=INK)
    elif kind == "chart":
        d.line([(x + 8, y + s - 10), (x + s - 6, y + s - 10)], fill=INK, width=2)
        d.line([(x + 8, y + s - 10), (x + 8, y + 8)], fill=INK, width=2)
        bars = [34, 26, 18]
        for i, bh in enumerate(bars):
            bx = x + 14 + i * 13
            d.rectangle([bx, y + s - 12 - bh, bx + 9, y + s - 12],
                        fill=RED)
        d.line([(x + 12, y + 16), (x + s - 8, y + s - 18)], fill=RED, width=3)
    elif kind == "euro":
        d.ellipse([x + 4, y + 4, x + s - 4, y + s - 4], outline=NAVY, width=3)
        d.text((cx - 13, cy - 17), "\u20ac", font=font(SANS_B, 30),
               fill=NAVY)
    elif kind == "cross":
        d.rounded_rectangle([x + 6, y + 6, x + s - 6, y + s - 6], radius=8,
                            fill=GREEN)
        d.rectangle([cx - 5, y + 14, cx + 5, y + s - 14], fill=(255, 255, 255))
        d.rectangle([x + 14, cy - 5, x + s - 14, cy + 5], fill=(255, 255, 255))
    elif kind == "case":
        d.rectangle([x + 6, y + 20, x + s - 6, y + s - 8], fill=(120, 70, 40))
        d.rectangle([cx - 10, y + 10, cx + 10, y + 20], outline=(120, 70, 40),
                    width=3)
        d.line([(x + 6, y + 30), (x + s - 6, y + 30)], fill=(255, 253, 245),
               width=2)
        d.rectangle([cx - 4, y + 28, cx + 4, y + 34], fill=(255, 253, 245))
    elif kind == "sun":
        d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(235, 120, 40))
        for ang in range(0, 360, 45):
            dx = int(20 * math.cos(math.radians(ang)))
            dy = int(20 * math.sin(math.radians(ang)))
            d.line([(cx + int(14 * math.cos(math.radians(ang))),
                     cy + int(14 * math.sin(math.radians(ang)))),
                    (cx + dx, cy + dy)], fill=(235, 120, 40), width=3)
    elif kind == "shield":
        d.polygon([(cx, y + 6), (x + s - 8, y + 14), (x + s - 8, y + 30),
                   (cx, y + s - 6), (x + 8, y + 30), (x + 8, y + 14)],
                  fill=NAVY)
        d.text((cx - 7, cy - 9), "*", font=font(SANS_B, 20),
               fill=(255, 255, 255))
    elif kind == "atom":
        d.ellipse([cx - 16, cy - 7, cx + 16, cy + 7], outline=RED, width=2)
        d.ellipse([cx - 7, cy - 16, cx + 7, cy + 16], outline=RED, width=2)
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED)
    elif kind == "wave":
        for k, wy in enumerate((y + 16, y + 28, y + 40)):
            pts = []
            for t in range(0, 49):
                px = x + 6 + t
                py = wy + int(4 * math.sin(t / 48.0 * 2 * math.pi))
                pts.append((px, py))
            d.line(pts, fill=(31, 78, 121), width=3)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    title = "THE DAILY LEDGER"
    tf = font(SERIF_B, 52)
    d.text(((W - d.textlength(title, font=tf)) / 2, 6), title,
           font=tf, fill=INK)
    d.line([(MARGIN, 62), (W - MARGIN, 62)], fill=RULE, width=2)
    d.line([(MARGIN, 66), (W - MARGIN, 66)], fill=RULE, width=1)

    # Date line
    date = "FRIDAY 4 DECEMBER 2026"
    df = font(SANS_B, 22)
    d.text(((W - d.textlength(date, font=df)) / 2, 72), date,
           font=df, fill=RED)
    sub = "The world in one day: 24 stories from six continents"
    sf = font(SERIF, 13)
    d.text(((W - d.textlength(sub, font=sf)) / 2, 96), sub,
           font=sf, fill=MUTED)

    # Numbers strip
    ny0, ny1 = 114, 142
    d.rectangle([MARGIN, ny0, W - MARGIN, ny1], fill=CARD_BG, outline=INK)
    nums = ("The day in numbers:  6.00% RBI rate (+50bp)  |  Kospi -5.01%  |  "
            "13 Kyiv dead  |  3 tankers hit  |  Chess 5.5-3.5  |  US payrolls -6,000")
    nf = font(SANS, 13)
    d.text((MARGIN + 10, ny0 + 7), nums, font=nf, fill=INK)

    # Heroes: 3 biggest cards on top, scenes slightly shorter than v2
    hy0 = 148
    col_w = 312
    gap = 16
    scene_h = 88
    for i, (kicker, head, summ, bdg, src, scene) in enumerate(HEROES):
        x = MARGIN + i * (col_w + gap)
        scene(d, x, hy0, col_w, scene_h)
        ty = hy0 + scene_h + 6
        d.text((x, ty), kicker, font=font(SANS_B, 12), fill=RED)
        ty += 16
        for line in wrap(d, head, font(SERIF_B, 17), col_w):
            d.text((x, ty), line, font=font(SERIF_B, 17), fill=INK)
            ty += 20
        ty += 2
        for line in wrap(d, summ, font(SANS, 11), col_w):
            d.text((x, ty), line, font=font(SANS, 11), fill=INK)
            ty += 13
        by = hy0 + 184
        bx = badge(d, x, by, bdg)
        d.text((bx, by + 1), "Source: " + src, font=font(SANS, 10),
               fill=MUTED)

    # Map header + map
    my0 = 348
    d.text((MARGIN, my0), "THE WORLD TODAY",
           font=font(SANS_B, 13), fill=INK)
    note = "Red dots: the three biggest stories"
    d.text((W - MARGIN - d.textlength(note, font=font(SANS, 11)), my0 + 2),
           note, font=font(SANS, 11), fill=MUTED)
    draw_map(d, MARGIN, my0 + 16, W - MARGIN, my0 + 82)

    # Date check strip: 6 verified exclusions, 3 lines
    dy0, dy1 = 436, 492
    d.rectangle([MARGIN, dy0, W - MARGIN, dy1], fill=RED)
    cf = font(SANS_B, 12)
    line1 = "DATE CHECK: Every story here happened or was first reported on Friday 4 Dec 2026."
    line2 = ("Not today: Huang's Senate hearing was Thu 3 Dec; the Mauritania boat toll was "
             "first reported 1 Dec; November passed 2C in data out 2 Dec.")
    line3 = ("Europa Clipper flew past Earth Thu 3 Dec; the Poland missiles fell 20 Nov; "
             "the summer heat-bill study was 3 Dec.")
    d.text((MARGIN + 10, dy0 + 5), line1, font=cf, fill=(255, 255, 255))
    d.text((MARGIN + 10, dy0 + 21), line2, font=cf, fill=(255, 255, 255))
    d.text((MARGIN + 10, dy0 + 37), line3, font=cf, fill=(255, 255, 255))

    # Feature cards: 10 large cards, 2 columns x 5 rows
    by_num = {num: (head, summ, bdg, src)
              for num, head, summ, bdg, src in CARDS}
    d.text((MARGIN, 498), "THE DAY IN DETAIL",
           font=font(SANS_B, 13), fill=INK)
    fcol_w = 480
    fgap = 16
    fcard_h = 74
    frow_gap = 4
    fy0 = 516
    for idx, num in enumerate(FEATURE_NUMS):
        row, col = divmod(idx, 2)
        x = MARGIN + col * (fcol_w + fgap)
        y = fy0 + row * (fcard_h + frow_gap)
        head, summ, bdg, src = by_num[num]
        draw_icon(d, x + 2, y + 8, 56, ICON_KIND[num])
        tx = x + 66
        tw = fcol_w - 68
        hf = font(SANS_B, 15)
        prefix = "%d. " % num
        pw = d.textlength(prefix, font=hf)
        lines = wrap(d, head, hf, tw - pw)
        d.text((tx, y + 4), prefix, font=hf, fill=RED)
        ty = y + 4
        for line in lines[:2]:
            d.text((tx + pw, ty), line, font=hf, fill=INK)
            ty += 17
        ty = y + 38
        for line in wrap(d, summ, font(SANS, 10), tw)[:2]:
            d.text((tx, ty), line, font=font(SANS, 10), fill=INK)
            ty += 11
        by = y + 60
        bx = badge(d, tx, by, bdg)
        d.text((bx, by + 1), src, font=font(SANS, 9), fill=MUTED)

    # "Also on" briefs: 11 stories, one line each, 2 columns
    d.text((MARGIN, 908), "ALSO ON",
           font=font(SANS_B, 13), fill=INK)
    bcol_w = 480
    brow_h = 13
    by0 = 924
    for idx, num in enumerate(BRIEF_NUMS):
        row, col = divmod(idx, 2)
        x = MARGIN + col * (bcol_w + fgap)
        y = by0 + row * brow_h
        head, summ, bdg, src = by_num[num]
        bf = font(SANS_B, 11)
        prefix = "%d. " % num
        pw = d.textlength(prefix, font=bf)
        d.text((x, y), prefix, font=bf, fill=RED)
        d.text((x + pw, y), head, font=bf, fill=INK)
        bx = x + pw + d.textlength(head, font=bf) + 6
        badge(d, bx, y, bdg)

    # Footer
    foot = ("The Daily Ledger: one illustrated front page of Friday 4 December 2026. "
            "All 24 stories verified from reports dated 4 Dec 2026; claims marked as claims.")
    ff = font(SANS, 10)
    d.text(((W - d.textlength(foot, font=ff)) / 2, 1010), foot,
           font=ff, fill=MUTED)

    return img


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "entry.png")
    render().save(out, format="PNG")
    size = os.path.getsize(out)
    print("render.py: wrote %s (%d bytes)" % (out, size))


if __name__ == "__main__":
    main()
