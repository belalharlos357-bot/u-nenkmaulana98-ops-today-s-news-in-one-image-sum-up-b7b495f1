#!/usr/bin/env python3
"""news5 FINAL: Sunday 6 December 2026 in one image (F-1..F-10 rebuild).

Competition u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.
Final edition rebuilt per research F-1..F-10: reported-date chips
("source - 6 Dec 2026") on every card with the event day in the body,
F-16 friendly-fire probe as headline, 9 main stories each with a scene
panel >=35% of card area, body >=14pt / captions >=12pt at 1024 scale,
a TODAY'S VERDICTS results band, and an ALSO/BACKGROUND footer band.

Two pre-verified templates share one layout; only slot text differs:
  F1_MODE=LIVE   -> entry.png        (race not finished / single-source)
  F1_MODE=RESULT -> entry-result.png (flip only after Formula1.com +
                     Reuters/AP dual-source confirmation of the finish)
Chess G10 and Gambia count slots are likewise slot constants below.
Drawn at 2x, downscaled to 1024x1024, palette-quantised (<350KB).
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

S = 2
W = H = 1024 * S
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

# ------------------------------------------------------------- data slots
SLOT_EDITION = "14:50Z"           # flip re-verified 2026-12-06 14:45Z
SLOT_BTC = "$43,808"              # Finnhub Binance BTC/USDT 09:01:41Z
SLOT_BTC_TIME = "09:01Z"
SLOT_BTC_THRESHOLD = "$44,766"    # CryptoCompass Bitstamp weekly close
SLOT_BTC_SAT_LOW = "$40,833"      # Binance Sat 13:09Z low
# Gambia: IEC constituency sheets, 72.53% reporting at 14:03Z (Alkamba
# Times tally; Seneweb 29/53 tally shares agree 39.4/33.7). Chairman
# has not declared a winner.
GAMBIA = [("Barrow", 242217, 39.8), ("Darboe", 208438, 34.3),
          ("Gibba", 74341, 12.2), ("Bensouda", 74057, 12.2)]
GAMBIA_VALID = 608038
GAMBIA_OTHERS = 5748 + 2007 + 1230  # Darbo, Manneh, Touray (Alkamba tally)
# Verdict-band slots (flip text only; layout frozen).
F1_MODE = os.environ.get("F1_MODE", "LIVE")
# Defaults are worst-case-length placeholders (longest plausible names),
# so the RESULT template overflow test bounds the real flip text.
F1_RESULT_LINE1 = os.environ.get("F1_RESULT_LINE1", "VERSTAPPEN WINS")
F1_RESULT_LINE2 = os.environ.get("F1_RESULT_LINE2",
                                 "P2 ANTONELLI - P3 RUSSELL")
F1_RESULT_P3 = os.environ.get("F1_RESULT_P3", "P3 RED BULL")
CHESS_SLOT = os.environ.get("CHESS_SLOT", "Gukesh White - Sindarov 5.5-3.5")
GAMBIA_SLOT = os.environ.get("GAMBIA_SLOT", "21/53 - Barrow 55.6%")
EISENKOT_SLOT = os.environ.get(
    "EISENKOT_SLOT", "47-seat bloc - UTJ undecided")

SERIF_K = "NotoSerifDisplay-Black.ttf"
SERIF_B = "NotoSerifDisplay-Bold.ttf"
SERIF = "NotoSerif-Regular.ttf"
BOLD = "NotoSans-Bold.ttf"
REG = "NotoSans-Regular.ttf"
SEMI = "NotoSans-SemiBold.ttf"
COND_B = "NotoSans-CondensedBold.ttf"
COND_K = "NotoSans-CondensedBlack.ttf"

NAVY = (10, 30, 64)
NAVY2 = (20, 50, 96)
GOLD = (232, 168, 30)
PAPER = (251, 247, 238)
INK = (22, 24, 30)
BODY = (40, 44, 52)
GREY = (84, 88, 96)
RED = (196, 30, 36)
BLUE = (28, 96, 184)
GREEN = (16, 120, 64)
TEAL = (8, 108, 108)
ORANGE = (196, 100, 16)
BROWN = (144, 82, 30)
PURPLE = (104, 64, 140)
EDGE = (204, 200, 190)
WHITE = (255, 255, 255)
SKY = (120, 170, 220)
SEA = (30, 80, 140)
NIGHT = (18, 24, 48)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def F(name, size):
    return ImageFont.truetype(os.path.join(ASSETS, name), int(size * S))


def tw(text, font):
    return d.textlength(text, font=font) / S


def wrap(text, font, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if tw(trial, font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def panel(x, y, w, h, fill=WHITE):
    d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S],
                        radius=8 * S, fill=fill, outline=EDGE, width=2 * S)


def para(x, y, text, name, size, max_w, fill, max_lines, leading=1.18,
         max_words=28):
    assert len(text.split()) <= max_words, f"word cap: {text[:60]}"
    f = F(name, size)
    lines = wrap(text, f, max_w)
    assert len(lines) <= max_lines, f"para overflow ({len(lines)}): {text[:60]}"
    for ln in lines:
        d.text((x * S, y * S), ln, font=f, fill=fill)
        y += size * leading
    return y


def title_lines(x, y, text, size, max_w, fill=INK, max_lines=2, leading=1.05):
    f = F(COND_K, size)
    lines = wrap(text, f, max_w)
    assert len(lines) <= max_lines, f"title overflow: {text}"
    for ln in lines:
        d.text((x * S, y * S), ln, font=f, fill=fill)
        y += size * leading
    return y


def kicker(x, y, text, color):
    f = F(COND_K, 12.5)
    assert tw(text, f) <= 460, f"kicker too long: {text}"
    d.text((x * S, y * S), text, font=f, fill=color)


def scene_box(x, y, w, h, fill):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=fill)


# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 88 * S], fill=NAVY)
d.text((18 * S, 6 * S), "The World in One Day", font=F(SERIF_K, 38),
       fill=WHITE)
d.text((19 * S, 48 * S), "SUNDAY 6 DECEMBER 2026", font=F(COND_K, 23),
       fill=GOLD)
d.text((19 * S, 71 * S),
       f"REPORTED TODAY - AS OF {SLOT_EDITION} - EVERY CARD SOURCED + DATED",
       font=F(COND_B, 12), fill=(166, 186, 216))
d.text((W - 18 * S, 8 * S), "9 STORIES REPORTED TODAY",
       font=F(COND_K, 20), fill=(216, 230, 250), anchor="ra")
d.text((W - 18 * S, 33 * S), "F-16 FRIENDLY-FIRE PROBE LEADS",
       font=F(COND_B, 14), fill=(216, 230, 250), anchor="ra")
d.text((W - 18 * S, 53 * S), "event days in text - background labelled",
       font=F(REG, 12), fill=(166, 186, 216), anchor="ra")
d.line([0, 88 * S, W, 88 * S], fill=GOLD, width=3 * S)

# Layout anchors.
HX, HY, HW, HH = 12, 94, 1000, 268
AY, AH = 368, 192
BY, BH = 566, 202
CY, CH = 774, 116
VY, VH = 896, 62
OY, OH = 964, 28


# ------------------------------------------------------------------- hero
panel(HX, HY, HW, HH)
kicker(HX + 14, HY + 10, "GULF - CNN / JERUSALEM POST - 6 Dec 2026", RED)
d.text(((HX + HW - 14) * S, (HY + 10) * S), "HEADLINE",
       font=F(COND_K, 12.5), fill=RED, anchor="ra")
ty = title_lines(HX + 14, HY + 28,
                 "F-16 DOWN OFF HORMUZ; U.S. PROBES FRIENDLY FIRE",
                 43, 556)
ty = para(HX + 14, ty + 4,
          "The jet fell Friday off Oman; a drone boat rescued the pilot. "
          "U.S. officials probe friendly fire; Iran says a U.S. missile "
          "did it. Cause unconfirmed.",
          REG, 15, 556, BODY, 3)
ty = para(HX + 14, ty + 4,
          "Why it leads: the Sunday probe is new, and the strait carries "
          "a fifth of world oil. CENTCOM says lanes are mine-free.",
          SERIF, 14, 556, (74, 54, 20), 2)
# fact chips row (captions >=12pt)
fy = HY + HH - 34
fx = HX + 14
for label, col in [("PILOT SAFE", GREEN), ("PROBE OPEN", RED),
                   ("CAUSE UNCONFIRMED", NAVY2)]:
    f = F(COND_K, 13)
    wch = tw(label, f) + 18
    d.rounded_rectangle([fx * S, fy * S, (fx + wch) * S, (fy + 22) * S],
                        radius=5 * S, fill=col)
    d.text(((fx + wch / 2) * S, (fy + 11) * S), label, font=f, fill=WHITE,
           anchor="mm")
    fx += wch + 8
assert ty <= fy - 4, f"hero text overflow {ty} > {fy}"

# Hero scene: jet over sea with rescue ship (right panel, ~40% of card).
SX, SY, SW, SH = HX + 572, HY + 24, 414, 240
scene_box(SX, SY, SW, SH, SKY)
d.rectangle([SX * S, (SY + 150) * S, (SX + SW) * S, (SY + SH) * S], fill=SEA)
# sun + clouds
d.ellipse([(SX + 320) * S, (SY + 18) * S, (SX + 356) * S, (SY + 54) * S],
          fill=GOLD)
for cx, cy, cw in [(40, 30, 90), (170, 20, 70), (260, 44, 80)]:
    d.ellipse([(SX + cx) * S, (SY + cy) * S, (SX + cx + cw) * S,
               (SY + cy + 22) * S], fill=WHITE)
# F-16 silhouette: fuselage + delta wing + tail fin, nose right
jx, jy = SX + 56, SY + 66
d.polygon([(jx * S, (jy + 16) * S), ((jx + 120) * S, (jy + 8) * S),
           ((jx + 196) * S, (jy + 16) * S), ((jx + 196) * S, (jy + 20) * S),
           ((jx + 120) * S, (jy + 24) * S), (jx * S, (jy + 22) * S)],
          fill=(30, 36, 48))  # fuselage
d.polygon([((jx + 70) * S, (jy + 22) * S), ((jx + 118) * S, (jy + 22) * S),
           ((jx + 92) * S, (jy + 48) * S), ((jx + 62) * S, (jy + 48) * S)],
          fill=(30, 36, 48))  # main wing
d.polygon([((jx + 6) * S, (jy + 10) * S), ((jx + 26) * S, (jy - 14) * S),
           ((jx + 40) * S, (jy + 10) * S)], fill=(30, 36, 48))  # tail fin
d.polygon([(jx * S, (jy + 22) * S), ((jx + 34) * S, (jy + 22) * S),
           ((jx + 22) * S, (jy + 34) * S), ((jx + 4) * S, (jy + 34) * S)],
          fill=(30, 36, 48))  # tailplane
d.ellipse([(jx + 132) * S, (jy + 10) * S, (jx + 162) * S, (jy + 19) * S],
          fill=(150, 200, 240))  # canopy
# second jet distant + question mark of probe
jx2, jy2 = SX + 270, SY + 96
jet2 = [(jx2, jy2 + 8), (jx2 + 34, jy2 + 4), (jx2 + 74, jy2 + 7),
        (jx2 + 110, jy2 + 10), (jx2 + 74, jy2 + 13), (jx2 + 54, jy2 + 22),
        (jx2 + 40, jy2 + 22), (jx2 + 48, jy2 + 13), (jx2 + 22, jy2 + 15),
        (jx2 + 8, jy2 + 22), (jx2 + 2, jy2 + 19)]
d.polygon([(x * S, y * S) for x, y in jet2], fill=(60, 70, 88))
# ship + drone boat on sea
shx, shy = SX + 40, SY + 168
d.polygon([(shx * S, shy * S), ((shx + 150) * S, shy * S),
           ((shx + 136) * S, (shy + 22) * S), ((shx + 14) * S, (shy + 22) * S)],
          fill=(52, 60, 74))
d.rectangle([(shx + 56) * S, (shy - 20) * S, (shx + 96) * S, shy * S],
            fill=(90, 100, 116))
d.rectangle([(shx + 70) * S, (shy - 34) * S, (shx + 76) * S, (shy - 20) * S],
            fill=(52, 60, 74))
dbx, dby = SX + 250, SY + 186
d.polygon([(dbx * S, dby * S), ((dbx + 84) * S, dby * S),
           ((dbx + 74) * S, (dby + 14) * S), ((dbx + 10) * S, (dby + 14) * S)],
          fill=GOLD)
d.rectangle([(dbx + 34) * S, (dby - 12) * S, (dbx + 52) * S, dby * S],
            fill=(52, 60, 74))
for wx in range(0, SW, 26):
    d.arc([(SX + wx) * S, (SY + 202) * S, (SX + wx + 22) * S,
           (SY + 214) * S], 0, 180, fill=(150, 200, 240), width=2 * S)
d.text(((SX + 12) * S, (SY + SH - 20) * S),
       "STRAIT OF HORMUZ - PILOT RESCUED BY DRONE BOAT",
       font=F(COND_K, 12.5), fill=WHITE)
assert SW * SH >= 0.35 * HW * HH, "hero scene <35%"


# ------------------------------------------------------------- row A cards
# Ukraine (wide)
UX, UW = 12, 640
panel(UX, AY, UW, AH)
kicker(UX + 12, AY + 8, "UKRAINE - REUTERS / GUARDIAN - 6 Dec 2026", RED)
# scene left: Christmas tree square
USX, USY, USW, USH = UX + 12, AY + 26, 268, 164
scene_box(USX, USY, USW, USH, NIGHT)
# tree
tx = USX + USW // 2
for i, (tw_, ty_) in enumerate([(96, 96), (76, 70), (54, 46), (32, 24)]):
    d.polygon([((tx - tw_ // 2) * S, (USY + ty_ + 30) * S),
               ((tx + tw_ // 2) * S, (USY + ty_ + 30) * S),
               (tx * S, (USY + ty_) * S)], fill=(24, 110, 60))
d.rectangle([(tx - 6) * S, (USY + 126) * S, (tx + 6) * S, (USY + 138) * S],
            fill=BROWN)
d.polygon([(tx * S, (USY + 8) * S), ((tx + 6) * S, (USY + 20) * S),
           ((tx - 6) * S, (USY + 20) * S)], fill=GOLD)
for ox, oy in [(-30, 60), (24, 74), (-14, 92), (30, 100), (0, 112)]:
    d.ellipse([(tx + ox - 4) * S, (USY + oy - 4) * S, (tx + ox + 4) * S,
               (USY + oy + 4) * S], fill=RED)
# crowd silhouettes
for cx in (28, 52, 168, 192, 208):
    d.ellipse([(USX + cx) * S, (USY + 118) * S, (USX + cx + 12) * S,
               (USY + 130) * S], fill=(200, 200, 210))
    d.rectangle([(USX + cx + 2) * S, (USY + 130) * S, (USX + cx + 10) * S,
                 (USY + 146) * S], fill=(120, 130, 160))
# drone
dx, dy = USX + 178, USY + 30
d.ellipse([(dx - 5) * S, (dy - 5) * S, (dx + 5) * S, (dy + 5) * S],
          fill=(16, 16, 20))
for ax, ay in [(-11, -7), (11, -7), (-11, 7), (11, 7)]:
    d.ellipse([(dx + ax - 3) * S, (dy + ay - 3) * S, (dx + ax + 3) * S,
               (dy + ay + 3) * S], fill=RED)
d.line([(dx - 8) * S, (dy + 10) * S, (tx + 40) * S, (USY + 96) * S],
       fill=GOLD, width=2 * S)
d.text(((USX + 8) * S, (USY + USH - 18) * S), "ZAPORIZHZHIA - ARTISTS' SQUARE",
       font=F(COND_K, 12), fill=WHITE)
assert USW * USH >= 0.35 * UW * AH, "ukraine scene <35%"
UTX = UX + 292
uty = title_lines(UTX, AY + 28, "12 DEAD; DRONE HITS CHRISTMAS-TREE CROWD",
                  24, UW - 306)
uty = para(UTX, uty + 4,
           "Saturday strikes killed 12 (Reuters; AP count 10). Drone "
           "wounded 5 at the tree, incl. a girl aged 2.",
           REG, 14.5, UW - 306, BODY, 3)
uty = para(UTX, uty + 3,
           "20 hurt Sunday morning; Kaniv road closed.",
           REG, 14.5, UW - 306, BODY, 2)
for j, ln in enumerate(["12 = ZAPORIZHZHIA 4 - BALABYNE 2 - KYIV/KHARKIV 4",
                        "RIVNE 1 - IZIUM 1 - AP OVERNIGHT COUNT 10"]):
    lf = F(COND_K, 12)
    assert tw(ln, lf) <= UW - 306, f"toll line too wide: {ln}"
    d.text((UTX * S, (AY + AH - 34 + j * 13) * S), ln, font=lf, fill=NAVY2)
assert uty <= AY + AH - 38, f"ukraine overflow {uty}"

# Gambia
GX, GW = 660, 352
panel(GX, AY, GW, AH)
kicker(GX + 12, AY + 8, "GAMBIA - IEC VIA ALKAMBA - 6 Dec 2026", GREEN)
gty = title_lines(GX + 12, AY + 28, "BARROW 39.8% AS COUNT REACHES 72%",
                  22, GW - 24)
# scene: marble drum + count bars
GSX, GSY, GSW, GSH = GX + 8, gty + 2, GW - 16, 72
scene_box(GSX, GSY, GSW, GSH, (238, 244, 238))
# drum
drx, dry = GSX + 14, GSY + 14
d.rectangle([drx * S, dry * S, (drx + 44) * S, (dry + 44) * S],
            fill=(90, 100, 116))
d.ellipse([(drx + 12) * S, (dry + 10) * S, (drx + 32) * S, (dry + 22) * S],
          fill=(30, 36, 48))
d.ellipse([(drx + 18) * S, (dry - 6) * S, (drx + 28) * S, (dry + 4) * S],
          fill=GOLD)
d.text(((drx + 2) * S, (dry + 47) * S), "MARBLE", font=F(COND_K, 12),
       fill=NAVY2)
assert sum(v for _, v, _ in GAMBIA) + GAMBIA_OTHERS == GAMBIA_VALID
bx = GSX + 86
for i, (name, votes, pct) in enumerate(GAMBIA):
    yy = GSY + 6 + i * 17
    d.text((bx * S, yy * S), name, font=F(COND_K, 12.5), fill=INK)
    bw = 110 * pct / 39.8
    col = [GREEN, BLUE, GOLD, GREY][i]
    d.rectangle([(bx + 74) * S, (yy + 2) * S, (bx + 74 + bw) * S,
                 (yy + 12) * S], fill=col)
    d.text(((GSX + GSW - 6) * S, yy * S), f"{pct:.1f}%",
           font=F(COND_K, 12.5), fill=INK, anchor="ra")
assert GSW * GSH >= 0.35 * GW * AH, "gambia scene <35%"
gty = para(GX + 12, GSY + GSH + 4,
           "Sunday: Barrow 242,217; Darboe 208,438; Gibba 74,341. "
           "IEC not declared.",
           REG, 14, GW - 24, BODY, 2, leading=1.12)
assert gty <= AY + AH - 4, f"gambia overflow {gty}"


# ------------------------------------------------------------- row B cards
def std_card(x, kick, kcol, headline, body, scene_fn, caption):
    w = 244
    panel(x, BY, w, BH)
    kicker(x + 10, BY + 6, kick, kcol)
    sx, sy, sw, sh = x + 8, BY + 23, w - 16, 76
    scene_fn(sx, sy, sw, sh)
    d.rectangle([sx * S, (sy + sh - 18) * S, (sx + sw) * S, (sy + sh) * S],
                fill=(22, 26, 36))
    d.text(((sx + 6) * S, (sy + sh - 16) * S), caption,
           font=F(COND_K, 12), fill=WHITE)
    assert sw * sh >= 0.35 * w * BH, f"scene <35%: {headline}"
    ty = title_lines(x + 10, sy + sh + 3, headline, 22, w - 20)
    ty = para(x + 10, ty + 1, body, REG, 14, w - 20, BODY, 3,
              leading=1.12)
    assert ty <= BY + BH - 4, f"card overflow: {headline}"
    return w


def scene_hood(x, y, w, h):
    scene_box(x, y, w, h, (110, 130, 160))
    # flag pole + flag, abstract silhouettes (no gore)
    d.rectangle([(x + 30) * S, (y + 8) * S, (x + 34) * S, (y + 56) * S],
                fill=(200, 200, 210))
    d.rectangle([(x + 34) * S, (y + 8) * S, (x + 86) * S, (y + 26) * S],
                fill=RED)
    for i in range(3):
        d.rectangle([(x + 34) * S, (y + 12 + i * 5) * S, (x + 86) * S,
                     (y + 14 + i * 5) * S], fill=WHITE)
    d.rectangle([(x + 34) * S, (y + 8) * S, (x + 56) * S, (y + 18) * S],
                fill=NAVY2)
    for cx in (120, 146, 172, 198):
        d.ellipse([(x + cx) * S, (y + 30) * S, (x + cx + 11) * S,
                   (y + 41) * S], fill=(16, 16, 20))
        d.rectangle([(x + cx + 2) * S, (y + 41) * S, (x + cx + 9) * S,
                     (y + 58) * S], fill=(16, 16, 20))
    d.rectangle([x * S, (y + 58) * S, (x + w) * S, (y + h) * S],
                fill=(30, 36, 48))


def scene_mine(x, y, w, h):
    scene_box(x, y, w, h, (240, 226, 196))
    d.polygon([(x * S, (y + h) * S), ((x + 70) * S, (y + 18) * S),
               ((x + 140) * S, (y + h) * S)], fill=(170, 130, 84))
    d.polygon([((x + 110) * S, (y + h) * S), ((x + 180) * S, (y + 26) * S),
               ((x + w) * S, (y + h) * S)], fill=(150, 112, 70))
    # headframe
    hx = x + 96
    d.line([(hx * S, (y + 58) * S), ((hx + 16) * S, (y + 14) * S)],
           fill=(52, 60, 74), width=3 * S)
    d.line([((hx + 32) * S, (y + 58) * S), ((hx + 16) * S, (y + 14) * S)],
           fill=(52, 60, 74), width=3 * S)
    d.line([((hx + 4) * S, (y + 36) * S), ((hx + 28) * S, (y + 36) * S)],
           fill=(52, 60, 74), width=2 * S)
    d.ellipse([(hx + 10) * S, (y + 8) * S, (hx + 22) * S, (y + 20) * S],
              outline=(52, 60, 74), width=2 * S)
    d.ellipse([(x + 196) * S, (y + 8) * S, (x + 218) * S, (y + 30) * S],
              fill=GOLD)


def scene_tunnel(x, y, w, h):
    scene_box(x, y, w, h, (30, 32, 40))
    d.pieslice([(x + 30) * S, (y + 6) * S, (x + 194) * S, (y + 110) * S],
               180, 360, fill=(90, 100, 116))
    d.pieslice([(x + 48) * S, (y + 16) * S, (x + 176) * S, (y + 104) * S],
               180, 360, fill=(16, 16, 20))
    # fire glow + coach silhouette
    d.ellipse([(x + 88) * S, (y + 30) * S, (x + 136) * S, (y + 58) * S],
              fill=ORANGE)
    d.ellipse([(x + 100) * S, (y + 36) * S, (x + 124) * S, (y + 54) * S],
              fill=GOLD)
    d.rectangle([(x + 140) * S, (y + 34) * S, (x + 186) * S, (y + 52) * S],
                fill=(200, 200, 210))
    for wx in (148, 172):
        d.ellipse([(x + wx) * S, (y + 48) * S, (x + wx + 9) * S,
                   (y + 57) * S], fill=(16, 16, 20))
    d.rectangle([x * S, (y + 58) * S, (x + w) * S, (y + h) * S],
                fill=(52, 60, 74))


def scene_plant(x, y, w, h):
    scene_box(x, y, w, h, NIGHT)
    for sx_, sh_ in [(30, 44), (62, 54), (94, 38)]:
        d.rectangle([(x + sx_) * S, (y + 58 - sh_) * S, (x + sx_ + 14) * S,
                     (y + 58) * S], fill=(90, 100, 116))
        d.ellipse([(x + sx_ + 2) * S, (y + 50 - sh_) * S,
                   (x + sx_ + 16) * S, (y + 60 - sh_) * S], fill=(150, 160, 180))
    d.rectangle([(x + 120) * S, (y + 34) * S, (x + 196) * S, (y + 58) * S],
                fill=(70, 80, 100))
    # explosion glow
    d.ellipse([(x + 140) * S, (y + 10) * S, (x + 186) * S, (y + 40) * S],
              fill=ORANGE)
    d.ellipse([(x + 152) * S, (y + 17) * S, (x + 174) * S, (y + 34) * S],
              fill=GOLD)
    for ox, oy in [(20, 10), (210, 14), (196, 30)]:
        d.ellipse([(x + ox) * S, (y + oy) * S, (x + ox + 4) * S,
                   (y + oy + 4) * S], fill=WHITE)
    d.rectangle([x * S, (y + 58) * S, (x + w) * S, (y + h) * S],
                fill=(24, 30, 44))


BX = 12
std_card(BX, "USA - AP / CNN - 6 Dec 2026", NAVY2,
         "HASAN EXECUTED AT FORT HOOD",
         "Executed by firing squad Saturday - first since 1961. "
         "Killed 13 in 2009.",
         scene_hood, "FORT HOOD, TEXAS")
std_card(BX + 252, "PAKISTAN - CNN / AP - 6 Dec 2026", RED,
         "REKO DIQ: 8 HOSTAGES KILLED",
         "Friday-night gunmen killed 8 hostages, a soldier. "
         "Barrick halted work.",
         scene_mine, "REKO DIQ MINE, BALOCHISTAN")
std_card(BX + 504, "CHINA - XINHUA / AP - 6 Dec 2026", BROWN,
         "FUJIAN TUNNEL FIRE KILLS 26",
         "Late-Friday truck fire trapped coach; 26 died, 10 hurt, "
         "58 trapped.",
         scene_tunnel, "JIKENG TUNNEL, FUJIAN")
std_card(BX + 756, "RUSSIA - KYIV INDEP. - 6 Dec 2026", TEAL,
         "DRONES HIT MISSILE-FUEL PLANT",
         "Overnight Sunday, 10+ blasts hit Redkino plant - "
         "monitors, unconfirmed.",
         scene_plant, "REDKINO, TVER REGION")


# ------------------------------------------------------------- row C cards
def wide_card(x, kick, kcol, headline, body, scene_fn, caption):
    w = 496
    panel(x, CY, w, CH)
    sx, sy, sw, sh = x + 8, CY + 8, 214, CH - 16
    scene_fn(sx, sy, sw, sh)
    d.rectangle([sx * S, (sy + sh - 18) * S, (sx + sw) * S, (sy + sh) * S],
                fill=(22, 26, 36))
    d.text(((sx + 6) * S, (sy + sh - 16) * S), caption,
           font=F(COND_K, 12), fill=WHITE)
    assert sw * sh >= 0.35 * w * CH, f"scene <35%: {headline}"
    tx = x + 234
    kicker(tx, CY + 7, kick, kcol)
    ty = title_lines(tx, CY + 25, headline, 22, w - 248)
    ty = para(tx, ty + 3, body, REG, 14, w - 248, BODY, 2,
              leading=1.12)
    assert ty <= CY + CH - 4, f"wide overflow: {headline}"


def scene_btc(x, y, w, h):
    scene_box(x, y, w, h, (24, 28, 44))
    # coin
    cx, cy, r = x + 46, y + 44, 30
    d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S],
              fill=GOLD, outline=(180, 120, 10), width=3 * S)
    d.text((cx * S, cy * S), "B", font=F(COND_K, 34), fill=(120, 80, 0),
           anchor="mm")
    # down line
    pts = [(x + 88, y + 18), (x + 112, y + 30), (x + 132, y + 26),
           (x + 152, y + 48), (x + 172, y + 66)]
    d.line([(px * S, py * S) for px, py in pts], fill=RED, width=3 * S)
    for px, py in pts:
        d.ellipse([(px - 3) * S, (py - 3) * S, (px + 3) * S, (py + 3) * S],
                  fill=RED)
    d.text(((x + 88) * S, (y + 62) * S), "-26.6% THIS WEEK",
           font=F(COND_K, 12.5), fill=WHITE)


def scene_pitch(x, y, w, h):
    scene_box(x, y, w, h, (24, 110, 60))
    d.line([((x + w // 2) * S, y * S), ((x + w // 2) * S, (y + h) * S)],
           fill=WHITE, width=2 * S)
    d.ellipse([(x + w // 2 - 20) * S, (y + h // 2 - 20) * S,
               (x + w // 2 + 20) * S, (y + h // 2 + 20) * S],
              outline=WHITE, width=2 * S)
    d.rectangle([(x + w - 34) * S, (y + 22) * S, (x + w) * S, (y + h - 22) * S],
                outline=WHITE, width=2 * S)
    bx, by = x + w - 52, y + h // 2
    d.ellipse([(bx - 9) * S, (by - 9) * S, (bx + 9) * S, (by + 9) * S],
              fill=WHITE, outline=(16, 16, 20), width=1 * S)
    d.text(((x + 8) * S, (y + 6) * S), "100", font=F(COND_K, 22), fill=GOLD)


wide_card(12, "MARKETS - FINNHUB - 6 Dec 2026", RED,
          f"BITCOIN {SLOT_BTC}: WEAKEST WEEK?",
          f"-26.6% this week; below {SLOT_BTC_THRESHOLD} tonight: "
          f"weakest since 2020.",
          scene_btc, f"BTC - SUN {SLOT_BTC_TIME}")
wide_card(516, "SPAIN - REUTERS - 6 Dec 2026", PURPLE,
          "RAPHINHA 100: BARCA BEAT CELTA 4-1",
          "Saturday brace: 100th Barca goal in 196 games. Nine "
          "points clear.",
          scene_pitch, "CAMP NOU - SATURDAY")

# Story-count audit: hero 1 + row A 2 + row B 4 + row C 2 = 9 main stories.
assert 1 + 2 + 4 + 2 == 9


# ------------------------------------------------------- verdicts band (F-7)
panel(12, VY, 1000, VH, fill=(240, 244, 250))
d.rectangle([12 * S, VY * S, 1012 * S, (VY + 18) * S], fill=NAVY)
d.text((22 * S, (VY + 2) * S), "TODAY'S VERDICTS - SUNDAY 6 DEC 2026",
       font=F(COND_K, 13.5), fill=GOLD)
d.text((1002 * S, (VY + 3) * S), "STATUS + ONE LINE EACH",
       font=F(COND_B, 12), fill=WHITE, anchor="ra")
if F1_MODE == "RESULT":
    f1_status = "RESULT"
    f1_l1 = F1_RESULT_LINE1 + " - " + F1_RESULT_P3
    f1_l2 = F1_RESULT_LINE2
else:
    f1_status, f1_l1, f1_l2 = "LIVE", "13:00Z - HADJAR POLE", \
        "ANTONELLI P2 - RUSSELL P3"
verdicts = [
    ("GAMBIA", "COUNTING", GAMBIA_SLOT, "IEC chairman not declared"),
    ("EISENKOT", "EXPECTED", EISENKOT_SLOT, "expected to announce today"),
    ("F1 ABU DHABI", f1_status, f1_l1, f1_l2),
    ("CHESS G10", "LIVE", CHESS_SLOT, "14:00Z - first to 7.5 wins"),
    ("BEACH SOCCER", "TONIGHT", "18:30Z SENEGAL v MOROCCO", "final in Saly"),
]
STATUS_COL = {"COUNTING": BLUE, "EXPECTED": NAVY2, "RESULT": GREEN,
              "LIVE": RED, "TONIGHT": PURPLE}
vw = 1000 / 5
for i, (name, status, l1, l2) in enumerate(verdicts):
    x = 12 + i * vw
    if i:
        d.line([x * S, (VY + 22) * S, x * S, (VY + VH - 4) * S], fill=EDGE,
               width=1 * S)
    d.text(((x + 10) * S, (VY + 21) * S), name, font=F(COND_K, 12.5),
           fill=INK)
    sf = F(COND_K, 12)
    swch = tw(status, sf) + 12
    d.rounded_rectangle([(x + vw - 10 - swch) * S, (VY + 21) * S,
                         (x + vw - 10) * S, (VY + 36) * S],
                        radius=4 * S, fill=STATUS_COL[status])
    d.text(((x + vw - 10 - swch / 2) * S, (VY + 28.5) * S), status,
           font=sf, fill=WHITE, anchor="mm")
    for j, ln in enumerate([l1, l2]):
        lf = F(COND_B, 12)
        assert tw(ln, lf) <= vw - 16, f"verdict overflow: {ln}"
        d.text(((x + 10) * S, (VY + 38 + j * 12) * S), ln, font=lf,
               fill=BODY)

# --------------------------------------------- also / background band (F-1)
panel(12, OY, 1000, OH, fill=(255, 243, 214))
d.text((22 * S, (OY + 6) * S),
       "ALSO TODAY: CIA chief Ratcliffe: Russia unlikely to end Ukraine "
       "war this winter (AP - 6 Dec 2026)",
       font=F(COND_B, 12.5), fill=(90, 74, 30))
d.text((1002 * S, (OY + 6) * S),
       "BACKGROUND: Henna UNESCO (3 Dec) - India repo 6% (4 Dec)",
       font=F(COND_B, 12.5), fill=(90, 74, 30), anchor="ra")

# -------------------------------------------------------------------- footer
d.rectangle([0, 1002 * S, W, H], fill=NAVY)
d.text((18 * S, 1005 * S),
       "SOURCES: CNN - JPOST - REUTERS - GUARDIAN - IEC/ALKAMBA - AP - XINHUA - KYIV INDEP. - FINNHUB",
       font=F(COND_B, 12), fill=(210, 224, 245))
d.text((W - 18 * S, 1006 * S), "6 DEC 2026", font=F(COND_K, 13), fill=GOLD,
       anchor="ra")

out = img.resize((1024, 1024), Image.LANCZOS)
out = out.quantize(colors=64, method=Image.MEDIANCUT).convert("RGB")
fname = "entry-result.png" if F1_MODE == "RESULT" else "entry.png"
out.save(os.path.join(HERE, fname), "PNG", optimize=True)
print(f"wrote {fname}", os.path.getsize(os.path.join(HERE, fname)))
