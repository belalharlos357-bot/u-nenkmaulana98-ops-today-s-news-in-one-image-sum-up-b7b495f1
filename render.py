#!/usr/bin/env python3
"""news5 R2: Sunday 6 December 2026 in one image.

Competition u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.
R2 is a structural rebuild of the R1 page (which ranked 2009/2446):
one hero headline (Ukraine Sunday toll update), a right-hand SUNDAY
DECIDES verdict rail with a Gambia early-count bar chart, three
secondary cards with big-number visuals, an 8-item brief set (6 brief
cards + a Sunday market strip), a labelled locator map inside the hero,
and a serif nameplate with an edition line. Every story carries a date
chip, a named source and a RESULT / TODAY / LIVE status; previews print
UTC times, never results; disputed tolls are printed two-sided.

Data slots were re-verified at build time 2026-12-06 01:41-01:50Z
(see REPORT-r2.md for sources per slot). Drawn at 2x, downscaled to
1024x1024, saved as a true PNG.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

S = 2
W = H = 1024 * S
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

# ------------------------------------------------------------- data slots
# Values after the build-time recheck (2026-12-06 01:41-01:50Z).
SLOT_EDITION = "01:50Z"
SLOT_UKRAINE_TOLL = 12  # Reuters Sat: >=12 killed overnight + Saturday
SLOT_GAMBIA_REPORTING = "7.54% reporting - 00:37Z"
SLOT_BTC_SUN = "$43,576"        # Finnhub Binance BTC/USDT 01:31:50Z
SLOT_BTC_SUN_LOW = "$40,833"    # Finnhub Sunday low
SLOT_BTC_SAT_LOW = "$41,400"    # Reuters Sat 13:05Z $41,399.77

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
BODY = (54, 58, 66)
GREY = (96, 100, 108)
RED = (196, 30, 36)
BLUE = (28, 96, 184)
GREEN = (16, 120, 64)
TEAL = (8, 108, 108)
ORANGE = (196, 100, 16)
BROWN = (144, 82, 30)
PURPLE = (104, 64, 140)
EDGE = (204, 200, 190)
WHITE = (255, 255, 255)

STATUS_STYLE = {
    "RESULT": (GREEN, (238, 246, 238), (20, 70, 40)),
    "TODAY": (BLUE, (232, 240, 252), (16, 52, 110)),
    "LIVE": (RED, (252, 236, 236), (110, 16, 20)),
}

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


def fit(text, name, size, max_w, floor=8.0):
    s = size
    while s > floor:
        f = F(name, s)
        if tw(text, f) <= max_w:
            return f
        s -= 0.3
    return F(name, floor)


def panel(x, y, w, h, fill=WHITE):
    d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S],
                        radius=10 * S, fill=fill, outline=EDGE, width=2 * S)


def chip(x_right, y, text, fill=NAVY, fg=GOLD, size=11):
    """Date chip whose right edge sits at x_right, top at y."""
    f = F(COND_K, size)
    w = tw(text, f) + 14
    d.rounded_rectangle([(x_right - w) * S, y * S, x_right * S, (y + 17) * S],
                        radius=5 * S, fill=fill)
    d.text(((x_right - w / 2) * S, (y + 8.5) * S), text, font=f, fill=fg,
           anchor="mm")
    return w


def status_bar(x, y, w, status, text):
    label_col, bar_bg, bar_fg = STATUS_STYLE[status]
    d.rectangle([x * S, y * S, (x + w) * S, (y + 17) * S], fill=bar_bg)
    d.text(((x + 6) * S, (y + 2.5) * S), status, font=F(COND_K, 10),
           fill=label_col)
    lw = tw(status, F(COND_K, 10)) + 8
    rf = fit(text, COND_B, 10.5, w - 14 - lw, floor=8.5)
    assert tw(text, rf) <= w - 12 - lw + 2, f"status overflow: {text}"
    d.text(((x + 6 + lw) * S, (y + 2.5) * S), text, font=rf, fill=bar_fg)


def para(x, y, text, name, size, max_w, fill, max_lines, leading=1.24):
    f = F(name, size)
    lines = wrap(text, f, max_w)
    assert len(lines) <= max_lines, f"para overflow ({len(lines)}): {text[:50]}"
    for ln in lines:
        d.text((x * S, y * S), ln, font=f, fill=fill)
        y += size * leading
    return y


# ---------------------------------------------------------------- masthead
# R2-8: serif nameplate + edition furniture; honesty framed as freshness.
d.rectangle([0, 0, W, 94 * S], fill=NAVY)
d.text((18 * S, 8 * S), "The World in One Day", font=F(SERIF_K, 40),
       fill=WHITE)
d.text((19 * S, 54 * S), "SUNDAY 6 DECEMBER 2026",
       font=F(COND_K, 24), fill=GOLD)
d.text((19 * S, 79 * S),
       f"{SLOT_EDITION} EDITION - COUNTED, DATED, SOURCED",
       font=F(COND_B, 12), fill=(166, 186, 216))
d.text((W - 18 * S, 10 * S), "17 DATED STORIES", font=F(COND_K, 21),
       fill=(216, 230, 250), anchor="ra")
d.text((W - 18 * S, 36 * S), "FIVE VERDICTS LAND TODAY",
       font=F(COND_B, 14), fill=(216, 230, 250), anchor="ra")
d.text((W - 18 * S, 56 * S), "8 updated Sunday - background labelled",
       font=F(REG, 11.5), fill=(166, 186, 216), anchor="ra")
d.text((W - 18 * S, 74 * S), "locator map + date check inside",
       font=F(REG, 11.5), fill=(166, 186, 216), anchor="ra")
d.line([0, 94 * S, W, 94 * S], fill=GOLD, width=3 * S)

# Layout anchors (R2-1 hero 660x300, R2-2 rail 330 wide).
HX, HY, HW, HH = 12, 102, 664, 322          # hero
RX, RW = 684, 328                            # verdict rail
RY, RH = 102, 518                            # rail spans hero+secondary
SY, SH = 432, 188                            # secondary row


# ------------------------------------------------------------------- hero
# R2-1: single hero headline - Ukraine Sunday toll update.
# R2-7: locator map embedded in the hero (labelled pins), world map deleted.
panel(HX, HY, HW, HH)
chip(HX + HW - 10, HY + 10, "SUN UPDATE", fill=RED, fg=WHITE)
d.text(((HX + 14) * S, (HY + 10) * S),
       "EUROPE - UKRAINE WAR - REUTERS / AP - 5-6 DEC",
       font=F(COND_B, 12), fill=RED)
hero_head = "12 DEAD AS RUSSIA TARGETS THE DAM"
hf = F(COND_K, 35)
hl = wrap(hero_head, hf, HW - 28)
assert len(hl) <= 2, "hero headline too long"
ty = HY + 30
for ln in hl:
    d.text(((HX + 14) * S, ty * S), ln, font=hf, fill=INK)
    ty += 38
# R2-5: WHY IT MATTERS deck (serif, sourced stakes only).
ty = para(HX + 14, ty + 1,
          "WHY IT MATTERS: the Kaniv dam carries the town's only road "
          "across the Dnipro - and Ukraine says it has no interceptors "
          "for the ballistic missiles that hit it.",
          SERIF, 13.5, HW - 28, (74, 54, 20), 2, leading=1.22)

# Hero visual row: dam cross-section (left) + locator map (right).
VY = ty + 6
VH = 104
# Dam panel.
DX, DW = HX + 14, 404
d.rectangle([DX * S, VY * S, (DX + DW) * S, (VY + VH) * S], fill=(40, 52, 74))
d.text(((DX + 10) * S, (VY + 5) * S), "KANIV DAM - DNIPRO RIVER CROSS-SECTION",
       font=F(COND_B, 10.5), fill=WHITE)
# Reservoir + dam body + road deck.
d.rectangle([(DX + 8) * S, (VY + 30) * S, (DX + 150) * S, (VY + 62) * S],
            fill=(86, 150, 204))
d.polygon([((DX + 150) * S, (VY + 26) * S), ((DX + 196) * S, (VY + 26) * S),
           ((DX + 214) * S, (VY + 88) * S), ((DX + 138) * S, (VY + 88) * S)],
          fill=(150, 164, 186))
d.rectangle([(DX + 140) * S, (VY + 22) * S, (DX + 206) * S, (VY + 27) * S],
            fill=(210, 216, 226))
d.line([(DX + 140) * S, (VY + 24.5) * S, (DX + 206) * S, (VY + 24.5) * S],
       fill=RED, width=2 * S)
for gx in (158, 176, 194):
    d.rectangle([(DX + gx) * S, (VY + 62) * S, (DX + gx + 10) * S,
                 (VY + 86) * S], fill=(70, 84, 110))
pts = [((DX + 214 + px) * S, (VY + 92 + 2 * math.sin(px / 10)) * S)
       for px in range(0, 180, 6)]
d.line(pts, fill=(110, 170, 220), width=3 * S)
d.text(((DX + 12) * S, (VY + 66) * S), "reservoir", font=F(REG, 9.5),
       fill=(216, 230, 250))
d.text(((DX + 232) * S, (VY + 66) * S), "road over dam: CLOSED",
       font=F(COND_B, 10.5), fill=(255, 196, 160))
d.text(((DX + 232) * S, (VY + 80) * S), "only Dnipro crossing for Kaniv",
       font=F(REG, 9.5), fill=(216, 230, 250))
# Drone-wave glyphs + impact marker.
for i, (ox, oy) in enumerate([(262, 30), (292, 22), (322, 32), (350, 24)]):
    cxp, cyp = DX + ox, VY + oy
    d.ellipse([(cxp - 4) * S, (cyp - 4) * S, (cxp + 4) * S, (cyp + 4) * S],
              fill=(16, 16, 20))
    for ax, ay in [(-9, -6), (9, -6), (-9, 6), (9, 6)]:
        d.ellipse([(cxp + ax - 2.5) * S, (cyp + ay - 2.5) * S,
                   (cxp + ax + 2.5) * S, (cyp + ay + 2.5) * S], fill=RED)
d.text(((DX + 256) * S, (VY + 42) * S), "123 drones + 25 cruise missiles",
       font=F(COND_B, 10.5), fill=WHITE)
d.text(((DX + 256) * S, (VY + 54) * S), "cruise all downed (Kyiv); ballistics hit",
       font=F(REG, 9.5), fill=(216, 230, 250))

# Locator map: Ukraine outline (stylised) with three labelled pins.
LX, LW = DX + DW + 10, HW - 28 - DW - 10
d.rectangle([LX * S, VY * S, (LX + LW) * S, (VY + VH) * S],
            fill=(236, 242, 248), outline=EDGE, width=1 * S)
d.text(((LX + 8) * S, (VY + 4) * S), "WHERE: UKRAINE", font=F(COND_K, 10),
       fill=NAVY)
# Stylised Ukraine border polygon inside the locator box.
ux0, uy0 = LX + 14, VY + 22
uw, uh = LW - 28, VH - 34
border = [(0.02, 0.30), (0.10, 0.12), (0.24, 0.06), (0.40, 0.10),
          (0.55, 0.04), (0.72, 0.10), (0.88, 0.16), (0.98, 0.30),
          (0.94, 0.48), (0.98, 0.62), (0.84, 0.74), (0.70, 0.70),
          (0.58, 0.86), (0.44, 0.80), (0.30, 0.88), (0.16, 0.76),
          (0.04, 0.58)]
d.polygon([((ux0 + fx * uw) * S, (uy0 + fy * uh) * S) for fx, fy in border],
          fill=(198, 214, 234), outline=NAVY2, width=1 * S)
# Dnipro river line.
river = [(0.52, 0.08), (0.50, 0.26), (0.56, 0.44), (0.60, 0.62), (0.62, 0.84)]
d.line([((ux0 + fx * uw) * S, (uy0 + fy * uh) * S) for fx, fy in river],
       fill=(28, 108, 178), width=2 * S)
pins = [("Kyiv", 0.47, 0.24, "r"), ("Kaniv dam", 0.53, 0.38, "r"),
        ("Zaporizhzhia", 0.66, 0.66, "l")]
for name, fx, fy, side in pins:
    px, py = ux0 + fx * uw, uy0 + fy * uh
    d.ellipse([(px - 4) * S, (py - 4) * S, (px + 4) * S, (py + 4) * S],
              fill=RED, outline=WHITE, width=1 * S)
    if side == "r":
        d.text(((px + 7) * S, (py - 6) * S), name, font=F(COND_B, 10),
               fill=INK)
    else:
        d.text(((px - 7) * S, (py - 6) * S), name, font=F(COND_B, 10),
               fill=INK, anchor="ra")

# Toll composition bar (Reuters segments; sums to the >=12 headline toll).
BY = VY + VH + 8
d.text(((HX + 14) * S, BY * S),
       "SATURDAY TOLL, BY PLACE (REUTERS): 4 IN THE MORNING -> 12 BY NIGHT",
       font=F(COND_K, 11), fill=NAVY)
segments = [("Zaporizhzhia city 4", 4, RED),
            ("Balabyne 2", 2, ORANGE),
            ("Kyiv + Kharkiv (morning) 4", 4, NAVY2),
            ("Rivne 1", 1, TEAL),
            ("Izium 1", 1, PURPLE)]
assert sum(n for _, n, _ in segments) == SLOT_UKRAINE_TOLL
bar_x, bar_w = HX + 14, HW - 28
bar_y, bar_h = BY + 16, 20
cx = bar_x
for label, n, col in segments:
    seg_w = bar_w * n / SLOT_UKRAINE_TOLL
    d.rectangle([cx * S, bar_y * S, (cx + seg_w) * S, (bar_y + bar_h) * S],
                fill=col)
    lf = fit(label, COND_B, 10, seg_w - 6, floor=7.5)
    if tw(label, lf) <= seg_w - 4:
        d.text(((cx + seg_w / 2) * S, (bar_y + bar_h / 2) * S), label,
               font=lf, fill=WHITE, anchor="mm")
    cx += seg_w
body_y = para(HX + 14, bar_y + bar_h + 5,
              "Kyiv police: 2 dead, 17 hurt in the capital. Prime "
              "Minister Koretskyi: the Kaniv plant was a primary target. "
              "AP's overnight window counts 10; Reuters' full-Saturday "
              "count is 12 - both printed, neither hidden.",
              REG, 12, HW - 28, BODY, 2)
assert body_y <= HY + HH - 24, f"hero overflow {body_y}"
status_bar(HX + 6, HY + HH - 23, HW - 12, "RESULT",
           "toll updated Sunday - Reuters / AP")


# ------------------------------------------------------------ verdict rail
# R2-2: SUNDAY DECIDES rail - the page thesis as a visual column.
# R2-3: Gambia early-count bar chart (data as visual, scope labelled).
panel(RX, RY, RW, RH, fill=(240, 244, 250))
d.rectangle([RX * S, RY * S, (RX + RW) * S, (RY + 30) * S], fill=NAVY)
d.text(((RX + 12) * S, (RY + 5) * S), "SUNDAY DECIDES", font=F(COND_K, 19),
       fill=GOLD)
d.text(((RX + RW - 12) * S, (RY + 8) * S), "5 VERDICTS", font=F(COND_K, 13),
       fill=WHITE, anchor="ra")
d.text(((RX + 12) * S, (RY + 32) * S),
       "all times UTC - previews print times, never results",
       font=F(REG, 9.5), fill=GREY)

ry = RY + 45


def verdict_head(time_txt, title, chip_txt):
    global ry
    tf = F(COND_K, 16)
    chip_w = tw(time_txt, tf) + 16
    d.rounded_rectangle([(RX + 10) * S, ry * S,
                         (RX + 10 + chip_w) * S, (ry + 22) * S],
                        radius=5 * S, fill=RED)
    d.text(((RX + 18) * S, (ry + 3) * S), time_txt, font=tf, fill=WHITE)
    cw = chip(RX + RW - 10, ry + 2, chip_txt)
    title_f = fit(title, COND_K, 15.5, RW - 24 - chip_w - cw)
    d.text(((RX + 16 + chip_w) * S, (ry + 3) * S), title, font=title_f,
           fill=INK)
    ry += 27


def verdict_body(text, status, status_text, lines=2):
    global ry
    ry = para(RX + 12, ry, text, REG, 11.5, RW - 24, BODY, lines,
              leading=1.15)
    status_bar(RX + 6, ry + 2, RW - 12, status, status_text)
    ry += 22


# 1) Gambia - early count chart.
verdict_head("TONIGHT", "GAMBIA: BARROW LEADS", "6 DEC")
gambia = [("Barrow NPP", 7023, 38.15, GREEN),
          ("Darboe UDP", 4889, 26.56, BLUE),
          ("Bensouda UNITE", 4512, 24.51, GOLD),
          ("Gibba ind.", 1531, 8.32, GREY)]
assert sum(v for _, v, _, _ in gambia) == 17955  # of 18,409 counted
for name, votes, pct, col in gambia:
    d.text(((RX + 12) * S, ry * S), name, font=F(COND_B, 10.5), fill=INK)
    bw = 118 * pct / 40.0
    d.rectangle([(RX + 104) * S, (ry + 2) * S, (RX + 104 + bw) * S,
                 (ry + 11) * S], fill=col)
    d.text(((RX + RW - 12) * S, ry * S), f"{votes:,} {pct:.1f}%",
           font=F(COND_K, 10.5), fill=INK, anchor="ra")
    ry += 16
ry = para(RX + 12, ry + 1,
          "7.54% rep. 00:37Z, 18,409 counted (Standard). Banjul "
          "IEC 38.58%; Nov poll 37.9 / 24.2.",
          REG, 11.5, RW - 24, BODY, 2, leading=1.15)
status_bar(RX + 6, ry + 2, RW - 12, "LIVE",
           "early count only - IEC declares tonight")
ry += 24
d.line([(RX + 10) * S, ry * S, (RX + RW - 10) * S, ry * S], fill=EDGE,
       width=1 * S)
ry += 5

# 2) Eisenkot deadline.
verdict_head("TONIGHT", "EISENKOT DEADLINE", "6 DEC")
verdict_body("Mandate ends midnight; Israeli media expect him to tell "
             "Herzog tonight. Bloc 48 v Netanyahu 53; 61 needed.",
             "TODAY", "expected tonight - no announcement yet")
d.line([(RX + 10) * S, ry * S, (RX + RW - 10) * S, ry * S], fill=EDGE,
       width=1 * S)
ry += 5

# 3) F1 finale.
verdict_head("13:00Z", "F1 ABU DHABI FINALE", "6 DEC")
verdict_body("Hadjar pole 1:23.956; Antonelli P2, Russell P3, "
             "Verstappen P4. 58 laps; Red Bull-McLaren tied for P3.",
             "TODAY", "lights out 13:00Z - 58 laps")
d.line([(RX + 10) * S, ry * S, (RX + RW - 10) * S, ry * S], fill=EDGE,
       width=1 * S)
ry += 5

# 4) Chess Game 10.
verdict_head("14:00Z", "CHESS G10: 5.5-3.5", "6 DEC")
verdict_body("Gukesh (White) needs two wins to level; Sindarov needs "
             "2 pts from 5. Game 9 drawn in 41 moves Friday.",
             "TODAY", "Game 10 at 14:00Z - Gukesh White")
d.line([(RX + 10) * S, ry * S, (RX + RW - 10) * S, ry * S], fill=EDGE,
       width=1 * S)
ry += 5

# 5) Beach soccer final (kicks off after this edition's deadline).
verdict_head("18:30Z", "BEACH SOCCER FINAL", "6 DEC")
verdict_body("Senegal 4-1 Angola; Morocco 5-4 Mozambique aet. "
             "Final tonight in Saly.",
             "TODAY", "18:30Z - both hold 2027 WC places")
assert ry <= RY + RH - 4, f"rail overflow {ry} > {RY + RH}"


# ---------------------------------------------------------- secondary cards
# R2-1/R2-5/R2-6: three secondary cards, 20pt headlines, WHY lines,
# big-number visuals instead of clip-art scenes.
def secondary(x, kicker, kcolor, headline, why, bignum, num_label, body,
              detail, status, status_text, chip_txt):
    w = (HW - 16) / 3
    panel(x, SY, w, SH)
    chip(x + w - 8, SY + 8, chip_txt)
    kf = fit(kicker, COND_B, 10.5, w - 70)
    d.text(((x + 10) * S, (SY + 9) * S), kicker, font=kf, fill=kcolor)
    ty = SY + 24
    hf = F(COND_K, 20)
    hl = wrap(headline, hf, w - 20)
    assert len(hl) <= 2, f"secondary headline too long: {headline}"
    for ln in hl:
        d.text(((x + 10) * S, ty * S), ln, font=hf, fill=INK)
        ty += 20
    ty = para(x + 10, ty + 1, why, SERIF, 11.5, w - 20, (74, 54, 20), 1,
              leading=1.1)
    # Big-number visual band.
    by = ty + 4
    d.rectangle([(x + 8) * S, by * S, (x + w - 8) * S, (by + 28) * S],
                fill=(40, 52, 74))
    nf = fit(bignum, COND_K, 22, w - 90)
    d.text(((x + 14) * S, (by + 3) * S), bignum, font=nf, fill=WHITE)
    nw = tw(bignum, nf)
    lf = fit(num_label, COND_B, 10, w - 28 - nw, floor=7.5)
    d.text(((x + 20 + nw) * S, (by + 8) * S), num_label, font=lf,
           fill=(255, 196, 160))
    by2 = para(x + 10, by + 31, body, REG, 11.5, w - 20, BODY, 3,
               leading=1.1)
    by2 = para(x + 10, by2 + 2, detail, COND_B, 10.5, w - 20, NAVY2, 1,
               leading=1.0)
    assert by2 <= SY + SH - 24, f"secondary overflow: {headline}"
    status_bar(x + 6, SY + SH - 23, w - 12, status, status_text)


sec_w = (HW - 16) / 3
secondary(HX, "ASIA - PAKISTAN - AP/CNN", RED,
          "REKO DIQ: 8 HOSTAGES KILLED",
          "Why: a giant mine is shut.",
          "8 + 1", "hostages + soldier dead",
          "3 foreign + 5 Pakistani hostages, 1 soldier dead; 7 "
          "attackers killed.",
          "1,000+ out; BLF claimed it.",
          "RESULT", "Barrick halted; India accused, no reply", "5 DEC")
secondary(HX + sec_w + 8, "EUROPE - UK ESTIMATE - AP", NAVY2,
          "MI6: 600,000+ RUSSIAN DEAD",
          "Why: +100k vs September.",
          "600k+", "dead of 1.6M casualties",
          "Doha Sat: 50,000 a month dead or wounded, incl. coerced "
          "foreign recruits.",
          "Sept estimate ~100k lower.",
          "RESULT", "speech 5 Dec - reported Sunday", "5 DEC")
secondary(HX + 2 * (sec_w + 8), "ASIA - CHINA - XINHUA/AP", BROWN,
          "FUJIAN TUNNEL FIRE: 26 DEAD",
          "Why: a nationwide sweep.",
          "26", "dead - 10 hurt",
          "Driver fled with his cab; burning trailer blocked a "
          "coach of ~40. 5 detained.",
          "58 vehicles trapped; out 05:25.",
          "RESULT", "probe supervised by Beijing", "4-5 DEC")

# ------------------------------------------------------------- market strip
# R2-9: Sunday-live market strip (BTC re-pulled at build time).
MY, MH = 628, 40
panel(12, MY, 1000, MH, fill=(248, 240, 226))
d.text((24 * S, (MY + 6) * S), "SUNDAY MARKETS", font=F(COND_K, 15), fill=NAVY)
d.text((24 * S, (MY + 25) * S), "BTC + oil, timed",
       font=F(REG, 9.5), fill=GREY)
chip(1002, MY + 8, "6 DEC")
markets = [
    (f"BTC {SLOT_BTC_SUN}", "01:31Z Sun (Finnhub)"),
    (f"Sun low {SLOT_BTC_SUN_LOW}", "-0.95% on the day"),
    (f"Sat low {SLOT_BTC_SAT_LOW}", "13:05Z Sat (Reuters)"),
    ("Target cut $60k", "StanChart, from $100k (Reuters)"),
    ("Brent $91.63", "Fri close -1.41%"),
]
mx = 190
for big, small in markets:
    bf = fit(big, COND_K, 16, 150)
    d.text((mx * S, (MY + 6) * S), big, font=bf, fill=RED)
    sf = fit(small, REG, 9.5, 150, floor=7.5)
    d.text((mx * S, (MY + 26) * S), small, font=sf, fill=BODY)
    mx += 158
assert mx <= 1012, f"market strip overflow {mx}"


# ------------------------------------------------------------------- briefs
# R2-4: brief set cut 15 -> 8 (6 cards here + BTC & StanChart in the
# market strip). Every brief answers: what happened + when + source.
briefs = [
    ("ASIA - S. CHINA SEA - PCG/REUTERS", TEAL,
     "STANDOFF ENTERS DAY 10 SUNDAY",
     "Why: a research ship ringed by cutters.",
     "Sat: CCG-4304 water-cannoned a Philippine vessel twice, 11 "
     "bow crossings (closest 110m). Tan Suo Er Hao: day 10.",
     "LIVE", "day 10 Sunday - PCG statement", "5-6 DEC"),
    ("ASIA - GULF - REUTERS/CENTCOM", ORANGE,
     "HORMUZ: MINE CLAIM UNVERIFIED",
     "Why: a fifth of world oil passes here.",
     "IRGC: 3 tankers mined - unverified (Reuters). CENTCOM: lanes "
     "mine-free, 4,000+ escorted. Exports ~9M bpd (Kpler).",
     "RESULT", "claim vs CENTCOM denial", "4 DEC"),
    ("ASIA - GULF - CENTCOM/CNN", NAVY2,
     "F-16 DOWN FRIDAY; PILOT RESCUED",
     "Why: both sides dispute how it fell.",
     "Pilot ejected off Oman Dec 4, drone-boat rescue, good "
     "condition (CENTCOM). Cause probed; Iran claims US missile.",
     "RESULT", "cause disputed - both sides printed", "4-5 DEC"),
    ("EUROPE - UKRAINE POWER - ENERGY MIN.", RED,
     "SIX REGIONS LOSE POWER",
     "Why: outages widen the strike's reach.",
     "13 regions affected Saturday; six lost power (Energy "
     "Ministry). Moscow confirmed a 'massive strike'.",
     "RESULT", "13 regions affected Saturday", "5 DEC"),
    ("ASIA - LEBANON - REUTERS", PURPLE,
     "HEZBOLLAH VOWS POLITICAL PUSH",
     "Why: arms giving way to street pressure.",
     "Qassem vowed a political offensive and called protests "
     "Saturday (Reuters). No Sunday follow-up by this edition.",
     "RESULT", "Saturday statement - Sunday quiet", "5 DEC"),
    ("PLANET - CLIMATE - WMO", TEAL,
     "EL NINO STRONGEST SINCE 1950",
     "Why: it shapes harvests into 2027.",
     "WMO 3 Dec: strongest since 1950, near-100% odds to last to "
     "Mar 2027. Background - not Sunday news.",
     "RESULT", "background - 3 Dec WMO release", "3 DEC BG"),
]
assert len(briefs) == 6
BY0 = 676
bw_ = (1000 - 16) / 3
bh_ = 138
for i, (kick, kc, head, why, body, st, stx, chip_txt) in enumerate(briefs):
    r, c = divmod(i, 3)
    x = 12 + c * (bw_ + 8)
    y = BY0 + r * (bh_ + 8)
    panel(x, y, bw_, bh_)
    chip(x + bw_ - 8, y + 8, chip_txt)
    kf = fit(kick, COND_B, 10, bw_ - 74)
    d.text(((x + 10) * S, (y + 9) * S), kick, font=kf, fill=kc)
    ty = y + 28
    hf = F(COND_K, 15)
    hl = wrap(head, hf, bw_ - 20)
    assert len(hl) <= 2, f"brief headline too long: {head}"
    for ln in hl:
        d.text(((x + 10) * S, ty * S), ln, font=hf, fill=INK)
        ty += 15.5
    ty = para(x + 10, ty + 1, why, SERIF, 11.5, bw_ - 20, (74, 54, 20), 1,
              leading=1.1)
    ty = para(x + 10, ty + 2, body, REG, 11.5, bw_ - 20, BODY, 3,
              leading=1.12)
    assert ty <= y + bh_ - 24, f"brief overflow: {head}"
    status_bar(x + 6, y + bh_ - 23, bw_ - 12, st, stx)

# Story-count audit: hero 1 + verdicts 5 + secondary 3 + briefs 6 +
# market-strip stories 2 (BTC price, StanChart target) = 17.
assert 1 + 5 + 3 + len(briefs) + 2 == 17

# ------------------------------------------------- date check + week ahead
DY = BY0 + 2 * bh_ + 10
d.rounded_rectangle([12 * S, DY * S, 560 * S, (DY + 38) * S],
                    radius=7 * S, fill=(255, 243, 214), outline=GOLD,
                    width=2 * S)
d.text((20 * S, (DY + 4) * S), "DATE CHECK - SUNDAY 6 DECEMBER 2026 (UTC)",
       font=F(COND_K, 11.5), fill=(140, 100, 10))
for i, ln in enumerate([
        "Chips show event dates; SUN UPDATE = Sunday reporting on Saturday events.",
        "Previews print UTC times, never results. Disputed tolls printed two-sided."]):
    d.text((20 * S, (DY + 16 + i * 10) * S), ln, font=F(REG, 9.5),
           fill=(90, 74, 30))
d.rounded_rectangle([568 * S, DY * S, 1012 * S, (DY + 38) * S],
                    radius=7 * S, fill=NAVY)
d.text((576 * S, (DY + 4) * S), "WEEK AHEAD (NOT COUNTED ABOVE)",
       font=F(COND_K, 11.5), fill=GOLD)
for i, ln in enumerate([
        "Fed decides Wed - 91.3% price +25bp (CME FedWatch).",
        "Senate Saudi civil-nuclear vote 'within days'; USD/JPY 160.67 watch."]):
    d.text((576 * S, (DY + 16 + i * 10) * S), ln, font=F(REG, 9.5),
           fill=(216, 230, 250))
assert DY + 38 <= 1000, f"bottom strip overflow {DY + 38}"

# -------------------------------------------------------------------- footer
d.rectangle([0, 1002 * S, W, H], fill=NAVY)
d.text((18 * S, 1007 * S),
       "SOURCES: REUTERS - AP - CNN - IEC/THE STANDARD - CENTCOM - CAF - FIDE - FINNHUB",
       font=F(COND_B, 11), fill=(210, 224, 245))
d.text((W - 18 * S, 1007 * S), "6 DEC 2026", font=F(COND_K, 13), fill=GOLD,
       anchor="ra")

out = img.resize((1024, 1024), Image.LANCZOS)
out.save(os.path.join(HERE, "entry.png"), "PNG", optimize=True)
print("wrote entry.png", os.path.getsize(os.path.join(HERE, "entry.png")))
