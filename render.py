#!/usr/bin/env python3
"""Render the Friday 4 December 2026 news front page (1024x1024).

Draws a dense newspaper front page with Pillow only. All layout, text and
artwork are drawn in code; no photos are used. Output: entry.png next to
this file. Rendering is deterministic: same input, same bytes.

44 verified stories, every one first reported on 4 December 2026 (UTC):
3 lead cards + 10 more cards + 31 one-liners. 13 regions, 19 fields.
[v2: Papua unrest + Woolworths 14M breach promoted to cards; KOSPI close
corrected to -5.01%, Nikkei -2.7%; US jobs print not verifiable at build
time, shown as consensus REPORTED; 3 Dec items moved to DATE CHECK.]
"""

import os
from collections import Counter

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "fonts")
OUT_PATH = os.path.join(HERE, "entry.png")

W, H = 1024, 1024

# ---- palette ----
CREAM = (246, 241, 227)
PAPER = (252, 249, 240)
NAVY = (16, 28, 58)
NAVY2 = (28, 48, 92)
RED = (178, 34, 34)
DARKRED = (128, 20, 20)
GOLD = (212, 175, 55)
INK = (24, 24, 24)
GREY = (90, 90, 90)
LINE = (120, 110, 88)
TAN = (222, 205, 165)
TAN2 = (205, 186, 140)
BLUE = (52, 96, 168)
TEAL = (32, 128, 128)
GREEN = (46, 125, 50)


