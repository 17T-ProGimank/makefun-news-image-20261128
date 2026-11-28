#!/usr/bin/env python3
"""Render news-image-20261128 entry.png — Sat 28 Nov 2026 world news poster.
1024x1024, Pillow + DejaVu. All 40 stories from the verified pool
(news-image-20261128-final40.md); every figure is a Sat 28 Nov 2026 event
or a labelled earlier date (DATE CHECK). Vector scenes are drawn fresh here
with plain PIL shapes — no copied artwork.

Builder warnings honoured: Taiwan 11-10-1 (never 12-9), Yunlin/Hualien
recount-bound; Sarawak GPS 29 seats (never 30); Matildas NO score;
no Saturday Brent price; Black Friday sales Fri, tally Sat; Bitcoin
"about $59,000" / range only; 1,246 drones is RUSSIA'S CLAIM;
Mlambo-Ngcuka died Fri 20 Nov (funeral Sat is the story); MSF Gaza clinic
strike was Fri evening (DATE CHECK only).
"""
import hashlib
import math
from datetime import datetime
from zoneinfo import ZoneInfo

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FD = "/usr/share/fonts/truetype/dejavu/"

EDITION = datetime.now(ZoneInfo("Asia/Makassar")).strftime("%H:%M")


def F(sz, bold=False, serif=False):
    if serif:
        return ImageFont.truetype(FD + "DejaVuSerif-Bold.ttf", int(sz))
    return ImageFont.truetype(
        FD + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), int(sz))


img = Image.new("RGB", (W, H), (246, 244, 239))
d = ImageDraw.Draw(img)

NAVY = (15, 33, 66)
RED = (176, 32, 32)
GOLD = (198, 158, 38)
INK = (22, 22, 22)
BODY = (52, 52, 52)
MUT = (96, 96, 96)
LINE = (198, 194, 186)
CARD = (255, 255, 255)
BADGE = {"CONFIRMED": (26, 118, 58), "OFFICIAL": (17, 82, 158),
         "REPORTED": (148, 98, 8), "CLAIM": (158, 38, 38)}


def wrap(text, font, maxw):
    """Wrap text to pixel width; returns list of lines."""
    lines, cur = [], ""
    for w_ in text.split():
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            while d.textlength(w_, font=font) > maxw and len(w_) > 1:
                k = len(w_) - 1
                while k > 1 and d.textlength(w_[:k], font=font) > maxw:
                    k -= 1
                lines.append(w_[:k])
                w_ = w_[k:]
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def para(text, font, maxw, maxlines):
    """Wrapped lines, capped; appends ellipsis if cut."""
    ls = wrap(text, font, maxw)
    if len(ls) > maxlines:
        ls = ls[:maxlines]
        while ls and d.textlength(ls[-1] + " …", font=font) > maxw:
            ls[-1] = ls[-1].rsplit(" ", 1)[0] if " " in ls[-1] else ls[-1][:-1]
        ls[-1] = ls[-1] + " …"
    return ls


def badge(x, y, label, size=7):
    f = F(size, True)
    w_ = int(d.textlength(label, font=f)) + 9
    d.rounded_rectangle([x, y, x + w_, y + size + 6], radius=3, fill=BADGE[label])
    d.text((x + 4, y + 1), label, font=f, fill=(255, 255, 255))
    return w_


def badge_w(label, size=7):
    return int(d.textlength(label, font=F(size, True))) + 9


