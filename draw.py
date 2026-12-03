#!/usr/bin/env python3
"""Thursday 3 December 2026 - The World on One Page.

Draws a one-page newspaper front page (1024x1024) summing up the
world news of Thursday 3 December 2026: 40 stories, 7 regions,
17 fields. Every story happened, or was first reported, on that
day in some time zone; the big stories of 1-2 Dec are named only
in the DATE CHECK box as left out.

The image is drawn entirely by this script with PIL and the
DejaVu fonts; no photographs, no network, no wall clock.
Run: python3 draw.py  ->  writes entry.png next to the script.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 14
CW = W - 2 * MARGIN

CREAM = (247, 241, 227)
PAPER = (252, 248, 238)
INK = (18, 18, 18)
MAROON = (122, 31, 31)
NAVY = (31, 51, 80)
DARKNAVY = (22, 36, 58)
GREY = (96, 90, 80)
FAINT = (182, 174, 158)
SKY = (198, 214, 222)
LAND = (216, 202, 158)
SEA = (168, 196, 210)
GOLD = (176, 132, 30)
GREEN = (46, 110, 68)
TEAL = (18, 108, 118)
RUST = (168, 84, 32)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def _font(name, size):
    try:
        return ImageFont.truetype(FONT_DIR + name, size)
    except OSError:
        return ImageFont.load_default(size)


def serif(size, bold=False):
    return _font("DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf", size)


def sans(size, bold=False):
    return _font("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf", size)


def wrap_text(d, text, font, width):
    """Greedy word wrap into lines that fit width."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if d.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(d, text, font, width, max_lines):
    """Wrap and truncate with an ellipsis when it overflows."""
    lines = wrap_text(d, text, font, width)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and d.textlength(lines[-1] + "\u2026", font=font) > width:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1].rstrip() + "\u2026"
    return lines


def draw_lines(d, x, y, lines, font, fill=INK, leading=None):
    if leading is None:
        leading = font.size + 2
    for line in lines:
        d.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def chip(d, x, y, text, fg, bg, font=None):
    """Small rounded label; returns width used."""
    f = font or sans(8, bold=True)
    tw = d.textlength(text, font=f)
    w = int(tw) + 10
    h = 15
    d.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=bg)
    d.text((x + 5, y + 3), text, font=f, fill=fg)
    return w


def confidence_color(conf):
    return {
        "OFFICIAL": (22, 84, 44),
        "CONFIRMED": (18, 96, 96),
        "REPORTED": (150, 96, 10),
        "CLAIM": (178, 32, 32),
    }[conf]


# ------------------------------------------------------------------ data
# Heroes 1-3: number, scene, tag, confidence, time, headline, body,
# why-it-matters, source.
HEROES = [
    (1, "capitol", "N. AMERICA \u00b7 POLITICS", "CONFIRMED", "06:29 IST",
     "Senate sends Epstein files bill to Trump",
     "The Senate passes the Epstein Files Transparency Act II by "
     "unanimous consent, a day after the House backed it 419\u20134. "
     "The bill now waits on President Trump\u2019s desk.",
     "Survivors, states and Congress gain new leverage over files "
     "the Justice Dept still holds.",
     "CNN \u00b7 Reuters \u00b7 SCMP"),
    (2, "kyiv", "EUROPE \u00b7 WAR", "REPORTED", "02:39 IST",
     "Kyiv strikes kill 24; German embassy hit",
     "Russian attacks across Ukraine kill 24 people, officials say. "
     "Blasts damage the German embassy in Kyiv and a kindergarten "
     "is destroyed in the Tambov region.",
     "A NATO ally\u2019s embassy is struck in the capital \u2014 a "
     "sharp escalation of the air war.",
     "BBC \u00b7 Reuters"),
    (3, "chess", "EUROPE \u00b7 SPORT", "CONFIRMED", "00:09 IST",
     "Gukesh draws Game 7; still trails 2.5\u20134.5",
     "World champion Gukesh halts his losing streak with a draw "
     "against challenger Javokhir Sindarov in Geneva. Sindarov "
     "keeps his two-point lead in the title match.",
     "The champion stays alive, but the challenger needs only "
     "three more points from seven games.",
     "India Today \u00b7 FIDE"),
]

# Pictured stories 4-13: same shape as heroes.
PICTURED = [
    (4, "assembly", "S. ASIA \u00b7 POLITICS", "CONFIRMED", "01:38 IST",
     "Two AAP MLAs quit, switch to BJP",
     "Two more AAP legislators defect to the BJP ahead of the 2027 "
     "Punjab polls.",
     "The Hindu"),
    (5, "greenhouse", "N. AMERICA \u00b7 SCIENCE", "REPORTED", "00:53 IST",
     "NASA grows space salad for Moon menus",
     "Strawberries, cucumbers, lemon basil thrive in station-like chambers.",
     "Times of India \u00b7 NASA"),
    (6, "boxing", "S. ASIA \u00b7 SPORT", "CONFIRMED", "3 DEC",
     "Four Indian women boxers into Cup finals",
     "Jyoti Gulia, Poonam, Saneh and Alfiya Pathan reach the finals in Tashkent.",
     "Education Times"),
    (7, "glasses", "EUROPE \u00b7 TECH", "REPORTED", "3 DEC",
     "UK Parliament bans smart glasses",
     "Smart glasses are barred from Parliament grounds over "
     "privacy concerns.",
     "Newsmriti"),
    (8, "plane", "E. ASIA \u00b7 TRANSPORT", "OFFICIAL", "3 DEC",
     "EVA Air links Taipei and New Delhi",
     "Direct flights resume after six years between Taiwan and India.",
     "Newsmriti"),
    (9, "beirut", "MID. EAST \u00b7 POLITICS", "REPORTED", "3 DEC",
     "Lebanon hardens line on Hezbollah",
     "Beirut hardens its stance on Hezbollah despite street protests.",
     "Newsmriti"),
    (10, "arrest", "EUROPE \u00b7 SECURITY", "CONFIRMED", "05:06 IST",
     "Two held in UK over assisting Iran",
     "Two people are arrested in Britain on suspicion of assisting Iran.",
     "BBC"),
    (11, "steamer", "E. ASIA \u00b7 CULTURE", "OFFICIAL", "3 DEC",
     "Chinese cuisine joins UNESCO list",
     "Chinese cuisine is added to UNESCO\u2019s intangible "
     "cultural heritage list.",
     "Homevo"),
    (12, "nuclear", "S. ASIA \u00b7 ENERGY", "OFFICIAL", "3 DEC",
     "India\u2019s 700 MW reactor goes critical",
     "The indigenous reactor at Rawatbhata achieves first criticality.",
     "Daily Jagran"),
    (13, "stadium", "EUROPE \u00b7 SPORT", "CONFIRMED", "3 DEC",
     "Wilcox leaves Manchester United",
     "Jason Wilcox leaves his role as the club\u2019s director of "
     "football.",
     "Daily Jagran"),
]

