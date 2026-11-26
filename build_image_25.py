#!/usr/bin/env python3
"""Build entry.png for make.fun 'Sum up 25 November's world news in one image'.

Square 1024x1024 broadsheet front page. Every word is typeset with PIL
(Noto Serif + Noto Sans) so the text stays crisp at thumbnail size.
All 35 stories happened or were first reported on Wednesday 25 Nov 2026.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 241, 227)
INK = (26, 24, 20)
MUTE = (96, 88, 74)
RULE = (26, 24, 20)
RED = (164, 38, 30)
BLUE = (30, 74, 138)
TEAL = (14, 116, 110)
GOLD = (176, 124, 22)
GREEN = (46, 110, 52)
CARD = (255, 252, 244)

SER = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SERB = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERI = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SAN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANB = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def F(path, size):
    return ImageFont.truetype(path, size)


def tw(txt, font):
    b = d.textbbox((0, 0), txt, font=font)
    return b[2] - b[0]


def wrap(txt, font, width):
    words, lines, cur = txt.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text(x, y, txt, font, fill=INK, anchor="la"):
    d.text((x, y), txt, font=font, fill=fill, anchor=anchor)


def badge(x, y, num, colour):
    d.ellipse([x, y, x + 26, y + 26], fill=colour)
    text(x + 13, y + 4, str(num), F(SANB, 14), (255, 255, 255), "ma")


def chip(x, y, txt, colour):
    f = F(SANB, 10)
    w_ = tw(txt, f) + 12
    d.rectangle([x, y, x + w_, y + 17], fill=colour)
    text(x + 6, y + 3, txt, f, (255, 255, 255))
    return w_


# ---------------------------------------------------------------- top strip
d.rectangle([0, 0, W, 30], fill=INK)
text(512, 7, "THE WORLD IN ONE DAY  ·  35 STORIES  ·  8 REGIONS  ·  EVERY ONE DATED WEDNESDAY 25 NOVEMBER 2026",
     F(SANB, 13), PAPER, "ma")

# ---------------------------------------------------------------- masthead
text(512, 44, "THE WORLD IN ONE DAY", F(SERB, 63), INK, "ma")
text(512, 122, "Wednesday 25 November 2026 — the day in a single page", F(SERI, 21), MUTE, "ma")
text(512, 152, "Houthi drone hits Riyadh's tallest tower again · Huawei guilty in New York · US tariffs target 14 partners",
     F(SER, 15), INK, "ma")
d.line([28, 182, W - 28, 182], fill=RULE, width=3)
d.line([28, 187, W - 28, 187], fill=RULE, width=1)

# ---------------------------------------------------------------- stat strip
STATS = [("11", "wounded in Riyadh"), ("10 of 12", "counts vs Huawei"),
         ("14", "partners tariffed"), ("305", "drones downed claim"),
         ("6,803", "to be repatriated"), ("$94.81", "Brent crude")]
sx = 28
d.rectangle([28, 196, W - 28, 238], outline=RULE, width=1)
for i, (big, small) in enumerate(STATS):
    cx = 28 + i * 161
    text(cx + 80, 202, big, F(SERB, 19), RED if i % 2 == 0 else BLUE, "ma")
    text(cx + 80, 226, small, F(SAN, 10), MUTE, "ma")
    if i:
        d.line([cx, 200, cx, 234], fill=MUTE, width=1)

# region colour bar
REGIONS = [("MIDDLE EAST", RED, 5), ("N. AMERICA", BLUE, 7), ("EUROPE", TEAL, 6),
           ("ASIA", GOLD, 8), ("AFRICA", GREEN, 4), ("E. EUROPE", (110, 60, 140), 3),
           ("SPACE", (70, 70, 70), 1), ("GLOBAL", (150, 90, 30), 1)]
bx = 28
by = 246
for name, col, n in REGIONS:
    wseg = 34 + n * 9
    d.rectangle([bx, by, bx + wseg, by + 13], fill=col)
    bx += wseg + 4
text(28, by + 17, "STORIES BY REGION —  ", F(SANB, 10), MUTE)
rx = 28 + tw("STORIES BY REGION —  ", F(SANB, 10))
for name, col, n in REGIONS:
    text(rx, by + 17, "%s %d" % (name, n), F(SAN, 10), col)
    rx += tw("%s %d" % (name, n), F(SAN, 10)) + 12

# ---------------------------------------------------------------- heroes
HY = 292
HW = 312
HGAP = 16


def hero_frame(x, num, region, colour):
    d.rectangle([x, HY, x + HW, HY + 196], fill=CARD, outline=RULE, width=1)
    d.rectangle([x, HY, x + HW, HY + 84], fill=(238, 231, 210), outline=RULE, width=1)
    badge(x + 8, HY + 8, num, colour)
    text(x + HW - 8, HY + 9, region, F(SANB, 11), colour, "ra")


def hero_text(x, colour, head, deck, tag):
    lines = wrap(head, F(SERB, 15), HW - 20)
    for ln_i, ln in enumerate(lines):
        text(x + 10, HY + 90 + ln_i * 19, ln, F(SERB, 15))
    dy = HY + 90 + len(lines) * 19 + 2
    for ln in wrap(deck, F(SAN, 10), HW - 20):
        text(x + 10, dy, ln, F(SAN, 10), MUTE)
        dy += 13
    chip(x + 10, HY + 172, tag, colour)


# hero 1: Riyadh tower + drone
hx = 28
hero_frame(hx, 1, "MIDDLE EAST", RED)
d.rectangle([hx + 128, HY + 14, hx + 176, HY + 76], fill=(90, 96, 110))          # tower
d.polygon([(hx + 152, HY + 4), (hx + 140, HY + 16), (hx + 164, HY + 16)], fill=(60, 64, 76))
for r in range(5):
    for c in range(3):
        d.rectangle([hx + 134 + c * 13, HY + 20 + r * 11, hx + 142 + c * 13, HY + 26 + r * 11], fill=(250, 220, 130))
d.ellipse([hx + 196, HY + 16, hx + 214, HY + 26], fill=RED)                       # drone burst
d.line([hx + 178, HY + 22, hx + 196, HY + 22], fill=RED, width=2)
d.rectangle([hx + 40, HY + 66, hx + 264, HY + 76], fill=(120, 110, 92))           # ground
hero_text(hx, RED,
          "Houthi drone hits Riyadh's tallest tower again",
          "Second strike in a week wounds 11; the coalition answers with strikes on Yemen's Hodeidah port.",
          "CONFIRMED · REUTERS")

# hero 2: phone + gavel (Huawei verdict)
hx = 28 + HW + HGAP
hero_frame(hx, 2, "UNITED STATES", BLUE)
d.rounded_rectangle([hx + 116, HY + 8, hx + 168, HY + 78], 8, fill=(40, 44, 54))
d.rectangle([hx + 122, HY + 16, hx + 162, HY + 62], fill=(120, 170, 220))
d.line([hx + 196, HY + 38, hx + 252, HY + 64], fill=(120, 84, 40), width=7)        # gavel handle
d.rectangle([hx + 222, HY + 24, hx + 246, HY + 42], fill=(150, 104, 52))           # gavel head
d.rectangle([hx + 200, HY + 70, hx + 262, HY + 76], fill=(90, 62, 30))
hero_text(hx, BLUE,
          "Huawei guilty on 10 of 12 counts in New York",
          "A federal jury convicts the Chinese tech giant of bank fraud, sanctions breaches and stealing US trade secrets.",
          "VERDICT · REUTERS")

# hero 3: container ship + tariff crates
hx = 28 + 2 * (HW + HGAP)
hero_frame(hx, 3, "TRADE", TEAL)
d.polygon([(hx + 52, HY + 58), (hx + 252, HY + 58), (hx + 232, HY + 78), (hx + 72, HY + 78)], fill=(52, 58, 70))
for i, col in enumerate([(164, 38, 30), (30, 74, 138), (176, 124, 22), (14, 116, 110), (110, 60, 140), (46, 110, 52)]):
    d.rectangle([hx + 76 + (i % 3) * 56, HY + 40 - (i // 3) * 18, hx + 124 + (i % 3) * 56, HY + 56 - (i // 3) * 18], fill=col)
d.line([hx + 40, HY + 80, hx + 264, HY + 80], fill=BLUE, width=2)
hero_text(hx, TEAL,
          "US proposes new tariffs on 14 trading partners",
          "Washington targets what it calls excess factory capacity — and the highest rates land on China, blamed most for flooding world markets.",
          "OFFICIAL · REUTERS")

# ---------------------------------------------------------------- grid cards
GRID = [
    (4, "UKRAINE WAR", (110, 60, 140), "Ukrainian drones strike refineries in Russia's Samara region overnight; Moscow says 305 drones were downed."),
    (5, "UKRAINE WAR", (110, 60, 140), "Russian strike kills 2 and injures 48 as Kyiv publicly explains its attack on a Russian vessel off Libya."),
    (6, "ASIA", GOLD, "Malaysia will repatriate 6,803 Myanmar nationals despite the ICJ's genocide ruling."),
    (7, "ASIA", GOLD, "Magnitude 5.3 earthquake shakes Nepal; tremors felt in India, Bhutan and China."),
    (8, "MARKETS", BLUE, "Anthropic shares slide below the $83 IPO price, erasing nearly $200bn in value."),
    (9, "SPACE", (70, 70, 70), "A Pakistani astronaut becomes the first foreigner to board China's Tiangong space station."),
    (10, "UNITED STATES", BLUE, "Thanksgiving travel snarled as ground stops hit Chicago O'Hare two days running."),
    (11, "UNITED STATES", BLUE, "US consumer confidence jumps to its highest level in nearly two years."),
    (12, "EUROPE", TEAL, "Hungary approves a 1% wealth tax on millionaires."),
    (13, "MIDDLE EAST", RED, "Iran claims mines set four tankers ablaze in the Strait of Hormuz — unconfirmed by any maritime authority."),
]
GY = 500
GW, GH, GG = 184, 92, 8
for i, (num, region, colour, body) in enumerate(GRID):
    x = 28 + (i % 5) * (GW + GG)
    y = GY + (i // 5) * (GH + GG)
    d.rectangle([x, y, x + GW, y + GH], fill=CARD, outline=MUTE, width=1)
    badge(x + 6, y + 6, num, colour)
    text(x + 38, y + 9, region, F(SANB, 9), colour)
    for j, ln in enumerate(wrap(body, F(SAN, 10), GW - 14)):
        text(x + 7, y + 34 + j * 13, ln, F(SAN, 10))

# ---------------------------------------------------------------- map strip
MY = 704
d.rectangle([28, MY, 620, MY + 112], fill=(238, 231, 210), outline=RULE, width=1)
text(40, MY + 6, "WHERE IT HAPPENED", F(SERB, 13))
LAND = [
    "  ####    ##   #####  ######   ##    ",
    " ########  ##  ##################### ",
    "  ######        ########  #########  ",
    "   ####   ##     ######    #######   ",
    "    ##   ####     ####      #####    ",
    "        ######     ##        ###     ",
    "         ####                 #      ",
]
for r, row in enumerate(LAND):
    for c, ch in enumerate(row):
        if ch == "#":
            d.ellipse([52 + c * 14, MY + 30 + r * 11, 55 + c * 14, MY + 33 + r * 11], fill=(120, 112, 92))
PINS = [(1, 300, 44), (2, 118, 34), (3, 140, 42), (4, 330, 34), (6, 428, 62), (7, 420, 52), (9, 452, 40), (13, 292, 56)]
for num, px, py in PINS:
    d.ellipse([px - 8, MY + py - 8, px + 8, MY + py + 8], fill=RED)
    text(px, MY + py - 6, str(num), F(SANB, 9), (255, 255, 255), "ma")

# date check box
d.rectangle([636, MY, W - 28, MY + 112], fill=CARD, outline=RED, width=2)
text(652, MY + 8, "DATE CHECK", F(SERB, 14), RED)
DC = ("Every story on this page happened, or was first reported, on "
      "Wednesday 25 November 2026. The Huawei verdict, the Riyadh strike "
      "and the tariff proposal all landed on the day itself.")
for j, ln in enumerate(wrap(DC, F(SAN, 11), W - 28 - 652 - 14)):
    text(652, MY + 34 + j * 15, ln, F(SAN, 11))

# ---------------------------------------------------------------- briefs
BRIEFS_L = [
    "Trump pardons Thanksgiving turkeys Freedom and Feathers at the White House.",
    "Wrongly deported migrant Abrego Garcia leaves the US for Spain, ending his legal fight.",
    "Saudi national kidnapped by suspected Islamic State militants in Niger.",
    "MI5 warns UK defence chiefs to watch for Russian sabotage plots.",
    "China investigates its Shanghai party chief in a widening purge.",
    "EU weighs visa bans and quotas on Chinese cars.",
    "France's Senate rejects a crypto-assets declaration.",
    "South Korea pays rewards to students who report AI cheating.",
    "DR Congo military aircraft reported missing.",
    "Syria's landmines keep maiming children, aid groups warn.",
    "Iran faces medicine shortages and rationing.",
]
BRIEFS_R = [
    "South Africa launches a national AI push.",
    "Qatar's Formula 1 Grand Prix goes ahead this weekend despite the war.",
    "Saudi Arabia budgets for a narrower deficit in 2027.",
    "Trump warns Russia over its war in Ukraine.",
    "EU: technical cooperation with the Taliban is not recognition.",
    "WHO counts 25 polio cases in Afghanistan so far in 2026.",
    "EU weighs fresh sanctions on Russian energy and banking.",
    "Washington weighs new strikes on Iran.",
    "Houthi forces close on Aden; Yemen's temporary capital digs in.",
    "East Coast storm brings rain and strong winds for US Thanksgiving.",
    "India tells 'cockroach' movement leader Das not to use his passport.",
]
BY = 828
text(28, BY, "ALSO ON WEDNESDAY — 22 MORE", F(SERB, 14))
for col, briefs in enumerate((BRIEFS_L, BRIEFS_R)):
    x = 28 + col * 492
    for j, b in enumerate(briefs):
        y = BY + 22 + j * 12
        text(x, y, "·", F(SANB, 10), RED)
        for k, ln in enumerate(wrap(b, F(SAN, 10), 470)):
            text(x + 10, y + k * 12, ln, F(SAN, 10))
        # briefs are single-line by construction

# ---------------------------------------------------------------- footer
d.line([28, 986, W - 28, 986], fill=RULE, width=1)
text(512, 992, "Sources: Reuters · AP · AFP · BBC · The Guardian · WHO · FAA — compiled Wednesday 25 November 2026",
     F(SAN, 10), MUTE, "ma")

img.save("entry.png", optimize=True)
print("saved entry.png")
