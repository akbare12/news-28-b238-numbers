#!/usr/bin/env python3
"""Render entry.png for news-image-20261128, variant b238 numbers (template trio)."""
import os
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 227)
NAVY = (20, 38, 74)
RED = (176, 30, 36)
GOLD = (201, 162, 39)
INK = (30, 30, 30)
GREY = (90, 90, 90)
SEA = (223, 232, 238)
LAND = (217, 201, 143)
CARD_BG = (255, 253, 247)
LINE = (180, 170, 150)

FDIR = "/usr/share/fonts/truetype/liberation"
def serif(size, bold=False, italic=False):
    n = "LiberationSerif-Bold.ttf" if bold else ("LiberationSerif-Italic.ttf" if italic else "LiberationSerif-Regular.ttf")
    return ImageFont.truetype(os.path.join(FDIR, n), size)
def sans(size, bold=False, italic=False):
    n = "LiberationSans-Bold.ttf" if bold else ("LiberationSans-Italic.ttf" if italic else "LiberationSans-Regular.ttf")
    return ImageFont.truetype(os.path.join(FDIR, n), size)

CHECKS = []
def check(name, ok):
    CHECKS.append((name, bool(ok)))
    if not ok:
        raise AssertionError("CHECK FAILED: " + name)

def wrap_text(d, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_lines(d, lines, x, y, font, fill, lh=None):
    lh = lh or int(font.size * 1.18)
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y

def fit_block(d, text, font, x, y, max_w, max_h, fill=INK, lh=None):
    """Draw wrapped text inside a box; raise on overflow (never loosen)."""
    lines = wrap_text(d, text, font, max_w)
    lh = lh or int(font.size * 1.18)
    need = len(lines) * lh
    if need > max_h:
        raise AssertionError("OVERFLOW %r needs %d > %d" % (text[:40], need, max_h))
    return draw_lines(d, lines, x, y, font, fill, lh), len(lines)

def art_scene(d, x, y, w, h, kind):
    """Simple flat vector scene; distinct palette per story, no text over art."""
    d.rectangle([x, y, x + w, y + h], fill=(233, 226, 205))
    d.rectangle([x, y, x + w, y + h], outline=LINE)
    cx, cy = x + w // 2, y + h // 2
    if kind == "blast":
        d.ellipse([x + 8, y + 6, x + w - 8, y + h - 6], fill=(240, 200, 120))
        for dx, dy, r in [(-18, -8, 14), (16, -12, 12), (0, 10, 16), (-8, 14, 10), (20, 8, 9)]:
            d.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r], fill=(176, 30, 36))
        d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(250, 230, 90))
    elif kind == "vote":
        d.rectangle([x + w // 4, y + h // 3, x + 3 * w // 4, y + 2 * h // 3], fill=(20, 38, 74))
        d.rectangle([x + w // 4 + 6, y + h // 3 - 14, x + 3 * w // 4 - 6, y + h // 3 + 2], fill=(201, 162, 39))
        d.rectangle([x + w // 2 - 4, y + h // 3 - 26, x + w // 2 + 4, y + h // 3 - 12], fill=(176, 30, 36))
        d.ellipse([x + 10, y + h - 18, x + 26, y + h - 2], fill=(176, 30, 36))
        d.ellipse([x + w - 26, y + h - 18, x + w - 10, y + h - 2], fill=(20, 38, 74))
    elif kind == "drone":
        d.rectangle([x, y, x + w, y + h], fill=(38, 52, 84))
        for i, (px, py) in enumerate([(0.2, 0.3), (0.5, 0.55), (0.75, 0.25), (0.35, 0.75), (0.65, 0.7)]):
            px, py = int(x + w * px), int(y + h * py)
            d.ellipse([px - 14, py - 4, px + 14, py + 4], fill=(220, 220, 220))
            d.ellipse([px - 4, py - 8, px + 4, py + 8], fill=(220, 220, 220))
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(176, 30, 36))
    elif kind == "wedding":
        d.rectangle([x, y, x + w, y + h], fill=(245, 225, 200))
        d.ellipse([cx - 26, cy - 14, cx - 2, cy + 10], outline=(201, 162, 39), width=4)
        d.ellipse([cx + 2, cy - 14, cx + 26, cy + 10], outline=(201, 162, 39), width=4)
        d.polygon([(x + 12, y + h - 8), (cx, y + 12), (x + w - 12, y + h - 8)], fill=(176, 30, 36))
    elif kind == "shield":
        d.rectangle([x, y, x + w, y + h], fill=(200, 215, 230))
        d.polygon([(cx - 22, cy - 18), (cx + 22, cy - 18), (cx + 22, cy + 6), (cx, cy + 24), (cx - 22, cy + 6)], fill=(20, 38, 74))
        d.text((cx - 4, cy - 8), "162", font=sans(11, bold=True), fill=(255, 255, 255))
    elif kind == "strike":
        d.rectangle([x, y, x + w, y + h], fill=(60, 60, 70))
        for px in [0.25, 0.5, 0.75]:
            px = int(x + w * px)
            d.polygon([(px, y + 8), (px - 5, y + h // 2), (px + 5, y + h // 2)], fill=(240, 200, 90))
        d.rectangle([x, y + h - 14, x + w, y + h], fill=(176, 30, 36))
    elif kind == "ship":
        d.rectangle([x, y, x + w, y + h], fill=(190, 215, 230))
        d.polygon([(x + 12, y + h - 22), (x + w - 12, y + h - 22), (x + w - 22, y + h - 8), (x + 22, y + h - 8)], fill=(20, 38, 74))
        d.rectangle([x + w // 3, y + h // 2 - 14, x + 2 * w // 3, y + h - 22], fill=(176, 30, 36))
        d.rectangle([x + w // 2 - 3, y + 8, x + w // 2 + 3, y + h // 2 - 14], fill=(90, 90, 90))
    elif kind == "handshake":
        d.rectangle([x, y, x + w, y + h], fill=(230, 225, 210))
        d.ellipse([cx - 30, cy - 12, cx - 6, cy + 12], fill=(20, 38, 74))
        d.ellipse([cx + 6, cy - 12, cx + 30, cy + 12], fill=(176, 30, 36))
        d.rectangle([cx - 6, cy - 4, cx + 6, cy + 4], fill=(255, 255, 255))
    elif kind == "parliament":
        d.rectangle([x, y, x + w, y + h], fill=(225, 230, 235))
        for i in range(5):
            px = x + 14 + i * (w - 28) // 4
            d.rectangle([px - 7, y + h - 34, px + 7, y + h - 10], fill=(20, 38, 74) if i % 2 else (176, 30, 36))
        d.polygon([(x + 10, y + h - 34), (cx, y + 10), (x + w - 10, y + h - 34)], fill=(201, 162, 39))
    elif kind == "volcano":
        d.rectangle([x, y, x + w, y + h], fill=(215, 225, 235))
        d.polygon([(cx - 34, y + h - 8), (cx - 8, y + 12), (cx + 8, y + 12), (cx + 34, y + h - 8)], fill=(90, 90, 90))
        d.ellipse([cx - 10, y + 2, cx + 10, y + 16], fill=(240, 200, 90))
        d.rectangle([x, y + h - 8, x + w, y + h], fill=(201, 162, 39))
    elif kind == "parade":
        d.rectangle([x, y, x + w, y + h], fill=(200, 220, 240))
        d.ellipse([cx - 26, cy - 18, cx + 26, cy + 14], fill=(176, 30, 36))
        d.rectangle([cx - 2, cy + 14, cx + 2, y + h - 8], fill=(90, 90, 90))
        d.ellipse([x + 10, cy - 8, x + 30, cy + 8], fill=(201, 162, 39))
        d.ellipse([x + w - 30, cy - 8, x + w - 10, cy + 8], fill=(20, 38, 74))
    elif kind == "quake":
        d.rectangle([x, y, x + w, y + h], fill=(235, 225, 205))
        d.line([(x + 8, y + h - 18), (x + w // 3, y + 14), (x + w // 2, y + h - 24), (x + 2 * w // 3, y + 10), (x + w - 8, y + h - 18)], fill=(176, 30, 36), width=4)
        d.rectangle([x + 10, y + h - 12, x + 30, y + h - 4], fill=(20, 38, 74))
        d.rectangle([x + w - 30, y + h - 12, x + w - 10, y + h - 4], fill=(20, 38, 74))
    else:  # trophy
        d.rectangle([x, y, x + w, y + h], fill=(220, 235, 215))
        d.polygon([(cx - 16, cy - 20), (cx + 16, cy - 20), (cx + 10, cy + 4), (cx - 10, cy + 4)], fill=(201, 162, 39))
        d.rectangle([cx - 3, cy + 4, cx + 3, cy + 16], fill=(201, 162, 39))
        d.rectangle([cx - 12, cy + 16, cx + 12, cy + 22], fill=(201, 162, 39))
        d.ellipse([x + 12, y + 10, x + 26, y + 24], fill=(255, 255, 255))

REGIONS = ["South Asia", "East Asia", "Southeast Asia", "Middle East",
           "Eastern Europe", "Western Europe", "Africa", "North America",
           "South America", "Oceania"]

STATS = [
    ("1.246", "drones claimed SAID"),
    ("110", "hurt in Kunar blast"),
    ("$13.1bn", "Black Friday online US, record +11.1% YoY (Adobe via Reuters 28 Nov)"),
    ("18-3", "ITLOS rejects Argentina bid on Falklands drilling"),
    ("12 years", "end of Labor rule in Victoria"),
    ("53,7%", "Chiang Wan-an, Taipei mayor"),
]

UTC_STRIP = [
    ("05:30", "Kunar blast"), ("06:30", "Marsa Virgo"), ("13:15", "Kamchatka"),
    ("13:30", "Macy's parade"), ("16:21", "Taiwan final"), ("17:30", "LA quake"),
    ("22:13", "Palmeiras win"),
]

HEROES = [
    dict(n=1, kind="blast", badge="10 DEAD \u00b7 110 HURT", pil="CONFIRMED",
         head="SCHOOL BLAST KILLS 10 IN KUNAR",
         deck="Blast at a primary and middle school in Andar Ser, outside Asadabad, at 05:30 UTC. A mining explosives depot stood beside the school. Most of the 110 hurt were children.",
         why="Most of those wounded were children.", src="AP / NPR"),
    dict(n=2, kind="vote", badge="53,7% \u00b7 11-10", pil="DONE",
         head="TAIWAN VOTES: KMT 11, DPP 10",
         deck="Chiang Wan-an re-elected Taipei mayor with 781,312 votes (53.72%). Nuclear referendum Yes 7,434,677 (61.99%), turnout 62.79%.",
         why="The DPP doubles its seats despite losing Taipei.", src="Reuters / CEC"),
    dict(n=3, kind="drone", badge="1.246 CLAIM", pil="SAID",
         head="RUSSIA CLAIMS 1,246 DRONES DOWN",
         deck="Moscow claims 1,246 Ukrainian drones shot down overnight, 460+ toward Moscow. CLAIM \u2014 not independently verified.",
         why="Ukraine reports civilian deaths as the bombardments intensify.", src="AP / Reuters"),
]

CARDS = [
    dict(n=4, kind="wedding", pil="REPORTED", head="MYANMAR WEDDING HIT",
         deck="Airstrike on a wedding in Moe Bye kills 21, incl. 5 children; 35+ hurt. See hero 3.", src="Reuters / BBC"),
    dict(n=5, kind="shield", pil="REPORTED", head="UKRAINE: 162 DRONES, 141 DOWNED",
         deck="Kyiv says Russia launched 162 drones; 141 shot down or suppressed.", src="Reuters"),
    dict(n=6, kind="strike", pil="SAID", head="RUSSIA STRIKES KILL 10+",
         deck="Russian strikes kill at least 10 civilians; 460+ drones claimed toward Moscow.", src="AP"),
    dict(n=7, kind="ship", pil="CONFIRMED", head="MARSA VIRGO SEIZED",
         deck="Six Somali pirates board the container ship at 06:30 UTC; 19 crew safe in the citadel.", src="UKMTO / AP"),
    dict(n=8, kind="handshake", pil="REPORTED", head="NETANYAHU OFFERS ROTATION",
         deck="Netanyahu offers Eisenkot the premiership first in a rotation, in a Saturday-night post.", src="CNN / Reuters"),
    dict(n=9, kind="parliament", pil="DONE", head="VICTORIA: LABOR FALLS",
         deck="Liberal-National coalition ends 12 years of Labor rule; Jess Wilson, 36, becomes premier.", src="Reuters / ABC"),
    dict(n=10, kind="volcano", pil="CONFIRMED", head="KAMCHATKA EVENT, 13:15 UTC",
         deck="Kamchatka event at 13:15 UTC; deep, no tsunami warning, no casualties reported.", src="USGS"),
    dict(n=11, kind="parade", pil="DONE", head="MACY'S 100TH PARADE",
         deck="The 100th parade marches, delayed a day by storms; a record 100 balloons.", src="AP / CNN"),
    dict(n=12, kind="quake", pil="CONFIRMED", head="LA QUAKE M5.0",
         deck="M5.0 quake near Manhattan Beach at 17:30 UTC, the biggest near LA since 2014.", src="USGS"),
    dict(n=13, kind="trophy", pil="DONE", head="PALMEIRAS WIN 1-0",
         deck="Palmeiras beat Estudiantes 1-0 to win the Libertadores in Montevideo.", src="AP"),
]

ALSO = [
    (14, "Tirana: 30 hurt as student protests turn violent", "Reuters"),
    (15, "Algeria: local elections, turnout 21.9% by 16:00", "APS"),
    (16, "Gaza: MSF says 2 guards killed in drone strike, reported Sat", "MSF"),
    (17, "Falklands: ITLOS rejects Argentina bid 18-3", "UN News"),
    (18, "Black Friday: US online sales $13.1bn, a record", "Adobe via Reuters"),
    (19, "Crete: ~1,000 migrants rescued, 2 dead off Gavdos", "Reuters"),
    (20, "Riyadh: Saudi-led coalition intercepts Houthi missile", "Reuters"),
    (21, "Rugby: All Blacks beat England 26-8", "AP"),
    (22, "Skating: Malinin wins NHK Trophy 305.31; WR 114.81 was Fri", "AP"),
    (23, "Football: Brentford thrash Man Utd 4-0", "AP"),
    (24, "Davis Cup: Spain reach final vs Italy on Sunday", "AP"),
    (25, "Ecuador: El Nino rains; 34 dead cumulative since Aug", "AP"),
    (26, "US storm: 191,000 still without power on Saturday", "AP"),
    (27, "Hunger: FAO/WFP list 16 hotspots, up from 13", "FAO"),
    (28, "China: industrial profits +20.1% in data out Sat", "NBS"),
    (29, "Space: Tiangong handover ceremony held Saturday", "Xinhua"),
    (30, "UK: DWP confirms pension-system cyber incident", "BBC"),
    (31, "Markets: S&P 500 closed Fri at 7,297.49; no Sat close", "Reuters"),
    (32, "Gold $3,668.50; Brent $95.44; WTI $83.08", "Reuters"),
    (33, "Cyber Monday forecast $15.1bn after record Friday", "Adobe"),
    (34, "Thanksgiving online sales $7.1bn", "Adobe"),
    (35, "Palmeiras take $25m prize; Brazil's 8th straight title", "AP"),
    (36, "Macy's: record 100 balloons; mayor absent after foot surgery", "CNN"),
    (37, "LA: M4.5 aftershock at 11:41 PT; pier closed", "USGS"),
    (38, "Kamchatka: 188.4 km deep; no tsunami, no damage", "USGS"),
    (39, "Marsa Virgo: pirates later left; crew retook ship", "UKMTO"),
    (40, "Netanyahu: Eisenkot meets Likud Sun 10:00 in Herzliya", "Reuters"),
    (41, "Israel: Likud 27 seats vs Yashar 21; blocs 53-48", "CNN"),
    (42, "Algeria: 24.2m voters; 162,864 candidates", "APS"),
    (43, "Tirana: 'Flamingo' protests target Kushner resort plan", "Reuters"),
    (44, "Gaza: 17 MSF staff killed since Oct 2023", "MSF"),
]

PINS = [
    (1, "Kunar", 71, 35), (2, "Taipei", 121, 25), (3, "Moscow", 37, 56),
    (4, "Moe Bye", 97, 19), (5, "Kyiv", 30.5, 50.4), (6, "Nizhyn", 33.5, 51),
    (7, "Gulf of Aden", 48, 13), (8, "Tel Aviv", 34.8, 32),
    (9, "Melbourne", 145, -37.8), (10, "Kamchatka", 158, 53),
    (11, "New York", -74, 40.7), (12, "Los Angeles", -118.4, 34),
    (13, "Montevideo", -56.2, -34.9),
]

def pil_chip(d, x, y, pil):
    col = {"DONE": (20, 90, 50), "SAID": (176, 30, 36), "REPORTED": (160, 110, 10),
           "CONFIRMED": (20, 38, 74)}[pil]
    f = sans(9, bold=True)
    w = int(d.textlength(pil, font=f)) + 10
    d.rounded_rectangle([x, y, x + w, y + 14], radius=7, fill=col)
    d.text((x + 5, y + 2), pil, font=f, fill=(255, 255, 255))
    return w

def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=4)
    # --- masthead (~15% height) ---
    d.text((W // 2, 10), "THE WORLD IN ONE DAY", font=sans(13, bold=True),
           fill=GOLD, anchor="mt")
    t1 = "Saturday "
    t2 = "28 November 2026"
    f = serif(58, bold=True)
    w1 = d.textlength(t1, font=f)
    w2 = d.textlength(t2, font=f)
    x0 = (W - w1 - w2) // 2
    d.text((x0, 30), t1, font=f, fill=NAVY)
    d.text((x0 + w1, 30), t2, font=f, fill=RED)
    check("masthead fits", w1 + w2 <= 1000)
    d.line([(12, 104), (1012, 104)], fill=GOLD, width=2)
    # --- deck line: 3 stories ---
    deck = ("Kunar school blast kills 10 \u00b7 Taiwan votes: KMT 11, DPP 10 \u00b7 "
            "Russia claims 1,246 drones down")
    fit_block(d, deck, serif(14, italic=True), 12, 110, 1000, 20, fill=NAVY)
    # --- stat strip: 6 big numbers, horizontal, full width, above the fold ---
    sy, sh = 134, 48
    d.rectangle([12, sy, 1012, sy + sh], fill=(255, 253, 247), outline=NAVY)
    cw = 1000 // 6
    for i, (num, lab) in enumerate(STATS):
        x = 12 + i * cw + 6
        d.text((x, sy + 3), num, font=sans(22, bold=True), fill=RED)
        fit_block(d, lab, sans(8), x, sy + 28, cw - 12, 20, fill=INK)
        if i:
            d.line([(12 + i * cw, sy + 4), (12 + i * cw, sy + sh - 4)], fill=LINE)
    # --- UTC strip: 7 exact times ---
    uy = 188
    for i, (t, lab) in enumerate(UTC_STRIP):
        x = 12 + i * (1000 // 7)
        d.text((x, uy), t, font=sans(12, bold=True), fill=NAVY)
        d.text((x + 44, uy + 1), lab, font=sans(10), fill=INK)
    d.line([(12, 208), (1012, 208)], fill=LINE)
    # --- region bar: exactly 10 geographic regions ---
    ry = 212
    d.text((12, ry), "REGIONS:", font=sans(10, bold=True), fill=RED)
    d.text((76, ry), "  \u00b7  ".join(REGIONS), font=sans(10), fill=NAVY)
    d.line([(12, 228), (1012, 228)], fill=NAVY, width=2)
    # --- hero trio: 3 equal columns, art on top ---
    hy, hh, hw, gap = 234, 236, 326, 11
    for i, h in enumerate(HEROES):
        x = 12 + i * (hw + gap)
        d.rectangle([x, hy, x + hw, hy + hh], fill=CARD_BG, outline=NAVY)
        ah = 100
        check("hero art >=40pct", ah * 100 >= 40 * hh)
        art_scene(d, x + 1, hy + 1, hw - 2, ah, h["kind"])
        d.text((x + 8, hy + 6), str(h["n"]), font=sans(16, bold=True), fill=(255, 255, 255),
               stroke_width=2, stroke_fill=NAVY)
        bf = sans(11, bold=True)
        bw = int(d.textlength(h["badge"], font=bf)) + 12
        d.rectangle([x + hw - bw - 6, hy + 6, x + hw - 6, hy + 26], fill=RED)
        d.text((x + hw - bw, hy + 8), h["badge"], font=bf, fill=(255, 255, 255))
        ty = hy + ah + 8
        fit_block(d, h["head"], sans(15, bold=True), x + 8, ty, hw - 16, 36, fill=NAVY)
        ty += 38
        ty, _ = fit_block(d, h["deck"], sans(11), x + 8, ty, hw - 16, 44, fill=INK)
        ty += 2
        ty, _ = fit_block(d, "WHY IT MATTERS: " + h["why"], sans(10, italic=True),
                          x + 8, ty, hw - 16, 28, fill=RED)
        pil_chip(d, x + 8, hy + hh - 20, h["pil"])
        d.text((x + 8, hy + hh - 20), "", font=sans(9))
        sf = sans(9, italic=True)
        sw = d.textlength(h["src"], font=sf)
        d.text((x + hw - 8 - sw, hy + hh - 18), h["src"], font=sf, fill=GREY)
    # --- cards 4-13: 2 rows x 5 cols ---
    cy0, ch, cw2 = 478, 146, 196
    for idx, c in enumerate(CARDS):
        r, col = divmod(idx, 5)
        x = 12 + col * (cw2 + 5)
        y = cy0 + r * (ch + 6)
        d.rectangle([x, y, x + cw2, y + ch], fill=CARD_BG, outline=NAVY)
        ah = 60
        check("card art >=40pct", ah * 100 >= 40 * ch)
        art_scene(d, x + 1, y + 1, cw2 - 2, ah, c["kind"])
        d.text((x + 6, y + 4), str(c["n"]), font=sans(13, bold=True), fill=(255, 255, 255),
               stroke_width=2, stroke_fill=NAVY)
        ty = y + ah + 5
        fit_block(d, c["head"], sans(11, bold=True), x + 6, ty, cw2 - 12, 26, fill=NAVY)
        ty += 27
        ty, _ = fit_block(d, c["deck"], sans(9), x + 6, ty, cw2 - 12, 30, fill=INK)
        pil_chip(d, x + 6, y + ch - 17, c["pil"])
        sf = sans(8, italic=True)
        sw = d.textlength(c["src"], font=sf)
        d.text((x + cw2 - 6 - sw, y + ch - 15), c["src"], font=sf, fill=GREY)
    return img, d

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70), (-80, 73),
     (-65, 60), (-55, 52), (-60, 47), (-70, 42), (-75, 35), (-80, 32), (-85, 30),
     (-90, 29), (-97, 26), (-105, 22), (-110, 23), (-115, 30), (-125, 40),
     (-125, 48), (-135, 58), (-155, 58), (-165, 60)],
    [(-80, 10), (-77, 4), (-75, -5), (-80, -6), (-81, -12), (-77, -15), (-70, -18),
     (-70, -23), (-65, -30), (-60, -35), (-57, -38), (-65, -41), (-68, -50),
     (-70, -54), (-73, -50), (-73, -40), (-73, -30), (-75, -20), (-78, -10), (-80, -3)],
    [(-6, 35), (-10, 31), (-17, 15), (-17, 12), (-13, 8), (-8, 5), (0, 6), (6, 4),
     (9, 4), (9, -1), (12, -5), (13, -12), (12, -18), (14, -22), (16, -28),
     (20, -35), (26, -34), (32, -26), (35, -20), (40, -15), (41, -10), (40, -5),
     (48, 11), (51, 12), (44, 15), (40, 18), (37, 22), (35, 28), (32, 31),
     (25, 32), (19, 33), (11, 34), (10, 37)],
    [(-10, 36), (-9, 43), (-2, 48), (-5, 50), (0, 51), (3, 53), (8, 55), (8, 58),
     (5, 60), (10, 62), (18, 69), (25, 71), (32, 70), (40, 68), (50, 69), (60, 69),
     (70, 72), (80, 73), (90, 75), (100, 76), (110, 74), (120, 73), (130, 72),
     (140, 72), (150, 70), (160, 69), (170, 67), (178, 65), (178, 62), (170, 60),
     (162, 56), (158, 52), (156, 50), (150, 59), (142, 55), (140, 45), (135, 43),
     (130, 42), (127, 40), (122, 38), (120, 32), (115, 23), (110, 20), (108, 12),
     (105, 9), (100, 7), (98, 10), (95, 16), (92, 21), (88, 22), (85, 19),
     (80, 13), (77, 8), (75, 12), (73, 16), (70, 20), (66, 25), (61, 25),
     (57, 26), (54, 27), (50, 29), (48, 30), (44, 29), (43, 34), (39, 36),
     (36, 36), (33, 36), (30, 36), (27, 37), (26, 38), (23, 36), (22, 37),
     (19, 40), (16, 38), (12, 44), (8, 44), (3, 43), (-2, 37), (-6, 36)],
    [(113, -22), (114, -30), (115, -34), (118, -35), (124, -33), (129, -32),
     (132, -32), (135, -35), (137, -35), (140, -38), (145, -38), (147, -39),
     (150, -37), (153, -32), (153, -27), (150, -23), (146, -19), (142, -11),
     (141, -15), (136, -15), (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53)],
    [(130, 31), (133, 34), (137, 35), (140, 38), (141, 41), (143, 43), (145, 44)],
]

def bottom(img, d):
    # --- legend HOW SURE (CLAIM explicit) ---
    legend = ("HOW SURE:  DONE = confirmed event  \u00b7  SAID = one party's claim  "
              "\u00b7  REPORTED = a single outlet  \u00b7  CLAIM = unverified claim "
              "(1,246 drones = SAID)")
    fit_block(d, legend, sans(10, bold=True), 12, 780, 1000, 14, fill=NAVY)
    # --- ALSO 14-44, two columns, bottom left ---
    d.text((12, 796), "ALSO  \u2014  MORE FROM 28 NOVEMBER", font=sans(11, bold=True), fill=RED)
    ax, ay, colw, lh = 12, 814, 292, 10
    for i, (n, txt, src) in enumerate(ALSO):
        col = i // 16
        row = i % 16
        x = ax + col * (colw + 6)
        y = ay + row * lh
        line = "%d %s (%s)" % (n, txt, src)
        f = sans(9)
        if d.textlength(line, font=f) > colw:
            f = sans(8)
        check("also line fits %d" % n, d.textlength(line, font=f) <= colw)
        d.text((x, y), line, font=f, fill=INK)
    # --- map, bottom right (panel 400 wide) ---
    mx, my, mw, mh = 612, 796, 400, 140
    d.rectangle([mx, my, mx + mw, my + mh], fill=SEA, outline=NAVY)
    d.text((mx + 6, my + 4), "THE WORLD  \u2014  pins = pictures 1-13", font=sans(10, bold=True), fill=NAVY)
    def proj(lon, lat):
        return (mx + int((lon + 180) / 360 * mw), my + int((90 - lat) / 180 * mh))
    for poly in CONTINENTS:
        d.polygon([proj(lo, la) for lo, la in poly], fill=LAND, outline=(150, 130, 90))
    check("map land not green schematic", LAND == (217, 201, 143))
    for n, name, lon, lat in PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255))
        d.text((px, py), str(n), font=sans(9, bold=True), fill=(255, 255, 255), anchor="mm")
    pinlist = "PINS: " + "  \u00b7  ".join("%d %s" % (n, nm) for n, nm, _, _ in PINS)
    fit_block(d, pinlist, sans(8), mx, 940, mw, 20, fill=INK)
    # --- DATE CHECK set B: red border, 2 lines + market note ---
    by = 962
    d.rectangle([12, by, 1012, by + 40], outline=RED, width=2)
    d.text((18, by + 3), "DATE CHECK \u2014 LEFT OUT (not 28 Nov): Flores M7.7, August 2026 \u00b7 Pacific Archer, 26 Nov \u00b7 Uganda Ebola trial, 27 Nov \u00b7 Peru helicopter crash, 26 Nov \u00b7 EU budget failed, 27 Nov",
           font=sans(10), fill=INK)
    d.text((18, by + 15), "NOT YET: Spain election 29 Nov \u00b7 OPEC+ 29 Nov \u00b7 Qatar GP 29 Nov \u00b7 Davis Cup final 29 Nov",
           font=sans(10), fill=INK)
    d.text((18, by + 27), "Friday close: S&P 500 7,297.49, Brent $95.44 \u2014 no Saturday close",
           font=sans(10, bold=True), fill=RED)
    # --- footer sources ---
    d.text((12, 1006), "Sources: AP, Reuters, AFP, BBC, USGS, NBS, Xinhua, APS, MSF, UN News, Adobe Analytics.  THE WORLD IN ONE DAY \u2014 Saturday 28 November 2026",
           font=sans(8), fill=GREY)

def main():
    img, d = render()
    bottom(img, d)
    total = len(HEROES) + len(CARDS) + len(ALSO)
    check("total stories 44", total == 44)
    check("regions exactly 10", len(REGIONS) == 10)
    check("also numbered 14-44 continuous", [n for n, _, _ in ALSO] == list(range(14, 45)))
    check("also all sourced", all(s for _, _, s in ALSO))
    check("cards all have pil", all(c["pil"] in ("DONE", "SAID", "REPORTED", "CONFIRMED") for c in CARDS))
    check("heroes all have pil", all(h["pil"] in ("DONE", "SAID", "REPORTED", "CONFIRMED") for h in HEROES))
    check("scenes 1-13 numbered", [h["n"] for h in HEROES] + [c["n"] for c in CARDS] == list(range(1, 14)))
    check("pins 1-13 match scenes", [n for n, _, _, _ in PINS] == list(range(1, 14)))
    check("hero3 badge says CLAIM", "CLAIM" in HEROES[2]["badge"])
    check("hero2 raw numbers shown", "781,312" in HEROES[1]["deck"] and "7,434,677" in HEROES[1]["deck"])
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    size = os.path.getsize(out)
    check("canvas 1024x1024", img.size == (1024, 1024))
    check("size <= 1MiB", size <= 1048576)
    print("OK entry.png %d bytes %s" % (size, img.size))
    print("stories=%d regions=%d cards=%d also=%d" % (total, len(REGIONS), len(CARDS), len(ALSO)))
    for name, ok in CHECKS:
        print("CHECK %s %s" % ("PASS" if ok else "FAIL", name))

if __name__ == "__main__":
    main()