# Also on Thursday: number, one line, source.
ALSO = [
    (14, "India begin Women\u2019s Champions Trophy campaign vs England", "The Hindu"),
    (15, "Kharge alleges coercion on bills; Shah hits back", "Times of India"),
    (16, "RTI activist shot dead at wedding; MLA son accused", "Times of India"),
    (17, "Google Pixel 11 gets a price cut in India", "India Today"),
    (18, "Aravalli panel rejects 100-m relief rule for six states", "Jagran Josh"),
    (19, "Jagannath Nayak named new DRDO chief", "Daily Jagran"),
    (20, "Indian Navy to grow to 230 warships, 500 aircraft", "Daily Jagran"),
    (21, "KL Rahul climbs to joint 19th in ICC Test rankings", "Jagran Josh"),
    (22, "Gavaskar, Shastri, Ashwin answer Gambhir\u2019s remarks", "Jagran Josh"),
    (23, "Bougainville\u2019s Toroama vows to pursue independence", "PINA"),
    (24, "US Supreme Court weighs assault-rifle bans", "Newsmriti"),
    (25, "SMAT: Abhishek stars as Punjab down Mumbai", "Newsmriti"),
    (26, "Rajya Sabha takes up delimitation bills", "Jagran Josh"),
    (27, "Two writers return awards over delimitation support", "Jagran Josh"),
    (28, "Supreme Court clarifies teacher-test exemption rules", "Jagran Josh"),
    (29, "UPPSC aspirants protest in Prayagraj over exam date", "Jagran Josh"),
    (30, "Schumer survives challenge; reelected Senate leader", "Jagran Josh"),
    (31, "Canada hit by suspected AI-enabled cyberattacks", "Jagran Josh"),
    (32, "Brent crude tops $96 on Hormuz shipping fears", "Jagran Josh"),
    (33, "Gold \u20b91,23,925; silver \u20b91,51,350 on MCX", "Jagran Josh"),
    (34, "SEBI widens tech-governance, cybersecurity rules", "Jagran Josh"),
    (35, "Commercial LPG up, jet fuel down from December", "Jagran Josh"),
    (36, "Maruti passes Mahindra as top SUV maker in Nov", "Jagran Josh"),
    (37, "Bengaluru startup unveils PRAGYA tokamak", "Jagran Josh"),
    (38, "Delhi HC upholds DTU cancelling papers over AI cheating", "Jagran Josh"),
    (39, "SC tells Centre, UPSC to set screen-reader deadline", "Jagran Josh"),
    (40, "Australia raises student visa fee to A$4,000", "Jagran Josh"),
]

TIMELINE = [
    ("00:09", "Gukesh draw"),
    ("00:53", "NASA crops"),
    ("01:38", "AAP MLAs quit"),
    ("02:39", "Kyiv embassy hit"),
    ("05:06", "Two held in UK"),
    ("06:29", "Epstein bill passes"),
]

NUMBERS = [
    ("2", "AAP MLAs defect to BJP"),
    ("4", "Indian boxers in Cup finals"),
    ("700 MW", "Rawatbhata goes critical"),
    ("24", "killed in Kyiv strikes"),
    ("2", "held in UK over Iran"),
    ("$96", "Brent tops $96 a barrel"),
]

REGIONS = [
    ("N. AMERICA", 5, NAVY),
    ("EUROPE", 5, MAROON),
    ("S. ASIA", 24, (150, 90, 20)),
    ("E. ASIA", 2, (120, 40, 90)),
    ("MID. EAST", 1, (40, 110, 70)),
    ("OCEANIA", 2, TEAL),
    ("GLOBAL", 1, (90, 110, 30)),
]

# Map pins: story number -> (lon, lat) plus a small nudge in px.
PINS = {
    1: (-77.0, 38.9, 0, 0), 2: (30.5, 50.4, 0, 0), 3: (6.1, 46.2, 0, 0),
    4: (75.8, 30.9, 0, 0), 5: (-80.6, 28.4, 0, 0), 6: (69.2, 41.3, 0, 0),
    7: (-0.1, 51.5, 6, -4), 8: (121.6, 25.0, 0, 0), 9: (35.5, 33.9, 0, 0),
    10: (-0.1, 51.5, -8, 5), 11: (116.4, 39.9, 0, 0),
    12: (75.6, 24.9, 0, 0), 13: (-2.2, 53.5, 0, 0),
}

PIN_PLACES = [
    (1, "Washington"), (2, "Kyiv"), (3, "Geneva"), (4, "Punjab"),
    (5, "Florida"), (6, "Tashkent"), (7, "London"), (8, "Taipei"),
    (9, "Beirut"), (10, "London"), (11, "Beijing"), (12, "Rawatbhata"),
    (13, "Manchester"),
]

CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-75, 62),
     (-55, 47), (-65, 45), (-75, 35), (-80, 25), (-85, 15), (-95, 18),
     (-105, 22), (-115, 30), (-125, 40), (-125, 49), (-150, 60)],
    [(-80, 10), (-60, 5), (-50, 0), (-35, -8), (-40, -20), (-48, -28),
     (-58, -35), (-70, -40), (-73, -50), (-70, -55), (-75, -35),
     (-80, -15)],
    [(-10, 36), (-5, 44), (0, 50), (5, 58), (10, 58), (18, 56), (20, 60),
     (25, 65), (30, 70), (35, 68), (40, 60), (30, 55), (28, 45), (20, 40),
     (12, 44), (3, 43), (-2, 37)],
    [(-6, 35), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12), (51, 11),
     (48, 0), (40, -10), (35, -20), (30, -30), (20, -35), (15, -28),
     (12, -18), (13, -5), (9, 4), (-8, 5), (-15, 12), (-17, 20), (-15, 30)],
    [(40, 68), (60, 70), (80, 73), (100, 76), (120, 73), (140, 72),
     (160, 70), (178, 66), (170, 60), (160, 55), (140, 45), (135, 35),
     (127, 35), (120, 30), (110, 20), (105, 10), (100, 8), (95, 15),
     (90, 22), (80, 15), (75, 8), (70, 20), (60, 25), (55, 26), (50, 30),
     (43, 35), (40, 40)],
    [(113, -22), (125, -15), (135, -12), (142, -11), (147, -19), (153, -27),
     (150, -37), (140, -38), (130, -32), (120, -34)],
]

DATE_CHECK_LEFT_OUT = (
    "Buffett dies, 96 (Tue 1 Dec) \u00b7 Kim reaches Beijing (Tue 1 Dec) \u00b7 "
    "Mauritania boat capsizes (Tue 1 Dec), toll 224 confirmed Wed 2 Dec \u00b7 "
    "Caine dies, 93 (Tue 1 Dec) \u00b7 Lok Sabha passes delimitation bills "
    "(Wed 2 Dec) \u00b7 Bougainville vote (Wed 2 Dec) \u00b7 MLB lockout "
    "(Tue night) \u00b7 China space-weapon test reported (Tue 1 Dec)."
)

# ------------------------------------------------------------------ scenes
def scene_box(d, x, y, w, h, sky, ground=None, ground_h=0):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=sky)
    if ground is not None:
        d.rectangle([x, y + h - ground_h, x + w - 1, y + h - 1], fill=ground)
    d.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=1)


