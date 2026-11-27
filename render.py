#!/usr/bin/env python3
"""Render v1 of the news-image-20261127 entry (FINAL LOCK v2, Gemini cross-check).

Canvas 1024x1024, 8 slots: masthead + lead (NZ hemicycle) + 6 cards + footer.
All text verbatim from ~/workspace/bounty-new-27nov-09h/news-image-20261127-gemini-crosscheck.txt.
No facts invented, no numbers changed. Run: python3 render.py  ->  entry.png
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

# --- palette (FINAL LOCK v2) ---
PAPER = (0xF5, 0xF1, 0xE8)
INK   = (0x17, 0x21, 0x2B)
CARD  = (0xED, 0xE7, 0xDA)
SLATE = (0x5A, 0x64, 0x70)
RED   = (0x8C, 0x2F, 0x39)
TEAL  = (0x1D, 0x5D, 0x73)
OCHRE = (0x8A, 0x5A, 0x12)
RULE  = (0xC8, 0xC1, 0xB4)
WHITE = (0xFF, 0xFF, 0xFF)

FDIR = "/usr/share/fonts/truetype/liberation/"
def font(name, size):
    return ImageFont.truetype(FDIR + name, size)

SERIF_B = "LiberationSerif-Bold.ttf"
SANS_B  = "LiberationSans-Bold.ttf"
SANS_R  = "LiberationSans-Regular.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# --- text helpers: measure first, never overflow silently ---
def text_w(s, f):
    return d.textlength(s, font=f)

def wrap(s, f, max_w):
    """Greedy word wrap; returns list of lines, each <= max_w px."""
    lines, cur = [], ""
    for word in s.split(" "):
        trial = word if not cur else cur + " " + word
        if text_w(trial, f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

def wrap_balanced(s, f, max_w, max_lines=2):
    """Split into <= max_lines lines, each <= max_w px, minimising the widest
    line (dynamic programming over word breaks). Greedy wrapping wastes a
    whole word per line and can spill to 3 lines where a balanced 2-line
    split fits; this finds the split that fits instead. Raises if impossible.
    """
    words = s.split(" ")
    n = len(words)
    # width of words[i:j] joined with single spaces
    w = [[0.0] * (n + 1) for _ in range(n)]
    for i in range(n):
        tot = 0.0
        for j in range(i, n):
            tot += text_w(words[j], f) + (text_w(" ", f) if j > i else 0)
            w[i][j + 1] = tot
    INF = float("inf")
    # dp[k][j] = minimal possible max-line-width splitting words[:j] into k lines
    dp = [[INF] * (n + 1) for _ in range(max_lines + 1)]
    cut = [[-1] * (n + 1) for _ in range(max_lines + 1)]
    dp[0][0] = 0.0
    for k in range(1, max_lines + 1):
        for j in range(1, n + 1):
            for i in range(j):
                if dp[k - 1][i] == INF or w[i][j] > max_w:
                    continue
                m = max(dp[k - 1][i], w[i][j])
                if m < dp[k][j]:
                    dp[k][j] = m
                    cut[k][j] = i
    for k in range(1, max_lines + 1):
        if dp[k][n] <= max_w:
            lines, j = [], n
            for kk in range(k, 0, -1):
                i = cut[kk][j]
                lines.append(" ".join(words[i:j]))
                j = i
            return lines[::-1]
    raise AssertionError(f"OVERFLOW: cannot fit in {max_lines} lines of {max_w}px: {s!r}")

def draw_lines(lines, x, y, f, fill, line_h, max_lines=None):
    """Draw lines top-anchored at (x, y); assert they fit the line budget."""
    if max_lines is not None:
        assert len(lines) <= max_lines, f"OVERFLOW: {len(lines)} lines > {max_lines}: {lines!r}"
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += line_h
    return y

def fit_or_fail(s, f, max_w, label):
    """Assert a single-line string fits; return its width."""
    w = text_w(s, f)
    assert w <= max_w, f"OVERFLOW {label}: {w:.0f}px > {max_w}px: {s!r}"
    return w


# ================= MASTHEAD =================
# Kicker 24px ALL-CAPS, date 54px serif bold, rule below. Region y 20..140.
KICKER = "WORLD NEWS SUMMARY \u00b7 03:00 UTC EDITION"
DATE = "FRIDAY, 27 NOVEMBER 2026"
fk = font(SANS_B, 24)
fit_or_fail(KICKER, fk, 952, "kicker")
d.text((36, 24), KICKER, font=fk, fill=RED)
fd = font(SERIF_B, 54)
fit_or_fail(DATE, fd, 952, "date")
d.text((36, 56), DATE, font=fd, fill=INK)
d.line([(36, 132), (988, 132)], fill=RULE, width=2)

# ================= LEAD #1: NZ =================
# Box (36,140,952,200). Left: tag + headline + fact (x 52..640).
# Right (x 660..972): big numbers + legend + hemicycle 130 seats.
LX, LY, LW, LH = 36, 140, 952, 200
d.rectangle([LX, LY, LX + LW, LY + LH], fill=CARD)
d.rectangle([LX, LY, LX + LW, LY + 5], fill=RED)  # accent bar
LEAD_TAG = "OCEANIA \u00b7 NEW ZEALAND"
LEAD_HEAD = "NZ Final Count: Coalition 1 Seat Short of Majority"   # 50 chars
LEAD_FACT = "Nov 27 tally: Right 65/130 (needs 66), Left 58; Opportunity (7) gives right 72."  # 79 chars
assert len(LEAD_HEAD) == 50 and len(LEAD_FACT) == 79
ftag = font(SANS_B, 24)
d.text((52, LY + 12), LEAD_TAG, font=ftag, fill=RED)
fh = font(SERIF_B, 32)
head_lines = wrap_balanced(LEAD_HEAD, fh, 588)
draw_lines(head_lines, 52, LY + 44, fh, INK, 38, max_lines=2)
ff = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSans-SemiCondensed.ttf", 28)
fact_lines = wrap_balanced(LEAD_FACT, ff, 588)
draw_lines(fact_lines, 52, LY + 126, ff, INK, 32, max_lines=2)

# Right column: big numbers, legend, hemicycle.
CX, CY = 816, LY + 196          # arc baseline near bottom of lead box
fbig = font(SANS_B, 40)
fit_or_fail("65/130", fbig, 300, "65/130")
tw = text_w("65/130", fbig)
d.text((CX - tw / 2, LY + 10), "65/130", font=fbig, fill=INK)
fsub = font(SANS_B, 22)
for j, (s, col) in enumerate([("1 SHORT", RED), ("+7 OPP = 72", TEAL)]):
    fit_or_fail(s, fsub, 300, s)
    tw2 = text_w(s, fsub)
    d.text((CX - tw2 / 2, LY + 54 + j * 24), s, font=fsub, fill=col)
# legend row, 16px, centred as one group (above arc top LY+132)
fleg = font(SANS_B, 16)
items = [("RIGHT 65", TEAL), ("LEFT 58", SLATE), ("OPP 7", OCHRE)]
widths = [(text_w(t, fleg) + 16 + 14) for t, _ in items]  # chip 12 + gap 4 + text + gap 14
total = sum(widths) - 14
x = CX - total / 2
for (t, col), w in zip(items, widths):
    d.rectangle([x, LY + 106, x + 12, LY + 118], fill=col)
    d.text((x + 16, LY + 104), t, font=fleg, fill=INK)
    x += w
# Hemicycle: 130 seats in 5 arcs (34+30+26+22+18), Left 58 slate, Opp 7 ochre, Right 65 teal.
RADII = [64, 52, 40, 28, 16]
COUNTS = [34, 30, 26, 22, 18]
assert sum(COUNTS) == 130
seat_colors = [SLATE] * 58 + [OCHRE] * 7 + [TEAL] * 65
idx = 0
for r, n in zip(RADII, COUNTS):
    for i in range(n):
        ang = math.pi * (1 - (i + 0.5) / n)   # 180deg -> 0deg
        px = CX + r * math.cos(ang)
        py = CY - r * math.sin(ang)
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=seat_colors[idx])
        idx += 1
assert idx == 130

# ================= CARDS #2-#7 =================
# Each card 464x184: tag 24px (y+8), headline 32px bold <=2 lines (y+36, lh 36),
# fact 28px <=2 lines (y+112, lh 32). Accent top bar 4px; icon 56x56 top-right.
def draw_icon(kind, x, y, col):
    if kind == "gas":      # flame
        d.polygon([(x + 28, y + 4), (x + 48, y + 30), (x + 44, y + 48),
                   (x + 28, y + 54), (x + 12, y + 48), (x + 8, y + 30)], fill=col)
        d.ellipse([x + 20, y + 30, x + 36, y + 48], fill=PAPER)
    elif kind == "chart":  # bars
        for i, h in enumerate([20, 34, 48]):
            d.rectangle([x + 6 + i * 16, y + 52 - h, x + 18 + i * 16, y + 52], fill=col)
    elif kind == "ice":    # iceberg
        d.polygon([(x + 28, y + 6), (x + 50, y + 40), (x + 6, y + 40)], fill=col)
        d.rectangle([x + 4, y + 42, x + 52, y + 50], fill=col)
    elif kind == "car":    # vehicle
        d.rectangle([x + 6, y + 26, x + 50, y + 42], fill=col)
        d.rectangle([x + 14, y + 14, x + 42, y + 28], fill=col)
        d.ellipse([x + 10, y + 40, x + 22, y + 52], fill=INK)
        d.ellipse([x + 34, y + 40, x + 46, y + 52], fill=INK)
    elif kind == "drop":   # oil drop
        d.polygon([(x + 28, y + 4), (x + 48, y + 34), (x + 8, y + 34)], fill=col)
        d.ellipse([x + 8, y + 26, x + 48, y + 54], fill=col)
    elif kind == "trend":  # rising arrow
        d.line([(x + 6, y + 46), (x + 22, y + 30), (x + 34, y + 36), (x + 50, y + 10)],
               fill=col, width=5)
        d.polygon([(x + 50, y + 10), (x + 38, y + 10), (x + 50, y + 22)], fill=col)

CARDS = [
    # (x, y, tag, accent, icon, headline, fact)
    (36, 352, "OCEANIA \u00b7 AUSTRALIA", TEAL, "gas",
     "Australia Passes 20% Gas Law",
     "Nov 27 law reserves up to 20% LNG from 2028; WA exempt."),
    (524, 352, "ASIA \u00b7 JAPAN", TEAL, "chart",
     "Tokyo Core CPI Hits 2.9%",
     "16-month high on Nov 27 strengthens December BoJ hike case."),
    (36, 546, "ANTARCTICA", TEAL, "ice",
     "Aus-China Antarctic Deal",
     "Nov 27 FOI reveals 2026-27 logistics & 2029-30 ice runway."),
    (524, 546, "EUROPE \u00b7 UK", TEAL, "car",
     "UK Vehicle Output Up 4.8%",
     "Nov 27 SMMT: Oct 64,141 units, rebounding from JLR cyber hit."),
    (36, 740, "OIL \u00b7 ENERGY", OCHRE, "drop",
     "Brent Crude Nears $96/bbl",
     "~$96.19 (01:40 UTC) on Mideast supply risk; intraday only."),
    (524, 740, "ASIA \u00b7 MARKETS", OCHRE, "trend",
     "Asia Shares & KOSPI Rebound",
     "KOSPI >2% intraday (AM KST); Asia edges up, down monthly."),
]
ftag2 = font(SANS_B, 24)
fhead = font(SANS_B, 32)
ffact = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSans-SemiCondensed.ttf", 28)
for (cx, cy, tag, acc, icon, head, fact) in CARDS:
    assert len(head) <= 29, f"headline too long: {head!r}"
    assert len(fact) <= 62, f"fact too long: {fact!r}"
    d.rectangle([cx, cy, cx + 464, cy + 184], fill=CARD, outline=RULE, width=1)
    d.rectangle([cx, cy, cx + 464, cy + 4], fill=acc)  # accent bar (ochre = provisional)
    fit_or_fail(tag, ftag2, 444 - 66, tag)
    d.text((cx + 10, cy + 10), tag, font=ftag2, fill=acc)
    draw_icon(icon, cx + 464 - 10 - 56, cy + 10, acc)
    hl = wrap_balanced(head, fhead, 370)  # 370: keep line 1 clear of the 56px icon at top-right
    draw_lines(hl, cx + 10, cy + 38, fhead, INK, 36, max_lines=2)
    fl = wrap_balanced(fact, ffact, 444)
    draw_lines(fl, cx + 10, cy + 114, ffact, INK, 32, max_lines=2)

# ================= FOOTER #8 =================
# Box (36,936,952,66): single line, 28px.
FOOTER = "BLACK FRIDAY (PROV.): US & AU buyers cautious; no tally yet."  # 63 chars
assert len(FOOTER) == 60
d.line([(36, 928), (988, 928)], fill=RULE, width=2)
ffoot = font(SANS_R, 28)
fit_or_fail(FOOTER, ffoot, 952, "footer")
d.text((36, 950), FOOTER, font=ffoot, fill=SLATE)

# ================= SAVE + SELF-CHECKS =================
img.save(OUT, optimize=True)
import os
size = os.path.getsize(OUT)
print(f"saved {OUT}: {img.size[0]}x{img.size[1]}, {size} bytes")
assert img.size == (1024, 1024), "dimensions wrong"
assert size <= 1048576, f"file too big: {size} > 1048576"
print("OK: dimensions + size within bounty caps")
