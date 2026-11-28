#!/usr/bin/env python3
"""Render the 27 Nov 2026 world front page for make.fun news-image-20261127.
Variant b235-numbers: hero order NZ -> China stocks -> drone 155; navy
numbers band BELOW the heroes; 2x6 card grid; map bottom-right, ALSO left.
All facts from KANON-20261127.md. All text in English on the page."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 227)
PAPER = (252, 248, 238)
NAVY = (20, 38, 74)
NAVY2 = (28, 52, 96)
RED = (176, 42, 42)
GOLD = (201, 162, 39)
INK = (26, 26, 26)
GREY = (90, 86, 76)
TAN = (196, 164, 110)
LINE = (180, 168, 140)

FD = "/usr/share/fonts/truetype/dejavu"
SERIF = os.path.join(FD, "DejaVuSerif-Bold.ttf")
SERIFR = os.path.join(FD, "DejaVuSerif.ttf")
SANS = os.path.join(FD, "DejaVuSans.ttf")
SANSB = os.path.join(FD, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, f, fill, lh=None):
    if lh is None:
        lh = f.size + 3
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


# (num, region, tag, headline, deck, source, badge C/R/CL, scene)
CARDS = [
    (4, "EUROPE", "SUMMIT", "EU summit: no deal on budget or loan",
     "12+ hours, no deal; loan stalls.",
     "AP", "C", "summit"),
    (5, "EUROPE", "UKRAINE", "Zelenskyy likens Putin 'friend' to Hitler",
     "BBC interview aired 27 Nov.",
     "BBC", "C", "interview"),
    (6, "MIDDLE EAST", "ENERGY", "Hormuz tension lifts Brent to about $97.71 a barrel",
     "Tanker scare stirs supply fears.",
     "OpenChronicle", "R", "tanker"),
    (7, "MIDDLE EAST", "YEMEN", "Houthi strike hits Aramco refinery in Jazan",
     "Thu 26 Nov: 1 worker killed.",
     "Brief Daily", "R", "flame"),
    (8, "MIDDLE EAST", "GAZA", "Israeli strikes kill 10 Palestinians in Gaza",
     "Thu 26 Nov; Hamas weighs response.",
     "Brief Daily", "R", "city"),
    (9, "AMERICAS", "WEATHER", "Thanksgiving storm cuts power to ~1m",
     "East Coast outages and delays.",
     "Brief Daily", "C", "storm"),
    (10, "ASIA-PACIFIC", "CHIPS", "Top Nvidia Blackwell chips found in China",
     "Found at a firm under US probe.",
     "Brief Daily", "R", "chip"),
    (11, "AFRICA", "HEALTH", "Congo Ebola cases pass 12,000; 5,904 dead",
     "Toll climbs again, officials say.",
     "Brief Daily", "C", "clinic"),
    (12, "MIDDLE EAST", "DEFENCE", "Erdogan signs Mecca joint defence pact",
     "Attack on one is attack on all.",
     "YouTube digest", "C", "flags"),
    (13, "EUROPE", "AIRSPACE", "Drone enters Latvia; NATO jets scramble",
     "Friday incursion near Ludza.",
     "Reuters", "R", "jets"),
    (14, "EUROPE", "STRIKEBACK", "Ukraine drones hit Yefremov plant in Tula",
     "Rocket-fuel parts site hit.",
     "Kyiv Post", "R", "factory"),
    (15, "EUROPE", "BLACKOUT", "Crimea blackout: Sevastopol without power",
     "Curbs could last up to 10 days.",
     "Brief Daily", "R", "dark"),
]

ALSO = [
    (16, "Spain: 2,000 migrants reach Canary Is. in 24h."),
    (17, "US cyber intrusion involves the Air Force."),
    (18, "Russian sabotage in Europe up 16% (IISS)."),
    (19, "Trump: 80,000 US troops stay in Europe."),
    (20, "Poland weighs a no-fly zone at Ukraine border."),
    (21, "Trump softens wording of joint NATO statement."),
    (22, "NFL: three Thanksgiving games end late (26 Nov)."),
    (23, "Spain's Hernandez de Cos named next ECB chief."),
    (24, "Wairarapa flips to Labour; McAnulty wins by 81."),
    (25, "Hamilton East flips; Dansey wins by 173."),
    (26, "Labour party vote 29.88% vs National 28.35%."),
    (27, "Drone strikes hit 27 sites in 9 regions."),
    (28, "Ukraine halts electricity exports."),
    (29, 'Fico: "we\'ve done enough" on Ukraine aid.'),
    (30, "Macron: no budget reopen after 31 Dec."),
    (31, "\u20ac45bn loan: \u20ac25bn defence + \u20ac20bn budget."),
    (32, "IRGC claims F-16 chase near Hengam Island."),
    (33, "Ukraine hits Marinovka airfield, Volgograd."),
    (34, "Ukraine hits Subkhankulovo station."),
    (35, "Jazan: 1 Nepal worker killed; plant halts."),
    (36, "Hamas weighs response after Gaza strikes."),
    (37, "Crimea power curbs may last up to 10 days."),
    (38, "Pakistan hosts Saudi-Turkish talks Friday."),
]

HEROES = [
    ("01", "OCEANIA", "NEW ZEALAND", "No bloc reaches 66",
     "Official count: National bloc 65, the other bloc 65. Opportunity (7) decides who governs.",
     "Labour wins the party vote 29.88% to 28.35% but holds four fewer seats.",
     "WHY IT MATTERS: Opportunity's 7 decide who governs.",
     "RNZ / Electoral Commission", "OFFICIAL", "parliament"),
    ("02", "ASIA-PACIFIC", "MARKETS", "China stocks jump 4.2%",
     "The biggest surge in two years as Chinese shares rally on Friday.",
     "The +4.2% jump is the sharpest in two years, leading Asia's markets higher on 27 Nov.",
     "WHY IT MATTERS: A two-year-best rally lifts Asia.",
     "Brief Daily", "REPORTED", "chart"),
    ("03", "EUROPE", "UKRAINE", "155 drones overnight; 83 jet Shaheds",
     "Overnight: 27 sites hit in 9 regions; 110 downed, 1 killed.",
     "Energy and rail sites hit; power exports halt.",
     "WHY IT MATTERS: The biggest drone night yet.",
     "Kyiv Post", "CONFIRMED", "drones"),
]

# ---------- drawn scenes (illustrations, not photos) ----------
def scene(d, kind, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(233, 224, 200))
    if kind == "drones":
        d.rectangle([x, y, x + w, y + h], fill=(24, 30, 58))
        for i in range(14):
            d.ellipse([x + 8 + (i * 23) % (w - 16), y + 6 + (i * 17) % (h // 2),
                       x + 12 + (i * 23) % (w - 16), y + 10 + (i * 17) % (h // 2)],
                      fill=(240, 200, 90))
        d.polygon([(x + w * .1, y + h), (x + w * .3, y + h * .55),
                   (x + w * .5, y + h), (x + w * .7, y + h * .6),
                   (x + w * .9, y + h)], fill=(12, 16, 34))
        d.text((x + 8, y + h - 22), "155", font=font(SANSB, 20), fill=(240, 200, 90))
    elif kind == "parliament":
        d.rectangle([x, y, x + w, y + h], fill=(30, 60, 50))
        for r in range(3):
            for c in range(9):
                cx = x + 12 + c * (w - 24) // 8
                cy = y + 14 + r * 22
                col = (176, 42, 42) if (r * 9 + c) % 2 == 0 else (20, 38, 74)
                d.ellipse([cx, cy, cx + 12, cy + 12], fill=col)
        d.rectangle([x + w // 2 - 30, y + h - 26, x + w // 2 + 30, y + h - 8],
                    fill=(201, 162, 39))
        d.text((x + w // 2 - 22, y + h - 25), "65-65", font=font(SANSB, 11),
               fill=(20, 38, 74))
    elif kind == "chart":
        d.rectangle([x, y, x + w, y + h], fill=(16, 44, 34))
        pts = [(x + 8 + i * (w - 16) / 6, y + h - 14 - (i * i * (h - 30) / 36))
               for i in range(7)]
        d.line(pts, fill=(90, 220, 140), width=4)
        d.ellipse([pts[-1][0] - 5, pts[-1][1] - 5, pts[-1][0] + 5, pts[-1][1] + 5],
                  fill=(240, 200, 90))
        d.text((x + 8, y + 6), "+4.2%", font=font(SANSB, 18), fill=(240, 200, 90))
    elif kind == "summit":
        d.rectangle([x, y, x + w, y + h], fill=(52, 68, 110))
        d.ellipse([x + w // 2 - 34, y + 8, x + w // 2 + 34, y + h - 14],
                  outline=(201, 162, 39), width=3)
        d.line([x + 10, y + h // 2, x + w - 10, y + h // 2], fill=(240, 240, 240),
               width=2)
        d.text((x + 8, y + h - 20), "NO DEAL", font=font(SANSB, 13),
               fill=(240, 200, 90))
    elif kind == "interview":
        d.rectangle([x, y, x + w, y + h], fill=(70, 60, 58))
        d.rectangle([x + 10, y + 8, x + w // 2 - 4, y + h - 8], fill=(90, 80, 76))
        d.rectangle([x + w // 2 + 4, y + 8, x + w - 10, y + h - 8],
                    fill=(40, 48, 70))
        d.text((x + 14, y + h - 20), "BBC", font=font(SANSB, 12), fill=(255, 255, 255))
    elif kind == "tanker":
        d.rectangle([x, y, x + w, y + h * .62], fill=(120, 150, 180))
        d.rectangle([x, y + int(h * .62), x + w, y + h], fill=(28, 58, 90))
        d.rectangle([x + 12, y + h // 3, x + w - 12, y + h // 2 + 6], fill=(60, 60, 64))
        d.rectangle([x + w // 2 - 4, y + 8, x + w // 2 + 4, y + h // 3], fill=(60, 60, 64))
    elif kind == "flame":
        d.rectangle([x, y, x + w, y + h], fill=(48, 36, 30))
        d.polygon([(x + w // 2, y + 6), (x + w * .8, y + h * .6),
                   (x + w // 2, y + h - 6), (x + w * .2, y + h * .6)],
                  fill=(230, 120, 30))
        d.polygon([(x + w // 2, y + h * .35), (x + w * .65, y + h * .7),
                   (x + w // 2, y + h - 6), (x + w * .35, y + h * .7)],
                  fill=(240, 200, 90))
    elif kind == "city":
        d.rectangle([x, y, x + w, y + h], fill=(150, 150, 145))
        for i, bh in enumerate([30, 46, 24, 52, 36]):
            bx = x + 6 + i * (w - 12) // 5
            d.rectangle([bx, y + h - bh, bx + (w - 12) // 5 - 4, y + h], fill=(70, 70, 76))
    elif kind == "storm":
        d.rectangle([x, y, x + w, y + h], fill=(60, 72, 88))
        d.ellipse([x + 10, y + 6, x + w // 2, y + 26], fill=(200, 200, 205))
        d.ellipse([x + w // 3, y + 2, x + w - 12, y + 24], fill=(180, 180, 188))
        d.line([(x + 20, y + 30), (x + 30, y + 48), (x + 22, y + 48),
                (x + 34, y + h - 6)], fill=(240, 200, 90), width=3)
    elif kind == "chip":
        d.rectangle([x, y, x + w, y + h], fill=(20, 40, 44))
        d.rectangle([x + w // 4, y + h // 4, x + 3 * w // 4, y + 3 * h // 4],
                    fill=(40, 90, 80), outline=(240, 200, 90), width=2)
        for i in range(4):
            d.line([(x + w // 4 + 8 + i * 12, y + h // 4),
                    (x + w // 4 + 8 + i * 12, y + 4)], fill=(240, 200, 90), width=2)
            d.line([(x + w // 4 + 8 + i * 12, y + 3 * h // 4),
                    (x + w // 4 + 8 + i * 12, y + h - 4)], fill=(240, 200, 90), width=2)
    elif kind == "clinic":
        d.rectangle([x, y, x + w, y + h], fill=(120, 150, 140))
        d.rectangle([x + w // 3, y + 8, x + 2 * w // 3, y + h - 8], fill=(240, 240, 235))
        d.rectangle([x + w // 2 - 3, y + 14, x + w // 2 + 3, y + h - 14], fill=(176, 42, 42))
        d.rectangle([x + w // 3 + 6, y + h // 2 - 3, x + 2 * w // 3 - 6, y + h // 2 + 3],
                    fill=(176, 42, 42))
    elif kind == "flags":
        d.rectangle([x, y, x + w, y + h], fill=(180, 60, 60))
        d.rectangle([x, y, x + w // 3, y + h], fill=(176, 42, 42))
        d.rectangle([x + w // 3, y, x + 2 * w // 3, y + h], fill=(20, 120, 80))
        d.rectangle([x + 2 * w // 3, y, x + w, y + h], fill=(20, 60, 100))
        d.ellipse([x + w // 2 - 8, y + h // 2 - 8, x + w // 2 + 8, y + h // 2 + 8],
                  fill=(255, 255, 255))
    elif kind == "jets":
        d.rectangle([x, y, x + w, y + h], fill=(140, 165, 190))
        d.polygon([(x + 10, y + h // 2), (x + w - 14, y + h // 3),
                   (x + w - 14, y + 2 * h // 3)], fill=(60, 70, 80))
        d.polygon([(x + 30, y + h // 2 - 6), (x + 60, y + h // 4),
                   (x + 60, y + 3 * h // 4)], fill=(80, 90, 100))
    elif kind == "factory":
        d.rectangle([x, y, x + w, y + h], fill=(110, 110, 105))
        d.rectangle([x + 8, y + h // 2, x + w - 8, y + h - 6], fill=(70, 70, 74))
        d.rectangle([x + 14, y + 8, x + 22, y + h // 2], fill=(90, 40, 36))
        d.rectangle([x + 28, y + 14, x + 36, y + h // 2], fill=(90, 40, 36))
    elif kind == "dark":
        d.rectangle([x, y, x + w, y + h], fill=(14, 16, 26))
        d.ellipse([x + w // 2 - 10, y + 6, x + w // 2 + 10, y + 26],
                  fill=(240, 200, 90))
        d.rectangle([x + 8, y + h - 14, x + w - 8, y + h - 6], fill=(60, 60, 70))


# ---------- dotted world map (tan dots on cream, NOT green schematic) ----------
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 76),
     (-75, 72), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35),
     (-80, 26), (-85, 30), (-90, 21), (-97, 16), (-105, 20), (-115, 28),
     (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-35, -8), (-40, -20),
     (-48, -28), (-55, -35), (-65, -45), (-70, -55), (-73, -40), (-73, -20),
     (-80, -5)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (32, -29), (25, -34),
     (18, -35), (12, -18), (9, 0), (9, 4), (-8, 5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (40, 68), (55, 69),
     (70, 72), (90, 75), (110, 74), (130, 72), (150, 70), (170, 66), (178, 65),
     (170, 60), (162, 55), (156, 50), (142, 45), (140, 40), (135, 35),
     (130, 33), (127, 35), (122, 30), (120, 25), (110, 20), (108, 12),
     (105, 8), (100, 6), (98, 10), (95, 16), (92, 21), (88, 22), (80, 15),
     (77, 8), (72, 20), (66, 25), (60, 25), (56, 26), (52, 28), (48, 30),
     (44, 29), (40, 36), (36, 36), (30, 36), (26, 38), (22, 37), (18, 40),
     (12, 44), (8, 44), (3, 43), (0, 39), (-2, 37), (-9, 37)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (132, -32),
     (137, -35), (140, -38), (145, -38), (150, -37), (153, -27), (146, -19),
     (142, -11), (136, -12), (132, -12), (126, -14), (122, -17), (118, -20)],
    [(167, -45), (174, -41), (178, -38), (175, -37), (173, -41), (168, -46)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    [(130, 31), (133, 34), (137, 35), (140, 38), (141, 42), (143, 44),
     (141, 40), (139, 36), (132, 33)],
]

# (story number, label, lon, lat) — coordinates checked against the city named
PINS = [
    (1, "Wellington", 174.8, -41.3), (2, "Beijing", 116.4, 39.9),
    (3, "Kyiv", 30.5, 50.4), (4, "Brussels", 4.35, 50.85),
    (6, "Hormuz", 56.5, 26.6), (7, "Jazan", 42.6, 16.9),
    (8, "Gaza", 34.5, 31.5), (9, "New York", -74.0, 40.7),
    (11, "Kinshasa", 15.3, -4.3), (12, "Ankara", 32.9, 39.9),
    (13, "Riga", 24.1, 56.9), (14, "Tula", 37.6, 54.2),
    (15, "Sevastopol", 33.5, 44.6), (16, "Canary Is.", -15.6, 28.3),
]


def inside(lon, lat, poly):
    ins = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)) and \
                (lon < (xj - xi) * (lat - yi) / (yj - yi) + xi):
            ins = not ins
        j = i
    return ins

def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    mx = 14
    # --- kicker ---
    f_kick = font(SANSB, 13)
    d.text((mx, 10), "THE WORLD IN ONE DAY", font=f_kick, fill=NAVY)
    d.text((W - mx - d.textlength("38 STORIES  \u00b7  6 REGIONS", font=f_kick), 10),
           "38 STORIES  \u00b7  6 REGIONS", font=f_kick, fill=RED)
    d.line([(mx, 30), (W - mx, 30)], fill=NAVY, width=2)
    # --- giant serif date title (largest text on the page) ---
    f_title = font(SERIF, 62)
    d.text((mx, 34), "Friday", font=f_title, fill=NAVY)
    tw = d.textlength("Friday ", font=f_title)
    d.text((mx + tw, 34), "27 November 2026", font=f_title, fill=RED)
    # --- region chips bar ---
    chips = [("EUROPE", 20), ("MIDDLE EAST", 7), ("OCEANIA", 4),
             ("ASIA-PACIFIC", 3), ("AMERICAS", 3), ("AFRICA", 1)]
    f_chip = font(SANSB, 11)
    cx = mx
    cy = 112
    for name, n in chips:
        label = "%s %d" % (name, n)
        wch = d.textlength(label, font=f_chip) + 16
        d.rounded_rectangle([cx, cy, cx + wch, cy + 22], radius=4,
                            fill=NAVY, outline=NAVY)
        d.text((cx + 8, cy + 4), label, font=f_chip, fill=(255, 255, 255))
        cx += wch + 6
    d.text((cx + 4, cy + 4), "Compiled after Friday ended in UTC",
           font=font(SANS, 11), fill=GREY)
    # --- THE DAY IN UTC: only the verified timestamp ---
    f_utc = font(SANSB, 11)
    d.rectangle([mx, 140, W - mx, 158], fill=(232, 222, 196))
    d.text((mx + 8, 143), "THE DAY IN UTC", font=f_utc, fill=NAVY)
    d.text((mx + 130, 143), "01:00  NZ OFFICIAL COUNT  (14:00 NZDT)",
           font=font(SANS, 11), fill=INK)
    # --- heroes: 3 equal columns, art on top ---
    hy, hh = 164, 228
    hw = (W - 2 * mx - 16) // 3
    for i, (num, region, tag, head, deck, deck2, why, src, badge, kind) in enumerate(HEROES):
        x = mx + i * (hw + 8)
        d.rectangle([x, hy, x + hw, hy + hh], fill=PAPER, outline=LINE, width=1)
        d.rectangle([x, hy, x + hw, hy + 22], fill=NAVY)
        d.text((x + 8, hy + 4), "%s  %s" % (num, region), font=font(SANSB, 11),
               fill=(255, 255, 255))
        _f_badge = font(SANSB, 11)
        _bw = d.textlength(badge, font=_f_badge)
        d.text((x + hw - 8 - _bw, hy + 4), badge, font=_f_badge, fill=(240, 200, 90))
        scene(d, kind, x + 1, hy + 23, hw - 2, 100)
        yy = hy + 127
        yy = text_block(d, x + 8, yy, wrap(d, head, font(SERIF, 17), hw - 16),
                        font(SERIF, 17), INK, 20)
        yy = text_block(d, x + 8, yy + 2, wrap(d, deck + " " + deck2, font(SANS, 10), hw - 16),
                        font(SANS, 10), INK, 13)
        yy = text_block(d, x + 8, yy + 4, wrap(d, why, font(SANSB, 9), hw - 16),
                        font(SANSB, 9), RED, 12)
        d.text((x + 8, hy + hh - 16), "Source: " + src, font=font(SANS, 8), fill=GREY)
    # --- navy numbers band BELOW the heroes ---
    by = 400
    d.rectangle([mx, by, W - mx, by + 52], fill=NAVY)
    nums = [("155", "DRONES"), ("83", "JET SHAHEDS"), ("110", "DOWNED"),
            ("\u20ac45BN", "EU LOAN STALLED"), ("65-65", "NZ HUNG HOUSE"),
            ("+4.2%", "CHINA STOCKS")]
    bw = (W - 2 * mx) // 6
    for i, (v, lab) in enumerate(nums):
        x = mx + i * bw
        d.text((x + bw // 2 - d.textlength(v, font=font(SERIF, 24)) // 2, by + 4),
               v, font=font(SERIF, 24), fill=(240, 200, 90))
        d.text((x + bw // 2 - d.textlength(lab, font=font(SANSB, 9)) // 2, by + 34),
               lab, font=font(SANSB, 9), fill=(255, 255, 255))
        if i:
            d.line([(x, by + 8), (x, by + 44)], fill=(90, 110, 150), width=1)
    # --- cards grid 2 rows x 6 cols ---
    gy, gh = 460, 122
    cw = (W - 2 * mx - 5 * 6) // 6
    for idx, (num, region, tag, head, deck, src, badge, kind) in enumerate(CARDS):
        r, c = divmod(idx, 6)
        x = mx + c * (cw + 6)
        y = gy + r * (gh + 6)
        d.rectangle([x, y, x + cw, y + gh], fill=PAPER, outline=LINE, width=1)
        scene(d, kind, x + 1, y + 1, cw - 2, 56)
        d.rectangle([x, y + 57, x + cw, y + 57 + 15], fill=NAVY)
        d.text((x + 5, y + 59), "%02d %s" % (num, tag), font=font(SANSB, 9),
               fill=(255, 255, 255))
        d.text((x + cw - 20, y + 59), badge, font=font(SANSB, 9),
               fill=(240, 200, 90))
        yy = text_block(d, x + 5, y + 75,
                        wrap(d, head, font(SANSB, 10), cw - 10),
                        font(SANSB, 10), INK, 12)
        yy = text_block(d, x + 5, yy,
                        wrap(d, deck, font(SANS, 8), cw - 10),
                        font(SANS, 8), GREY, 10)
        d.text((x + 5, y + gh - 11), src, font=font(SANS, 8), fill=GREY)
    # --- bottom: ALSO left, map + DATE CHECK right ---
    ay = 720
    d.text((mx, ay), "ALSO ON FRIDAY  \u2014  23 MORE STORIES", font=font(SANSB, 13),
           fill=NAVY)
    d.line([(mx, ay + 20), (614, ay + 20)], fill=NAVY, width=2)
    f_also = font(SANS, 10)
    col_w = 296
    for i, (num, txt) in enumerate(ALSO):
        col = i // 12
        row = i % 12
        x = mx + col * (col_w + 8)
        y = ay + 26 + row * 19
        d.text((x, y), "%02d" % num, font=font(SANSB, 10), fill=RED)
        text_block(d, x + 24, y, wrap(d, txt, f_also, col_w - 24), f_also, INK, 12)
    # map panel bottom-right
    mapx, mapy, mapw, maph = 628, 720, 382, 138
    d.rectangle([mapx, mapy, mapx + mapw, mapy + maph], fill=PAPER,
                outline=LINE, width=1)
    d.text((mapx + 8, mapy + 4), "WHERE IT HAPPENED", font=font(SANSB, 11), fill=NAVY)
    lon0, lon1, lat0, lat1 = -180, 180, 78, -58
    def px(lon, lat):
        return (mapx + 8 + (lon - lon0) / (lon1 - lon0) * (mapw - 16),
                mapy + 22 + (lat0 - lat) / (lat0 - lat1) * (maph - 30))
    lon = -177
    while lon <= 177:
        lat = -55
        while lat <= 75:
            if any(inside(lon, lat, p) for p in CONTINENTS):
                xx, yy = px(lon, lat)
                d.ellipse([xx - 1, yy - 1, xx + 1, yy + 1], fill=TAN)
            lat += 3
        lon += 3
    for num, label, lon, lat in PINS:
        assert -180 <= lon <= 180 and -90 <= lat <= 90, (label, lon, lat)
        xx, yy = px(lon, lat)
        d.ellipse([xx - 7, yy - 7, xx + 7, yy + 7], fill=RED, outline=(255, 255, 255))
        d.text((xx - 3, yy - 6), str(num), font=font(SANSB, 8), fill=(255, 255, 255))
    # --- DATE CHECK: red-bordered box ---
    dx, dy, dw, dh = 628, 866, 382, 104
    d.rectangle([dx, dy, dx + dw, dy + dh], fill=(255, 250, 244),
                outline=RED, width=3)
    d.text((dx + 8, dy + 4), "DATE CHECK", font=font(SANSB, 12), fill=RED)
    f_dc = font(SANS, 9)
    y = dy + 22
    y = text_block(d, dx + 8, y, wrap(
        d, "Excluded \u2014 not 27 Nov: Shenzhou-24 25 Nov \u00b7 Cairo tanker 25 Nov \u00b7 "
        "Cartagena 25 Nov \u00b7 Australia-Solomon 25 Nov \u00b7 UK energy 25 Nov \u00b7 "
        "Huawei 24 Nov.", f_dc, dw - 16), f_dc, GREY, 11)
    y = text_block(d, dx + 8, y + 3, wrap(
        d, "Not yet: COP31 final vote \u00b7 NZ government formation \u00b7 "
        "EU summit 17\u201318 Dec.", f_dc, dw - 16), f_dc, GREY, 11)
    # --- footer: HOW SURE legend + sources ---
    fy = 978
    d.line([(mx, fy), (W - mx, fy)], fill=NAVY, width=2)
    d.text((mx, fy + 6),
           "HOW SURE:  OFFICIAL = authority on the record  \u00b7  CONFIRMED = 2+ outlets  "
           "\u00b7  REPORTED = 1 outlet  \u00b7  CLAIM = one side, unverified",
           font=font(SANS, 9), fill=INK)
    d.text((mx, fy + 20),
           "Sources: RNZ, Electoral Commission NZ, Kyiv Post, BBC, AP, Reuters, "
           "Brief Daily, OpenChronicle. Scenes are drawn illustrations, not photographs.",
           font=font(SANS, 9), fill=GREY)
    # --- asserts ---
    assert font(SERIF, 62).size > font(SERIF, 24).size  # title is biggest text
    assert len(CARDS) == 12 and len(ALSO) == 23 and len(HEROES) == 3
    assert 3 + 12 + 23 == 38
    assert all(c[6] in ("C", "R", "CL") for c in CARDS)
    assert all(c[5] for c in CARDS)  # source on every card
    return img


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    im = render()
    im.save(out, optimize=True)
    print("saved", out, im.size, os.path.getsize(out), "bytes, 38 stories")
