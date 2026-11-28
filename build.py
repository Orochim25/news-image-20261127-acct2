#!/usr/bin/env python3
"""Draw The Friday Ledger — one-day world news image, Fri 27 Nov 2026.

Deterministic PIL drawing. No network, no clock, no randomness.
Run:  python3 build.py   -> writes entry.png (1024x1024) next to this file.
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

CREAM = (247, 241, 222)
PAPER2 = (242, 234, 208)
INK = (26, 26, 46)
NAVY = (20, 38, 77)
NAVY2 = (32, 58, 110)
BRICK = (179, 64, 42)
BRICK2 = (140, 40, 26)
GOLD = (200, 155, 60)
TEAL = (18, 110, 105)
GREY = (90, 88, 80)
LINE = (60, 58, 50)
SKY = (168, 205, 225)
SEA = (46, 98, 140)
SAND = (226, 205, 160)
GREEN = (52, 110, 62)
WHITE = (255, 255, 255)
DARKRED = (120, 20, 20)

W, H = 1024, 1024
M = 14  # page margin


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def fit(draw, text, fname, size, max_w):
    """Largest font size <= size whose text fits max_w."""
    s = size
    while s > 6:
        f = font(fname, s)
        if draw.textlength(text, font=f) <= max_w:
            return f
        s -= 1
    return font(fname, 6)


def wrap(draw, text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, f, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y


def hline(draw, x0, x1, y, fill=INK, width=1):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def tag(draw, x, y, text, fill, fg=WHITE, size=10):
    f = font("DejaVuSans-Bold.ttf", size)
    tw = draw.textlength(text, font=f)
    pad = 5
    draw.rounded_rectangle([x, y, x + tw + pad * 2, y + size + 8],
                           radius=3, fill=fill)
    draw.text((x + pad, y + 3), text, font=f, fill=fg)
    return x + tw + pad * 2


def num_badge(draw, x, y, n, d=26, fill=BRICK):
    draw.ellipse([x, y, x + d, y + d], fill=fill, outline=WHITE, width=2)
    f = font("DejaVuSans-Bold.ttf", 13 if d >= 24 else 9)
    t = str(n)
    tw = draw.textlength(t, font=f)
    draw.text((x + (d - tw) / 2, y + (d - 13) / 2 - 1), t, font=f, fill=WHITE)


# ---------------------------------------------------------------- art panels
def art(kind, w, h):
    """Flat-vector illustration on its own layer, exactly w x h."""
    img = Image.new("RGB", (w, h), SKY)
    d = ImageDraw.Draw(img)
    if kind == "tanker":
        d.rectangle([0, 0, w, h], fill=(250, 196, 90))
        d.ellipse([w - 58, 8, w - 18, 48], fill=(255, 226, 130))
        d.rectangle([0, h - 34, w, h], fill=SEA)
        d.rectangle([0, h - 40, w, h - 34], fill=(90, 150, 190))
        d.polygon([(14, h - 42), (w - 60, h - 42), (w - 70, h - 66),
                   (24, h - 66)], fill=(60, 40, 34))
        d.rectangle([w - 58, h - 88, w - 46, h - 66], fill=(60, 40, 34))
        d.rectangle([30, h - 60, 52, h - 46], fill=(255, 240, 200))
        d.rectangle([60, h - 60, 82, h - 46], fill=(255, 240, 200))
        d.polygon([(w - 74, h - 92), (w - 58, h - 118), (w - 44, h - 92)],
                  fill=(230, 90, 30))
        d.polygon([(w - 66, h - 96), (w - 56, h - 114), (w - 48, h - 96)],
                  fill=(255, 190, 60))
        for xx in (10, 90, 170, 240):
            d.line([(xx, h - 22), (xx + 26, h - 22)], fill=(200, 230, 245),
                   width=3)
    elif kind == "eu":
        d.rectangle([0, 0, w, h], fill=(24, 48, 96))
        d.rectangle([0, h - 26, w, h], fill=(200, 200, 200))
        d.rectangle([w // 2 - 66, 26, w // 2 + 66, h - 26], fill=(240, 238, 228))
        d.polygon([(w // 2 - 78, 26), (w // 2 + 78, 26), (w // 2 + 60, 10),
                   (w // 2 - 60, 10)], fill=(180, 40, 40))
        for i in range(5):
            x0 = w // 2 - 54 + i * 24
            d.rectangle([x0, 34, x0 + 12, h - 30], fill=(200, 198, 186))
        for i in range(12):
            import math
            a = math.pi * 2 * i / 12 - math.pi / 2
            cx = w // 2 + int(88 * math.cos(a))
            cy = 30 + int(16 * math.sin(a))
            d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=GOLD)
        d.line([(w // 2 - 40, h - 52), (w // 2 + 40, h - 52)], fill=BRICK, width=4)
        d.text((12, h - 24), "€45bn BLOCKED", font=font("DejaVuSans-Bold.ttf", 15),
               fill=NAVY)
    elif kind == "drones":
        d.rectangle([0, 0, w, h], fill=(36, 44, 74))
        for i in range(14):
            x = (i * 53) % w
            y = (i * 29) % 40 + 6
            d.ellipse([x, y, x + 2, y + 2], fill=WHITE)
        d.ellipse([w - 70, 10, w - 30, 50], fill=(235, 220, 180))
        for i, (dx, dy) in enumerate([(30, 30), (110, 55), (190, 28), (250, 70)]):
            d.line([(dx - 40, dy + 14), (dx, dy)], fill=(150, 150, 170), width=2)
            d.ellipse([dx - 12, dy - 5, dx + 12, dy + 5], fill=(120, 125, 140))
            d.line([(dx - 12, dy), (dx - 26, dy)], fill=(120, 125, 140), width=3)
            d.line([(dx + 12, dy), (dx + 26, dy)], fill=(120, 125, 140), width=3)
            d.ellipse([dx - 3, dy - 3, dx + 3, dy + 3], fill=BRICK)
        d.polygon([(150, h - 10), (175, h - 46), (200, h - 10)], fill=(230, 120, 40))
        d.polygon([(168, h - 10), (180, h - 30), (192, h - 10)], fill=(255, 200, 80))
        d.text((10, h - 26), "155 DRONES", font=font("DejaVuSans-Bold.ttf", 16),
               fill=WHITE)
    elif kind == "gaza":
        d.rectangle([0, 0, w, h], fill=(214, 180, 140))
        d.rectangle([6, 34, 30, h], fill=(150, 130, 105))
        d.rectangle([36, 48, 58, h], fill=(170, 150, 125))
        for bx in (10, 40):
            for by in (44, 58):
                d.rectangle([bx, by, bx + 8, by + 7], fill=(60, 50, 40))
        d.ellipse([w - 34, 8, w - 8, 34], fill=(120, 120, 120))
        d.ellipse([w - 44, 20, w - 16, 48], fill=(150, 150, 150))
    elif kind == "ebola":
        d.rectangle([0, 0, w, h], fill=(235, 225, 200))
        d.ellipse([10, 10, 44, 44], fill=BRICK)
        d.ellipse([40, 26, 62, 48], fill=(180, 60, 50))
        d.ellipse([8, 40, 28, 60], fill=(200, 90, 70))
        for (cx, cy) in [(12, 12), (42, 12), (27, 27), (60, 28), (10, 42)]:
            d.line([(cx - 6, cy), (cx + 6, cy)], fill=BRICK, width=2)
            d.line([(cx, cy - 6), (cx, cy + 6)], fill=BRICK, width=2)
        d.rectangle([w - 22, 8, w - 14, 40], fill=TEAL)
        d.rectangle([w - 34, 20, w - 6, 28], fill=TEAL)
    elif kind == "nz":
        d.rectangle([0, 0, w, h], fill=(70, 130, 90))
        d.rectangle([0, h - 16, w, h], fill=(40, 90, 60))
        d.polygon([(w // 2 - 26, 14), (w // 2 + 26, 14), (w // 2, h - 16)],
                  fill=(240, 238, 228))
        d.rectangle([w // 2 - 4, 30, w // 2 + 4, h - 16], fill=NAVY)
        d.ellipse([w // 2 - 10, 8, w // 2 + 10, 26], fill=GOLD)
        d.text((6, h - 15), "65–65", font=font("DejaVuSans-Bold.ttf", 13), fill=WHITE)
    elif kind == "storm":
        d.rectangle([0, 0, w, h], fill=(90, 100, 130))
        d.ellipse([6, 8, 40, 30], fill=(220, 220, 225))
        d.ellipse([26, 4, 58, 28], fill=(200, 200, 208))
        d.polygon([(30, 28), (22, 48), (32, 48), (24, h - 8), (38, 44), (28, 44)],
                  fill=(255, 220, 60))
        d.rectangle([w - 34, h - 26, w - 8, h - 6], fill=(150, 120, 90))
        d.polygon([(w - 36, h - 26), (w - 21, h - 38), (w - 6, h - 26)],
                  fill=BRICK)
    elif kind == "jazan":
        d.rectangle([0, 0, w, h], fill=(210, 150, 90))
        for tx in (8, 34, 58):
            d.rectangle([tx, 26, tx + 16, h - 8], fill=(120, 120, 125))
            d.ellipse([tx + 2, 14, tx + 14, 26], fill=(90, 90, 95))
        d.polygon([(w - 26, 20), (w - 16, 2), (w - 6, 20)], fill=(230, 90, 30))
        d.polygon([(w - 20, 20), (w - 14, 8), (w - 8, 20)], fill=(255, 190, 60))
    elif kind == "sabotage":
        d.rectangle([0, 0, w, h], fill=(60, 60, 70))
        d.line([(6, 20), (w // 2 - 8, 44)], fill=GOLD, width=4)
        d.line([(w // 2 + 8, 44), (w - 6, 20)], fill=GOLD, width=4)
        d.ellipse([w // 2 - 10, 36, w // 2 + 10, 56], fill=BRICK)
        d.text((w // 2 - 5, 39), "!", font=font("DejaVuSans-Bold.ttf", 14),
               fill=WHITE)
        d.polygon([(w // 2 - 24, h - 6), (w // 2 + 24, h - 6), (w // 2, h - 34)],
                  fill=(255, 220, 60))
        d.text((w // 2 - 4, h - 28), "!", font=font("DejaVuSans-Bold.ttf", 13),
               fill=INK)
    return img


# ---------------------------------------------------------------- map
def draw_map(d, x0, y0, w, h):
    """World map: smooth-ish continent polygons + graticule + numbered dots."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(190, 215, 228),
                outline=LINE, width=1)
    # graticule
    for gx in range(1, 8):
        gx0 = x0 + w * gx / 8
        d.line([(gx0, y0), (gx0, y0 + h)], fill=(255, 255, 255), width=1)
    for gy in range(1, 5):
        gy0 = y0 + h * gy / 5
        d.line([(x0, gy0), (x0 + w, gy0)], fill=(255, 255, 255), width=1)
    # continents (rough, smooth polygons in map-local 0..100 x 0..62 space)
    def poly(pts, fill):
        xy = [(x0 + w * px / 100.0, y0 + h * py / 62.0) for px, py in pts]
        d.polygon(xy, fill=fill, outline=(120, 140, 120))
    land = (150, 190, 130)
    poly([(6, 8), (16, 5), (24, 9), (27, 16), (20, 22), (12, 20), (7, 14)], land)  # N America
    poly([(24, 26), (30, 24), (33, 30), (29, 38), (24, 33)], land)  # S America
    poly([(46, 8), (52, 5), (58, 8), (56, 14), (50, 16), (45, 12)], land)  # Europe
    poly([(45, 18), (56, 16), (62, 22), (58, 34), (50, 40), (46, 30)], land)  # Africa
    poly([(60, 6), (76, 4), (88, 8), (92, 16), (82, 22), (70, 18), (62, 12)], land)  # Asia
    poly([(80, 44), (90, 42), (94, 48), (86, 52), (80, 49)], land)  # Australia
    # dots: (story number, map x%, map y%, colour, radius)
    # Europe + Middle East stories are fanned out in rows so no two dots
    # sit on the same spot; isolated stories get a bigger numbered dot.
    dots = [
        (1, 66, 19, BRICK, 6), (2, 42, 6, NAVY2, 5), (3, 49, 6, NAVY2, 5),
        (4, 59, 24, BRICK, 6), (5, 56, 34, TEAL, 8), (6, 96, 47, GREEN, 8),
        (7, 22, 13, NAVY2, 8), (8, 69, 24, BRICK, 6), (9, 56, 6, NAVY2, 5),
        (10, 44, 11, NAVY2, 5), (11, 30, 26, NAVY2, 8), (12, 76, 15, GOLD, 6),
        (13, 63, 6, NAVY2, 5), (14, 64, 24, BRICK, 6), (15, 55, 19, BRICK, 6),
        (16, 71, 22, GOLD, 6), (17, 20, 18, NAVY2, 8), (18, 70, 6, NAVY2, 5),
        (19, 52, 11, NAVY2, 5), (20, 60, 11, NAVY2, 5), (21, 46, 16, NAVY2, 5),
        (22, 68, 11, NAVY2, 5), (23, 82, 13, GOLD, 6), (24, 89, 23, GOLD, 6),
        (25, 35, 32, NAVY2, 8), (26, 77, 22, GOLD, 6), (27, 87, 17, GOLD, 6),
        (28, 54, 16, NAVY2, 5), (29, 62, 16, NAVY2, 5), (30, 16, 16, NAVY2, 8),
        (31, 70, 16, NAVY2, 5), (32, 58, 29, BRICK, 6), (33, 60, 18, BRICK, 6),
        (34, 54, 24, BRICK, 6), (35, 51, 29, TEAL, 8), (36, 84, 22, GOLD, 6),
        (37, 50, 21, NAVY2, 5), (38, 60, 21, NAVY2, 5), (39, 66, 28, BRICK, 6),
        (40, 74, 42, GOLD, 8),
    ]
    for n, mx, my, col, r in dots:
        cx = x0 + w * mx / 100.0
        cy = y0 + h * my / 100.0
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col,
                  outline=WHITE, width=1)
        f = font("DejaVuSans-Bold.ttf", 7 if r <= 6 else 8)
        t = str(n)
        tw = d.textlength(t, font=f)
        d.text((cx - tw / 2, cy - 5), t, font=f, fill=WHITE)
    return


