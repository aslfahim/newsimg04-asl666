#!/usr/bin/env python3
"""Render entry.png for news-image-20261204 (@asl666).

Design: ADVENT CALENDAR / WALL CALENDAR — "THE FOURTH OF DECEMBER".
A December wall-calendar page: 24 numbered doors, each opened door reveals
stories of Friday 4 December 2026; door 4 is the hero (Kyiv day of mourning).
A December calendar strip across the top has the 4th circled in red.
Palette: deep green / red / gold on cream paper. 1024x1024, deterministic.
Run: python3 gen_image.py  -> writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
CREAM = (247, 240, 220)
PAPER = (250, 244, 228)
GREEN = (18, 77, 43)
GREEN_DK = (11, 55, 30)
RED = (139, 26, 26)
RED_DK = (110, 18, 18)
GOLD = (201, 162, 39)
GOLD_LT = (232, 196, 90)
INK = (32, 28, 22)
MUTED = (96, 88, 70)
DOOR_BG = (255, 251, 240)
DOOR_LINE = (201, 162, 39)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSerif-Bold.ttf", 46)
F_SUB = font("DejaVuSans-Bold.ttf", 19)
F_STRIP = font("DejaVuSans-Bold.ttf", 15)
F_DAY = font("DejaVuSans-Bold.ttf", 13)
F_TAG = font("DejaVuSans-Bold.ttf", 11)
F_NUM = font("DejaVuSans-Bold.ttf", 15)
F_BODY = font("DejaVuSans.ttf", 12)
F_BODY_B = font("DejaVuSans-Bold.ttf", 12)
F_HERO = font("DejaVuSans.ttf", 15)
F_HERO_B = font("DejaVuSans-Bold.ttf", 15)
F_FOOT = font("DejaVuSans.ttf", 13)
F_FOOT_B = font("DejaVuSans-Bold.ttf", 13)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# (door number, continent tag, [stories]) — every story first reported
# Friday 4 December 2026; headline items verified against primary outlets.
DOORS = [
    (1, "EUROPE", [
        "Berlin summons Russia's ambassador; pledges more IRIS-T missiles to Ukraine",
        "EU states agree a solidarity pool: 30,000 asylum relocations or \u20ac600m for 2027",
    ]),
    (2, "EUROPE", [
        "Serbia: Vucic's party votes to boycott the 27 December presidential election",
        "Estonia closes its border with Russia over alleged sabotage and arson plots",
    ]),
    (3, "EUROPE", [
        "France records its hottest year ever in 2026",
        "Gaia telescope maps the Milky Way in record detail; 23 dormant black holes found",
    ]),
    (4, "EUROPE", [
        "KYIV HOLDS A DAY OF MOURNING for 13 killed in Russian strikes; a shopping mall hit, 4 dead",
    ]),
    (5, "EUROPE", [
        "Manchester's Co-op Live arena evacuated after a suspected CS spray",
        "Extreme summer weather cost the EU \u20ac112bn this year — double last year's total",
    ]),
    (6, "EUROPE", [
        "Lavrov claims a recording of Burnham and Macron is authentic; London and Paris deny it",
        "Number of billionaires hits a record high, banking giant says",
    ]),
    (7, "AMERICAS", [
        "Venezuela's exiled opposition leader Edmundo Gonzalez returns home after two years",
        "Trump signs the permitting overhaul and uses the ceremony to promote Keystone XL",
    ]),
    (8, "AMERICAS", [
        "US November jobs report due; forecasts 86,000\u201392,000 new jobs",
        "Mercosur summit in Montevideo; Milei takes the chair amid a row with Brazil",
    ]),
    (9, "AMERICAS", [
        "Mexico's government captures 13 officials and probes links to criminal groups",
        "Ex-US national security adviser John Bolton due to be sentenced in Maryland",
    ]),
    (10, "AMERICAS", [
        "Cubans brave waves and police to scavenge goods from a sunken cargo ship",
        "Football: Newcastle beat Manchester United 2\u20131, Harvey Barnes with a brace",
    ]),
    (11, "AMERICAS", [
        "Football: Barcelona beat Atletico Madrid 2\u20131",
        "Tiger Woods returns to competition at the Hero World Challenge",
    ]),
    (12, "AMERICAS", [
        "NBA: Sacramento Kings dismiss Doug Christie amid a 2\u201319 start",
        "Carney ditches Canada's 2030 emissions target as MPs fast-track infrastructure",
    ]),
    (13, "MID EAST", [
        "Iran says more tankers have hit sea mines; Hormuz standoff deepens",
        "About 500 international troops slated for Gaza within two months as a stabilisation force",
    ]),
    (14, "MID EAST", [
        "Saudis shoot down a Houthi missile; attack on a Saudi naval base kills four officers",
        "Flydubai resumes service to Israel after two months halted",
    ]),
    (15, "MID EAST", [
        "Israel coalition turmoil: six MPs defect from Bennett's party to talk with Eisenkot",
        "Duterte's crimes-against-humanity trial at The Hague, day 5; Maria Ressa testified",
    ]),
    (16, "ASIA", [
        "India surprises with a half-point rate hike: repo rate lifted to 6% as inflation tops 6%",
        "Kim Jong Un returns home by train after a state visit to China, having met Xi Jinping",
    ]),
    (17, "ASIA", [
        "Sara Duterte takes the stand in the Philippines",
        "Nikkei tops 62,000, then turns lower; Kospi touches a bull market, then slips",
    ]),
    (18, "ASIA", [
        "Hong Kong: ex-husband and ex-in-laws of socialite Abby Choi found guilty of murder",
        "World chess title, Game 9: Sindarov leads 5\u20133",
    ]),
    (19, "ASIA", [
        "Nepal announces 3,915 missing, presumed dead; flood death toll reaches 5,366",
        "India's Lok Sabha passes bills for 33% women's reservation in legislatures",
    ]),
    (20, "ASIA", [
        "Oil falls: Brent down $2.39 to $92.94, WTI down $2.63 to $84.36",
        "US crude inventory approaches a 1982 record low",
    ]),
    (21, "AFRICA", [
        "Kampala bids farewell to Chameleone: requiem and free tribute concert",
        "Hakimi and Chawinga named Africa's 2026 Players of the Year",
    ]),
    (22, "AFRICA", [
        "Nigeria promotes 98 senior army officers to Major General and Brigadier General",
        "Ex-Kenyan president Uhuru Kenyatta joins a Ghana summit on Africa's changing role",
    ]),
    (23, "OCEANIA", [
        "Sydney's first big heatwave of the season",
        "Strongest El Ni\u00f1o on record to peak in December\u2013January, UN warns",
    ]),
    (24, "TECH", [
        "Nvidia CEO Jensen Huang testifies in his first televised Senate hearing",
        "Bitcoin suffers its sharpest daily sell-off in four years",
    ]),
]

TAG_COLOR = {
    "EUROPE": (30, 90, 160),
    "AMERICAS": (158, 74, 10),
    "MID EAST": (120, 40, 120),
    "ASIA": (150, 30, 30),
    "AFRICA": (30, 120, 80),
    "OCEANIA": (20, 110, 130),
    "TECH": (90, 90, 90),
}


def draw_star(d, cx, cy, r, color):
    pts = []
    import math
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=color)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # --- subtle paper frame ---
    d.rectangle([0, 0, W - 1, H - 1], outline=GOLD, width=4)
    d.rectangle([8, 8, W - 9, H - 9], outline=(GOLD[0], GOLD[1], GOLD[2]), width=1)

    # --- header band ---
    d.rectangle([12, 12, W - 13, 104], fill=GREEN)
    d.rectangle([12, 12, W - 13, 104], outline=GOLD, width=2)
    draw_star(d, 52, 58, 16, GOLD_LT)
    draw_star(d, W - 52, 58, 16, GOLD_LT)
    title = "THE FOURTH OF DECEMBER"
    tw = d.textlength(title, font=F_TITLE)
    d.text(((W - tw) / 2, 20), title, font=F_TITLE, fill=GOLD_LT)
    sub = "FRIDAY  \u00b7  4 DECEMBER 2026  \u00b7  THE WORLD IN ONE DAY"
    sw = d.textlength(sub, font=F_SUB)
    d.text(((W - sw) / 2, 72), sub, font=F_SUB, fill=(250, 244, 228))

    # --- December calendar strip ---
    sy = 116
    label = "DECEMBER 2026"
    d.text((20, sy + 2), label, font=F_STRIP, fill=GREEN_DK)
    # 31 day boxes
    box_w, box_h, gap = 24, 24, 2
    total = 31 * box_w + 30 * gap
    x0 = W - 20 - total
    for day in range(1, 32):
        x = x0 + (day - 1) * (box_w + gap)
        if day == 4:
            d.rectangle([x, sy, x + box_w, sy + box_h], fill=RED,
                        outline=GOLD, width=2)
            t = str(day)
            twd = d.textlength(t, font=F_DAY)
            d.text((x + (box_w - twd) / 2, sy + 4), t, font=F_DAY,
                   fill=(255, 255, 255))
        else:
            d.rectangle([x, sy, x + box_w, sy + box_h], fill=DOOR_BG,
                        outline=DOOR_LINE, width=1)
            t = str(day)
            twd = d.textlength(t, font=F_DAY)
            d.text((x + (box_w - twd) / 2, sy + 4), t, font=F_DAY, fill=INK)

    # --- doors grid: 4 cols x 6 rows ---
    gx, gy = 14, 152
    cols, rows = 4, 6
    gap = 8
    dw = (W - 2 * gx - (cols - 1) * gap) // cols
    gh = (972 - gy - (rows - 1) * gap) // rows
    for idx, (num, tag, stories) in enumerate(DOORS):
        r, c = divmod(idx, cols)
        x = gx + c * (dw + gap)
        y = gy + r * (gh + gap)
        hero = (num == 4)
        if hero:
            d.rectangle([x, y, x + dw, y + gh], fill=RED, outline=GOLD, width=3)
            # number badge
            d.ellipse([x + 8, y + 8, x + 30, y + 30], fill=GOLD)
            t = "4"
            twd = d.textlength(t, font=F_NUM)
            d.text((x + 19 - twd / 2, y + 10), t, font=F_NUM, fill=RED_DK)
            d.text((x + 38, y + 11), "EUROPE \u2014 TODAY", font=F_TAG,
                   fill=GOLD_LT)
            # hero story, larger
            max_w = dw - 20
            lines = wrap(d, stories[0], F_HERO, max_w)
            yy = y + 38
            for ln in lines:
                d.text((x + 10, yy), ln, font=F_HERO, fill=(255, 244, 220))
                yy += 19
            d.text((x + 10, y + gh - 22), "\u2605  the day itself  \u2605",
                   font=F_TAG, fill=GOLD_LT)
            continue
        # normal door
        d.rectangle([x, y, x + dw, y + gh], fill=DOOR_BG, outline=DOOR_LINE, width=1)
        d.rectangle([x, y, x + dw, y + 26], fill=(238, 228, 200))
        d.line([x, y + 26, x + dw, y + 26], fill=DOOR_LINE, width=1)
        # number badge
        d.ellipse([x + 6, y + 4, x + 24, y + 22], fill=GREEN)
        t = str(num)
        twd = d.textlength(t, font=F_NUM)
        d.text((x + 15 - twd / 2, y + 5), t, font=F_NUM, fill=(255, 255, 255))
        # continent tag
        tc = TAG_COLOR[tag]
        d.text((x + 30, y + 7), tag, font=F_TAG, fill=tc)
        # stories
        max_w = dw - 16
        yy = y + 32
        for si, story in enumerate(stories):
            lines = wrap(d, story, F_BODY, max_w - 10)
            d.text((x + 8, yy), "\u25b8", font=F_BODY_B, fill=RED)
            for ln in lines:
                d.text((x + 18, yy), ln, font=F_BODY, fill=INK)
                yy += 15
            yy += 2
            if si == 0 and len(stories) > 1:
                d.line([x + 18, yy - 1, x + dw - 10, yy - 1],
                       fill=(220, 210, 185), width=1)

    # --- footer ---
    fy = 982
    d.line([20, fy, W - 20, fy], fill=GOLD, width=2)
    foot = "47 stories  \u00b7  6 continents  \u00b7  every story first reported Friday 4 December 2026"
    fw = d.textlength(foot, font=F_FOOT_B)
    d.text(((W - fw) / 2, fy + 8), foot, font=F_FOOT_B, fill=GREEN_DK)

    img.save(OUT, format="PNG")
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