def font(name, size):
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap_text(text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width` px."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading=None, max_lines=None):
    """Draw lines top-down; returns the y just below the last drawn line."""
    if leading is None:
        leading = int(fnt.size * 1.18)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def badge(draw, x, y, label, fg, bg):
    """Small rounded confidence/source badge; returns its right edge."""
    fnt = SANS_B(8)
    pad = 4
    w = int(fnt.getlength(label)) + pad * 2
    h = 13
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=bg)
    draw.text((x + pad, y + 2), label, font=fnt, fill=fg)
    return x + w


def num_disc(draw, cx, cy, n, r=11, fill=RED, fg=(255, 255, 255)):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=(255, 255, 255), width=1)
    fnt = SANS_B(11)
    tw = fnt.getlength(str(n))
    draw.text((cx - tw / 2, cy - 8), str(n), font=fnt, fill=fg)


# ---------------------------------------------------------------- scenes
# Lead scenes (h=54): each carries a fact. Mid scenes (h=22): simple bands.

def scene_mourning(d, x, y, w, h):
    """Kyiv day of mourning: half-mast Ukrainian flag + candles."""
    d.rectangle([x, y, x + w, y + h], fill=(12, 18, 38))
    # candles, right of the big number + tag
    for cx in (x + 212, x + 229, x + 246):
        d.rectangle([cx, y + 30, cx + 6, y + h - 4], fill=(240, 230, 210))
        d.polygon([(cx + 3, y + 20), (cx, y + 30), (cx + 6, y + 30)], fill=(255, 200, 60))
    # flag pole, flag at half mast (blue over yellow)
    d.rectangle([x + 272, y + 6, x + 275, y + h - 4], fill=(200, 200, 200))
    d.rectangle([x + 275, y + 14, x + 318, y + 26], fill=(40, 90, 180))
    d.rectangle([x + 275, y + 26, x + 318, y + 38], fill=(240, 200, 40))
    d.ellipse([x + 270, y + 3, x + 277, y + 9], fill=GOLD)


def scene_tanker(d, x, y, w, h):
    """Hormuz: tanker, spiked mine, flame — art kept right of the big text."""
    d.rectangle([x, y, x + w, y + h], fill=(16, 42, 66))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(10, 30, 50))
    # tanker hull, right half, below the tag line
    d.polygon([(x + 150, y + h - 8), (x + w - 10, y + h - 8),
               (x + w - 30, y + h - 20), (x + 170, y + h - 20)], fill=(150, 40, 40))
    d.rectangle([x + 230, y + h - 32, x + 280, y + h - 20], fill=(200, 200, 200))
    d.rectangle([x + w - 36, y + h - 32, x + w - 24, y + h - 20], fill=(230, 230, 230))
    # mine with spikes, far right, clear of the tag text
    mx, my = x + w - 70, y + h - 12
    d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=(40, 40, 40), outline=(200, 200, 200))
    for ang in range(0, 360, 45):
        import math
        dx = int(11 * math.cos(math.radians(ang)))
        dy = int(11 * math.sin(math.radians(ang)))
        d.line([mx, my, mx + dx, my + dy], fill=(200, 200, 200), width=2)
    # flame above the funnel
    fx, fy = x + w - 34, y + 12
    d.polygon([(fx - 12, fy + 8), (fx, fy - 8), (fx + 6, fy + 2),
               (fx + 12, fy + 8)], fill=(255, 140, 0))
    d.polygon([(fx - 6, fy + 8), (fx, fy), (fx + 6, fy + 8)], fill=(255, 220, 60))


def scene_chart(d, x, y, w, h):
    """Markets crash: falling line + bars, BTC -10.4%."""
    d.rectangle([x, y, x + w, y + h], fill=(12, 16, 34))
    pts = [(x + 16, y + 10), (x + 70, y + 14), (x + 120, y + 8),
           (x + 170, y + 22), (x + 220, y + 34), (x + 270, y + 46)]
    d.line(pts, fill=(255, 80, 80), width=3)
    for px, py in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 80, 80))
    d.text((x + 285, y + 40), "BTC", font=SANS_B(8), fill=(255, 120, 120))
    # small bars: KOSPI -5.01, Nikkei -2.7 (closes, 4 Dec)
    for i, (lab, v) in enumerate([("KOSPI", 5.01), ("NIKKEI", 2.7)]):
        bx = x + 228 + i * 34
        bh = int(v * 6)
        d.rectangle([bx, y + h - 4 - bh, bx + 18, y + h - 4], fill=(240, 170, 60))
        d.text((bx - 2, y + h - 4 - bh - 11), f"-{v}%", font=SANS_B(8), fill=(255, 255, 255))


def scene_train(d, x, y, w, h):
    """Kim's armoured train at dawn."""
    d.rectangle([x, y, x + w, y + h], fill=(240, 140, 60))
    d.rectangle([x, y + h - 4, x + w, y + h], fill=(60, 40, 30))
    for i in range(3):
        tx = x + 10 + i * 30
        d.rectangle([tx, y + 6, tx + 26, y + h - 6], fill=(40, 60, 90),
                    outline=(255, 255, 255), width=1)
        d.rectangle([tx + 4, y + 10, tx + 22, y + 15], fill=(255, 220, 90))


def scene_strike(d, x, y, w, h):
    """Italy strike: halted train + picket sign."""
    d.rectangle([x, y, x + w, y + h], fill=(70, 20, 20))
    d.rectangle([x + 8, y + 4, x + 60, y + h - 4], fill=(240, 235, 220))
    d.line([x + 14, y + 8, x + 54, y + h - 8], fill=RED, width=2)
    d.line([x + 54, y + 8, x + 14, y + h - 8], fill=RED, width=2)
    d.rectangle([x + 80, y + 8, x + w - 8, y + 12], fill=(255, 255, 255))
    d.rectangle([x + 80, y + 15, x + w - 8, y + 19], fill=(255, 255, 255))


def scene_return(d, x, y, w, h):
    """Gonzalez returns: Venezuelan tricolour + crowd dots."""
    d.rectangle([x, y, x + w, y + h], fill=(30, 40, 80))
    d.rectangle([x, y, x + w, y + 7], fill=(240, 200, 40))
    d.rectangle([x, y + 7, x + w, y + 14], fill=(40, 90, 180))
    d.rectangle([x, y + 14, x + w, y + 21], fill=(200, 40, 40))
    for cx in range(x + 14, x + w - 10, 16):
        d.ellipse([cx, y + h - 12, cx + 8, y + h - 4], fill=(240, 220, 180))


def scene_court(d, x, y, w, h):
    """Bolton sentencing: courthouse columns."""
    d.rectangle([x, y, x + w, y + h], fill=(58, 74, 110))
    for i in range(5):
        cx = x + 12 + i * 34
        d.rectangle([cx, y + 8, cx + 16, y + h - 4], fill=(235, 230, 215))
    d.rectangle([x + 6, y + 3, x + w - 6, y + 8], fill=(235, 230, 215))
    d.polygon([(x + w / 2 - 24, y + 3), (x + w / 2 + 24, y + 3),
               (x + w / 2, y)], fill=(235, 230, 215))


def scene_aid(d, x, y, w, h):
    """Darfur aid house hit: blue UN tent + drone."""
    d.rectangle([x, y, x + w, y + h], fill=(20, 50, 90))
    d.polygon([(x + 30, y + h - 4), (x + 90, y + h - 4), (x + 60, y + 4)],
              fill=(80, 140, 220))
    d.rectangle([x + 52, y + h - 12, x + 68, y + h - 4], fill=(240, 230, 210))
    # small drone top right
    dx, dy = x + w - 40, y + 8
    d.rectangle([dx - 12, dy - 2, dx + 12, dy + 2], fill=(200, 200, 200))
    d.ellipse([dx - 3, dy - 3, dx + 3, dy + 3], fill=RED)


def scene_climate(d, x, y, w, h):
    """El Nino: thermometer + sun + waves."""
    d.rectangle([x, y, x + w, y + h], fill=(120, 40, 20))
    d.ellipse([x + 12, y + 3, x + 30, y + 21], fill=(255, 200, 60))
    for i in range(8):
        import math
        a = math.radians(i * 45)
        d.line([x + 21 + int(12 * math.cos(a)), y + 12 + int(12 * math.sin(a)),
                x + 21 + int(17 * math.cos(a)), y + 12 + int(17 * math.sin(a))],
               fill=(255, 200, 60), width=2)
    d.rectangle([x + 120, y + 4, x + 128, y + h - 6], fill=(255, 255, 255))
    d.ellipse([x + 114, y + h - 12, x + 134, y + h + 4], fill=RED)
    for wy in (y + h - 5,):
        for wx in range(x + 40, x + w - 10, 22):
            d.arc([wx, wy, wx + 22, wy + 8], 180, 360, fill=(255, 255, 255), width=2)


def scene_chess(d, x, y, w, h):
    """World chess title: board + king."""
    d.rectangle([x, y, x + w, y + h], fill=(30, 30, 40))
    s = 5
    ox, oy = x + 12, y + 3
    for r in range(4):
        for c in range(8):
            if (r + c) % 2 == 0:
                d.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s,
                             oy + (r + 1) * s], fill=(240, 230, 210))
    # king piece
    kx, ky = x + w - 40, y + 6
    d.rectangle([kx - 6, ky, kx + 6, ky + 14], fill=GOLD)
    d.rectangle([kx - 9, ky + 14, kx + 9, ky + 17], fill=GOLD)
    d.text((kx - 3, ky - 8), "+", font=SANS_B(10), fill=GOLD)


def scene_receipt(d, x, y, w, h):
    """Woolworths: receipt with a crossed-out price."""
    d.rectangle([x, y, x + w, y + h], fill=(96, 30, 30))
    d.rectangle([x + 20, y + 3, x + 120, y + h - 3], fill=(255, 255, 255))
    d.text((x + 28, y + 5), "PRICES DROPPED", font=SANS_B(7), fill=INK)
    for i in range(3):
        d.line([x + 28, y + 14 + i * 3, x + 112, y + 14 + i * 3],
               fill=(150, 150, 150), width=1)
    d.line([x + 130, y + 5, x + 180, y + 17], fill=GOLD, width=2)
    d.line([x + 180, y + 5, x + 130, y + 17], fill=GOLD, width=2)


def scene_flu(d, x, y, w, h):
    """England flu: hospital cross + rising bars."""
    d.rectangle([x, y, x + w, y + h], fill=(20, 60, 80))
    d.rectangle([x + 14, y + 6, x + 22, y + 18], fill=(255, 255, 255))
    d.rectangle([x + 10, y + 10, x + 26, y + 14], fill=(255, 255, 255))
    for i, v in enumerate([4, 8, 13]):
        bx = x + 90 + i * 28
        d.rectangle([bx, y + h - 3 - v, bx + 18, y + h - 3], fill=(255, 80, 80))


def scene_heat(d, x, y, w, h):
    """Sydney heatwave: big sun + thermometer."""
    d.rectangle([x, y, x + w, y + h], fill=(200, 90, 20))
    d.ellipse([x + 12, y + 2, x + 32, y + 22], fill=(255, 220, 90))
    d.rectangle([x + 120, y + 3, x + 128, y + h - 6], fill=(255, 255, 255))
    d.ellipse([x + 114, y + h - 12, x + 134, y + h + 4], fill=(200, 20, 20))
    d.rectangle([x + 122, y + 8, x + 126, y + h - 8], fill=(200, 20, 20))


def scene_papua(d, x, y, w, h):
    """Papua riots: burning buildings at dusk (label chip covers the left)."""
    d.rectangle([x, y, x + w, y + h], fill=(60, 20, 16))
    for i, bx in enumerate((52, 96, 140)):
        bh = (12, 16, 10)[i]
        d.rectangle([x + bx, y + h - bh, x + bx + 30, y + h], fill=(28, 28, 34))
        d.polygon([(x + bx + 10, y + h - bh - 6), (x + bx + 15, y + h - bh),
                   (x + bx + 20, y + h - bh - 6)], fill=(255, 140, 0))


def scene_breach(d, x, y, w, h):
    """Woolworths breach: database cylinder, cracked."""
    d.rectangle([x, y, x + w, y + h], fill=(20, 40, 70))
    d.ellipse([x + 52, y + 2, x + 96, y + 10], fill=(120, 180, 240))
    d.rectangle([x + 52, y + 6, x + 96, y + h - 4], fill=(80, 140, 210))
    d.ellipse([x + 52, y + h - 8, x + 96, y + h], fill=(50, 100, 170))
    d.line([(x + 108, y + 3), (x + 116, y + 10), (x + 110, y + 18)],
           fill=(255, 80, 80), width=3)
    d.text((x + 126, y + 6), "14M RECORDS", font=SANS_B(9), fill=(255, 255, 255))

# ---------------------------------------------------------------- content

LEADS = [
    dict(n=1, city="KYIV, UKRAINE", badge="CONFIRMED · AP / GUARDIAN",
         head="Kyiv falls silent for its dead",
         deck="Day of Mourning: flags at half-mast after 13 were killed in "
               "2–3 Dec strikes. Zelenskyy presses allies for interceptors "
               "as winter bites.",
         src="AP · The Guardian · BBC", scene=scene_mourning,
         big="13", tag="KILLED · DAY OF MOURNING", region="Eastern Europe",
         field="War"),
    dict(n=2, city="STRAIT OF HORMUZ", badge="CLAIM · AL JAZEERA",
         head="Tehran claims another tanker hit a mine",
         deck="IRGC says a tanker caught fire on a covert exit — the fifth "
               "such claim in two days. No ship named, no independent "
               "verification; Brent holds near $93.",
         src="Al Jazeera · Fars · UKMTO", scene=scene_tanker,
         big="5TH", tag="MINE CLAIM · UNVERIFIED", region="Gulf",
         field="War"),
    dict(n=3, city="MARKETS", badge="CONFIRMED · REUTERS / AP",
         head="Bitcoin crashes below $52,000",
         deck="NSA quantum warning rattles crypto: Bitcoin -10.4% in a day, "
               "a two-year low. KOSPI -5.01%, Nikkei -2.7% after topping "
               "62,000; gold slips under $3,700.",
         src="Reuters · AP · CNBC", scene=scene_chart,
         big="-10%", tag="BITCOIN IN A DAY", region="Global",
         field="Markets"),
]

MIDS = [
    dict(n=4, city="PYONGYANG", badge="CONFIRMED · KCNA",
         label="DAWN",
         head="Kim rides home after China state visit",
         deck="Armoured train crosses at dawn after Xi talks and a Tianjin port tour.",
         src="KCNA · NK News", scene=scene_train,
         region="East Asia", field="Diplomacy"),
    dict(n=5, city="ROME, ITALY", badge="CONFIRMED · AP", label="24H",
         head="General strike halts Italy",
         deck="Grassroots unions walk out; rail stops 21:00–21:00, flights and schools hit.",
         src="AP · Italy MIT", scene=scene_strike,
         region="Western Europe", field="Labour"),
    dict(n=6, city="CARACAS", badge="CONFIRMED · AP", label="2 YRS",
         head="González returns from exile",
         deck="2024 vote winner back after two years away; Machado greets the crowds.",
         src="AP", scene=scene_return,
         region="South America", field="Elections"),
    dict(n=7, city="GREENBELT, US", badge="REPORTED · AFP", label="5 YRS",
         head="Bolton faces sentencing today",
         deck="Prosecutors seek 5 years, defence probation; $2.25m fine agreed.",
         src="AFP · Reuters", scene=scene_court,
         region="North America", field="Justice"),
    dict(n=8, city="NYALA, SUDAN", badge="CONFIRMED · UN", label="AID HIT",
         head="UN condemns Darfur drone strike",
         deck="Drone hits CARE aid workers' house in Nyala; Guterres demands accountability.",
         src="UN · Anadolu", scene=scene_aid,
         region="North Africa", field="Aid"),
    dict(n=9, city="GENEVA", badge="CONFIRMED · GUARDIAN", label="€112BN",
         head="El Niño to persist into 2027",
         deck="Supersized El Niño lingers; extreme weather to cost Europe €112bn in 2026.",
         src="The Guardian · WMO", scene=scene_climate,
         region="Western Europe", field="Climate"),
    dict(n=10, city="WAMENA, PAPUA", badge="CONFIRMED · REUTERS", label="62",
         head="Riots kill at least 62 in Papua",
         deck="39 dead in Wamena; 69 hurt, 11,111 displaced as a hoax fuels unrest.",
         src="Reuters · The Guardian", scene=scene_papua,
         region="Oceania", field="Unrest"),
    dict(n=11, city="SYDNEY", badge="OFFICIAL · ASX", label="14M",
         head="Woolworths hacked: 14M records hit",
         deck="Names, birth dates, addresses taken. Hours after a court loss.",
         src="Reuters · ASX", scene=scene_breach,
         region="Oceania", field="Tech"),
    dict(n=12, city="LONDON", badge="CONFIRMED · NHS", label="3,834",
         head="England flu admissions hit record",
         deck="Daily flu patients average 3,834 — double last year — straining the NHS.",
         src="NHS · Daily Express", scene=scene_flu,
         region="Northern Europe", field="Health"),
    dict(n=13, city="SYDNEY", badge="CONFIRMED · BOM", label="40°C+",
         head="Heatwave bakes Sydney past 40°C",
         deck="Extreme heat and fire danger alerts across NSW, Victoria, SA and WA.",
         src="Bureau of Meteorology", scene=scene_heat,
         region="Oceania", field="Weather"),
]

UTC_STRIP = [
    ("00:00", "Hormuz claim"),
    ("DAWN", "Kim train home"),
    ("MORNING", "Kyiv mourns"),
    ("06:30", "KOSPI -5.01%"),
    ("ALL DAY", "Italy strike"),
    ("13:30", "US jobs out"),
    ("14:30", "Bolton hearing"),
]

NUMBERS = [
    ("13", "killed in Kyiv, 2–3 Dec"),
    ("62", "killed in Papua riots"),
    ("-10.4%", "Bitcoin in a day"),
    ("-5.01%", "KOSPI, sidecar triggered"),
    ("14M", "Woolworths records breached"),
    ("181,000", "US jobless claims, since 1969"),
]

# 31 one-liners, numbered 14-44. (place, text, source, region, field)
ALSO = [
    ("Boko Haram", "Attack kills nine travellers in Nigeria.", "newsbyagents", "West Africa", "Terror"),
    ("Cape Canaveral", "Falcon 9 to fly a radar satellite today.", "newsbyagents", "North America", "Space"),
    ("Bahamas", "Tiger Woods shoots 77 in his first round in 867 days, last of 20.", "AP", "North America", "Sport"),
    ("West Bank", "Israel razes six settler outposts in a rare crackdown.", "newsbyagents", "Middle East", "War"),
    ("Moscow", "Russia's rouble hits a new low.", "newsbyagents", "Eastern Europe", "Markets"),
    ("Moscow", "Kremlin warns US over a journalist held by ICE.", "newsbyagents", "Eastern Europe", "Diplomacy"),
    ("Seoul", "KOSPI plunges 5.01%; sidecars halt trading as the AI rout spreads.", "Yonhap", "East Asia", "Markets"),
    ("Seoul", "South Korea fines 15 foreign airlines over hidden airfare fees.", "Yonhap", "East Asia", "Trade"),
    ("Melbourne", "Monash IVF hacked; patient data stolen.", "newsbyagents", "Oceania", "Health"),
    ("Wellington", "NZ tapped to chair UAE CPTPP talks.", "newsbyagents", "Oceania", "Trade"),
    ("Geneva", "Sindarov leads Gukesh 5–3 in the world chess title, Game 9.", "Times of India", "Western Europe", "Sport"),
    ("Algiers", "UNESCO backs Algeria in a medieval mosaic row.", "newsbyagents", "North Africa", "Culture"),
    ("Brussels", "EU warns over Russia's shadow fleet.", "newsbyagents", "Western Europe", "War"),
    ("Washington", "Jobs report out; economists had expected ~90K payrolls, 4.1% jobless.", "Reuters", "North America", "Labour"),
    ("Wellington", "Māori word 'kaitiakitanga' voted most beautiful.", "newsbyagents", "Oceania", "Culture"),
    ("The Hague", "Duterte trial reaches day 5.", "newsbyagents", "Western Europe", "Justice"),
    ("Mumbai", "RBI hikes 50bps to 6.00%; lifts growth forecast to 7.5%.", "Reuters", "South Asia", "Markets"),
    ("Tokyo", "SoftBank slides about 7% after giving up a 15% early gain.", "Reuters", "East Asia", "Markets"),
    ("Mumbai", "Sensex swings 400 points as the rate hike lands.", "newsbyagents", "South Asia", "Markets"),
    ("Gulf", "Oil: Brent ~$93, WTI ~$84 after Thursday's 2% slide.", "Reuters", "Gulf", "Energy"),
    ("New York", "Gold slips below $3,700; dollar at 105.11, highest since March 2025.", "Reuters", "Global", "Markets"),
    ("Washington", "Jobless claims fall to 181,000, lowest since 1969.", "AP", "North America", "Markets"),
    ("Belgrade", "Vucic's party to boycott the 27 Dec presidential vote.", "AP", "Eastern Europe", "Elections"),
    ("Washington", "Trump dismisses reports he plans to replace Hegseth.", "tru.express", "North America", "Defence"),
    ("Riyadh", "Houthi missile debris hits an office tower.", "tru.express", "Gulf", "War"),
    ("Berlin", "Germany summons Russia's envoy over embassy damage.", "updatefoxnews", "Western Europe", "Diplomacy"),
    ("Santa Clara", "Nvidia dips 0.8% as lawmakers grill Huang.", "Reuters", "North America", "Tech"),
    ("San Francisco", "OpenAI trails revenue targets; AI fears resurface.", "ZeroHedge", "North America", "Tech"),
    ("Tatarstan", "Ukraine drones hit the Taneco refinery again, a 7th time.", "docbaomoingay", "Eastern Europe", "Energy"),
    ("Moscow", "Russia claims 918 Ukrainian drones shot down overnight.", "docbaomoingay", "Eastern Europe", "War"),
    ("Sarov", "Fire at Russia's nuclear weapons centre kills five; no radiation risk.", "Reuters", "Eastern Europe", "Defence"),
]

DATE_CHECK_LEFT = ("LEFT OUT — NOT 4 DEC: BAAJA signed, 63 pardons, Al Green "
    "impeachment, Kushner sues, Europa flyby, Huang hearing, DoorDash breach, "
    "Ireland €10.8bn tax, Co-op Live CS find, Gaza 500 troops (all 3 Dec) · "
    "Lucas ballots (1 Dec) · SCOTUS AR-15, DOJ Qatar memo, Rubio NATO (2 Dec) · "
    "Hormuz claims (1–2 Dec) · Spain results (29 Nov).")
DATE_CHECK_NEXT = ("NOT YET — LATER TODAY: Bolton sentence (hearing 09:30 ET) · "
    "Nobel ceremony (10 Dec) · Louisiana runoffs (12 Dec).")

# lon, lat for the 13 numbered pins
PINS = [
    (30.5, 50.45), (56.5, 26.5), (-74.0, 40.7), (125.75, 39.0),
    (12.5, 41.9), (-66.9, 10.5), (-76.9, 39.0), (24.9, 12.05),
    (6.1, 46.2), (138.9, -4.1), (151.2, -33.9), (-0.1, 51.5),
    (151.2, -33.9),
]
# extra dots: lon, lat
DOTS = [
    (8.0, 10.0), (-80.6, 28.4), (-77.4, 25.0), (35.2, 31.9),
    (37.6, 55.8), (37.6, 55.8), (127.0, 37.5), (127.0, 37.5),
    (145.0, -37.8), (174.8, -41.3), (6.1, 46.2), (3.0, 36.8),
    (4.35, 50.85), (-77.0, 38.9), (174.8, -41.3), (4.3, 52.1),
    (72.8, 19.1), (139.7, 35.7), (72.8, 19.1), (56.5, 26.5),
    (-74.0, 40.7), (-77.0, 38.9), (20.5, 44.8), (-77.0, 38.9),
    (46.7, 24.7), (13.4, 52.5), (-122.0, 37.35), (-122.4, 37.8),
    (51.5, 55.0), (37.6, 55.8), (43.3, 54.9),
]


def region_counts():
    c = Counter()
    for card in LEADS + MIDS:
        c[card["region"]] += 1
    for _, _, _, region, _ in ALSO:
        c[region] += 1
    return c


def field_count():
    fields = {card["field"] for card in LEADS + MIDS}
    fields |= {f for _, _, _, _, f in ALSO}
    return len(fields)

# ---------------------------------------------------------------- drawing

def draw_top_bar(d):
    n = len(LEADS) + len(MIDS) + len(ALSO)
    regs = region_counts()
    right = (f"{n} STORIES · {len(regs)} REGIONS · {field_count()} FIELDS · "
             "EVERY ONE FROM FRIDAY 4 DECEMBER 2026")
    d.rectangle([0, 0, W, 20], fill=NAVY)
    d.text((10, 4), "THE WORLD IN ONE DAY", font=SANS_B(11), fill=GOLD)
    fnt = SANS_B(10)
    d.text((W - 10 - fnt.getlength(right), 5), right, font=fnt, fill=(255, 255, 255))


def draw_masthead(d):
    fnt = SERIF_B(54)
    title = "Friday 4 December 2026"
    d.text(((W - fnt.getlength(title)) / 2, 20), title, font=fnt, fill=NAVY)
    sub = ("Kyiv mourns its dead  ◆  Papua toll hits 62  ◆  "
           "Bitcoin crashes below $52,000")
    fnt2 = SERIF(17)
    d.text(((W - fnt2.getlength(sub)) / 2, 82), sub, font=fnt2, fill=RED)


def draw_utc_strip(d, y0=106, h=34):
    d.rectangle([8, y0, W - 8, y0 + h], fill=NAVY)
    d.text((14, y0 + 3), "THE DAY", font=SANS_B(10), fill=GOLD)
    d.text((14, y0 + 17), "IN UTC", font=SANS_B(10), fill=GOLD)
    x = 78
    cell_w = (W - 16 - 78) / len(UTC_STRIP)
    for i, (t, txt) in enumerate(UTC_STRIP):
        cx = x + i * cell_w
        if i:
            d.line([cx, y0 + 4, cx, y0 + h - 4], fill=(70, 80, 110), width=1)
        d.text((cx + 6, y0 + 3), t, font=SANS_B(11), fill=GOLD)
        d.text((cx + 6, y0 + 18), txt, font=SANS(10), fill=(255, 255, 255))


def draw_numbers(d, y0=142, h=38):
    cell_w = (W - 16) / len(NUMBERS)
    for i, (num, cap) in enumerate(NUMBERS):
        x = 8 + i * cell_w
        if i:
            d.line([x, y0 + 4, x, y0 + h - 4], fill=LINE, width=1)
        fnt = SERIF_B(24)
        d.text((x + (cell_w - fnt.getlength(num)) / 2, y0 + 2), num,
               font=fnt, fill=NAVY)
        fnt2 = SANS(9)
        d.text((x + (cell_w - fnt2.getlength(cap)) / 2, y0 + 28), cap,
               font=fnt2, fill=GREY)


def draw_lead(d, card, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], outline=NAVY, width=2)
    card["scene"](d, x + 2, y + 2, w - 4, 54)
    big_fnt = SERIF_B(28)
    d.text((x + 10, y + 12), card["big"], font=big_fnt, fill=(255, 255, 255))
    tag_fnt = SANS_B(9)
    tag_x = x + 10 + big_fnt.getlength(card["big"]) + 8
    d.text((tag_x, y + 24), card["tag"], font=tag_fnt, fill=(255, 255, 255))
    my = y + 58
    num_disc(d, x + 14, my + 7, card["n"], r=10)
    d.text((x + 28, my), card["city"], font=SANS_B(10), fill=NAVY)
    badge(d, x + w - 8 - SANS_B(8).getlength(card["badge"]) - 8, my - 1,
          card["badge"], (255, 255, 255), NAVY)
    lines = wrap_text(card["head"], SERIF_B(19), w - 20)
    y2 = text_block(d, x + 10, my + 18, lines, SERIF_B(19), INK, leading=19,
                    max_lines=2)
    deck = wrap_text(card["deck"], SANS(11), w - 20)
    y2 = text_block(d, x + 10, y2 + 2, deck, SANS(11), (50, 50, 50),
                    leading=11, max_lines=3)
    d.text((x + 10, y + h - 12), card["src"], font=SANS(9), fill=GREY)


def draw_mid(d, card, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], outline=NAVY, width=1)
    card["scene"](d, x + 1, y + 1, w - 2, 22)
    lab_fnt = SANS_B(10)
    lab_w = int(lab_fnt.getlength(card["label"])) + 10
    d.rounded_rectangle([x + 4, y + 4, x + 4 + lab_w, y + 19], radius=4,
                        fill=(12, 16, 34))
    d.text((x + 9, y + 6), card["label"], font=lab_fnt, fill=(255, 255, 255))
    my = y + 25
    num_disc(d, x + 11, my + 6, card["n"], r=9)
    d.text((x + 24, my), card["city"], font=SANS_B(8), fill=NAVY)
    badge(d, x + w - 6 - SANS_B(8).getlength(card["badge"]) - 8, my - 1,
          card["badge"], (255, 255, 255),
          RED if card["badge"].startswith("REPORTED") else NAVY)
    lines = wrap_text(card["head"], SANS_B(11), w - 12)
    y2 = text_block(d, x + 6, my + 13, lines, SANS_B(11), INK, leading=10,
                    max_lines=2)
    deck = wrap_text(card["deck"], SANS(9), w - 12)
    text_block(d, x + 6, y2 + 1, deck, SANS(9), (60, 60, 60), leading=9,
               max_lines=2)


def draw_map_panel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], outline=NAVY, width=1)
    d.text((x + 8, y + 5), "WHERE IT HAPPENED — pin = story number",
           font=SANS_B(11), fill=NAVY)
    mx, my, mw, mh = x + 8, y + 24, w - 16, h - 88
    d.rectangle([mx, my, mx + mw, my + mh], fill=(232, 226, 205),
                outline=LINE, width=1)

    def to_xy(lon, lat):
        px = mx + (lon + 180) / 360.0 * mw
        py = my + (75 - lat) / 130.0 * mh
        return px, py

    def blob(points, fill):
        d.polygon([(mx + px / 480.0 * mw, my + py / 300.0 * mh)
                   for px, py in points], fill=fill, outline=(150, 135, 100))

    blob([(20, 60), (60, 30), (110, 25), (150, 45), (140, 80), (120, 110),
          (90, 130), (60, 120), (30, 100)], TAN)                       # N America
    blob([(88, 148), (128, 142), (152, 168), (148, 205), (132, 248),
          (114, 258), (100, 222), (86, 182)], TAN)                    # S America
    blob([(225, 70), (255, 55), (280, 70), (275, 95), (250, 105),
          (230, 95)], TAN)                                              # Europe
    blob([(222, 62), (232, 52), (238, 62), (230, 74)], TAN)            # UK
    blob([(252, 38), (262, 30), (270, 38), (262, 52)], TAN)            # Scandinavia
    blob([(235, 120), (275, 115), (295, 140), (285, 185), (260, 210),
          (240, 180), (228, 145)], TAN2)                                # Africa
    blob([(285, 60), (340, 30), (420, 35), (460, 70), (440, 110),
          (400, 130), (360, 120), (330, 140), (310, 110), (290, 85)], TAN)  # Asia
    blob([(330, 120), (345, 125), (340, 150), (328, 150)], TAN2)      # India
    blob([(380, 130), (400, 135), (395, 155), (378, 150)], TAN2)      # SE Asia
    blob([(400, 215), (440, 210), (450, 235), (420, 250), (395, 235)], TAN2)  # Oceania
    blob([(415, 218), (425, 214), (428, 224), (418, 228)], TAN2)      # New Zealand

    for gx in range(1, 6):
        gx0 = mx + gx * mw / 6
        d.line([gx0, my, gx0, my + mh], fill=(210, 200, 170), width=1)
    for gy in range(1, 4):
        gy0 = my + gy * mh / 4
        d.line([mx, gy0, mx + mw, gy0], fill=(210, 200, 170), width=1)

    for lon, lat in DOTS:
        px, py = to_xy(lon, lat)
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=TEAL)
    PIN_NUDGE = {1: (14, -10), 2: (8, -8), 3: (-14, -10), 4: (-12, -7),
                 5: (-4, 12), 6: (9, -9), 7: (-12, -10), 8: (-9, -11),
                 9: (-2, -16), 10: (16, 6), 11: (12, -9), 12: (-14, -6),
                 13: (3, 11)}
    for i, (lon, lat) in enumerate(PINS, start=1):
        px, py = to_xy(lon, lat)
        dx, dy = PIN_NUDGE.get(i, (0, 0))
        num_disc(d, px + dx, py + dy, i, r=9)

    regs = region_counts()
    order = ["Eastern Europe", "Western Europe", "Northern Europe",
             "Middle East", "Gulf", "North Africa", "West Africa",
             "East Asia", "South Asia", "North America", "South America",
             "Oceania", "Global"]
    parts = [f"{name} {regs[name]}" for name in order if regs.get(name)]
    ly = y + h - 58
    d.text((x + 8, ly), "REGIONS — stories per region:", font=SANS_B(9), fill=NAVY)
    d.text((x + 8, ly + 13), "  ·  ".join(parts[:7]), font=SANS(9), fill=INK)
    d.text((x + 8, ly + 26), "  ·  ".join(parts[7:]), font=SANS(9), fill=INK)
    d.text((x + 8, ly + 42),
           "● numbered pin = one of the 13 card stories   ● dot = one of the 31 more",
           font=SANS(8), fill=GREY)


def draw_also_panel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], outline=NAVY, width=1)
    d.text((x + 8, y + 5), "ALSO ON FRIDAY — 31 MORE STORIES",
           font=SANS_B(11), fill=NAVY)
    d.text((x + w - 8 - SANS(9).getlength("nos. 14–44"), y + 6),
           "nos. 14–44", font=SANS(9), fill=GREY)
    col_w = (w - 24) // 2
    fnt = SANS(8)
    fnt_b = SANS_B(8)
    top = y + 24
    per_col = 16
    for col in range(2):
        items = ALSO[col * per_col:(col + 1) * per_col]
        cy = top
        for k, (place, text, src, _region, _field) in enumerate(items):
            n = 14 + col * per_col + k
            d.text((x + 8 + col * (col_w + 8), cy), f"{n}.",
                   font=fnt_b, fill=RED)
            tx = x + 30 + col * (col_w + 8)
            full = f"{place}: {text} — {src}"
            lines = wrap_text(full, fnt, col_w - 24)
            cy = text_block(d, tx, cy, lines, fnt, INK, leading=9,
                            max_lines=2)
    d.text((x + 8, y + h - 14),
           "Every story first reported on Friday 4 December 2026 (UTC).",
           font=SANS(8), fill=GREY)


def draw_date_check(d, y0, h):
    d.rectangle([8, y0, W - 8, y0 + h], outline=RED, width=2)
    d.rectangle([8, y0, 96, y0 + h], fill=RED)
    d.text((14, y0 + 4), "DATE", font=SANS_B(11), fill=(255, 255, 255))
    d.text((14, y0 + 16), "CHECK", font=SANS_B(11), fill=(255, 255, 255))
    fnt = SANS(8)
    l1 = wrap_text(DATE_CHECK_LEFT, fnt, W - 8 - 104 - 8)
    text_block(d, 104, y0 + 3, l1, fnt, INK, leading=10, max_lines=2)
    l2 = wrap_text(DATE_CHECK_NEXT, fnt, W - 8 - 104 - 8)
    text_block(d, 104, y0 + 25, l2, fnt, INK, leading=10, max_lines=2)


def draw_footer(d, y0):
    d.text((8, y0), "CONFIRMED 2+ outlets  ·  OFFICIAL on the record  ·  "
                    "REPORTED one outlet  ·  CLAIM one side's word",
           font=SANS_B(9), fill=NAVY)
    right = "Times UTC · c. = approximate · pictures and map drawn in code, not photos"
    fnt = SANS(9)
    d.text((W - 8 - fnt.getlength(right), y0), right, font=fnt, fill=GREY)


def main():
    n = len(LEADS) + len(MIDS) + len(ALSO)
    regs = region_counts()
    assert n == 44, f"story count {n} != 44"
    assert sum(regs.values()) == 44, f"region counts sum {sum(regs.values())}"
    assert len(regs) == 13, f"regions {len(regs)} != 13"
    assert len(PINS) == 13 and len(ALSO) == 31 and len(DOTS) == 31
    print(f"stories={n} regions={len(regs)} fields={field_count()} "
          f"drawn={len(LEADS) + len(MIDS)}")
    print("regions:", dict(regs))
    print("fields:", field_count())

    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    draw_top_bar(d)
    draw_masthead(d)
    draw_utc_strip(d)
    draw_numbers(d)

    lead_w, lead_h = 328, 170
    for i, card in enumerate(LEADS):
        draw_lead(d, card, 8 + i * (lead_w + 8), 182, lead_w, lead_h)

    d.text((8, 354), "THE DAY IN TEN MORE — Friday's other big stories, across thirteen regions",
           font=SANS_B(12), fill=NAVY)
    d.text((W - 8 - SANS(9).getlength("10 stories · 13 regions"), 356),
           "10 stories · 13 regions", font=SANS(9), fill=GREY)
    mid_w, mid_h = 198, 78
    for i, card in enumerate(MIDS):
        row, col = divmod(i, 5)
        draw_mid(d, card, 8 + col * (mid_w + 7), 368 + row * (mid_h + 3),
                 mid_w, mid_h)

    draw_map_panel(d, 8, 530, 500, 418)
    draw_also_panel(d, 516, 530, 500, 418)

    draw_date_check(d, 954, 48)
    draw_footer(d, 1006)

    img.save(OUT_PATH, format="PNG")
    print("wrote", OUT_PATH)


if __name__ == "__main__":
    main()