# ---------------------------------------------------------------- stories
BIG = [
    (1, "HORMUZ", "OIL SHOCK — $100 IN REACH", "tanker",
     "Tanker hit in the Strait of Hormuz",
     "Brent jumps to $97.71 a barrel — its first weekly rise in four weeks — as attacks also hit Saudi energy sites. Traders eye $100.",
     "REUTERS • CONFIRMED"),
    (2, "EUROPE", "SUMMIT FAILS", "eu",
     "EU leaders fail on €45bn Ukraine loan",
     "After 12+ hours in Brussels, the 2028–2034 budget and the €45 billion loan stall. 24 states back it; a final call waits until December.",
     "AP • CONFIRMED"),
    (3, "UKRAINE", "NIGHT OF DRONES", "drones",
     "Russia fires 155 drones at Ukraine",
     "83 jet Shaheds among them; 110 shot down, 27 sites hit, one killed in Zaporizhzhia. Estonia warns of air threat; NATO jets scramble.",
     "AFP • CONFIRMED"),
]

SMALL = [
    (4, "GAZA", "gaza", "Israel strike kills 10 in Gaza",
     "Among them senior Hamas official Khaled Abu Nada, in Deir al-Balah."),
    (5, "CONGO", "ebola", "Ebola: 12,021 cases, 5,904 dead",
     "Fighting in Ituri drives health workers out as the toll climbs."),
    (6, "NEW ZEALAND", "nz", "Coalition loses its majority",
     "65 of 130 seats — one short. A hung parliament looms."),
    (7, "USA", "storm", "Thanksgiving storm hits power",
     "Severe weather disrupts electricity supply across the US."),
    (8, "SAUDI ARABIA", "jazan", "Houthis hit Aramco at Jazan",
     "One Nepalese worker killed; part of the refinery stops."),
    (9, "EUROPE", "sabotage", "Russian sabotage rises in Europe",
     "Analysts warn of a higher risk of casualties from covert attacks."),
]