# ---------------- vector scenes (fresh, drawn with plain shapes) ----------------
def scene(kind, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(233, 236, 239), outline=LINE)
    if kind == "taiwan":
        # election-night results bars: KMT 11 / DPP 10 / IND 1
        d.rectangle([x, y, x + w, y + h], fill=(250, 248, 244))
        d.text((x + 6, y + 2), "22 MAYORS DECIDED", font=F(8, True), fill=NAVY)
        d.text((x + w - 6, y + 2), "NUCLEAR YES", font=F(8, True), fill=RED, anchor="ra")
        d.text((x + w - 6, y + 13), "62.0%", font=F(14, True), fill=RED, anchor="ra")
        rows = [("KMT", 11, (31, 78, 156)), ("DPP", 10, (42, 122, 58)),
                ("IND", 1, (140, 140, 140))]
        for i, (lab, n, col) in enumerate(rows):
            ry = y + 16 + i * 12
            d.text((x + 6, ry), lab, font=F(7, True), fill=INK)
            bw = int(n * 13.5)
            d.rectangle([x + 36, ry + 1, x + 36 + bw, ry + 9], fill=col)
            d.text((x + 40 + bw, ry), str(n), font=F(7, True), fill=INK)
    elif kind == "wlfi":
        # crashing red chart
        d.rectangle([x, y, x + w, y + h], fill=(252, 246, 246))
        for gy in range(1, 4):
            d.line([x + 4, y + gy * h // 4, x + w - 4, y + gy * h // 4],
                   fill=(232, 214, 214), width=1)
        d.text((x + 6, y + 2), "WLFI −50%+ IN A DAY", font=F(9, True), fill=RED)
        pts = [(x + 8, y + 18), (x + 60, y + 20), (x + 110, y + 26),
               (x + 160, y + 32), (x + 210, y + 40), (x + 260, y + 46),
               (x + w - 8, y + h - 20)]
        d.line(pts, fill=(176, 32, 32), width=3)
        for px, py in pts:
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(176, 32, 32))
        d.text((x + 6, y + h - 12), "LOW ~$0.016", font=F(8, True), fill=RED)
        d.text((x + w - 6, y + h - 12), "USD1 $0.94", font=F(8, True),
               fill=NAVY, anchor="ra")
    elif kind == "drones":
        # night sky, drones over a city skyline
        d.rectangle([x, y, x + w, y + h], fill=(28, 34, 48))
        d.ellipse([x + w - 34, y + 4, x + w - 16, y + 22], fill=(224, 202, 160))
        for dx_, dy_, s in [(40, 14, 7), (90, 10, 6), (150, 16, 8),
                            (200, 10, 6), (250, 18, 7), (120, 22, 5)]:
            px, py = x + dx_, y + dy_
            d.ellipse([px - s, py - 2, px + s, py + 2], fill=(200, 205, 215))
            d.ellipse([px - s - 3, py - 5, px - s + 3, py - 1], fill=(150, 155, 165))
            d.ellipse([px + s - 3, py - 5, px + s + 3, py - 1], fill=(150, 155, 165))
        for i, bh in enumerate([16, 24, 14, 20, 18]):
            bx = x + 6 + i * (w - 12) // 5
            d.rectangle([bx, y + h - bh, bx + (w - 12) // 5 - 4, y + h],
                        fill=(45, 48, 62))
        # explosion flashes above the skyline
        for fx, fy in [(x + 70, y + h - 26), (x + 230, y + h - 30)]:
            for a in range(8):
                ang = 2 * math.pi * a / 8
                d.line([fx, fy, fx + 9 * math.cos(ang), fy + 9 * math.sin(ang)],
                       fill=(255, 190, 60), width=2)
        d.text((x + 6, y + 2), "RUSSIA CLAIMS 1,246 DOWNED", font=F(9, True),
               fill=(255, 255, 255))
        d.text((x + 6, y + h - 12), "400+ AIMED AT MOSCOW", font=F(7, True),
               fill=(200, 205, 215))
    elif kind == "victoria":
        # parliament bar: 88 seats, 48 called for the Coalition
        d.rectangle([x, y, x + w, y + h], fill=(250, 248, 244))
        d.text((x + 6, y + 2), "COALITION 48 / 88 CALLED", font=F(8, True), fill=NAVY)
        bar_x0, bar_x1 = x + 6, x + w - 6
        bar_y0, bar_y1 = y + 18, y + h - 16
        bw = (bar_x1 - bar_x0) / 88.0
        for i in range(88):
            if i < 48:
                col = (31, 78, 156)
            elif i < 68:
                col = (176, 32, 32)
            elif i < 76:
                col = (42, 122, 58)
            else:
                col = (160, 160, 160)
            d.rectangle([bar_x0 + i * bw, bar_y0, bar_x0 + (i + 1) * bw - 0.4, bar_y1],
                        fill=col)
        mx45 = bar_x0 + 45 * bw
        d.line([mx45, bar_y0 - 3, mx45, bar_y1 + 3], fill=NAVY, width=2)
        d.text((x + 6, y + h - 12), "WILSON, 36 — PREMIER-ELECT",
               font=F(7, True), fill=RED)
    elif kind == "saudi":
        # night sky, interceptor trails + bursts
        d.rectangle([x, y, x + w, y + h], fill=(20, 28, 44))
        d.text((x + 6, y + 2), "CRUISE MISSILE INTERCEPTED", font=F(8, True),
               fill=(255, 255, 255))
        for sx, sy, ex, ey in [(30, 44, 70, 14), (90, 44, 120, 10),
                               (150, 44, 175, 16)]:
            d.line([x + sx, y + sy, x + ex, y + ey], fill=(255, 255, 255), width=2)
            d.ellipse([x + ex - 2, y + ey - 2, x + ex + 2, y + ey + 2],
                      fill=(255, 220, 120))
        for fx, fy in [(70, 14), (175, 16)]:
            for a in range(8):
                ang = 2 * math.pi * a / 8
                d.line([x + fx, y + fy, x + fx + 7 * math.cos(ang),
                        y + fy + 7 * math.sin(ang)], fill=(255, 190, 60), width=2)
        d.rectangle([x, y + h - 13, x + w, y + h], fill=(20, 28, 44))
        d.text((x + 6, y + h - 12), "RIYADH · SAT EVENING", font=F(7, True),
               fill=(200, 205, 215))
    elif kind == "ohio":
        # football field + scoreboard
        d.rectangle([x, y, x + w, y + h], fill=(28, 110, 52))
        for i in range(1, 6):
            lx = x + i * w // 6
            d.line([lx, y, lx, y + h], fill=(255, 255, 255), width=1)
        d.ellipse([x + w // 2 - 14, y + h // 2 - 8, x + w // 2 + 14, y + h // 2 + 8],
                  fill=(122, 62, 22), outline=(255, 255, 255))
        d.line([x + w // 2 - 9, y + h // 2, x + w // 2 + 9, y + h // 2],
               fill=(255, 255, 255), width=2)
        d.text((x + 6, y + 2), "OHIO STATE 45 — 0 MICHIGAN", font=F(8, True),
               fill=(255, 255, 255))
        d.text((x + 6, y + h - 12), "BIGGEST MARGIN EVER", font=F(7, True),
               fill=(255, 220, 0))
    elif kind == "alaves":
        # football pitch, red card, ball
        d.rectangle([x, y, x + w, y + h], fill=(32, 120, 58))
        d.line([x + w // 2, y, x + w // 2, y + h], fill=(255, 255, 255), width=1)
        d.ellipse([x + w // 2 - 12, y + h // 2 - 12, x + w // 2 + 12, y + h // 2 + 12],
                  outline=(255, 255, 255), width=1)
        d.ellipse([x + 30, y + h - 20, x + 40, y + h - 10], fill=(255, 255, 255),
                  outline=(0, 0, 0))
        # red card, top right
        d.rectangle([x + w - 26, y + 16, x + w - 14, y + 34], fill=(200, 20, 20),
                    outline=(255, 255, 255))
        d.text((x + 6, y + 2), "ALAVÉS 2–1 REAL MADRID", font=F(8, True),
               fill=(255, 255, 255))
        d.text((x + 6, y + h - 12), "BELLINGHAM OFF 88'", font=F(7, True),
               fill=(255, 220, 0))
    elif kind == "netanyahu":
        # rotation arrows + podium
        d.rectangle([x, y, x + w, y + h], fill=(240, 238, 232))
        cx, cy = x + w // 2, y + 20
        d.arc([cx - 13, cy - 11, cx + 13, cy + 11], start=200, end=340,
              fill=NAVY, width=3)
        d.arc([cx - 13, cy - 11, cx + 13, cy + 11], start=20, end=160,
              fill=RED, width=3)
        d.polygon([(cx + 12, cy - 11), (cx + 16, cy - 4), (cx + 8, cy - 5)],
                  fill=NAVY)
        d.polygon([(cx - 12, cy + 11), (cx - 16, cy + 4), (cx - 8, cy + 5)],
                  fill=RED)
        d.polygon([(x + w // 2 - 26, y + h - 12), (x + w // 2 + 26, y + h - 12),
                   (x + w // 2 + 18, y + 32), (x + w // 2 - 18, y + 32)],
                  fill=(90, 70, 40))
        d.text((x + 6, y + 2), "ROTATION DEAL", font=F(8, True), fill=NAVY)
        d.text((x + 6, y + h - 12), "EISENKOT FIRST", font=F(7, True), fill=RED)
    elif kind == "brentford":
        # red-and-white stripes + scoreboard
        d.rectangle([x, y, x + w, y + h], fill=(176, 32, 32))
        for i in range(0, 6, 2):
            d.rectangle([x + i * w // 6, y, x + (i + 1) * w // 6, y + h],
                        fill=(255, 255, 255))
        d.rectangle([x, y, x + w, y + 13], fill=NAVY)
        d.rectangle([x, y + h - 13, x + w, y + h], fill=NAVY)
        d.text((x + 6, y + 2), "MAN UTD 0–4 BRENTFORD", font=F(8, True),
               fill=(255, 255, 255))
        d.text((x + 6, y + h - 12), "POCHETTINO'S DEBUT", font=F(7, True),
               fill=(255, 220, 0))
    elif kind == "funeral":
        # SA-flag stripes + wreath
        d.rectangle([x, y, x + w, y + h], fill=(245, 242, 236))
        stripes = [(200, 30, 30), (255, 255, 255), (0, 120, 60),
                   (0, 60, 140), (255, 200, 0), (20, 20, 20)]
        for i, col in enumerate(stripes):
            d.rectangle([x + 6, y + 14 + i * 3, x + 84, y + 16 + i * 3], fill=col)
        cx, cy, r = x + w - 42, y + h // 2 + 2, 13
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(30, 110, 50), width=3)
        for a in range(10):
            ang = 2 * math.pi * a / 10
            lx, ly = cx + r * math.cos(ang), cy + r * math.sin(ang)
            d.ellipse([lx - 2, ly - 2, lx + 2, ly + 2], fill=(30, 110, 50))
        d.text((x + 6, y + 2), "STATE FUNERAL", font=F(8, True), fill=NAVY)
        d.text((x + 6, y + h - 12), "MIDDLEDRIFT · EASTERN CAPE", font=F(7, True),
               fill=MUT)
    elif kind == "cricket":
        # pitch, stumps, scoreboard
        d.rectangle([x, y, x + w, y + h], fill=(250, 246, 238))
        d.rectangle([x + 6, y + 22, x + w - 6, y + h - 14], fill=(196, 164, 120))
        for sx in (x + 14, x + 18, x + 22):
            d.line([sx, y + 26, sx, y + 34], fill=(255, 220, 0), width=2)
        d.ellipse([x + w - 24, y + h - 22, x + w - 18, y + h - 16],
                  fill=(176, 32, 32))
        d.text((x + 6, y + 2), "NZ 356 · IND 116/6", font=F(8, True), fill=NAVY)
        d.text((x + 6, y + h - 12), "TRAIL BY 240 · DAY 2", font=F(7, True), fill=MUT)
    elif kind == "chess":
        # 8x8 board + kings
        d.rectangle([x, y, x + w, y + h], fill=(240, 235, 225))
        sq = 5
        bx, by = x + 6, y + 3
        for r_ in range(8):
            for c_ in range(8):
                col = (240, 220, 190) if (r_ + c_) % 2 == 0 else (110, 80, 50)
                d.rectangle([bx + c_ * sq, by + r_ * sq,
                             bx + (c_ + 1) * sq, by + (r_ + 1) * sq], fill=col)
        # white king on a light square, black king on a dark square
        d.ellipse([bx + 1, by + 1, bx + 9, by + 9], fill=(255, 255, 255),
                  outline=(0, 0, 0))
        d.ellipse([bx + 31, by + 31, bx + 39, by + 39], fill=(20, 20, 20),
                  outline=(255, 255, 255))
        d.text((x + 52, y + 3), "GAME 4 DRAWN", font=F(8, True), fill=NAVY)
        d.text((x + 52, y + 15), "2–2", font=F(14, True), fill=RED)
        d.text((x + 52, y + 33), "34 MOVES", font=F(7, True), fill=MUT)
    elif kind == "zapatistas":
        # buses + marchers in green vests
        d.rectangle([x, y, x + w, y + h], fill=(240, 248, 240))
        for bx in (x + 8, x + 100):
            d.rectangle([bx, y + 6, bx + 80, y + 22], fill=(240, 240, 240),
                        outline=NAVY)
            for wx in range(4):
                d.rectangle([bx + 6 + wx * 19, y + 10, bx + 20 + wx * 19, y + 18],
                            fill=(120, 180, 220))
            d.ellipse([bx + 12, y + 22, bx + 20, y + 30], fill=(20, 20, 20))
            d.ellipse([bx + 60, y + 22, bx + 68, y + 30], fill=(20, 20, 20))
        for i in range(6):
            mx_ = x + 14 + i * 29
            d.ellipse([mx_ + 2, y + 30, mx_ + 10, y + 38], fill=(220, 180, 140))
            d.rectangle([mx_, y + 38, mx_ + 12, y + h - 2], fill=(20, 140, 60))


# ---------------- MASTHEAD ----------------
d.rectangle([0, 0, W, 54], fill=NAVY)
d.text((10, 5), "THE WORLD IN ONE DAY", font=F(25, True), fill=(255, 255, 255))
d.text((10, 35), "SATURDAY 28 NOVEMBER 2026  •  EVERY FIGURE DATED + SOURCED  •  40 STORIES, 7 REGIONS",
       font=F(10, True), fill=(255, 210, 90))
d.text((W - 10, 6), "SATURDAY", font=F(11, True), fill=(255, 255, 255), anchor="ra")
d.text((W - 10, 24), f"EDITION {EDITION} WITA", font=F(10), fill=(200, 210, 225),
       anchor="ra")

# ---------------- REGION TABS ----------------
tabs = [("N. AMERICA", 9), ("LATIN AM.", 2), ("EUROPE", 6), ("MID. EAST", 5),
        ("AFRICA", 2), ("ASIA", 11), ("OCEANIA", 5)]
assert sum(n for _, n in tabs) == 40, "region tabs must sum to 40"
x = 10
for name, n in tabs:
    lab = f"{name} {n}"
    w_ = int(d.textlength(lab, font=F(9, True))) + 12
    d.rounded_rectangle([x, 58, x + w_, 74], radius=3, fill=NAVY)
    d.text((x + 6, 61), lab, font=F(9, True), fill=(255, 255, 255))
    x += w_ + 6
d.text((W - 10, 61), "TOTAL 40 STORIES", font=F(9, True), fill=NAVY, anchor="ra")

# ---------------- HEROES ----------------
heroes = [
    ("taiwan", "TAIWAN VOTES: KMT 11, DPP 10; NUCLEAR REFERENDUM PASSES 62%",
     "Preliminary counts: DPP flips Taichung + 5 more; KMT holds Taipei. "
     "Yunlin (173 votes) + Hualien recount-bound.",
     "CONFIRMED", "CEC counts"),
    ("wlfi", "TRUMP-LINKED WLFI CRASHES 50%+ IN A DAY; USD1 DEPEGS",
     "Record low ~$0.016–0.017, down ~95% from ~$0.33 peak. Binance auto-closed "
     "WLFI perps; open interest −82%; reserve wallet sold 12,121 ETH at ~$19.3m loss.",
     "CONFIRMED", "CoinDesk"),
    ("drones", "RECORD DRONE WAR: RUSSIA CLAIMS 1,246 UKRAINIAN DRONES DOWNED; 10 KILLED",
     "Moscow says 400+ aimed at the capital; Ukraine: 162 launched overnight, "
     "141 downed. Kyiv woman killed; Nizhyn 7 killed.",
     "CONFIRMED", "AP"),
]
hy, hh, hw = 78, 160, 328
for i, (kind, title, body, bdg, src) in enumerate(heroes):
    x = 8 + i * (hw + 8)
    d.rectangle([x, hy, x + hw, hy + hh], fill=CARD, outline=LINE)
    d.rectangle([x, hy, x + hw, hy + 20], fill=RED)
    d.text((x + 6, hy + 3), f"HERO {i + 1}", font=F(11, True), fill=(255, 255, 255))
    badge(x + hw - badge_w(bdg) - 5, hy + 3, bdg)
    scene(kind, x + 6, hy + 26, hw - 12, 54)
    ty = hy + 86
    for ln in para(title, F(11, True), hw - 12, 2):
        d.text((x + 6, ty), ln, font=F(11, True), fill=INK)
        ty += 13
    for ln in para(body, F(8), hw - 12, 3):
        d.text((x + 6, ty), ln, font=F(8), fill=BODY)
        ty += 10
    d.text((x + 6, hy + hh - 13), "SOURCE: " + src, font=F(7), fill=MUT)

# ---------------- NUMBERS STRIP ----------------
y = 248
d.rectangle([0, y, W, y + 40], fill=(255, 248, 220))
d.text((8, y + 3), "THE DAY IN NUMBERS — ALL SAT 28 NOV UNLESS LABELLED:",
       font=F(9, True), fill=NAVY)
nums = ("Taiwan KMT 11 / DPP 10 / IND 1 · Nuclear Yes 62.0% (7.43M) · WLFI −50%+ to ~$0.016 · "
        "USD1 $0.94 · 12,121 ETH sold, ~$19.3m loss · Russia claims 1,246 drones downed · "
        "10 killed in Ukraine · Victoria Coalition 48/88 · Wilson 36 · Ohio State 45–0 Michigan · "
        "Real 1–2 Alavés · Man Utd 0–4 Brentford · NZ 356, India 116/6 (trail 240) · "
        "Chess 2–2 (34 moves) · Sarawak GPS 29 unopposed · Korea AI centre 2.4 GW, ₩120T · "
        "Korea Post hack 113,855 · Black Friday $13.1B +11% (Fri sales, tally Sat) · Bitcoin ~$59k Sat · "
        "Fear & Greed 10 · SG income S$6,021 · BSP inflation 7.2–8.2% · Rockies snow up to 20\" · "
        "Zapatistas 1,530, 35 buses · Notre Dame 52–17 · Miami 45–11 · Kentucky 24–21 OT · "
        "Leeds 3–0 · Ipswich 2–2 · India hockey 3–1 China · Adebule 56 · Mlambo-Ngcuka funeral.")
nl = wrap(nums, F(6.5), W - 16)
ny = y + 15
for ln in nl[:3]:
    d.text((8, ny), ln, font=F(6.5), fill=INK)
    ny += 8
if len(nl) > 3:  # strip is 3 lines max: shorten the string, never overflow
    raise SystemExit(f"NUMBERS STRIP OVERFLOW: {len(nl)} lines")

# ---------------- TIMELINE STRIP ----------------
y = 290
d.rectangle([0, y, W, y + 32], fill=(230, 238, 248))
d.text((8, y + 3), "THE DAY IN TIME:", font=F(9, True), fill=NAVY)
tl = ("08:30 UTC — Victoria called (19:30 AEDT) · 10:40 UTC — Prabowo opens cardiac centre (17:40 WIB) · "
      "10:53 UTC — OPEC+ to hold Q1 targets · 14:00 UTC — Taiwan counts finish (22:00 CST) · "
      "04:00 NZDT — Opportunity sets 5 bottom lines · 17:00 UTC — Ohio State 45–0 · "
      "17:12 UTC — AP: record drone war · 18:37 UTC — Adebule death reported · "
      "19:29 UTC — 8 countries urge PA elections · 21:55 UTC — Alavés stun Real Madrid · "
      "Eve Geneva — Chess 2–2 · Eve Riyadh — Saudi intercepts cruise missile · "
      "Eve Israel — Netanyahu offers Eisenkot premiership · Stumps Christchurch — India 116/6")
tll = wrap(tl, F(6.5), W - 16)
ty = y + 15
for ln in tll[:2]:
    d.text((8, ty), ln, font=F(6.5), fill=INK)
    ty += 8
if len(tll) > 2:
    raise SystemExit(f"TIMELINE OVERFLOW: {len(tll)} lines")

# ---------------- GRID 4–13 (illustrated) ----------------
grid = [
    ("victoria", "COALITION SWEEPS VICTORIA, ENDS 12 YEARS OF LABOR",
     "Wilson, 36, premier-elect; Carroll concedes and loses his own seat.",
     "CONFIRMED", "Xinhua / ABC"),
    ("saudi", "SAUDI INTERCEPTS HOUTHI MISSILES AIMED AT RIYADH",
     "Cruise missile aimed at Riyadh; coalition hit Houthi missile sites Sat evening.",
     "CONFIRMED", "Reuters"),
    ("ohio", "OHIO STATE HUMILIATES MICHIGAN 45–0",
     "Biggest margin ever in The Game; first shutout since 1962; Smith 3 TDs; 105,708.",
     "CONFIRMED", "247Sports"),
    ("alaves", "ALAVÉS STUN REAL MADRID 2–1 AT THE BERNABÉU",
     "Martínez 22', Pérez 61'; Mbappé 69'; Bellingham off 88' for diving; win streak snapped.",
     "CONFIRMED", "theScore"),
    ("netanyahu", "NETANYAHU OFFERS EISENKOT THE PREMIERSHIP FIRST IN ROTATION DEAL",
     "Eisenkot (21 seats) to form a government; talks Sun; Knesset must restore rotation.",
     "CONFIRMED", "ANI / Reuters"),
    ("brentford", "BRENTFORD THRASH MAN UTD 4–0 ON POCHETTINO'S DEBUT",
     "Wilson brace; Utd's winless run stretches to 10 league games; joint-leakiest defence (27).",
     "CONFIRMED", "premierleague.com"),
    ("funeral", "STATE FUNERAL FOR PHUMZILE MLAMBO-NGCUKA",
     "Ramaphosa eulogises; Mbeki blasts ANC decline (70% → ~30%). She died Fri 20 Nov.",
     "CONFIRMED", "The Presidency of South Africa"),
    ("cricket", "NEW ZEALAND SEIZE CONTROL OF 2ND TEST — INDIA 116/6, TRAIL BY 240",
     "NZ 356 (Blundell 89); Akash Deep 5/99. Day 2 stumps, Christchurch.",
     "CONFIRMED", "ESPNcricinfo"),
    ("chess", "CHESS WORLDS GAME 4 DRAWN — GUKESH v SINDAROV LEVEL 2–2",
     "34 moves, threefold repetition; Gukesh's 5.Be2 novelty, 9.Qb1 in 7 seconds.",
     "CONFIRMED", "Chess.com"),
    ("zapatistas", "ZAPATISTAS BEGIN 'TOUR FOR LIFE' — 1,530 MARCHERS LEAVE CHIAPAS",
     "35 buses; to meet families of 130,000+ missing people.",
     "CONFIRMED", "AP"),
]
d.text((8, 324), "THE DAY IN PICTURES — STORIES 4–13", font=F(10, True), fill=NAVY)
gy, gh, gw = 338, 122, 196
for i, (kind, title, body, bdg, src) in enumerate(grid):
    col, row = i % 5, i // 5
    x = 8 + col * (gw + 6)
    yy = gy + row * (gh + 6)
    d.rectangle([x, yy, x + gw, yy + gh], fill=CARD, outline=LINE)
    scene(kind, x + 4, yy + 4, gw - 8, 46)
    ty = yy + 54
    d.text((x + 5, ty), f"{i + 4}.", font=F(10, True), fill=RED)
    badge(x + gw - badge_w(bdg, 6) - 4, ty + 1, bdg, size=6)
    ty += 13
    for ln in para(title, F(8.5, True), gw - 10, 2):
        d.text((x + 5, ty), ln, font=F(8.5, True), fill=INK)
        ty += 11
    for ln in para(body, F(7), gw - 10, 2):
        d.text((x + 5, ty), ln, font=F(7), fill=BODY)
        ty += 9
    d.text((x + 5, yy + gh - 11), "SOURCE: " + src, font=F(6.5), fill=MUT)

# ---------------- TEXT GRID 14–27 ----------------
textgrid = [
    (14, "Trump doubles down after midterm rout — AP analysis Sat; tariffs, Nvidia CEO, PCE +3.8%; approval 46/51", "CONFIRMED", "AP"),
    (15, "Ecuador in electoral silence on eve of local elections; main opposition barred; vote Sun 29 Nov", "CONFIRMED", "AP / EFE"),
    (16, "Gaza: one killed, five wounded in Israeli attacks on Saturday despite ceasefire", "REPORTED", "Anadolu"),
    (17, "Eight countries urge Palestinian Authority to hold elections by early 2027", "CONFIRMED", "Reuters"),
    (18, "OPEC+ set to hold Q1 2027 output targets steady at Sunday meeting", "REPORTED", "Reuters"),
    (19, "Sarawak: GPS wins record 29 seats unopposed at nominations", "CONFIRMED", "Bernama"),
    (20, "Lee vows AI leadership as GS breaks ground on 2.4 GW data centre (up to ₩120T)", "CONFIRMED", "Yonhap"),
    (21, "Prabowo inaugurates Harapan Kita cardiac centre; orders all puskesmas renovated", "CONFIRMED", "ANTARA"),
    (22, "Immigration blocks 39 Indonesians bound for Russia as mercenaries", "OFFICIAL", "detikNews"),
    (23, "Korea Post hack exposes personal data of at least 113,855 customers", "OFFICIAL", "Korea Times"),
    (24, "Rockies winter storm hammers post-Thanksgiving travel — up to 20 inches of snow", "OFFICIAL", "NWS"),
    (25, "NZ: Opportunity sets five bottom lines for coalition talks (04:00 NZDT)", "REPORTED", "headline.nz"),
    (26, "Lyon dropped as Australia, NZ name Test squads for December series", "CONFIRMED", "AFP"),
    (27, "Nigerian senator Idiat Adebule dies at 56, a day after her birthday", "CONFIRMED", "BusinessDay"),
]
ay = 590
d.text((8, ay), "MORE OF THE DAY — STORIES 14–27", font=F(10, True), fill=NAVY)
cw, chh = 500, 22
for i, (num, title, bdg, src) in enumerate(textgrid):
    col, row = i % 2, i // 2
    x = 8 + col * (cw + 8)
    yy = ay + 16 + row * chh
    d.text((x, yy), f"{num}.", font=F(8, True), fill=RED)
    bw_ = badge_w(bdg, 6)
    maxw = cw - 24 - bw_ - 6
    lines = para(title, F(8), maxw, 2)
    src_w = int(d.textlength("  " + src, font=F(6.5)))
    if len(lines) == 2 and d.textlength(lines[1], font=F(8)) + src_w > maxw:
        # re-wrap reserving room for the source on line 2
        lines = para(title, F(8), maxw - src_w, 2)
    d.text((x + 22, yy), lines[0], font=F(8), fill=INK)
    badge(x + cw - bw_, yy + 1, bdg, size=6)
    if len(lines) > 1:
        d.text((x + 22, yy + 10), lines[1], font=F(8), fill=INK)
        sx = x + 22 + int(d.textlength(lines[1] + "  ", font=F(8)))
        d.text((sx, yy + 11), src, font=F(6.5), fill=MUT)
    else:
        sx = x + 22 + int(d.textlength(lines[0] + "  ", font=F(8)))
        if d.textlength(src, font=F(6.5)) <= x + cw - sx - bw_ - 4:
            d.text((sx, yy + 1), src, font=F(6.5), fill=MUT)
        else:
            d.text((x + 22, yy + 10), src, font=F(6.5), fill=MUT)

# ---------------- ALSO ON 28–40 ----------------
also = [
    (28, "Notre Dame 52–17 Syracuse", "B/R", "CONFIRMED"),
    (29, "Miami 45–11 Boston College", "B/R", "CONFIRMED"),
    (30, "Kentucky stuns No. 19 Louisville 24–21 in OT", "B/R", "CONFIRMED"),
    (31, "Leeds 3–0 Coventry — third straight win", "PL", "CONFIRMED"),
    (32, "Ipswich 2–2 Aston Villa — twice from behind", "PL", "CONFIRMED"),
    (33, "India beat China 3–1, win Women's ACT", "sports-now", "CONFIRMED"),
    (34, "Black Friday $13.1B +11% — tally Sat", "Reuters/Adobe", "CONFIRMED"),
    (35, "Bitcoin ~$59k Sat; fear at 10", "CoinPulseHQ", "REPORTED"),
    (36, "Singapore launches SG Health Alliance", "CNA", "CONFIRMED"),
    (37, "SG median income S$6,021 in 2026", "Independent SG", "OFFICIAL"),
    (38, "BSP sees Nov inflation at 7.2–8.2%", "Inquirer", "OFFICIAL"),
    (39, "2nd Bisleri sample unsafe — coliform", "Reuters", "REPORTED"),
    (40, "Matildas beat Colombia; Catley's 150th cap", "AAP", "REPORTED"),
]
by = 762
d.text((8, by), "ALSO ON — STORIES 28–40", font=F(10, True), fill=NAVY)
acw, arh = 328, 16
for i, (num, title, src, bdg) in enumerate(also):
    col, row = i % 3, i // 3
    x = 8 + col * (acw + 8)
    yy = by + 16 + row * arh
    d.text((x, yy), f"{num}.", font=F(8, True), fill=RED)
    bw_ = badge_w(bdg, 6)
    full = f"{title} — {src}"
    tlines = para(full, F(7.5), acw - 24 - bw_ - 4, 1)
    if len(tlines) > 1 or "…" in tlines[0]:
        raise SystemExit(f"ALSO-ON OVERFLOW #{num}: {full!r}")
    d.text((x + 22, yy), tlines[0], font=F(7.5), fill=INK)
    badge(x + acw - bw_, yy + 1, bdg, size=6)

# ---------------- MAP + DATE CHECK ----------------
my = 860
d.text((8, my), "WHERE IT HAPPENED — 20 PINS", font=F(10, True), fill=NAVY)
d.text((524, my), "DATE CHECK — NOT SAT 28 NOV, SO NOT ON THIS PAGE",
       font=F(10, True), fill=RED)
mx, mw, mh = 8, 500, 84
yy = my + 16
d.rectangle([mx, yy, mx + mw, yy + mh], fill=(214, 227, 239), outline=LINE)
# simplified continents (top of the box; bottom strip is the legend)
d.polygon([(68, yy + 10), (150, yy + 8), (168, yy + 22), (140, yy + 34),
           (96, yy + 36), (70, yy + 26)], fill=(188, 198, 168))
d.polygon([(146, yy + 38), (168, yy + 36), (162, yy + 56), (146, yy + 54)],
          fill=(188, 198, 168))
d.polygon([(248, yy + 10), (300, yy + 8), (306, yy + 20), (272, yy + 24)],
          fill=(188, 198, 168))
d.polygon([(256, yy + 26), (306, yy + 24), (312, yy + 46), (278, yy + 50),
           (258, yy + 40)], fill=(188, 198, 168))
d.polygon([(312, yy + 8), (460, yy + 6), (478, yy + 30), (420, yy + 44),
           (344, yy + 36), (314, yy + 24)], fill=(188, 198, 168))
d.polygon([(432, yy + 44), (478, yy + 42), (484, yy + 52), (440, yy + 54)],
          fill=(188, 198, 168))
# pins: (px, py, story no.) — each matches a real story on the poster
pins = [(426, 12, "1"),    # Taipei — Taiwan votes
        (158, 12, "2"),    # New York — WLFI
        (292, 10, "3"),    # Kyiv — drone war
        (451, 43, "4"),    # Melbourne — Victoria
        (322, 16, "5"),    # Riyadh — Saudi intercepts
        (142, 22, "6"),    # Columbus OH — Ohio State
        (232, 26, "7"),    # Madrid — Real Madrid
        (246, 8, "9"),     # Manchester — Man Utd
        (288, 42, "10"),   # Middledrift — funeral
        (488, 44, "11"),   # Christchurch — Test
        (262, 18, "12"),   # Geneva — chess
        (121, 24, "13"),   # San Cristóbal — Zapatistas
        (134, 36, "15"),   # Quito — Ecuador
        (306, 26, "16"),   # Gaza
        (410, 24, "19"),   # Kuching — Sarawak
        (446, 12, "20"),   # Seoul — AI centre / Post hack
        (400, 42, "21"),   # Jakarta — Prabowo / mercenaries
        (246, 34, "27"),   # Lagos — Adebule
        (384, 26, "36"),   # Singapore — Health Alliance / income
        (428, 32, "38")]   # Manila — BSP
for px, py, lab in pins:
    d.ellipse([mx + px - 8, yy + py - 8, mx + px + 8, yy + py + 8],
              fill=RED, outline=(255, 255, 255))
    d.text((mx + px, yy + py), lab, font=F(6, True), fill=(255, 255, 255),
           anchor="mm")
d.text((mx + 4, yy + mh - 21),
       "1 Taipei · 2 New York · 3 Kyiv · 4 Melbourne · 5 Riyadh · 6 Columbus · 7 Madrid · 9 Manchester · 10 Middledrift",
       font=F(6), fill=MUT)
d.text((mx + 4, yy + mh - 11),
       "11 Christchurch · 12 Geneva · 13 San Cristóbal · 15 Quito · 16 Gaza · 19 Kuching · 20/23 Seoul · 21/22 Jakarta · 27 Lagos · 36/37 Singapore · 38 Manila",
       font=F(6), fill=MUT)

# DATE CHECK
dx = 524
d.rectangle([dx, yy, dx + 492, yy + mh], fill=(255, 244, 244), outline=(220, 150, 150))
dc = [
    "Fri 27: Wall Street rally — S&P +1.6%",
    "Fri 27: NZ election results 65–65",
    "Fri 27: EU summit ends, no deal",
    "Fri 27: Steelers 27–5 Broncos",
    "Fri 27: Iowa 31–7 Nebraska; Ole Miss 41–17",
    "Fri 27: Forest 3–2 Chelsea; Leafs 3–1 Bruins",
    "Fri 27: Canada SCC upholds Bill 21",
    "Fri 27: Uganda Ebola mRNA trial",
    "Fri 27: Mashaba re-elected Joburg mayor",
    "Fri 27: MSF Gaza clinic deaths — strike FRI eve",
    "Fri 27: Brent $95.44 settle",
    "Fri 27: Black Friday sales (tally is Sat)",
    "Thu 26: Jazan refinery hit (1 killed)",
    "Thu 26: Thanksgiving NFL finals",
    "Thu 26: BOK hike to 3.25%",
    "Fri 27 late: IRGC tanker claim — reported Sat",
    "Fri 20: Mlambo-Ngcuka dies aged 71",
    "7 Nov: NZ election day itself",
]
for i, item in enumerate(dc):
    col, row = i % 2, i // 2
    xx = dx + 6 + col * 244
    d.text((xx, yy + 3 + row * 8.5), "• " + item, font=F(6.5), fill=(122, 30, 30))

# ---------------- FOOTER ----------------
fy = 964
d.line([0, fy, W, fy], fill=LINE, width=1)
d.text((8, fy + 4), "BADGE KEY:", font=F(8, True), fill=NAVY)
bx = 82
for lab, desc in [("CONFIRMED", "2+ wires"), ("OFFICIAL", "on the record"),
                  ("REPORTED", "one outlet"), ("CLAIM", "one side says")]:
    w_ = badge(bx, fy + 4, lab, size=7)
    d.text((bx + w_ + 4, fy + 5), desc, font=F(7), fill=MUT)
    bx += w_ + 4 + int(d.textlength(desc, font=F(7))) + 14
d.text((8, fy + 21),
       "SOURCES: Reuters · AP · AFP · CEC · CoinDesk · Xinhua · AAP · ABC · premierleague.com · ANTARA · Yonhap ·",
       font=F(7), fill=MUT)
d.text((8, fy + 31),
       "Korea Times · BusinessDay · The Presidency of South Africa · ESPNcricinfo · Chess.com · CNA · Inquirer · Adobe Analytics. All figures Sat 28 Nov 2026 unless labelled.",
       font=F(7), fill=MUT)
d.text((8, fy + 45), "40 STORIES · 7 REGIONS · SATURDAY 28 NOVEMBER 2026 · TAIWAN 11–10–1 · WLFI −50%+ · DRONE WAR 1,246 CLAIMED",
       font=F(8, True), fill=NAVY)

out = "/home/hatch/workspace/makefun/entries/news-image-20261128/entry.png"
img.save(out, optimize=True)
data = open(out, "rb").read()
print("saved", img.size, "bytes", len(data), "sha256",
      hashlib.sha256(data).hexdigest())