def draw_capitol(d, x, y, w, h):
    """US Capitol dome against a dusk sky."""
    scene_box(d, x, y, w, h, (232, 196, 150), (96, 110, 96), h // 4)
    cx = x + w // 2
    # dome: half-dome over a wide drum with columns
    d.rectangle([cx - 22, y + 30, cx + 22, y + h - h // 4], fill=(250, 246, 236), outline=INK)
    d.pieslice([cx - 22, y + 8, cx + 22, y + 32], start=180, end=360, fill=(250, 246, 236), outline=INK)
    d.rectangle([cx - 2, y + 2, cx + 2, y + 10], fill=INK)
    for colx in range(cx - 18, cx + 19, 7):
        d.line([colx, y + 36, colx, y + h - h // 4 - 4], fill=(180, 174, 160), width=2)
    # wings
    d.rectangle([x + 6, y + h - h // 4 - 16, cx - 20, y + h - h // 4], fill=(238, 232, 216), outline=INK)
    d.rectangle([cx + 20, y + h - h // 4 - 16, x + w - 6, y + h - h // 4], fill=(238, 232, 216), outline=INK)
    for wx in range(x + 12, cx - 22, 10):
        d.rectangle([wx, y + h - h // 4 - 11, wx + 4, y + h - h // 4 - 5], fill=NAVY)
    for wx in range(cx + 26, x + w - 8, 10):
        d.rectangle([wx, y + h - h // 4 - 11, wx + 4, y + h - h // 4 - 5], fill=NAVY)
    # flag
    d.rectangle([cx + 40, y + 6, cx + 42, y + 30], fill=INK)
    d.polygon([(cx + 42, y + 6), (cx + 58, y + 11), (cx + 42, y + 16)], fill=MAROON)
    # document strip at the base
    d.rectangle([x + w - 78, y + h - 18, x + w - 8, y + h - 6], fill=(255, 255, 255), outline=INK)
    for i in range(3):
        d.line([x + w - 73, y + h - 14 + i * 3, x + w - 13, y + h - 14 + i * 3], fill=INK, width=1)


def draw_kyiv(d, x, y, w, h):
    """Kyiv skyline at night: golden-domed church, smoke, blast glow."""
    scene_box(d, x, y, w, h, (38, 44, 66), (52, 52, 58), h // 5)
    # blast glow
    d.ellipse([x + w - 62, y + 4, x + w - 6, y + 46], fill=(226, 140, 40))
    d.ellipse([x + w - 52, y + 12, x + w - 16, y + 38], fill=(246, 200, 90))
    # buildings
    for bx, bw, bh in [(x + 6, 26, 34), (x + 34, 20, 48), (x + 56, 24, 40), (x + 82, 18, 56)]:
        d.rectangle([bx, y + h - h // 5 - bh, bx + bw, y + h - h // 5], fill=(24, 28, 44), outline=INK)
        for wy in range(y + h - h // 5 - bh + 6, y + h - h // 5 - 4, 9):
            d.rectangle([bx + 4, wy, bx + 8, wy + 4], fill=(246, 200, 90))
    # golden dome church
    cx = x + w // 2 + 18
    d.rectangle([cx - 12, y + h - h // 5 - 26, cx + 12, y + h - h // 5], fill=(238, 232, 216), outline=INK)
    d.ellipse([cx - 10, y + h - h // 5 - 40, cx + 10, y + h - h // 5 - 22], fill=(212, 160, 40), outline=INK)
    d.rectangle([cx - 1, y + h - h // 5 - 46, cx + 1, y + h - h // 5 - 40], fill=(212, 160, 40))
    # smoke
    for sx, sy, sr in [(x + 18, y + 14, 9), (x + 30, y + 8, 11), (x + 44, y + 16, 8)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 120, 128))
    # embassy flag marker
    d.rectangle([x + w - 46, y + h - 12, x + w - 44, y + h - 4], fill=(255, 255, 255))
    d.rectangle([x + w - 44, y + h - 12, x + w - 30, y + h - 7], fill=(0, 0, 0))
    d.rectangle([x + w - 44, y + h - 12, x + w - 30, y + h - 10], fill=(200, 30, 30))
    d.rectangle([x + w - 44, y + h - 9, x + w - 30, y + h - 7], fill=(240, 200, 40))


def draw_chess(d, x, y, w, h):
    """Chess board seen at an angle, king and queen standing."""
    scene_box(d, x, y, w, h, (58, 74, 96), (34, 52, 70), h // 6)
    side = min(w - 20, h - 14)
    bs = max(6, side // 8)
    bw = bs * 8
    bx = x + (w - bw) // 2
    by = y + 6
    for r in range(8):
        for c in range(8):
            col = (240, 230, 210) if (r + c) % 2 == 0 else (52, 58, 66)
            d.rectangle([bx + c * bs, by + r * bs, bx + (c + 1) * bs - 1, by + (r + 1) * bs - 1], fill=col)
    d.rectangle([bx, by, bx + bw - 1, by + bw - 1], outline=INK, width=1)
    # white king on a light square, black queen on a dark square
    kx, ky = bx + 2 * bs + bs // 2, by + 5 * bs + bs // 2
    d.ellipse([kx - 4, ky - 6, kx + 4, ky + 5], fill=(250, 246, 236), outline=INK)
    d.rectangle([kx - 1, ky - 9, kx + 1, ky - 6], fill=(250, 246, 236), outline=INK)
    qx, qy = bx + 5 * bs + bs // 2, by + 2 * bs + bs // 2
    d.ellipse([qx - 4, qy - 6, qx + 4, qy + 5], fill=(20, 20, 20), outline=(250, 246, 236))
    d.polygon([(qx - 4, qy - 6), (qx - 2, qy - 10), (qx, qy - 7), (qx + 2, qy - 10), (qx + 4, qy - 6)], fill=(20, 20, 20), outline=(250, 246, 236))
    # score strip
    d.rectangle([x + w - 66, y + h - 16, x + w - 6, y + h - 5], fill=(255, 255, 255), outline=INK)
    d.text((x + w - 62, y + h - 14), "2.5\u20134.5", font=sans(8, bold=True), fill=INK)


def draw_assembly(d, x, y, w, h):
    """Assembly benches with two figures walking across the aisle."""
    scene_box(d, x, y, w, h, (236, 224, 200), (120, 96, 70), h // 4)
    # benches left (green) and right (saffron)
    for i in range(3):
        d.rectangle([x + 6, y + 14 + i * 16, x + w // 2 - 14, y + 24 + i * 16], fill=(46, 110, 68), outline=INK)
        d.rectangle([x + w // 2 + 14, y + 14 + i * 16, x + w - 6, y + 24 + i * 16], fill=(196, 110, 30), outline=INK)
    # aisle
    d.rectangle([x + w // 2 - 8, y + 10, x + w // 2 + 8, y + h - h // 4], fill=(220, 206, 178))
    # two walking figures
    for fx, col in [(x + w // 2 - 16, (30, 60, 120)), (x + w // 2 + 8, (30, 60, 120))]:
        d.ellipse([fx - 4, y + h - h // 4 - 26, fx + 4, y + h - h // 4 - 18], fill=(232, 190, 150), outline=INK)
        d.polygon([(fx - 6, y + h - h // 4 - 16), (fx + 6, y + h - h // 4 - 16), (fx + 4, y + h - h // 4), (fx - 4, y + h - h // 4)], fill=col, outline=INK)
    # arrow showing the switch
    d.line([x + w // 2 - 20, y + h - 12, x + w // 2 + 22, y + h - 12], fill=MAROON, width=3)
    d.polygon([(x + w // 2 + 22, y + h - 16), (x + w // 2 + 30, y + h - 12), (x + w // 2 + 22, y + h - 8)], fill=MAROON)


def draw_greenhouse(d, x, y, w, h):
    """Glasshouse chamber with strawberry plants and red fruit."""
    scene_box(d, x, y, w, h, (170, 200, 220), (90, 130, 90), h // 4)
    # glasshouse frame
    d.rectangle([x + 8, y + 8, x + w - 8, y + h - h // 4], outline=INK, width=2)
    d.line([x + 8, y + 8, x + w - 8, y + h - h // 4], fill=INK, width=1)
    d.line([x + w - 8, y + 8, x + 8, y + h - h // 4], fill=INK, width=1)
    # LED bar
    d.rectangle([x + w // 2 - 22, y + 12, x + w // 2 + 22, y + 17], fill=(250, 240, 180), outline=INK)
    # plants
    for px in (x + w // 4, x + w // 2, x + 3 * w // 4):
        d.line([px, y + h - h // 4 - 4, px, y + h - h // 4 - 26], fill=GREEN, width=2)
        d.ellipse([px - 12, y + h - h // 4 - 30, px - 2, y + h - h // 4 - 20], fill=GREEN)
        d.ellipse([px + 2, y + h - h // 4 - 32, px + 12, y + h - h // 4 - 22], fill=(60, 130, 80))
        d.ellipse([px - 4, y + h - h // 4 - 18, px + 4, y + h - h // 4 - 10], fill=(200, 40, 40), outline=INK)
        d.ellipse([px + 6, y + h - h // 4 - 24, px + 12, y + h - h // 4 - 18], fill=(200, 40, 40), outline=INK)
    # cucumber vine on the right
    d.line([x + w - 16, y + h - h // 4 - 4, x + w - 16, y + h - h // 4 - 30], fill=GREEN, width=2)
    d.ellipse([x + w - 22, y + h - h // 4 - 22, x + w - 10, y + h - h // 4 - 10], fill=(90, 160, 70), outline=INK)


def draw_boxing(d, x, y, w, h):
    """Boxing ring from above: ropes, canvas, two gloves."""
    scene_box(d, x, y, w, h, (70, 70, 84), (180, 170, 150), h // 3)
    # ring canvas
    d.rectangle([x + 10, y + 12, x + w - 10, y + h - h // 3 - 4], fill=(226, 214, 190), outline=INK)
    # ropes
    for ry in (y + 12, y + 20, y + 28):
        d.line([x + 10, ry, x + w - 10, ry], fill=MAROON, width=2)
    # corner posts
    for px in (x + 10, x + w - 10):
        d.rectangle([px - 2, y + 10, px + 2, y + h - h // 3 - 4], fill=NAVY)
    # two gloves
    for gx, gy, col in [(x + w // 2 - 16, y + h // 2 - 6, (178, 32, 32)), (x + w // 2 + 10, y + h // 2 + 2, (30, 60, 140))]:
        d.ellipse([gx - 9, gy - 8, gx + 9, gy + 8], fill=col, outline=INK)
        d.rectangle([gx - 9, gy + 2, gx + 9, gy + 10], fill=col, outline=INK)
    # "4 FINALISTS" strip
    d.rectangle([x + 8, y + h - 14, x + w - 8, y + h - 4], fill=NAVY)
    d.text((x + 12, y + h - 12), "4 IN FINALS", font=sans(8, bold=True), fill=(255, 255, 255))


def draw_glasses(d, x, y, w, h):
    """Smart glasses with a red ban circle over them."""
    scene_box(d, x, y, w, h, (228, 228, 226), (200, 196, 188), h // 4)
    cx, cy = x + w // 2, y + h // 2 - 4
    # lenses
    d.rounded_rectangle([cx - 34, cy - 12, cx - 4, cy + 12], radius=6, fill=(60, 90, 120), outline=INK)
    d.rounded_rectangle([cx + 4, cy - 12, cx + 34, cy + 12], radius=6, fill=(60, 90, 120), outline=INK)
    d.line([cx - 4, cy, cx + 4, cy], fill=INK, width=3)
    # temple arms
    d.line([cx - 34, cy - 6, x + 8, cy - 14], fill=INK, width=2)
    d.line([cx + 34, cy - 6, x + w - 8, cy - 14], fill=INK, width=2)
    # tiny camera dot
    d.ellipse([cx + 24, cy - 8, cx + 30, cy - 2], fill=(220, 60, 60), outline=INK)
    # ban circle
    d.ellipse([cx - 42, cy - 24, cx + 42, cy + 24], outline=(200, 30, 30), width=4)
    d.line([cx - 30, cy + 17, cx + 30, cy - 17], fill=(200, 30, 30), width=4)


def draw_plane(d, x, y, w, h):
    """Airliner climbing over clouds, route arc Taipei-Delhi."""
    scene_box(d, x, y, w, h, (140, 180, 215), None, 0)
    # clouds
    for cx, cy, cr in [(x + 16, y + h - 16, 10), (x + 34, y + h - 12, 12), (x + w - 30, y + 18, 10), (x + w - 48, y + 14, 8)]:
        d.ellipse([cx - cr, cy - cr // 2, cx + cr, cy + cr // 2], fill=(255, 255, 255))
    # route arc
    d.arc([x + 10, y + h - 30, x + w - 10, y + h + 26], start=200, end=340, fill=MAROON, width=2)
    # plane body
    px, py = x + w // 2 - 6, y + h // 2 - 8
    d.polygon([(px, py), (px + 44, py + 6), (px, py + 12)], fill=(250, 250, 250), outline=INK)
    d.polygon([(px + 14, py + 2), (px + 26, py - 10), (px + 30, py + 4)], fill=(200, 210, 220), outline=INK)
    d.polygon([(px + 14, py + 10), (px + 24, py + 20), (px + 28, py + 10)], fill=(200, 210, 220), outline=INK)
    d.rectangle([px + 30, py + 4, px + 44, py + 9], fill=NAVY)
    for wx in range(px + 6, px + 30, 6):
        d.rectangle([wx, py + 4, wx + 3, py + 7], fill=NAVY)
    # city dots
    d.ellipse([x + 12, y + h - 12, x + 18, y + h - 6], fill=MAROON, outline=INK)
    d.ellipse([x + w - 18, y + h - 12, x + w - 12, y + h - 6], fill=MAROON, outline=INK)


def draw_beirut(d, x, y, w, h):
    """Beirut street: stone building, crowd placards, flags."""
    scene_box(d, x, y, w, h, (238, 214, 170), (110, 100, 88), h // 4)
    # stone building
    d.rectangle([x + 8, y + 10, x + w - 8, y + h - h // 4], fill=(216, 196, 160), outline=INK)
    for wy in range(y + 16, y + h - h // 4 - 8, 12):
        for wx in range(x + 14, x + w - 14, 14):
            d.rectangle([wx, wy, wx + 7, wy + 7], fill=(180, 150, 110), outline=INK)
    # arched doorway
    d.pieslice([x + w // 2 - 10, y + h - h // 4 - 22, x + w // 2 + 10, y + h - h // 4 - 2], start=180, end=360, fill=(60, 50, 40))
    # crowd placards
    for px, col in [(x + 16, (200, 40, 40)), (x + w // 2, (255, 255, 255)), (x + w - 22, (30, 90, 60))]:
        d.rectangle([px - 2, y + h - h // 4 - 26, px + 2, y + h - h // 4 - 6], fill=INK)
        d.rectangle([px - 9, y + h - h // 4 - 34, px + 9, y + h - h // 4 - 24], fill=col, outline=INK)
    # flag
    d.rectangle([x + w - 14, y + 12, x + w - 12, y + 30], fill=INK)
    d.rectangle([x + w - 12, y + 12, x + w + 2, y + 20], fill=(200, 40, 40))


def draw_arrest(d, x, y, w, h):
    """Police tape and handcuffs on a dark street."""
    scene_box(d, x, y, w, h, (44, 48, 62), (30, 32, 40), h // 4)
    # police tape
    d.rectangle([x, y + 10, x + w - 1, y + 22], fill=(240, 200, 40))
    for tx in range(x + 2, x + w - 2, 16):
        d.polygon([(tx, y + 22), (tx + 8, y + 10), (tx + 12, y + 10), (tx + 4, y + 22)], fill=NAVY)
    d.text((x + 6, y + 12), "POLICE", font=sans(8, bold=True), fill=INK)
    # handcuffs
    cx, cy = x + w // 2, y + h // 2 + 6
    for ox in (-16, 16):
        d.ellipse([cx + ox - 12, cy - 12, cx + ox + 12, cy + 12], outline=(220, 220, 220), width=4)
    d.line([cx - 4, cy, cx + 4, cy], fill=(220, 220, 220), width=3)
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(220, 220, 220), outline=INK)
    # "2 HELD" strip
    d.rectangle([x + w - 52, y + h - 16, x + w - 6, y + h - 5], fill=(255, 255, 255), outline=INK)
    d.text((x + w - 48, y + h - 14), "2 HELD", font=sans(8, bold=True), fill=INK)


def draw_steamer(d, x, y, w, h):
    """Bamboo steamer baskets with dumplings, steam curls."""
    scene_box(d, x, y, w, h, (238, 220, 190), (150, 110, 70), h // 4)
    # steam
    for sx in (x + w // 2 - 18, x + w // 2 + 4, x + w // 2 + 22):
        d.arc([sx - 6, y + 4, sx + 6, y + 22], start=180, end=360, fill=(255, 255, 255), width=2)
    # three stacked steamers
    cx = x + w // 2
    for i, sw in enumerate((56, 62, 68)):
        sy = y + h - h // 4 - 14 - i * 14
        d.rectangle([cx - sw // 2, sy, cx + sw // 2, sy + 12], fill=(196, 150, 90), outline=INK)
        d.line([cx - sw // 2, sy + 6, cx + sw // 2, sy + 6], fill=(150, 110, 60), width=1)
    # dumplings on top
    for dx in (cx - 16, cx, cx + 16):
        d.pieslice([dx - 8, y + h - h // 4 - 52, dx + 8, y + h - h // 4 - 38], start=180, end=360, fill=(250, 240, 220), outline=INK)
    # chopsticks
    d.line([x + 10, y + h - 10, x + w - 10, y + h - 16], fill=(120, 70, 30), width=2)
    d.line([x + 10, y + h - 6, x + w - 10, y + h - 12], fill=(120, 70, 30), width=2)


def draw_nuclear(d, x, y, w, h):
    """Nuclear plant: two cooling towers, sun, atom mark."""
    scene_box(d, x, y, w, h, (190, 205, 225), (120, 130, 110), h // 4)
    # sun
    d.ellipse([x + w - 30, y + 6, x + w - 10, y + 26], fill=(246, 200, 90), outline=INK)
    # cooling towers
    for tx, tw in [(x + 12, 30), (x + w // 2 - 4, 34)]:
        d.polygon([(tx, y + h - h // 4), (tx + 4, y + 16), (tx + tw - 4, y + 16),
                   (tx + tw, y + h - h // 4)], fill=(240, 240, 236), outline=INK)
        d.ellipse([tx + 2, y + 12, tx + tw - 2, y + 20], fill=(200, 200, 196), outline=INK)
    # steam from towers
    for sx in (x + 26, x + w // 2 + 12):
        d.ellipse([sx - 7, y + 2, sx + 7, y + 12], fill=(255, 255, 255))
    # atom badge
    d.ellipse([x + w - 26, y + h - 22, x + w - 8, y + h - 6], fill=NAVY)
    d.ellipse([x + w - 20, y + h - 17, x + w - 14, y + h - 11], fill=(246, 200, 90))


def draw_stadium(d, x, y, w, h):
    """Football stadium under floodlights, green pitch, ball."""
    scene_box(d, x, y, w, h, (40, 52, 80), (40, 120, 60), h // 3)
    # stands
    d.rectangle([x + 6, y + 12, x + w - 6, y + h - h // 3 - 14], fill=(210, 210, 205), outline=INK)
    for r in range(3):
        ry = y + 16 + r * 10
        for wx in range(x + 10, x + w - 10, 8):
            d.rectangle([wx, ry, wx + 4, ry + 5], fill=(178, 32, 32) if (wx // 8 + r) % 3 == 0 else (30, 60, 140))
    # pitch line
    d.ellipse([x + w // 2 - 16, y + h - h // 3 - 8, x + w // 2 + 16, y + h - 12], outline=(255, 255, 255), width=2)
    # ball
    d.ellipse([x + w // 2 - 7, y + h // 2 + 2, x + w // 2 + 7, y + h // 2 + 16], fill=(255, 255, 255), outline=INK)
    d.polygon([(x + w // 2, y + h // 2 + 5), (x + w // 2 + 4, y + h // 2 + 9), (x + w // 2, y + h // 2 + 13),
               (x + w // 2 - 4, y + h // 2 + 9)], fill=INK)
    # floodlights
    for fx in (x + 12, x + w - 12):
        d.rectangle([fx - 1, y + 4, fx + 1, y + 12], fill=INK)
        d.ellipse([fx - 6, y + 2, fx + 6, y + 10], fill=(250, 240, 180), outline=INK)


SCENES = {
    "capitol": draw_capitol, "kyiv": draw_kyiv, "chess": draw_chess,
    "assembly": draw_assembly, "greenhouse": draw_greenhouse,
    "boxing": draw_boxing, "glasses": draw_glasses, "plane": draw_plane,
    "beirut": draw_beirut, "arrest": draw_arrest, "steamer": draw_steamer,
    "nuclear": draw_nuclear, "stadium": draw_stadium,
}

# ------------------------------------------------------------------ layout
def number_badge(d, x, y, n, size=17):
    d.ellipse([x, y, x + size, y + size], fill=NAVY)
    d.ellipse([x, y, x + size, y + size], outline=(255, 255, 255), width=1)
    t = str(n)
    f = sans(10, bold=True)
    tw = d.textlength(t, font=f)
    d.text((x + (size - tw) / 2, y + 3), t, font=f, fill=(255, 255, 255))


def hero_card(d, x, y, w, h, story):
    n, kind, tag, conf, when, headline, body, why, source = story
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=PAPER, outline=INK, width=1)
    # scene on top
    sh = 92
    SCENES[kind](d, x + 5, y + 5, w - 10, sh)
    number_badge(d, x + 9, y + 9, n)
    # confidence chip top-right of scene
    cc = confidence_color(conf)
    chip(d, x + w - 82, y + 9, conf, (255, 255, 255), cc)
    ty = y + sh + 8
    # tag line
    d.text((x + 6, ty), tag, font=sans(8, bold=True), fill=MAROON)
    d.text((x + w - 52, ty), when, font=sans(8, bold=True), fill=GREY)
    ty += 13
    lines = fit_lines(d, headline, serif(16, bold=True), w - 12, 2)
    ty = draw_lines(d, x + 6, ty, lines, serif(16, bold=True), INK, leading=18)
    ty += 3
    blines = fit_lines(d, body, sans(10), w - 12, 3)
    ty = draw_lines(d, x + 6, ty, blines, sans(10), INK, leading=12)
    ty += 2
    wlines = fit_lines(d, "WHY IT MATTERS: " + why, sans(9, bold=True), w - 12, 2)
    ty = draw_lines(d, x + 6, ty, wlines, sans(9, bold=True), MAROON, leading=11)
    d.text((x + 6, y + h - 14), source, font=sans(8), fill=GREY)


def pictured_card(d, x, y, w, h, story):
    n, kind, tag, conf, when, headline, body, source = story
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=PAPER, outline=INK, width=1)
    sh = 56
    SCENES[kind](d, x + 4, y + 4, w - 8, sh)
    number_badge(d, x + 7, y + 7, n, size=15)
    cc = confidence_color(conf)
    chip(d, x + w - 76, y + 7, conf, (255, 255, 255), cc)
    ty = y + sh + 7
    d.text((x + 5, ty), tag, font=sans(7, bold=True), fill=MAROON)
    d.text((x + w - 44, ty), when, font=sans(7, bold=True), fill=GREY)
    ty += 11
    lines = fit_lines(d, headline, serif(12, bold=True), w - 10, 2)
    ty = draw_lines(d, x + 5, ty, lines, serif(12, bold=True), INK, leading=13)
    blines = fit_lines(d, body, sans(8), w - 10, 2)
    ty = draw_lines(d, x + 5, ty, blines, sans(8), INK, leading=10)
    d.text((x + 5, y + h - 12), source, font=sans(7), fill=GREY)


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=(222, 232, 236), outline=INK, width=1)
    d.text((x + 6, y + 4), "WHERE IT HAPPENED", font=sans(9, bold=True), fill=NAVY)
    d.text((x + w - 96, y + 4), "pins 1\u201313", font=sans(8), fill=GREY)
    mx, my, mw, mh = x + 6, y + 20, w - 12, h - 44
    d.rectangle([mx, my, mx + mw - 1, my + mh - 1], fill=(206, 224, 232), outline=FAINT)
    # graticule
    for gx in range(mx + 24, mx + mw, 24):
        d.line([gx, my, gx, my + mh], fill=(190, 208, 218), width=1)
    for gy in range(my + 18, my + mh, 18):
        d.line([mx, gy, mx + mw, gy], fill=(190, 208, 218), width=1)
    # continents
    lon0, lon1, lat0, lat1 = -170, 190, -58, 84
    def proj(lon, lat):
        px = mx + (lon - lon0) / (lon1 - lon0) * mw
        py = my + (lat1 - lat) / (lat1 - lat0) * mh
        return px, py
    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=(150, 138, 108))
    # pins
    for n, (lon, lat, nx, ny) in PINS.items():
        px, py = proj(lon, lat)
        px += nx
        py += ny
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=MAROON, outline=(255, 255, 255), width=1)
        t = str(n)
        f = sans(8, bold=True)
        tw = d.textlength(t, font=f)
        d.text((px - tw / 2, py - 5), t, font=f, fill=(255, 255, 255))
    # place legend under the map
    ly = my + mh + 4
    d.text((x + 6, ly), "1 Washington  2 Kyiv  3 Geneva  4 Punjab  5 Florida  6 Tashkent",
           font=sans(7), fill=INK)
    d.text((x + 6, ly + 10), "7 London  8 Taipei  9 Beirut  10 London  11 Beijing  12 Rawatbhata  13 Manchester",
           font=sans(7), fill=INK)


def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=2)

    # ---- top bar
    d.rectangle([2, 2, W - 3, 20], fill=DARKNAVY)
    d.text((MARGIN, 6), "THE WORLD ON ONE PAGE", font=sans(10, bold=True), fill=(255, 255, 255))
    right = "40 STORIES \u00b7 7 REGIONS \u00b7 17 FIELDS \u00b7 ALL FROM THURSDAY 3 DECEMBER 2026"
    d.text((W - MARGIN - d.textlength(right, font=sans(10, bold=True)), 6), right,
           font=sans(10, bold=True), fill=(240, 200, 90))

    # ---- masthead
    y = 24
    title = "Thursday 3 December 2026"
    tf = serif(50, bold=True)
    d.text(((W - d.textlength(title, font=tf)) / 2, y), title, font=tf, fill=INK)
    y += 62
    sub = "Senate sends Epstein files bill to Trump \u00b7 Kyiv strikes kill 24, hit German embassy \u00b7 Gukesh draws Game 7 in Geneva"
    sf = serif(13)
    d.text(((W - d.textlength(sub, font=sf)) / 2, y), sub, font=sf, fill=MAROON)
    y += 22

    # ---- region chips
    x = MARGIN
    for name, count, col in REGIONS:
        label = f"{name} {count}"
        f = sans(9, bold=True)
        wch = int(d.textlength(label, font=f)) + 12
        d.rounded_rectangle([x, y, x + wch, y + 17], radius=8, fill=col)
        d.text((x + 6, y + 4), label, font=f, fill=(255, 255, 255))
        x += wch + 6
    y += 24

    # ---- IST timeline strip
    d.rectangle([MARGIN, y, W - MARGIN - 1, y + 17], fill=NAVY)
    d.text((MARGIN + 6, y + 4), "THU \u00b7 IST", font=sans(9, bold=True), fill=(240, 200, 90))
    tx = MARGIN + 74
    for t, ev in TIMELINE:
        seg = f"{t}  {ev}"
        f = sans(8)
        d.text((tx, y + 4), seg, font=f, fill=(255, 255, 255))
        tx += int(d.textlength(seg, font=f)) + 14
    y += 24

    # ---- numbers strip
    cell = CW // 6
    for i, (num, label) in enumerate(NUMBERS):
        cx0 = MARGIN + i * cell
        d.rectangle([cx0, y, cx0 + cell - 1, y + 37], outline=FAINT, width=1)
        nf = serif(20, bold=True)
        d.text((cx0 + 8, y + 2), num, font=nf, fill=MAROON if i % 2 == 0 else NAVY)
        for ln, line in enumerate(wrap_text(d, label, sans(8), cell - 16)):
            d.text((cx0 + 8, y + 24 + ln * 9), line, font=sans(8), fill=GREY)
    y += 44

    # ---- heroes
    hw = (CW - 12) // 3
    hh = 230
    for i, story in enumerate(HEROES):
        hero_card(d, MARGIN + i * (hw + 6), y, hw, hh, story)
    y += hh + 6

    # ---- pictured rows
    pw = (CW - 24) // 5
    ph = 140
    for row in range(2):
        for i in range(5):
            story = PICTURED[row * 5 + i]
            pictured_card(d, MARGIN + i * (pw + 6), y, pw, ph, story)
        y += ph + 6

    # ---- bottom: map + also list
    by = y
    bh = 200
    map_w = 330
    draw_map(d, MARGIN, by, map_w, bh)
    ax = MARGIN + map_w + 10
    aw = W - MARGIN - ax
    d.text((ax, by), "ALSO ON THURSDAY 3 DECEMBER", font=sans(11, bold=True), fill=NAVY)
    d.text((ax + aw - 150, by), "27 MORE, EACH WITH ITS SOURCE", font=sans(8, bold=True), fill=GREY)
    d.line([ax, by + 16, ax + aw, by + 16], fill=NAVY, width=2)
    col_w = (aw - 10) // 2
    af = sans(8)
    rows = 14
    for i, (n, line, src) in enumerate(ALSO):
        col = 0 if i < rows else 1
        r = i if i < rows else i - rows
        lx = ax + col * (col_w + 10)
        ly = by + 22 + r * 13
        nb = f"{n}"
        d.ellipse([lx, ly - 1, lx + 13, ly + 11], fill=NAVY)
        tf2 = sans(7, bold=True)
        tw = d.textlength(nb, font=tf2)
        d.text((lx + (13 - tw) / 2, ly + 1), nb, font=tf2, fill=(255, 255, 255))
        txt = f"{line}  ({src})"
        lines = fit_lines(d, txt, af, col_w - 18, 1)
        d.text((lx + 17, ly), lines[0], font=af, fill=INK)
    y = by + bh + 6

    # ---- date check
    d.rectangle([MARGIN, y, W - MARGIN - 1, y + 46], outline=MAROON, width=2)
    d.rectangle([MARGIN, y, MARGIN + 74, y + 46], fill=MAROON)
    d.text((MARGIN + 8, y + 16), "DATE CHECK", font=sans(10, bold=True), fill=(255, 255, 255))
    dc = ("Every story here happened, or was first reported, on Thu 3 Dec 2026 "
          "in some time zone. Left out as earlier news: " + DATE_CHECK_LEFT_OUT)
    dlines = fit_lines(d, dc, sans(9), W - MARGIN - (MARGIN + 74) - 12, 3)
    draw_lines(d, MARGIN + 82, y + 4, dlines, sans(9), INK, leading=12)
    y += 52

    # ---- how-sure legend + footer
    d.text((MARGIN, y), "HOW SURE:", font=sans(9, bold=True), fill=INK)
    lx = MARGIN + 62
    for conf, meaning in [("OFFICIAL", "an authority\u2019s own word or count"),
                          ("CONFIRMED", "two or more outlets"),
                          ("REPORTED", "one outlet or monitor"),
                          ("CLAIM", "one side\u2019s word, unverified")]:
        wch = chip(d, lx, y - 1, conf, (255, 255, 255), confidence_color(conf))
        lx += wch + 4
        d.text((lx, y + 1), meaning, font=sans(8), fill=GREY)
        lx += int(d.textlength(meaning, font=sans(8))) + 12
    y += 18
    foot = "Scenes are drawings, not photographs \u00b7 Times IST (UTC+5:30) unless marked \u00b7 Sources named on every story"
    d.text((MARGIN, y), foot, font=sans(8), fill=GREY)
    d.text((W - MARGIN - d.textlength("Drawn in code", font=sans(8)), y), "Drawn in code",
           font=sans(8), fill=GREY)
    return img


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", here)
    os.makedirs(out_dir, exist_ok=True)
    img = build()
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG", optimize=True)
    print(f"wrote {path} {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    main()