ALSO = [
    (10, "Spain nears election day"),
    (11, "Venezuela lifts opposition curbs"),
    (12, "Asia-Pacific trade pact signed"),
    (13, "Trump shifts on NATO; Putin invited to G20 in Florida"),
    (14, "Mecca pact: Erdogan signs accord"),
    (15, "Cairo tanker fire kills 31"),
    (16, "Karachi building collapse: 7 dead, 14 missing"),
    (17, "US deploys Dark Eagle hypersonic battery"),
    (18, "Norse Atlantic halts flights, goes bust"),
    (19, "Bundestag passes 2027 budget, ~€12bn for Ukraine"),
    (20, "US approves $622m F-16 package for Ukraine"),
    (21, "Ukraine downs Russian jet drone with laser"),
    (22, "Ukraine hits Subkhankulovo and Slavyansk oil sites"),
    (23, "China plans five-year defence education drive"),
    (24, "Taiwan holds local elections on Saturday"),
    (25, "Brazil: Lula names Trabuco finance minister"),
    (26, "Myanmar rejects ICJ ruling on Rohingya"),
    (27, "North Korea expands tactical nuclear arms"),
    (28, "Serbia sets presidential vote for 27 December"),
    (29, "ECB minutes hint at another rate rise"),
    (30, "Trump heads to Phoenix on 4 Dec over TSMC"),
    (31, "UK: 100,000 reservists called; flu jabs extended"),
    (32, "Kuwait summons Iran's ambassador"),
    (33, "Israel strikes southern Lebanon"),
    (34, "Egypt negotiates 100 FA-50 jets"),
    (35, "ISIS kills 13 soldiers in Niger"),
    (36, "Seoul returns six North Korean defectors"),
    (37, "FSB widens sensitive-data net; Putin's Arctic plan to 2035"),
    (38, "Partners pledge €70m to clear Ukraine's mines"),
    (39, "US 'neutralises' cargo ship in Gulf of Oman"),
    (40, "UN lists 16 hunger hotspots"),
]

