#!/usr/bin/env python3
"""Render entry.png for make.fun bounty news-image-20261127 v2.

FINAL LOCK v2.4 — "Editorial World Atlas", 20 verified stories, 7 regions.
Fresh code written for this entry only. Deterministic, offline, no network.
Pipeline: draw at 2048x2048 (supersampled 2x), LANCZOS downsample to
1024x1024, optimised PNG, hard cap 1,048,576 bytes.
Run: python3 render.py  ->  writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

S = 2  # supersample factor

# ---------------------------------------------------------------- palette
CANVAS = (0xF7, 0xF3, 0xEA)
CARD = (0xFF, 0xFF, 0xFF)
BORDER = (0xD5, 0xCE, 0xC0)
INK = (0x12, 0x1C, 0x26)
FACT_INK = (0x2C, 0x3A, 0x47)
MAP_SEA = (0xDC, 0xE9, 0xF0)
MAP_LAND = (0xED, 0xE6, 0xD6)
COAST = (0x9B, 0xA8, 0xB4)
WIRE_RULE = (0xDD, 0xD6, 0xC8)
CREAM = (0xF7, 0xF3, 0xEA)
GOLD = (0xE8, 0xC5, 0x74)
GREEN = (0x1B, 0x7A, 0x52)
GOLD_DARK = (0xC9, 0xA2, 0x27)
RED = (0xB3, 0x26, 0x2E)
BLUE = (0x1E, 0x4D, 0x8C)
TEAL = (0x0E, 0x6E, 0x78)
PURPLE = (0x6A, 0x3D, 0x9A)
AMBER = (0xB3, 0x6B, 0x00)
WHITE = (0xFF, 0xFF, 0xFF)

REGION_COLORS = {
    "ME": RED, "EU": BLUE, "AF": GREEN, "OC": TEAL,
    "GL": PURPLE, "EC": AMBER,
}

# ---------------------------------------------------------------- fonts
FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
FM = "/usr/share/fonts/truetype/noto/NotoSans-Medium.ttf"
FB = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
_font_cache = {}


def font(path, size):
    key = (path, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(path, int(round(size * S)))
    return _font_cache[key]


def XB(size):
    return font(FD, size)


def BD(size):
    return font(FB, size)


def MD(size):
    return font(FM, size)


def RG(size):
    return font(FR, size)


def SB(size):
    return font(FS, size)


# ---------------------------------------------------------------- data
# (pin, region, strip label, headline, fact, pin x, pin y)
STORIES = [
    (1, "ME", "MIDDLE EAST \u00b7 GULF",
     "US Disables Iran Blockade Ship",
     "CENTCOM (Nov 27): Pacific Archer hit off Iran; 6th disabled since July.",
     304, 588),
    (2, "EU", "EUROPE \u00b7 EU SUMMIT",
     "EU Delays \u20ac45B Ukraine Loan",
     "24 states back 2027 loan; 3 hold out at Brussels summit (Costa, Nov 27).",
     235, 560),
    (3, "AF", "AFRICA \u00b7 HEALTH",
     "Uganda Starts mRNA Ebola Trial",
     "Africa's 1st Bundibugyo mRNA trial targets 224 incl. kids 1+ (UVRI).",
     261, 617),
    (4, "OC", "OCEANIA \u00b7 NEW ZEALAND",
     "NZ Count: Hung Parliament",
     "Final tally: Coalition 65/130 (needs 66); Opportunity (7) is kingmaker.",
     430, 664),
    (5, "GL", "GLOBAL \u00b7 WHO HEALTH",
     "US, Mexico, Bolivia Lose Status",
     "WHO: 2025 measles deaths hit low 72,000, yet 59 nations saw outbreaks.",
     108, 598),
    (6, "GL", "AFRICA & MIDEAST \u00b7 UN",
     "UN Lists 16 Hunger Hotspots",
     "FAO/WFP: 5 highest concern\u2014Sudan, S. Sudan, Somalia, N. Nigeria & Yemen.",
     255, 599),
    (7, "EC", "N. AMERICA \u00b7 WALL ST",
     "Wall St Rally: S&P 7,297.49 (+1.60%)",
     "Dow 50,774.94 (+1.18%); Nasdaq 24,129.50 (+2.31%).",
     146, 570),
    (8, "EC", "EAST ASIA \u00b7 MARKETS",
     "Asia Rally: KOSPI 4,915.68 (+4.34%)",
     "Nikkei 58,711.11, HSI 22,694.77 +2.11%; SSE +3.73%.",
     395, 580),
    (9, "EC", "GLOBAL \u00b7 ENERGY",
     "Crude Oil Settles Lower (27 Nov)",
     "ICE Brent $95.44/bbl (-1.17%); WTI $83.08 (-0.72%).",
     217, 558),
    (10, "EC", "N. AMERICA \u00b7 RETAIL",
     "US Black Friday Online (Partial)",
     "Adobe: $9.7B to 6:30p ET (+12.8%); final pending.",
     112, 573),
    (11, "ME", "Middle East (Gaza)",
     "GAZA: Strike Kills 2 MSF Watchmen",
     "Fri clinic strike lifts MSF Gaza staff toll to 17.",
     267, 579),
    (12, "EU", "Europe (Russia)",
     "RUSSIA: Nuclear Sub Perm Delivered",
     "Putin attends handover; Yasen-M sub carries Zircon.",
     275, 547),
    (13, "EU", "Europe (France)",
     "FRANCE: S&P Cuts Outlook to Negative",
     "INSEE: Q3 GDP revised -0.2%; Nov CPI eases to 2.9%.",
     225, 576),
    (14, "AF", "Africa (Kenya)",
     "KENYA: Cult Guilty of 123 Deaths",
     "Paul Mackenzie & 29 guilty of manslaughter in Mombasa.",
     281, 625),
    (15, "EC", "East Asia (China)",
     "CHINA: Oct Profits Jump 20.1% YoY",
     "NBS: 5-mo high; State Council vows to steady stocks.",
     362, 574),
    (16, "GL", "Space/Science (USA)",
     "SPACE: NASA Clears NG-25 Launch",
     "Cygnus XL (~11,000 lb) set for Sun Nov 29 ISS liftoff.",
     134, 589),
    (17, "OC", "Oceania (Australia)",
     "AUSTRALIA: Passes 20% LNG Gas Law",
     "Reserves up to 20% of annual LNG exports from 2028.",
     405, 657),
    (18, "EC", "N. America (Canada)",
     "CANADA: Top Court Upholds Bill 21",
     "Top court keeps Quebec public religious-symbol ban.",
     132, 553),
    (19, "EC", "Latin America (Brazil)",
     "BRAZIL: Real Rallies on Trabuco",
     "Real hits 5.50 peak (5.56 close) on Lula FinMin pick.",
     171, 636),
    (20, "ME", "Middle East/Sports",
     "F1 QATAR: Antonelli Sweeps Friday",
     "Mercedes rookie tops FP1 (1:23.217) & FP2 (1:23.077).",
     285, 594),
]

# char limits from the spec (verified with Python len())
LIMITS = {"hero_h": 35, "hero_f": 74, "board_h": 37,
          "board_f": 54, "wire_h": 36, "wire_f": 54}

# hero card origins (x, y) for pins 1..6
HERO_XY = [(22, 82), (353, 82), (684, 82), (22, 296), (353, 296), (684, 296)]
HERO_W, HERO_H = 318, 204

# board rows for pins 7..10 live inside the markets board
BOARD_BARS = [("KOSPI", 4.34), ("SSE", 3.73), ("NDX", 2.31),
              ("NKY", 2.11), ("S&P", 1.60)]

# wire rows: left column pins 11..15, right column pins 16..20
WIRE_LEFT = [11, 12, 13, 14, 15]
WIRE_RIGHT = [16, 17, 18, 19, 20]
WIRE_ROWS_Y = [720, 777, 834, 891, 948]

# ---------------------------------------------------------------- helpers
def tw(draw, text, fnt):
    """Text width in 1x pixels."""
    return draw.textlength(text, font=fnt) / S


def fit_font(draw, text, path, size, max_w, min_size=8.0):
    """Largest font size <= size whose text fits max_w (1x px)."""
    sz = size
    while sz > min_size and tw(draw, text, font(path, sz)) > max_w:
        sz -= 0.5
    return font(path, sz), sz


def wrap(draw, text, fnt, max_w, max_lines):
    """Greedy word wrap to at most max_lines lines of width <= max_w."""
    words = text.split(" ")
    lines = []
    cur = ""
    for w in words:
        trial = (cur + " " + w).strip()
        if tw(draw, trial, fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines[:max_lines]


def fit_block(draw, text, path, size, max_w, max_lines, min_size=8.0):
    """Shrink font until the wrapped text fits max_lines lines."""
    sz = size
    while sz > min_size:
        fnt = font(path, sz)
        lines = wrap(draw, text, fnt, max_w, max_lines)
        if len(lines) <= max_lines and all(
                tw(draw, ln, fnt) <= max_w for ln in lines):
            return fnt, sz, lines
        sz -= 0.5
    fnt = font(path, min_size)
    return fnt, min_size, wrap(draw, text, fnt, max_w, max_lines)


def rrect(draw, box, radius, fill=None, outline=None, width=1):
    x0, y0, x1, y1 = [v * S for v in box]
    draw.rounded_rectangle([x0, y0, x1, y1], radius=radius * S,
                           fill=fill, outline=outline, width=int(width * S))


def rect(draw, box, fill=None, outline=None, width=1):
    x0, y0, x1, y1 = [v * S for v in box]
    draw.rectangle([x0, y0, x1, y1], fill=fill, outline=outline,
                   width=int(width * S))


def line(draw, pts, fill, width=1):
    draw.line([(x * S, y * S) for x, y in pts], fill=fill,
              width=int(width * S))


def ellipse(draw, box, fill=None, outline=None, width=1):
    x0, y0, x1, y1 = [v * S for v in box]
    draw.ellipse([x0, y0, x1, y1], fill=fill, outline=outline,
                 width=int(width * S))


def poly(draw, pts, fill=None, outline=None):
    draw.polygon([(x * S, y * S) for x, y in pts], fill=fill, outline=outline)


def text(draw, xy, s, fnt, fill):
    draw.text((xy[0] * S, xy[1] * S), s, font=fnt, fill=fill)


def text_c(draw, cx, y, s, fnt, fill):
    w = tw(draw, s, fnt)
    text(draw, (cx - w / 2, y), s, fnt, fill)


def badge(draw, x, y, w, h, s, fnt, bg, fg):
    """Small pill badge with centred text (1x coords)."""
    rrect(draw, (x, y, x + w, y + h), h / 2, fill=bg)
    text_c(draw, x + w / 2, y + (h - fnt.size / S) / 2 - 1.5, s, fnt, fg)


def pin(draw, cx, cy, n, color, d=15):
    """Numbered map pin: filled circle, white ring, bold number."""
    ellipse(draw, (cx - d / 2, cy - d / 2, cx + d / 2, cy + d / 2),
            fill=color, outline=WHITE, width=1.5)
    fnt = XB(10)
    text_c(draw, cx, cy - 5.5, str(n), fnt, WHITE)


# ---------------------------------------------------------------- world map
# Simplified continent outlines in (lon, lat); equirectangular projection.
MAP_X, MAP_Y, MAP_W, MAP_H = 26, 535, 416, 144


def proj(lon, lat):
    x = MAP_X + (lon + 170.0) / 350.0 * MAP_W
    y = MAP_Y + (75.0 - lat) / 130.0 * MAP_H
    return (x, y)


CONTINENTS = [
    # North America
    [(-168, 66), (-165, 60), (-158, 58), (-152, 60), (-140, 60), (-135, 58),
     (-130, 54), (-125, 49), (-124, 42), (-120, 34), (-114, 29), (-110, 24),
     (-105, 20), (-97, 16), (-94, 17), (-90, 14), (-86, 12), (-83, 9),
     (-80, 8), (-77, 7), (-79, 9), (-81, 13), (-84, 16), (-87, 21),
     (-90, 21), (-91, 19), (-96, 19), (-97, 26), (-93, 30), (-89, 30),
     (-84, 30), (-81, 25), (-80, 32), (-76, 35), (-74, 40), (-70, 42),
     (-68, 45), (-65, 44), (-60, 46), (-55, 47), (-59, 50), (-64, 58),
     (-68, 58), (-72, 62), (-78, 62), (-85, 66), (-92, 66), (-95, 69),
     (-110, 68), (-125, 70), (-140, 70), (-155, 71), (-165, 68), (-168, 66)],
    # Greenland
    [(-58, 64), (-52, 60), (-43, 60), (-40, 64), (-32, 68), (-22, 70),
     (-20, 74), (-25, 76), (-35, 77), (-50, 76), (-58, 74), (-60, 70),
     (-58, 64)],
    # South America
    [(-77, 7), (-75, 10), (-72, 12), (-64, 10), (-60, 8), (-52, 5),
     (-50, 0), (-44, -3), (-35, -8), (-39, -13), (-41, -22), (-48, -27),
     (-57, -38), (-62, -41), (-66, -47), (-68, -52), (-70, -54), (-73, -50),
     (-73, -44), (-73, -37), (-71, -30), (-70, -20), (-70, -18), (-75, -15),
     (-77, -12), (-80, -6), (-81, -1), (-80, 1), (-77, 7)],
    # Africa
    [(-17, 15), (-16, 20), (-15, 25), (-10, 30), (-5, 35), (0, 36),
     (10, 37), (11, 34), (20, 32), (30, 31), (32, 31), (34, 28), (35, 23),
     (37, 18), (40, 15), (43, 12), (48, 11), (51, 10), (46, 5), (41, 0),
     (40, -5), (36, -12), (33, -18), (32, -26), (28, -33), (20, -35),
     (17, -32), (15, -27), (12, -18), (13, -10), (12, -5), (9, 4), (6, 4),
     (-2, 5), (-8, 5), (-13, 8), (-17, 12), (-17, 15)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 48), (-4, 49), (0, 50), (3, 53), (8, 57),
     (10, 59), (5, 60), (5, 62), (12, 65), (18, 69), (25, 71), (32, 70),
     (40, 68), (45, 68), (55, 69), (65, 69), (75, 72), (85, 74), (95, 76),
     (105, 77), (115, 73), (125, 72), (135, 71), (145, 72), (155, 70),
     (162, 66), (170, 66), (178, 65), (178, 62), (170, 60), (162, 60),
     (158, 56), (156, 51), (150, 59), (142, 54), (140, 50), (135, 43),
     (130, 42), (127, 40), (122, 38), (120, 32), (118, 25), (110, 20),
     (108, 18), (105, 10), (103, 8), (100, 7), (98, 10), (94, 16),
     (92, 21), (89, 22), (86, 20), (82, 17), (80, 13), (77, 8), (75, 12),
     (72, 20), (68, 23), (66, 25), (62, 25), (58, 26), (56, 27), (52, 26),
     (50, 29), (48, 30), (52, 33), (56, 26), (54, 24), (50, 26), (48, 29),
     (44, 29), (42, 27), (39, 24), (38, 21), (35, 29), (34, 31), (33, 31),
     (30, 36), (27, 37), (23, 36), (20, 39), (18, 40), (15, 44), (12, 44),
     (8, 44), (3, 43), (0, 40), (-2, 37), (-6, 36), (-9, 36), (-10, 36)],
    # Australia
    [(114, -22), (114, -30), (115, -35), (118, -35), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -23), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20), (114, -22)],
    # United Kingdom
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
     (-2, 50), (-5, 50)],
    # Japan
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37), (140, 39),
     (141, 41), (142, 43), (144, 44), (141, 45), (140, 42), (139, 38),
     (137, 36), (134, 34), (131, 32), (130, 31)],
    # Indonesia
    [(95, 5), (98, 3), (100, 0), (103, -2), (106, -6), (110, -7),
     (114, -8), (118, -9), (120, -10), (119, -8), (116, -6), (112, -5),
     (108, -3), (104, 0), (100, 2), (95, 5)],
    # Borneo
    [(109, 1), (111, 3), (114, 4), (117, 2), (117, -2), (115, -4),
     (111, -3), (109, 1)],
    # New Guinea
    [(131, -1), (136, -2), (141, -3), (146, -6), (147, -9), (143, -8),
     (138, -8), (133, -4), (131, -1)],
    # New Zealand
    [(167, -45), (170, -42), (173, -40), (175, -38), (177, -37),
     (175, -40), (172, -42), (169, -44), (167, -45)],
    # Madagascar
    [(44, -16), (47, -15), (50, -16), (49, -20), (47, -24), (44, -25),
     (43, -21), (44, -16)],
    # Iceland
    [(-22, 64), (-18, 63), (-14, 64), (-16, 66), (-20, 66), (-22, 64)],
    # Caribbean
    [(-84, 22), (-80, 23), (-76, 21), (-74, 20), (-70, 19), (-68, 18),
     (-66, 18), (-64, 18), (-61, 17), (-62, 16), (-61, 14), (-65, 13),
     (-70, 12), (-75, 11), (-79, 9), (-82, 10), (-84, 12), (-85, 15),
     (-86, 16), (-84, 20), (-84, 22)],
]

# ---------------------------------------------------------------- masthead
def draw_masthead(draw):
    rect(draw, (22, 12, 1002, 16), fill=RED)          # top bar h=4
    rect(draw, (22, 72, 1002, 74), fill=INK)          # bottom bar h=2
    text(draw, (22, 18), "THE WORLD IN ONE DAY", XB(15), INK)
    text(draw, (22, 33), "FRIDAY, 27 NOVEMBER 2026", SB(38), INK)
    # right pill
    rrect(draw, (706, 21, 1002, 65), 6, fill=RED)
    text_c(draw, 854, 25, "20 VERIFIED STORIES \u00b7 7 REGIONS",
           XB(13.5), CREAM)
    text_c(draw, 854, 43, "FULL DAY EDITION \u00b7 FINAL CLOSES",
           MD(11.5), GOLD)


# ---------------------------------------------------------------- hero scenes
def tint(color, frac):
    return tuple(int(c + (255 - c) * frac) for c in color)


def scene_1(draw, x, y, w, h, color):
    """Cargo ship Pacific Archer, stern strike + patrol plane."""
    rect(draw, (x, y, x + w, y + h), fill=tint(color, 0.88))
    sea_y = y + h - 26
    rect(draw, (x, sea_y, x + w, y + h), fill=(0x9F, 0xC3, 0xD8))
    for i in range(5):
        wx = x + 8 + i * 60
        wy = sea_y + 6 + (i % 2) * 5
        line(draw, [(wx, wy), (wx + 30, wy)], (0xFF, 0xFF, 0xFF), 2)
    # hull
    poly(draw, [(x + 40, sea_y - 6), (x + 250, sea_y - 6), (x + 262, sea_y + 12),
                (x + 52, sea_y + 12)], fill=INK)
    # containers
    cx = x + 62
    for i, c in enumerate([(0xB3, 0x26, 0x2E), (0x1E, 0x4D, 0x8C),
                           (0xB3, 0x6B, 0x00), (0x1B, 0x7A, 0x52)]):
        rect(draw, (cx + i * 46, sea_y - 26, cx + i * 46 + 42, sea_y - 6),
             fill=c)
    # bridge
    rect(draw, (x + 248, sea_y - 34, x + 262, sea_y - 6), fill=WHITE,
         outline=INK, width=1)
    # stern strike burst + smoke
    for r, c in [(16, (0xE8, 0x6A, 0x1B)), (11, (0xF2, 0xA5, 0x1B)),
                 (6, (0xFF, 0xD7, 0x5E))]:
        ellipse(draw, (x + 44 - r, sea_y - 14 - r, x + 44 + r, sea_y - 14 + r),
                fill=c)
    ellipse(draw, (x + 30, sea_y - 40, x + 52, sea_y - 22),
            fill=(0x8A, 0x94, 0x9C))
    ellipse(draw, (x + 40, sea_y - 48, x + 58, sea_y - 32),
            fill=(0xA8, 0xB0, 0xB8))
    # patrol plane
    poly(draw, [(x + 236, y + 12), (x + 272, y + 18), (x + 236, y + 22),
                (x + 244, y + 17)], fill=INK)
    line(draw, [(x + 244, y + 12), (x + 250, y + 22)], INK, 2)
    badge(draw, x + 8, y + 6, 118, 17, "6TH SINCE JULY", XB(10.5), RED, WHITE)


def scene_2(draw, x, y, w, h, color):
    """EU stars + EUR45B document + Ukraine ribbon."""
    rect(draw, (x, y, x + w, y + h), fill=tint(color, 0.88))
    # blue panel with 12 stars
    rrect(draw, (x + 10, y + 8, x + 118, y + h - 8), 6, fill=BLUE)
    import math
    cx, cy, r = x + 64, y + 42, 26
    for i in range(12):
        a = -math.pi / 2 + i * math.pi / 6
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        poly(draw, [(sx, sy - 4), (sx + 1.2, sy - 1.2), (sx + 4, sy),
                    (sx + 1.2, sy + 1.2), (sx, sy + 4), (sx - 1.2, sy + 1.2),
                    (sx - 4, sy), (sx - 1.2, sy - 1.2)], fill=GOLD)
    # document
    rrect(draw, (x + 132, y + 12, x + 238, y + h - 12), 4, fill=WHITE,
          outline=BORDER, width=1)
    line(draw, [(x + 142, y + 24), (x + 228, y + 24)], BORDER, 1)
    line(draw, [(x + 142, y + 32), (x + 228, y + 32)], BORDER, 1)
    text(draw, (x + 142, y + 40), "\u20ac45B", XB(20), INK)
    text(draw, (x + 142, y + 62), "UKRAINE LOAN", XB(10), FACT_INK)
    # Ukraine ribbon
    poly(draw, [(x + 248, y + 14), (x + 296, y + 14), (x + 288, y + 30),
                (x + 256, y + 30)], fill=(0x2B, 0x6C, 0xB3))
    poly(draw, [(x + 248, y + 30), (x + 288, y + 30), (x + 280, y + 46),
                (x + 256, y + 46)], fill=(0xF2, 0xC2, 0x1B))
    poly(draw, [(x + 248, y + 46), (x + 280, y + 46), (x + 272, y + 62),
                (x + 256, y + 62)], fill=(0x2B, 0x6C, 0xB3))
    badge(draw, x + 150, y + 6, 140, 17, "24 YES \u00b7 3 HOLD", XB(10.5),
          BLUE, WHITE)


def scene_3(draw, x, y, w, h, color):
    """Syringe + mRNA strand + East Africa silhouette."""
    rect(draw, (x, y, x + w, y + h), fill=tint(color, 0.88))
    # East Africa silhouette
    poly(draw, [(x + 250, y + 14), (x + 268, y + 10), (x + 282, y + 18),
                (x + 278, y + 34), (x + 286, y + 44), (x + 276, y + 58),
                (x + 262, y + 62), (x + 252, y + 48), (x + 244, y + 30),
                (x + 250, y + 14)], fill=tint(color, 0.45))
    ellipse(draw, (x + 258, y + 28, x + 264, y + 34), fill=RED)
    # mRNA strand (wavy line with dots)
    pts = []
    import math
    for i in range(25):
        px = x + 20 + i * 7
        py = y + 62 + 8 * math.sin(i * 0.7)
        pts.append((px, py))
    line(draw, pts, color, 2)
    for i in range(0, 25, 3):
        ellipse(draw, (pts[i][0] - 2, pts[i][1] - 2, pts[i][0] + 2,
                       pts[i][1] + 2), fill=color)
    # syringe (diagonal)
    poly(draw, [(x + 96, y + 20), (x + 190, y + 58), (x + 182, y + 70),
                (x + 88, y + 32)], fill=WHITE, outline=INK)
    line(draw, [(x + 190, y + 58), (x + 214, y + 68)], INK, 2)
    line(draw, [(x + 88, y + 32), (x + 76, y + 26)], INK, 2)
    line(draw, [(x + 72, y + 20), (x + 84, y + 34)], INK, 2)
    rect(draw, (x + 128, y + 30, x + 136, y + 52), fill=RED)
    badge(draw, x + 8, y + 6, 92, 17, "224 TRIAL", XB(10.5), GREEN, WHITE)


def scene_4(draw, x, y, w, h, color):
    """Hemicycle: 130 seats (65 right, 58 left, 7 gold) + 65/130."""
    rect(draw, (x, y, x + w, y + h), fill=tint(color, 0.88))
    import math
    cx, cy = x + 88, y + 78
    rows = [(18, 26), (22, 38), (26, 50), (30, 62), (34, 74)]
    idx = 0
    for count, r in rows:
        for i in range(count):
            a = (i + 0.5) / count * math.pi
            sx = cx + r * 1.15 * math.cos(a)
            sy = cy - r * 0.95 * math.sin(a)
            if idx < 65:
                c = BLUE
            elif idx < 72:
                c = GOLD_DARK
            else:
                c = (0x5A, 0x6B, 0x7D)
            ellipse(draw, (sx - 3, sy - 3, sx + 3, sy + 3), fill=c)
            idx += 1
    # podium
    rect(draw, (x + 68, y + 66, x + 108, y + 76), fill=INK)
    fnt, _ = fit_font(draw, "65 / 130", FD, 24, 104)
    text(draw, (x + 196, y + 12), "65 / 130", fnt, INK)
    text(draw, (x + 196, y + 42), "HUNG PARLIAMENT", XB(10.5), FACT_INK)
    badge(draw, x + 196, y + 58, 104, 17, "1 SHORT \u00b7 +7 OPP", XB(10),
          TEAL, WHITE)


def scene_5(draw, x, y, w, h, color):
    """Americas silhouette + vaccine shield + 72,000."""
    rect(draw, (x, y, x + w, y + h), fill=tint(color, 0.88))
    # Americas silhouette (two blobs)
    poly(draw, [(x + 16, y + 12), (x + 52, y + 10), (x + 58, y + 26),
                (x + 48, y + 44), (x + 34, y + 50), (x + 22, y + 34),
                (x + 14, y + 22)], fill=tint(color, 0.45))
    poly(draw, [(x + 30, y + 52), (x + 52, y + 54), (x + 56, y + 68),
                (x + 40, y + 76), (x + 26, y + 66), (x + 28, y + 58)],
           fill=tint(color, 0.45))
    # red markers: US, Mexico, Bolivia
    for mx, my in [(38, 26), (34, 44), (40, 62)]:
        ellipse(draw, (x + mx - 4, y + my - 4, x + mx + 4, y + my + 4),
                fill=RED, outline=WHITE, width=1)
    # shield with check
    poly(draw, [(x + 92, y + 14), (x + 122, y + 14), (x + 122, y + 38),
                (x + 107, y + 54), (x + 92, y + 38)], fill=WHITE,
         outline=GREEN)
    line(draw, [(x + 98, y + 30), (x + 104, y + 38), (x + 118, y + 20)],
         GREEN, 3)
    text(draw, (x + 140, y + 12), "72,000", XB(24), INK)
    text(draw, (x + 140, y + 42), "MEASLES DEATHS 2025", XB(10.5), FACT_INK)
    badge(draw, x + 140, y + 58, 158, 17, "2025 LOW \u00b7 59 OUTBREAKS",
          XB(10), PURPLE, WHITE)


def scene_6(draw, x, y, w, h, color):
    """Cracked wheat + Horn of Africa & Yemen, 5 red dots."""
    rect(draw, (x, y, x + w, y + h), fill=tint(color, 0.88))
    # wheat stalk
    line(draw, [(x + 40, y + 74), (x + 40, y + 22)], (0x8A, 0x6D, 0x2B), 2)
    for i in range(5):
        yy = y + 26 + i * 10
        poly(draw, [(x + 40, yy), (x + 28, yy + 4), (x + 40, yy + 8)],
             fill=(0xC9, 0xA2, 0x27))
        poly(draw, [(x + 40, yy), (x + 52, yy + 4), (x + 40, yy + 8)],
             fill=(0xC9, 0xA2, 0x27))
    # crack through the stalk
    line(draw, [(x + 40, y + 48), (x + 48, y + 54), (x + 36, y + 60)],
         RED, 2)
    # Horn of Africa + Yemen mini-map
    poly(draw, [(x + 96, y + 14), (x + 128, y + 10), (x + 150, y + 20),
                (x + 146, y + 40), (x + 156, y + 52), (x + 140, y + 64),
                (x + 118, y + 66), (x + 100, y + 48), (x + 92, y + 30)],
           fill=tint(color, 0.45))
    for dx, dy in [(118, 24), (132, 30), (142, 44), (128, 54), (108, 40)]:
        ellipse(draw, (x + dx - 4, y + dy - 4, x + dx + 4, y + dy + 4),
                fill=RED, outline=WHITE, width=1)
    fnt, _ = fit_font(draw, "16 HOTSPOTS", FD, 24, 124)
    text(draw, (x + 176, y + 12), "16 HOTSPOTS", fnt, INK)
    text(draw, (x + 176, y + 42), "HUNGER CRISIS", XB(10.5), FACT_INK)
    badge(draw, x + 176, y + 58, 126, 17, "5 HIGHEST CONCERN", XB(10),
          GREEN, WHITE)


SCENES = {1: scene_1, 2: scene_2, 3: scene_3,
          4: scene_4, 5: scene_5, 6: scene_6}


def draw_hero(draw, st):
    pin_n, region, label, headline, fact, _, _ = st
    color = REGION_COLORS[region]
    x, y = HERO_XY[pin_n - 1]
    rrect(draw, (x, y, x + HERO_W, y + HERO_H), 6, fill=CARD,
          outline=BORDER, width=1)
    # strip
    rect(draw, (x + 1, y + 1, x + HERO_W - 1, y + 23), fill=color)
    text(draw, (x + 10, y + 5), label, XB(11.5), WHITE)
    ellipse(draw, (x + HERO_W - 28, y + 4, x + HERO_W - 8, y + 20),
            fill=WHITE)
    fnt = XB(11)
    text_c(draw, x + HERO_W - 18, y + 4.5, str(pin_n), fnt, color)
    # scene
    SCENES[pin_n](draw, x + 6, y + 26, 306, 84, color)
    # headline (up to 2 lines, 20px)
    fnt, _, lines = fit_block(draw, headline, FD, 20, 294, 2)
    for i, ln in enumerate(lines):
        text(draw, (x + 12, y + 113 + i * 22), ln, fnt, INK)
    # fact (up to 2 lines, 15.5px)
    fnt, _, lines = fit_block(draw, fact, FM, 15.5, 294, 2)
    for i, ln in enumerate(lines):
        text(draw, (x + 12, y + 158 + i * 19), ln, fnt, FACT_INK)

# ---------------------------------------------------------------- map + board
def draw_map(draw):
    x0, y0, w, h = 22, 510, 424, 172
    rrect(draw, (x0, y0, x0 + w, y0 + h), 6, fill=CARD, outline=BORDER,
          width=1)
    rect(draw, (x0 + 1, y0 + 1, x0 + w - 1, y0 + 23), fill=INK)
    text(draw, (x0 + 10, y0 + 5), "GLOBAL COVERAGE MAP \u00b7 7 REGIONS "
         "\u00b7 PINS 1\u201320", XB(12), WHITE)
    # sea
    rect(draw, (x0 + 4, y0 + 27, x0 + w - 4, y0 + h - 4), fill=MAP_SEA)
    # land
    for cont in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in cont]
        poly(draw, pts, fill=MAP_LAND, outline=COAST)
    # graticule (light)
    for lon in range(-150, 181, 30):
        px, _ = proj(lon, 75)
        line(draw, [(px, y0 + 27), (px, y0 + h - 4)],
             (0xC8, 0xD6, 0xDE), 1)
    for lat in [60, 30, 0, -30]:
        _, py = proj(-170, lat)
        line(draw, [(x0 + 4, py), (x0 + w - 4, py)], (0xC8, 0xD6, 0xDE), 1)
    # pins 1..20
    for st in STORIES:
        pin_n, region, _, _, _, px, py = st
        pin(draw, px, py, pin_n, REGION_COLORS[region])


def draw_board(draw):
    x0, y0, w, h = 458, 510, 544, 172
    rrect(draw, (x0, y0, x0 + w, y0 + h), 6, fill=CARD, outline=BORDER,
          width=1)
    rect(draw, (x0 + 1, y0 + 1, x0 + w - 1, y0 + 23), fill=AMBER)
    text(draw, (x0 + 10, y0 + 5),
         "FINAL MARKETS, ENERGY & RETAIL CLOSE \u00b7 27 NOV", XB(12), WHITE)
    # --- left: rally bar chart, horizontal bars (464,536,110,140)
    bx, by = 464, 536
    rect(draw, (bx, by, bx + 110, by + 140), fill=(0xF2, 0xEF, 0xE6))
    text(draw, (bx + 6, by + 4), "RALLY %", XB(9), FACT_INK)
    maxv = 4.34
    for i, (name, val) in enumerate(BOARD_BARS):
        ry = by + 20 + i * 19
        text(draw, (bx + 5, ry), name, XB(8), INK)
        bw = int(44 * val / maxv)
        rect(draw, (bx + 31, ry + 1, bx + 31 + bw, ry + 11), fill=GREEN)
        text(draw, (bx + 31 + bw + 3, ry), "+%.2f%%" % val, XB(8), GREEN)
    # oil barrel icon + price
    rect(draw, (bx + 14, by + 120, bx + 34, by + 134), fill=INK)
    ellipse(draw, (bx + 14, by + 118, bx + 34, by + 124), fill=INK)
    text(draw, (bx + 40, by + 120), "BRENT $95.44", XB(9.5), INK)
    # --- right: pins 7..10, 4 rows x 36px
    for i, pin_n in enumerate([7, 8, 9, 10]):
        st = STORIES[pin_n - 1]
        _, region, _, headline, fact, _, _ = st
        color = REGION_COLORS[region]
        ry = 534 + i * 36
        ellipse(draw, (580, ry + 2, 600, ry + 22), fill=color)
        fnt = XB(11)
        text_c(draw, 590, ry + 5.5, str(pin_n), fnt, WHITE)
        fnt, _ = fit_font(draw, headline, FD, 15, 384)
        text(draw, (606, ry + 1), headline, fnt, INK)
        fnt, _ = fit_font(draw, fact, FM, 14, 384)
        text(draw, (606, ry + 19), fact, fnt, FACT_INK)

# ---------------------------------------------------------------- wire
def draw_wire(draw):
    # header
    rect(draw, (22, 692, 1002, 714), fill=INK)
    text_c(draw, 512, 696,
           "AROUND THE WORLD \u00b7 10 MORE VERIFIED STORIES OF "
           "27 NOVEMBER 2026 (MATCHING MAP PINS 11\u201320)", XB(12.5), WHITE)
    # vertical divider between columns
    line(draw, [(511, 720), (511, 1005)], BORDER, 1)
    for col_x, pins in [(22, WIRE_LEFT), (520, WIRE_RIGHT)]:
        for i, pin_n in enumerate(pins):
            st = STORIES[pin_n - 1]
            _, region, _, headline, fact, _, _ = st
            color = REGION_COLORS[region]
            ry = WIRE_ROWS_Y[i]
            # pin badge 26x26
            ellipse(draw, (col_x + 4, ry + 15, col_x + 30, ry + 41),
                    fill=color)
            fnt = XB(12.5)
            text_c(draw, col_x + 17, ry + 20, str(pin_n), fnt, WHITE)
            # headline 1 line, 18px
            fnt, used = fit_font(draw, headline, FD, 18, 416)
            text(draw, (col_x + 38, ry + 7), headline, fnt, INK)
            # fact 1 line, 15.5px
            fnt, used = fit_font(draw, fact, FM, 15.5, 416)
            text(draw, (col_x + 38, ry + 31), fact, fnt, FACT_INK)
            # rule under the row
            line(draw, [(col_x, ry + 56), (col_x + 482, ry + 56)],
                 WIRE_RULE, 1)


# ---------------------------------------------------------------- main
def check_limits():
    """Assert every headline/fact respects the spec char limits."""
    bad = []
    for st in STORIES:
        pin_n, _, _, headline, fact, _, _ = st
        if pin_n <= 6:
            hl, fl = LIMITS["hero_h"], LIMITS["hero_f"]
        elif pin_n <= 10:
            hl, fl = LIMITS["board_h"], LIMITS["board_f"]
        else:
            hl, fl = LIMITS["wire_h"], LIMITS["wire_f"]
        if len(headline) > hl:
            bad.append((pin_n, "headline", len(headline), hl))
        if len(fact) > fl:
            bad.append((pin_n, "fact", len(fact), fl))
    return bad


def main():
    bad = check_limits()
    assert not bad, "char limit violations: %r" % (bad,)
    img = Image.new("RGB", (1024 * S, 1024 * S), CANVAS)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    for st in STORIES[:6]:
        draw_hero(draw, st)
    draw_map(draw)
    draw_board(draw)
    draw_wire(draw)
    # downsample to 1024x1024
    out = img.resize((1024, 1024), Image.LANCZOS)
    out.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    print("wrote %s 1024x1024 %d bytes (cap 1048576)" % (OUT, size))
    assert size <= 1048576, "entry.png exceeds 1 MiB"
    return size


if __name__ == "__main__":
    main()
