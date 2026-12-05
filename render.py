#!/usr/bin/env python3
"""news5 R1: Sunday 6 December 2026 in one image.

Competition u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.
Spine: SUNDAY DECIDES - five verdicts land today. Every card carries a
date chip (6 DEC / 5 DEC / 4 DEC BG / 3 DEC BG), a named source and a
three-state status bar: RESULT (settled) / TODAY (scheduled today, UTC
time shown) / LIVE (moving now). Previews never print results; disputed
tolls are printed two-sided. Data slots below were dual-source verified
at 2026-12-05 18:50Z and rechecked before render (see NOTE.md).

Drawn at 2x, downscaled to 1024x1024, saved as a true PNG.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

S = 2
W = H = 1024 * S
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

# ------------------------------------------------------------- data slots
# R1 values after the pre-render recheck (2026-12-06 ~03:00 CST).
SLOT_REKODIQ = "Govt late Sat: operation complete, 8 dead, 1,000+ out"
SLOT_GAMBIA = "Counting under way; IEC declares Sunday night"
SLOT_KYIV_TOLL = "Zelensky 4 dead; AP Kyiv 2 dead, 17 hurt"
SLOT_EISENKOT = "Mandate expires today; +14d extension possible"
SLOT_F1 = "Lights out 13:00Z; Hadjar pole 1:23.956"
SLOT_CHESS_OPEN = "Game 10 at 14:00Z; Sindarov leads 5.5-3.5"
SLOT_BTC = "$43,376 at 18:37Z Sat (Finnhub); Sat low $41,400"
COMPILED = "compiled 01:00 UTC Sunday - every story dated & sourced"

SERIF_K = "NotoSerifDisplay-Black.ttf"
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


def badge(cx, cy, text, size=24):
    f = F(COND_K, size)
    w = tw(text, f)
    d.rounded_rectangle([(cx - w / 2 - 9) * S, (cy - size * 0.76) * S,
                         (cx + w / 2 + 9) * S, (cy + size * 0.76) * S],
                        radius=9 * S, fill=RED)
    d.text((cx * S, cy * S), text, font=f, fill=WHITE, anchor="mm")


def panel(x, y, w, h, fill=WHITE):
    d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S],
                        radius=10 * S, fill=fill, outline=EDGE, width=2 * S)


def date_chip(x, y, text):
    """Date chip pinned to the top-right of a scene box (x,y = scene origin)."""
    f = F(COND_K, 11)
    w = tw(text, f) + 14
    d.rounded_rectangle([(x - w) * S, y * S, x * S, (y + 17) * S],
                        radius=5 * S, fill=NAVY)
    d.text(((x - w / 2) * S, (y + 8.5) * S), text, font=f, fill=GOLD,
           anchor="mm")


# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 80 * S], fill=NAVY)
d.text((18 * S, 6 * S), "THE WORLD IN ONE DAY", font=F(COND_K, 42), fill=WHITE)
d.text((19 * S, 50 * S), "SUNDAY 6 DECEMBER 2026 - SUNDAY DECIDES",
       font=F(COND_K, 22), fill=GOLD)
d.text((W - 18 * S, 8 * S), "24 DATED STORIES", font=F(COND_K, 21),
       fill=(216, 230, 250), anchor="ra")
d.text((W - 18 * S, 34 * S), "FIVE VERDICTS LAND TODAY - MAP + DATE CHECK",
       font=F(COND_B, 14), fill=(216, 230, 250), anchor="ra")
d.text((W - 18 * S, 57 * S), COMPILED, font=F(REG, 11.5),
       fill=(166, 186, 216), anchor="ra")

# ------------------------------------------------------- verdict timeline
d.rectangle([0, 80 * S, W, 116 * S], fill=NAVY2)
d.text((18 * S, 84 * S), "SUNDAY, VERDICT BY VERDICT (UTC)",
       font=F(COND_B, 13), fill=GOLD)
clock = [("01:00", "this page filed"), ("TODAY", "Eisenkot deadline"),
         ("13:00", "F1 lights out"), ("14:00", "chess G10"),
         ("TONIGHT", "Gambia declared"), ("15:35", "entries close")]
cx = 18
for i, (t, label) in enumerate(clock):
    d.text((cx * S, 99 * S), t, font=F(COND_K, 15), fill=WHITE)
    cx += tw(t, F(COND_K, 15)) + 6
    d.text((cx * S, 101 * S), label, font=F(SEMI, 12.5), fill=(204, 220, 244))
    cx += tw(label, F(SEMI, 12.5)) + 12
    if i < len(clock) - 1:
        d.text((cx * S, 99 * S), ">", font=F(BOLD, 15), fill=GOLD)
        cx += 12
assert cx < 1012, f"timeline overflow {cx}"

# ------------------------------------------------------------- number hooks
d.rectangle([0, 116 * S, W, 152 * S], fill=WHITE)
d.line([0, 152 * S, W, 152 * S], fill=GOLD, width=3 * S)
hooks = [("1,000+", "REKO DIQ OUT"), ("123", "DRONES OVER UKRAINE"),
         ("1,146,474", "GAMBIA VOTERS"), ("1:23.956", "HADJAR POLE"),
         ("5.5-3.5", "SINDAROV LEADS"), ("$41,400", "BTC SAT LOW")]
col = 1024 / len(hooks)
for i, (num, lab) in enumerate(hooks):
    cxx = col * i + col / 2
    d.text((cxx * S, 119 * S), num, font=F(COND_K, 20), fill=RED, anchor="ma")
    d.text((cxx * S, 141 * S), lab, font=F(COND_B, 9.5), fill=GREY, anchor="ma")

# ------------------------------------------------------------------- scenes
def sc_mine(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(238, 224, 200))
    d.polygon([(x * S, (y + h) * S), ((x + w * 0.30) * S, (y + h * 0.30) * S),
               ((x + w * 0.52) * S, (y + h) * S)], fill=(176, 140, 96))
    d.polygon([((x + w * 0.40) * S, (y + h) * S),
               ((x + w * 0.66) * S, (y + h * 0.42) * S),
               ((x + w * 0.88) * S, (y + h) * S)], fill=(150, 114, 74))
    for i in range(3):
        hx = x + w * (0.08 + i * 0.13)
        d.rectangle([hx * S, (y + h * 0.72) * S, (hx + w * 0.10) * S,
                     (y + h * 0.86) * S], fill=(240, 240, 244))
        d.polygon([(hx * S, (y + h * 0.72) * S),
                   ((hx + w * 0.05) * S, (y + h * 0.64) * S),
                   ((hx + w * 0.10) * S, (y + h * 0.72) * S)], fill=(120, 84, 48))
    d.text(((x + w * 0.30) * S, (y + 6) * S), "CHAGAI - BARRICK CAMP",
           font=F(COND_B, 10), fill=NAVY, anchor="ma")
    badge(x + w * 0.74, y + h * 0.34, "1,000+ OUT", 20)


def sc_marbles(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(224, 238, 226))
    for i, c in enumerate([(196, 30, 36), (28, 96, 184), (232, 168, 30)]):
        bx = x + w * (0.16 + i * 0.24)
        d.rectangle([bx * S, (y + h * 0.46) * S, (bx + w * 0.17) * S,
                     (y + h * 0.86) * S], fill=(70, 78, 92))
        d.ellipse([(bx + w * 0.045) * S, (y + h * 0.28) * S,
                   (bx + w * 0.125) * S, (y + h * 0.28 + w * 0.08) * S], fill=c)
    d.text(((x + w * 0.5) * S, (y + 6) * S), "MARBLE VOTE - 1,773 STATIONS",
           font=F(COND_B, 10), fill=NAVY, anchor="ma")
    badge(x + w * 0.80, y + h * 0.72, "TONIGHT", 20)


def sc_kyiv(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(40, 52, 74))
    d.rectangle([(x + w * 0.08) * S, (y + h * 0.58) * S, (x + w * 0.92) * S,
                 (y + h * 0.72) * S], fill=(120, 134, 160))
    for i in range(4):
        gx = x + w * (0.16 + i * 0.20)
        d.rectangle([gx * S, (y + h * 0.72) * S, (gx + w * 0.10) * S,
                     (y + h * 0.92) * S], fill=(70, 84, 110))
    pts = [((x + px) * S, (y + h * 0.96 + 2 * math.sin(px / 10)) * S)
           for px in range(4, int(w), 6)]
    d.line(pts, fill=(110, 170, 220), width=3 * S)
    dx, dy = x + w * 0.72, y + h * 0.24
    d.ellipse([(dx - 6) * S, (dy - 6) * S, (dx + 6) * S, (dy + 6) * S],
              fill=(16, 16, 20))
    for ox, oy in [(-13, -9), (13, -9), (-13, 9), (13, 9)]:
        d.ellipse([(dx + ox - 3.5) * S, (dy + oy - 3.5) * S,
                   (dx + ox + 3.5) * S, (dy + oy + 3.5) * S], fill=RED)
        d.line([dx * S, dy * S, (dx + ox) * S, (dy + oy) * S],
               fill=(16, 16, 20), width=2 * S)
    d.text(((x + w * 0.30) * S, (y + 6) * S), "KANIV DAM - DNIPRO",
           font=F(COND_B, 10), fill=WHITE, anchor="ma")
    badge(x + w * 0.26, y + h * 0.36, "123 DRONES", 19)


def sc_tanker(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(204, 228, 242))
    pts = [((x + px) * S, (y + h * 0.86 + 3 * math.sin(px / 12)) * S)
           for px in range(4, int(w), 6)]
    d.line(pts, fill=(28, 108, 178), width=3 * S)
    sx, sy = x + w * 0.05, y + h * 0.58
    d.polygon([(sx * S, sy * S), ((sx + w * 0.52) * S, sy * S),
               ((sx + w * 0.47) * S, (sy + h * 0.17) * S),
               ((sx + 8) * S, (sy + h * 0.17) * S)], fill=(58, 68, 88))
    for fx, fh in [(0.16, 0.20), (0.30, 0.28)]:
        px = x + w * fx
        d.polygon([(px * S, sy * S), ((px + 9) * S, (sy - h * fh) * S),
                   ((px + 18) * S, sy * S)], fill=(236, 108, 18))
    mx, my = x + w * 0.30, y + h * 0.24
    d.ellipse([(mx - 7.5) * S, (my - 7.5) * S, (mx + 7.5) * S, (my + 7.5) * S],
              fill=(28, 28, 34))
    for ang in range(0, 360, 60):
        d.line([mx * S, my * S, (mx + 12 * math.cos(math.radians(ang))) * S,
                (my + 12 * math.sin(math.radians(ang))) * S],
               fill=(28, 28, 34), width=3 * S)
    d.text(((x + w * 0.30) * S, (y + h * 0.90) * S), "KHASAB - MUSANDAM",
           font=F(COND_B, 9.5), fill=NAVY, anchor="ma")
    badge(x + w * 0.74, y + h * 0.68, "3 HIT?", 19)


def sc_parliament(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(236, 230, 214))
    bx, by = x + w * 0.14, y + h * 0.34
    d.polygon([(bx * S, by * S), ((bx + w * 0.30) * S, (by - h * 0.20) * S),
               ((bx + w * 0.60) * S, by * S)], fill=(90, 70, 44))
    for i in range(5):
        cxp = bx + w * (0.05 + i * 0.125)
        d.rectangle([cxp * S, by * S, (cxp + w * 0.05) * S, (y + h * 0.82) * S],
                    fill=(160, 140, 104))
    d.rectangle([bx * S, (y + h * 0.82) * S, (bx + w * 0.60) * S,
                 (y + h * 0.90) * S], fill=(90, 70, 44))
    d.text(((x + w * 0.30) * S, (y + h * 0.06) * S), "KNESSET",
           font=F(COND_B, 9.5), fill=NAVY, anchor="ma")
    badge(x + w * 0.76, y + h * 0.70, "48 v 53", 19)


def sc_f1(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(52, 62, 88))
    for i in range(6):
        fx = x + 10 + i * (w - 20) / 6
        d.rectangle([fx * S, (y + h * 0.78) * S, (fx + (w - 20) / 12) * S,
                     (y + h * 0.90) * S], fill=WHITE if i % 2 == 0 else (30, 34, 48))
    cy = y + h * 0.48
    d.polygon([((x + w * 0.10) * S, cy * S), ((x + w * 0.34) * S, (cy - h * 0.16) * S),
               ((x + w * 0.52) * S, (cy - h * 0.16) * S),
               ((x + w * 0.66) * S, cy * S)], fill=RED)
    d.rectangle([(x + w * 0.06) * S, (cy - h * 0.24) * S, (x + w * 0.14) * S,
                 cy * S], fill=(200, 200, 210))
    for wx in (0.20, 0.56):
        d.ellipse([((x + w * wx) * S), ((cy - 2) * S),
                   ((x + w * wx + 22) * S), ((cy + 20) * S)], fill=(12, 12, 16),
                  outline=(200, 200, 210), width=2 * S)
    d.text(((x + w * 0.42) * S, (y + 5) * S), "YAS MARINA - 58 LAPS",
           font=F(COND_B, 9.5), fill=(216, 230, 250), anchor="ma")
    badge(x + w * 0.74, y + h * 0.66, "13:00Z", 19)


def sc_chess(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(236, 230, 218))
    cell = min(12, h * 0.20)
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([((x + 9 + c * cell) * S), ((y + 7 + r * cell) * S),
                             ((x + 9 + (c + 1) * cell) * S),
                             ((y + 7 + (r + 1) * cell) * S)], fill=(68, 68, 78))
    d.text(((x + w * 0.44) * S, (y + 4) * S), "GENEVA - GAME 10",
           font=F(COND_K, 11), fill=GREEN, anchor="ma")
    badge(x + w * 0.72, y + h * 0.68, "5.5-3.5", 19)


def sc_btc(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(248, 228, 224))
    pts = [((x + 12 + i * (w * 0.52 / 6)) * S, (y + h * fr) * S)
           for i, fr in enumerate([0.18, 0.26, 0.22, 0.42, 0.58, 0.76, 0.68])]
    d.line(pts, fill=RED, width=4 * S)
    d.text(((x + w * 0.36) * S, (y + 4) * S), "BTC WEEKEND SLIDE",
           font=F(COND_B, 9.5), fill=NAVY, anchor="ma")
    badge(x + w * 0.74, y + h * 0.66, "$41.4K", 19)


def sc_tunnel(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(246, 226, 202))
    d.polygon([(x * S, (y + h) * S), ((x + w * 0.22) * S, (y + h * 0.22) * S),
               ((x + w * 0.58) * S, (y + h * 0.22) * S),
               ((x + w * 0.80) * S, (y + h) * S)], fill=(140, 116, 92))
    d.pieslice([(x + w * 0.28) * S, (y + h * 0.40) * S, (x + w * 0.52) * S,
                (y + h * 0.98) * S], start=180, end=360, fill=(40, 34, 30))
    for fx, fh in [(0.34, 20), (0.40, 30), (0.46, 16)]:
        px = x + w * fx
        d.polygon([(px * S, (y + h * 0.62) * S), ((px + 7) * S, (y + h * 0.62 - fh) * S),
                   ((px + 14) * S, (y + h * 0.62) * S)], fill=(236, 108, 18))
    d.text(((x + w * 0.40) * S, (y + h * 0.05) * S), "JIKENG TUNNEL",
           font=F(COND_B, 9.5), fill=NAVY, anchor="ma")
    badge(x + w * 0.76, y + h * 0.70, "26 DEAD", 18)


# -------------------------------------------------------------------- cards
def card(x, y, w, h, kicker, kcolor, headline, body, scene_fn, scene_h,
         head_size, body_size, status, status_text, chip):
    panel(x, y, w, h)
    scene_fn(x + 6, y + 6, w - 12, scene_h)
    date_chip(x + w - 10, y + 10, chip)
    ty = y + 6 + scene_h + 6
    kf = fit(kicker, COND_B, 11.5, w - 22)
    d.text(((x + 11) * S, ty * S), kicker, font=kf, fill=kcolor)
    ty += 15
    hf = F(COND_K, head_size)
    hl = wrap(headline, hf, w - 22)
    assert len(hl) <= 2, f"headline too long: {headline}"
    for ln in hl:
        d.text(((x + 11) * S, ty * S), ln, font=hf, fill=INK)
        ty += head_size * 1.10
    bf = F(REG, body_size)
    bl = wrap(body, bf, w - 22)
    assert len(bl) <= 3, f"body too long ({len(bl)} lines): {headline}"
    for ln in bl:
        d.text(((x + 11) * S, ty * S), ln, font=bf, fill=BODY)
        ty += body_size * 1.24
    label_col, bar_bg, bar_fg = STATUS_STYLE[status]
    ry = y + h - 22
    d.rectangle([(x + 6) * S, ry * S, (x + w - 6) * S, (y + h - 6) * S],
                fill=bar_bg)
    d.text(((x + 11) * S, (ry + 2) * S), status, font=F(COND_K, 9.5),
           fill=label_col)
    lw = tw(status, F(COND_K, 9.5)) + 8
    rf = fit(status_text, COND_B, 10, w - 22 - lw, floor=8.0)
    assert tw(status_text, rf) <= w - 22 - lw + 2, f"status overflow: {headline}"
    d.text(((x + 11 + lw) * S, (ry + 2) * S), status_text, font=rf, fill=bar_fg)
    assert ty <= y + h - 24, f"card overflow: {headline}"


lead_y, lead_h = 158, 232
lead_w = (1024 - 24 - 16) / 3
card(12, lead_y, lead_w, lead_h, "ASIA - PAKISTAN - GOVT/AP - 5 DEC", RED,
     "REKO DIQ RESCUE ENDS: 1,000+ OUT, 8 DEAD",
     "Govt late Sat: SSG cleared the Barrick camp - 7 attackers killed, "
     "1,000+ out. Dead: 3 foreign + 5 Pakistani workers, 1 soldier. "
     "Earlier: 5 dead, ~24 held.",
     sc_mine, 92, 19, 11.5, "RESULT", "toll unreconciled - Sunday follow-up",
     "5 DEC")
card(12 + lead_w + 8, lead_y, lead_w, lead_h,
     "AFRICA - ELECTION - REUTERS/AJ - 6 DEC", GREEN,
     "GAMBIA COUNTS MARBLES; VERDICT TONIGHT",
     "1,146,474 voters cast marbles Saturday at 1,773 stations. "
     "Barrow seeks a 3rd term vs 6 rivals. IEC declares the winner "
     "Sunday night; no runoff.",
     sc_marbles, 92, 19, 11.5, "TODAY", "IEC declares tonight - count under way",
     "6 DEC")
card(12 + 2 * (lead_w + 8), lead_y, lead_w, lead_h,
     "EUROPE - UKRAINE WAR - REUTERS/AP - 5 DEC", RED,
     "KYIV + KANIV DAM HIT; TOLL STILL MOVING",
     "Sat: 123 drones, 25 cruise missiles downed (Kyiv); ballistics "
     "hit Kyiv + Kaniv dam. Zelensky: 4 dead; AP: Kyiv 2 dead, 17 hurt. "
     "No new Sat-night wave reported.",
     sc_kyiv, 92, 19, 11.5, "RESULT", "6 regions lost power - Energy Ministry",
     "5 DEC")

mid_y = lead_y + lead_h + 6
mid_w = (1024 - 24 - 16) / 3
mid_h = 152
mids = [
    ("ASIA - GULF - REUTERS/CENTCOM - 4 DEC", ORANGE,
     "IRAN: 3 TANKERS MINED IN HORMUZ",
     "IRGC Fri: 3 hit mines since Thu night. Reuters: unverified. "
     "CENTCOM: lanes mine-free, 4,000+ escorted. US F-16 down Fri; "
     "pilot rescued.",
     sc_tanker, "RESULT", "claim vs CENTCOM denial", "4 DEC"),
    ("ASIA - ISRAEL - JPOST/TOI - 6 DEC", NAVY2,
     "EISENKOT'S CLOCK RUNS OUT TODAY",
     "28-day mandate ends Sunday: present a government or seek +14 "
     "days from Herzog. Bloc 48 seats vs Netanyahu 53; rabbis weighed "
     "draft deal Sat night.",
     sc_parliament, "TODAY", "deadline today - extension possible", "6 DEC"),
    ("ASIA - F1 - FORMULA1.COM/FIA - 6 DEC", RED,
     "HADJAR ON POLE FOR ABU DHABI FINALE",
     "Sat quali: Hadjar 1:23.956, first career pole, +0.117 over "
     "champion Antonelli. 58-lap finale Sunday; Red Bull-McLaren "
     "tied for P3.",
     sc_f1, "TODAY", "lights out 13:00Z - 58 laps", "6 DEC"),
    ("EUROPE - CHESS - FIDE/CHESS.COM - 6 DEC", INK,
     "SINDAROV LEADS 5.5-3.5; G10 TODAY",
     "Geneva: Sindarov needs 2 pts from 5 games for the crown; "
     "Gukesh, White today, must win twice to level. G9 drawn in 41 "
     "moves Fri.",
     sc_chess, "TODAY", "Game 10 at 14:00Z - Gukesh White", "6 DEC"),
    ("MARKETS - CRYPTO - REUTERS/FINNHUB - 6 DEC", RED,
     "BITCOIN: SAT LOW $41,400, STILL SLIDING",
     "Fri broke $50k first time since Aug 2024; Sat 13:05Z $41,399.77 "
     "(-13.8%, Reuters). Latest $43,376 (18:37Z Sat). StanChart cut "
     "target to $60k.",
     sc_btc, "LIVE", "$43,376 at 18:37Z Sat", "6 DEC"),
    ("ASIA - CHINA - XINHUA/AP - 4-5 DEC", BROWN,
     "FUJIAN TUNNEL FIRE: 26 DEAD, PROBE OPENS",
     "Fri 23:50 local: truck tyre fire in 2.4km Jikeng tunnel trapped "
     "58 vehicles. 26 dead (all on coach), 10 hurt; out by 05:25. "
     "Five detained.",
     sc_tunnel, "RESULT", "Beijing supervises probe", "4-5 DEC"),
]
for i, (kick, kc, head, body, fn, st, stx, chip) in enumerate(mids):
    r, c = divmod(i, 3)
    card(12 + c * (mid_w + 8), mid_y + r * (mid_h + 6), mid_w, mid_h,
         kick, kc, head, body, fn, 42, 15.5, 10.5, st, stx, chip)

# ------------------------------------------------------------- bottom: map
bot_y = mid_y + 2 * mid_h + 12
bot_h = 1000 - bot_y
map_x, map_w, map_h = 12, 400, 168
panel(map_x, bot_y, map_w, map_h, fill=(236, 242, 248))
d.text(((map_x + 12) * S, (bot_y + 7) * S), "WHERE IT HAPPENED - WORLD MAP",
       font=F(COND_K, 14), fill=NAVY)
d.text(((map_x + 12) * S, (bot_y + 26) * S),
       "red = lead stories - every pin is a dated story on this page",
       font=F(REG, 9.5), fill=GREY)


def blob(lons_lats):
    pts = []
    for lon, lat in lons_lats:
        px = map_x + 14 + (lon + 170) / 340 * (map_w - 28)
        py = bot_y + 44 + (75 - lat) / 135 * (map_h - 58)
        pts.append((px * S, py * S))
    d.polygon(pts, fill=(186, 202, 222))


blob([(-165, 65), (-140, 70), (-110, 68), (-85, 66), (-60, 52), (-65, 44),
      (-75, 35), (-80, 26), (-97, 16), (-105, 20), (-117, 33), (-125, 48),
      (-150, 60)])
blob([(-77, 8), (-60, 8), (-50, 0), (-35, -8), (-40, -20), (-48, -28),
      (-58, -39), (-70, -52), (-75, -45), (-70, -20), (-77, -5)])
blob([(-9, 43), (-2, 49), (0, 52), (5, 53), (8, 57), (12, 56), (18, 56),
      (21, 60), (24, 59), (28, 66), (32, 70), (45, 68), (60, 69), (80, 73),
      (105, 77), (130, 72), (155, 70), (175, 66), (170, 62), (158, 56),
      (145, 52), (140, 46), (132, 43), (127, 40), (122, 37), (121, 31),
      (114, 23), (108, 16), (103, 8), (100, 6), (98, 14), (92, 21), (89, 22),
      (84, 19), (80, 13), (77, 8), (72, 20), (66, 25), (61, 25), (57, 27),
      (51, 28), (48, 30), (44, 29), (40, 31), (36, 36), (30, 36), (27, 37),
      (23, 36), (19, 40), (12, 44), (7, 44), (3, 43), (-2, 37), (-9, 37)])
blob([(-16, 16), (-17, 21), (-13, 28), (-6, 35), (3, 37), (10, 34), (20, 32),
      (30, 31), (33, 27), (35, 24), (38, 20), (43, 12), (48, 11), (51, 12),
      (48, 5), (41, -2), (40, -8), (37, -18), (33, -26), (28, -33), (20, -35),
      (17, -32), (13, -26), (12, -18), (13, -10), (9, -4), (6, 4), (-4, 5),
      (-8, 4), (-13, 8), (-16, 12)])
blob([(113, -22), (122, -17), (132, -11), (142, -11), (146, -19), (150, -27),
      (147, -38), (140, -38), (130, -32), (118, -35), (114, -28)])
pins = [(61, 29, True), (-16.6, 13.4, True), (31, 50, True),
        (56, 27, False), (35, 32, False), (54, 24, False), (6, 46, False),
        (119, 27, False), (121, 18, False), (35, 34, False), (-17.0, 14.4, False)]
for lon, lat, lead in pins:
    px = map_x + 14 + (lon + 170) / 340 * (map_w - 28)
    py = bot_y + 44 + (75 - lat) / 135 * (map_h - 58)
    r = 5.0 if lead else 3.4
    d.ellipse([(px - r) * S, (py - r) * S, (px + r) * S, (py + r) * S],
              fill=RED if lead else NAVY2, outline=WHITE, width=1 * S)

# continent pills + date check under the map
continents = [("Asia", 12), ("Europe", 4), ("Africa", 3),
              ("Planetary & markets", 4), ("North America", 1)]
assert sum(n for _, n in continents) == 24
px, py = 12, bot_y + map_h + 7
for name, n in continents:
    label = f"{name} {n}"
    f_p = F(COND_B, 11.5)
    wlab = tw(label, f_p) + 16
    if px + wlab > 412:
        px = 12
        py += 24
    d.rounded_rectangle([px * S, py * S, (px + wlab) * S, (py + 20) * S],
                        radius=10 * S, fill=NAVY)
    d.text(((px + wlab / 2) * S, (py + 10) * S), label, font=f_p, fill=WHITE,
           anchor="mm")
    px += wlab + 5

dc_y = py + 28
d.rounded_rectangle([12 * S, dc_y * S, 412 * S, (dc_y + 52) * S],
                    radius=7 * S, fill=(255, 243, 214), outline=GOLD, width=2 * S)
d.text((20 * S, (dc_y + 4) * S), "DATE CHECK - SUNDAY 6 DECEMBER 2026 (UTC)",
       font=F(COND_K, 11.5), fill=(140, 100, 10))
for i, ln in enumerate([
        "6 DEC = reported today - 5/4/3 DEC = labelled background.",
        "Previews marked TODAY with UTC times - no results faked.",
        "Disputed tolls printed two-sided, sources named."]):
    d.text((20 * S, (dc_y + 17 + i * 10) * S), ln, font=F(REG, 9.2),
           fill=(90, 74, 30))
assert dc_y + 52 <= 1000, f"date-check overflow {dc_y + 52}"

# ------------------------------------------------------------- wire rail
rail_x = 424
rail_w = 1024 - rail_x - 12
panel(rail_x, bot_y, rail_w, bot_h)
d.text(((rail_x + 12) * S, (bot_y + 7) * S),
       "ALSO ON SUNDAY'S WIRE - 15 MORE DATED BRIEFS",
       font=F(COND_K, 15), fill=NAVY)
d.text(((rail_x + 12) * S, (bot_y + 27) * S),
       "each brief: what happened + its date - BG = background, not today",
       font=F(REG, 9.5), fill=GREY)
rail = [
    ("S. CHINA SEA", "5 DEC", "CCG water-cannoned PH ship twice Sat; standoff day 10 Sun."),
    ("HEZBOLLAH", "5 DEC", "Qassem vows political offensive, calls protests (Reuters)."),
    ("BEACH SOCCER", "6 DEC", "Senegal v Morocco, Africa Cup final today in Saly (CAF)."),
    ("EL NINO", "3 DEC BG", "WMO: strongest since 1950, near-100% to Mar 2027."),
    ("GAMBIA POLL", "NOV BG", "Nov survey: Barrow 37.9%, Darboe 24.2% (CPRSS)."),
    ("ISRAEL MATH", "5 DEC", "Eisenkot 48 - Netanyahu 53 - Arab lists 19."),
    ("F1 GRID", "5 DEC", "Russell P3, Verstappen P4, Piastri P5, Norris P7."),
    ("CHESS G9", "4 DEC BG", "Drawn in 41 moves Fri; Sindarov blundered move 32."),
    ("BTC TARGET", "5 DEC", "StanChart cuts year-end target $100k to $60k."),
    ("KYIV POWER", "5 DEC", "6 regions out; Moscow confirms 'massive strike'."),
    ("FUJIAN", "5 DEC", "5 detained incl. both drivers; Beijing supervises."),
    ("BRENT", "3 DEC BG", "$95.33 Thu close amid Hormuz risk."),
    ("WEEK AHEAD", "9 DEC", "Fed decides Wed; 91.3% price +25bp (CME FedWatch)."),
    ("WEEK AHEAD", "DAYS", "Senate to vote Saudi civil-nuclear deal 'within days'."),
    ("WEEK AHEAD", "MON", "USD/JPY 160.67 - intervention watch into Monday."),
]
assert len(rail) == 15
rows = 8
col_w_r = (rail_w - 24 - 10) / 2
ry = bot_y + 44
row_h = (bot_h - 52) / rows
for i, (head, tag, rest) in enumerate(rail):
    col, row = divmod(i, rows)
    x0 = rail_x + 12 + col * (col_w_r + 10)
    y0 = ry + row * row_h
    hf = F(BOLD, 10.5)
    d.text((x0 * S, y0 * S), "•", font=hf, fill=RED)
    d.text(((x0 + 10) * S, y0 * S), head, font=hf, fill=INK)
    tf = F(COND_K, 9.5)
    twd = tw(tag, tf) + 10
    d.rounded_rectangle([(x0 + col_w_r - twd) * S, y0 * S,
                         (x0 + col_w_r) * S, (y0 + 14) * S],
                        radius=4 * S, fill=GREY if ("BG" in tag or head == "WEEK AHEAD") else NAVY)
    d.text(((x0 + col_w_r - twd / 2) * S, (y0 + 7) * S), tag, font=tf,
           fill=WHITE if ("BG" in tag or head == "WEEK AHEAD") else GOLD, anchor="mm")
    bf = fit(rest, REG, 10, col_w_r - 10, floor=8.5)
    assert tw(rest, bf) <= col_w_r - 8, f"rail overflow: {head} {rest}"
    d.text(((x0 + 10) * S, (y0 + 14) * S), rest, font=bf, fill=BODY)
# legend in the spare cell
lx = rail_x + 12 + (col_w_r + 10)
ly = ry + 7 * row_h
d.text((lx * S, ly * S), "HOW TO READ:", font=F(BOLD, 10.5), fill=NAVY)
d.text(((lx + 10) * S, (ly + 14) * S), "tag = story date - grey = background / week ahead",
       font=F(REG, 10), fill=BODY)

assert 3 + len(mids) + len(rail) == 24

# -------------------------------------------------------------------- footer
d.rectangle([0, 1002 * S, W, H], fill=NAVY)
d.text((18 * S, 1007 * S),
       "SOURCES: REUTERS - AP - AL JAZEERA - IEC - F1/FIA - FIDE - CENTCOM - FINNHUB",
       font=F(COND_B, 11), fill=(210, 224, 245))
d.text((W - 18 * S, 1007 * S), "6 DEC 2026", font=F(COND_K, 13), fill=GOLD,
       anchor="ra")

out = img.resize((1024, 1024), Image.LANCZOS)
out.save(os.path.join(HERE, "entry.png"), "PNG", optimize=True)
print("wrote entry.png", os.path.getsize(os.path.join(HERE, "entry.png")))