EXTRA_ALSO = [
    "Ukraine warns of new energy strikes",
    "Canada: US cars 40% of imports; 25% duty",
    "China answers Trump's tariffs",
    "JERA talks with Meta and Anthropic",
    "Morocco invests 2.217bn dirhams in tourism",
    "German wage deal agreed",
    "Global markets rally",
]


def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # page frame
    d.rectangle([M - 4, M - 4, W - M + 4, H - M + 4], outline=INK, width=2)

    y = M + 6
    # ---- masthead
    f_mast = font("DejaVuSerif-Bold.ttf", 52)
    d.text((M + 8, y), "The Friday Ledger", font=f_mast, fill=INK)
    f_date = font("DejaVuSans-Bold.ttf", 15)
    d.text((M + 8, y + 58), "FRIDAY 27 NOVEMBER 2026  •  THE WORLD IN ONE DAY",
           font=f_date, fill=BRICK)
    f_sub = font("DejaVuSans.ttf", 12)
    d.text((M + 8, y + 78),
           "Energy, war and a summit that failed — the day the oil price ran at $100.",
           font=f_sub, fill=GREY)
    # right masthead box
    bx0 = W - M - 168
    d.rectangle([bx0, y + 4, W - M - 8, y + 74], fill=NAVY)
    d.text((bx0 + 12, y + 12), "40 STORIES", font=font("DejaVuSans-Bold.ttf", 17),
           fill=WHITE)
    d.text((bx0 + 12, y + 36), "7 REGIONS  •  14 FIELDS",
           font=font("DejaVuSans.ttf", 11), fill=(220, 220, 230))
    d.text((bx0 + 12, y + 54), "PRICE $100  •  50 PLACES PAID",
           font=font("DejaVuSans.ttf", 9), fill=(200, 200, 210))
    y += 100
    hline(d, M + 8, W - M - 8, y, INK, 3)
    hline(d, M + 8, W - M - 8, y + 4, INK, 1)
    y += 10

    # ---- THE DAY IN UTC
    d.text((M + 8, y), "THE DAY IN UTC", font=font("DejaVuSans-Bold.ttf", 12),
           fill=NAVY)
    y += 18
    utc_y = y
    axis_y = y + 26
    hline(d, M + 20, W - M - 20, axis_y, NAVY, 2)
    events = [
        (2, "02:00", "Hormuz tanker hit"),
        (6, "06:00", "155 drones launched"),
        (9, "09:00", "EU summit stalls"),
        (12, "12:00", "Gaza strike"),
        (15, "15:00", "Houthi hits Jazan"),
        (18, "18:00", "Ebola toll rises"),
        (21, "21:00", "NZ coalition falls"),
    ]
    f_utc = font("DejaVuSans-Bold.ttf", 9)
    f_utcl = font("DejaVuSans.ttf", 9)
    for i, (hh, hhmm, label) in enumerate(events):
        ex = M + 20 + (W - M * 2 - 40) * hh / 24.0
        d.ellipse([ex - 5, axis_y - 5, ex + 5, axis_y + 5], fill=BRICK,
                  outline=WHITE, width=1)
        above = (i % 2 == 0)
        ly = axis_y - 24 if above else axis_y + 8
        tw = d.textlength(hhmm, font=f_utc)
        d.text((ex - tw / 2, ly), hhmm, font=f_utc, fill=NAVY)
        lw = d.textlength(label, font=f_utcl)
        lx = min(max(ex - lw / 2, M + 8), W - M - 8 - lw)
        d.text((lx, ly + 11), label, font=f_utcl, fill=INK)
    y = axis_y + 28

    # ---- THE DAY IN NUMBERS
    hline(d, M + 8, W - M - 8, y, LINE, 1)
    y += 6
    d.text((M + 8, y), "THE DAY IN NUMBERS", font=font("DejaVuSans-Bold.ttf", 12),
           fill=NAVY)
    y += 18
    nums = [("40", "STORIES"), ("7", "REGIONS"), ("$97.71", "BRENT / BARREL"),
            ("155", "DRONES FIRED"), ("12,021", "EBOLA CASES"),
            ("65–65", "NZ SEATS SPLIT")]
    cell_w = (W - M * 2 - 16) / 6.0
    for i, (big, small) in enumerate(nums):
        cx = M + 8 + i * cell_w
        f_big = fit(d, big, "DejaVuSans-Bold.ttf", 26, cell_w - 10)
        d.text((cx + 4, y), big, font=f_big, fill=BRICK if i in (0, 2) else NAVY)
        d.text((cx + 4, y + 30), small, font=font("DejaVuSans-Bold.ttf", 9),
               fill=GREY)
        if i:
            d.line([(cx, y), (cx, y + 44)], fill=(200, 195, 175), width=1)
    y += 42
    hline(d, M + 8, W - M - 8, y, LINE, 1)
    y += 8

    # ---- 3 big heroes
    col_w = (W - M * 2 - 16 - 16) / 3.0
    hero_top = y
    hero_h = 190
    for i, (n, region, kicker, kind, head, body, src) in enumerate(BIG):
        x0 = M + 8 + i * (col_w + 8)
        x1 = x0 + col_w
        d.rectangle([x0, y, x1, y + hero_h], fill=WHITE, outline=LINE, width=1)
        if i == 0:
            d.rectangle([x0, y, x1, y + 18], fill=BRICK)
            d.text((x0 + 8, y + 3), "★ TOP STORY",
                   font=font("DejaVuSans-Bold.ttf", 10), fill=WHITE)
        art_h = 70
        img2 = art(kind, int(col_w), art_h)
        img.paste(img2, (int(x0), int(y + (18 if i == 0 else 0))))
        ty = y + art_h + (18 if i == 0 else 0) + 6
        num_badge(d, x0 + 6, ty, n)
        tx = x0 + 38
        d.text((tx, ty + 1), region, font=font("DejaVuSans-Bold.ttf", 10),
               fill=NAVY)
        d.text((tx, ty + 14), kicker, font=font("DejaVuSans-Bold.ttf", 9),
               fill=BRICK)
        f_head = fit(d, head, "DejaVuSerif-Bold.ttf", 15, col_w - 14)
        lines = wrap(d, head, f_head, col_w - 14)
        ly = draw_lines(d, lines[:2], x0 + 7, ty + 32, f_head, INK, 18)
        f_body = font("DejaVuSans.ttf", 10)
        blines = wrap(d, body, f_body, col_w - 14)
        ly = draw_lines(d, blines[:2], x0 + 7, ly + 2, f_body, INK, 13)
        d.text((x0 + 7, y + hero_h - 16), src,
               font=font("DejaVuSans-Bold.ttf", 8), fill=GREY)
    y = hero_top + hero_h + 8

    # ---- 6 small heroes (3 cols x 2 rows)
    small_h = 78
    for r in range(2):
        for c in range(3):
            i = r * 3 + c
            n, region, kind, head, body = SMALL[i]
            x0 = M + 8 + c * (col_w + 8)
            x1 = x0 + col_w
            yy = y + r * (small_h + 6)
            d.rectangle([x0, yy, x1, yy + small_h], fill=PAPER2,
                        outline=LINE, width=1)
            iw = 78
            img.paste(art(kind, iw, small_h - 2), (int(x0 + 1), int(yy + 1)))
            tx = x0 + iw + 8
            tw = x1 - tx - 6
            num_badge(d, tx, yy + 6, n, d=20)
            d.text((tx + 26, yy + 8), region,
                   font=font("DejaVuSans-Bold.ttf", 9), fill=NAVY)
            f_h = fit(d, head, "DejaVuSerif-Bold.ttf", 12, tw)
            hl = wrap(d, head, f_h, tw)
            ly = draw_lines(d, hl[:2], tx, yy + 26, f_h, INK, 14)
            f_b = font("DejaVuSans.ttf", 9)
            bl = wrap(d, body, f_b, tw)
            draw_lines(d, bl[:2], tx, ly + 1, f_b, GREY, 11)
    y = y + 2 * small_h + 6 + 8

    # ---- lower band: map (left) + ALSO list (right)
    map_w = 396
    map_x = M + 8
    also_x = map_x + map_w + 12
    also_w = W - M - 8 - also_x
    d.text((map_x, y), "WHERE IT HAPPENED — 40 STORIES ON THE MAP",
           font=font("DejaVuSans-Bold.ttf", 11), fill=NAVY)
    d.text((also_x, y), "ALSO ON FRIDAY 27 NOVEMBER",
           font=font("DejaVuSans-Bold.ttf", 11), fill=NAVY)
    y += 17
    map_h = 180
    draw_map(d, map_x, y, map_w, map_h)
    # ALSO list: 31 numbered items, two columns
    f_a = font("DejaVuSans.ttf", 10)
    f_ab = font("DejaVuSans-Bold.ttf", 10)
    col2_w = also_w / 2.0 - 4
    ay = y
    for idx, (n, text) in enumerate(ALSO):
        col = idx // 16
        row = idx % 16
        ax = also_x + col * (col2_w + 8)
        ayy = ay + row * 13
        d.text((ax, ayy), str(n) + ".", font=f_ab, fill=BRICK)
        f_item = fit(d, text, "DejaVuSans.ttf", 10, col2_w - 24)
        d.text((ax + 22, ayy), text, font=f_item, fill=INK)
    y = y + map_h + 6

    # ---- REGION INDEX legend (two fixed rows, counts sum to 40)
    d.text((map_x, y), "REGION INDEX",
           font=font("DejaVuSans-Bold.ttf", 10), fill=NAVY)
    y += 14
    f_r = font("DejaVuSans-Bold.ttf", 8)
    for row in ([("MIDDLE EAST", "9"), ("EUROPE", "15"), ("ASIA", "7"),
                 ("AMERICAS", "5")],
                [("AFRICA", "2"), ("OCEANIA", "1"), ("GLOBAL", "1")]):
        rx = map_x
        for name, cnt in row:
            d.text((rx, y), name, font=f_r, fill=NAVY)
            d.text((rx + d.textlength(name, font=f_r) + 3, y), cnt,
                   font=f_r, fill=BRICK)
            rx += d.textlength(name + " " + cnt, font=f_r) + 14
        y += 12
    y += 2
    # extra ALSO lines under the map (the stories acct 1 cut)
    d.text((map_x, y), "ALSO: " + " • ".join(EXTRA_ALSO[:4]),
           font=font("DejaVuSans.ttf", 9), fill=INK)
    y += 13
    d.text((map_x, y), "ALSO: " + " • ".join(EXTRA_ALSO[4:]),
           font=font("DejaVuSans.ttf", 9), fill=INK)
    y += 16

    # ---- DATE CHECK bar
    hline(d, M + 8, W - M - 8, y, INK, 2)
    y += 5
    d.rectangle([M + 8, y, W - M - 8, y + 34], fill=(235, 228, 200),
                outline=LINE, width=1)
    d.text((M + 16, y + 4), "DATE CHECK",
           font=font("DejaVuSans-Bold.ttf", 10), fill=BRICK)
    f_dc = font("DejaVuSans.ttf", 10)
    dc1 = "All 40 stories above happened or were first reported on Friday 27 November 2026."
    dc2 = "Not yet verified: the final NZ seat tally (due Sat 28 Nov) and full Ebola access in Ituri."
    d.text((M + 16 + 92, y + 4), dc1, font=f_dc, fill=INK)
    d.text((M + 16, y + 19), dc2, font=f_dc, fill=GREY)
    y += 34 + 6

    # ---- footer
    hline(d, M + 8, W - M - 8, y, INK, 3)
    hline(d, M + 8, W - M - 8, y + 4, INK, 1)
    y += 10
    f_f = font("DejaVuSans.ttf", 10)
    d.text((M + 8, y),
           "Every story on this page happened or was first reported on Friday 27 November 2026.",
           font=font("DejaVuSans-Bold.ttf", 10), fill=INK)
    y += 15
    d.text((M + 8, y),
           "Sources: Reuters, AP, AFP, BBC, Bloomberg, Al Jazeera, Anadolu, Kyiv Independent, RNZ. Drawn, not photographed.",
           font=f_f, fill=GREY)

    img.save(os.path.join(HERE, "entry.png"), optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    build()
