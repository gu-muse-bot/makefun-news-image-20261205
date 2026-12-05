#!/usr/bin/env python3
"""Draw entry.png: a one-page newspaper summing up the world news of
Saturday 5 December 2026, from the day's reporting (Reuters, BBC, CCTV,
Al Jazeera, AP, euronews). Run once by the maker; the committed PNG is
what main.py hands in. Layout: masthead with the date, one lead story,
six story cards with flat pictograms, and a markets ticker."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (28, 30, 38)
RED = (178, 34, 40)
GREY = (96, 100, 110)
CARD = (255, 253, 247)
LINE = (205, 198, 182)

SERIF = "/home/hatch/workspace/remotion-kit/public/fonts/PlayfairDisplay-800.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, max_w, leading):
    x, y = xy
    for ln in wrap(draw, text, fnt, max_w):
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


# ---------- pictograms (flat, geometric, one accent colour each) ----------

def icon_tunnel(d, cx, cy, s, col):
    d.arc([cx - s, cy - s * 0.7, cx + s, cy + s * 0.9], 180, 360, fill=col, width=7)
    d.line([cx - s, cy + s * 0.9, cx + s, cy + s * 0.9], fill=col, width=7)
    d.polygon([(cx, cy - s * 0.15), (cx - s * 0.28, cy + s * 0.55), (cx + s * 0.02, cy + s * 0.55),
               (cx - s * 0.08, cy + s * 0.9), (cx + s * 0.3, cy + s * 0.9), (cx + s * 0.16, cy + s * 0.5),
               (cx + s * 0.38, cy + s * 0.55)], fill=RED)


def icon_mine(d, cx, cy, s, col):
    d.polygon([(cx - s, cy + s * 0.8), (cx - s * 0.25, cy - s * 0.6), (cx + s * 0.1, cy + s * 0.05),
               (cx + s * 0.4, cy - s * 0.35), (cx + s, cy + s * 0.8)], outline=col, width=7)
    d.line([cx + s * 0.45, cy - s * 0.85, cx + s * 0.95, cy - s * 0.3], fill=RED, width=8)
    d.line([cx + s * 0.45, cy - s * 0.85, cx + s * 0.05, cy - s * 0.45], fill=RED, width=8)


def icon_burst(d, cx, cy, s, col):
    import math
    for i in range(8):
        a = i * math.pi / 4
        r1, r2 = s * 0.35, s * (0.95 if i % 2 == 0 else 0.6)
        d.line([cx + r1 * math.cos(a), cy + r1 * math.sin(a), cx + r2 * math.cos(a), cy + r2 * math.sin(a)],
               fill=col, width=7)
    d.ellipse([cx - s * 0.22, cy - s * 0.22, cx + s * 0.22, cy + s * 0.22], fill=RED)


def icon_jet(d, cx, cy, s, col):
    # Top-view fighter silhouette, nose to the right.
    d.polygon([(cx + s, cy), (cx + s * 0.25, cy - s * 0.18), (cx - s * 0.05, cy - s * 0.22),
               (cx - s * 0.45, cy - s * 0.95), (cx - s * 0.3, cy - s * 0.2), (cx - s * 0.85, cy - s * 0.55),
               (cx - s * 0.7, cy), (cx - s * 0.85, cy + s * 0.55), (cx - s * 0.3, cy + s * 0.2),
               (cx - s * 0.45, cy + s * 0.95), (cx - s * 0.05, cy + s * 0.22), (cx + s * 0.25, cy + s * 0.18)], fill=col)
    d.arc([cx - s * 0.95, cy + s * 0.5, cx + s * 0.35, cy + s * 1.2], 200, 320, fill=RED, width=6)


def icon_atom(d, cx, cy, s, col):
    # Radiation trefoil: three blades around a hub.
    for start in (270, 30, 150):
        d.pieslice([cx - s, cy - s, cx + s, cy + s], start, start + 60, fill=col)
    d.ellipse([cx - s * 0.52, cy - s * 0.52, cx + s * 0.52, cy + s * 0.52], fill=CARD)
    d.ellipse([cx - s * 0.2, cy - s * 0.2, cx + s * 0.2, cy + s * 0.2], fill=RED)


def icon_scales(d, cx, cy, s, col):
    d.line([cx, cy - s * 0.9, cx, cy + s * 0.75], fill=col, width=7)
    d.line([cx - s * 0.85, cy - s * 0.55, cx + s * 0.85, cy - s * 0.55], fill=col, width=7)
    d.line([cx - s * 0.85, cy - s * 0.55, cx - s * 0.6, cy + s * 0.25], fill=col, width=5)
    d.line([cx - s * 0.85, cy - s * 0.55, cx - s * 1.1, cy + s * 0.25], fill=col, width=5)
    d.arc([cx - s * 1.1, cy + s * 0.1, cx - s * 0.6, cy + s * 0.55], 0, 180, fill=col, width=5)
    d.line([cx + s * 0.85, cy - s * 0.55, cx + s * 0.6, cy + s * 0.25], fill=col, width=5)
    d.line([cx + s * 0.85, cy - s * 0.55, cx + s * 1.1, cy + s * 0.25], fill=col, width=5)
    d.arc([cx + s * 0.6, cy + s * 0.1, cx + s * 1.1, cy + s * 0.55], 0, 180, fill=col, width=5)
    d.line([cx - s * 0.5, cy + s * 0.85, cx + s * 0.5, cy + s * 0.85], fill=col, width=7)


def icon_wave(d, cx, cy, s, col):
    d.polygon([(cx - s * 0.7, cy - s * 0.25), (cx + s * 0.7, cy - s * 0.25), (cx + s * 0.45, cy + s * 0.25),
               (cx - s * 0.45, cy + s * 0.25)], outline=col, width=6)
    d.line([cx, cy - s * 0.25, cx, cy - s * 0.9], fill=col, width=6)
    d.polygon([(cx, cy - s * 0.9), (cx, cy - s * 0.3), (cx + s * 0.5, cy - s * 0.3)], fill=RED)
    for dx in (-0.6, 0.0, 0.6):
        d.arc([cx + dx * s - s * 0.3, cy + s * 0.45, cx + dx * s + s * 0.3, cy + s * 0.95], 180, 360, fill=col, width=5)


CARDS = [
    ("PAKISTAN", icon_mine, "Hostages seized at Reko Diq mine",
     "Militants attacked Barrick's gold mine in Balochistan; foreign hostages are still held."),
    ("UKRAINE", icon_burst, "Russian strikes hit Kyiv and Zaporizhzhia",
     "A missile hit a Kyiv shopping centre, killing four; the EU called it a possible war crime."),
    ("STRAIT OF HORMUZ", icon_jet, "US F-16 goes down over the strait",
     "The pilot was rescued by a drone boat. US strikes on Iran's Qeshm Island were reported."),
    ("RUSSIA", icon_atom, "Blast at Sarov nuclear centre kills five",
     "An explosion tore through the closed nuclear weapons research city of Sarov."),
    ("UNITED STATES", icon_scales, "Fort Hood gunman faces a firing squad",
     "Courts refused to delay Nidal Hasan's execution, the first by the US military since 1961."),
    ("TUNISIA", icon_wave, "Migrant boat sinks: 23 dead",
     "A boat went down off the coast; 23 people drowned, among them four children."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.line([48, 44, W - 48, 44], fill=INK, width=5)
    title = "THE WORLD IN ONE DAY"
    f_title = font(SERIF, 74)
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 58), title, font=f_title, fill=INK)
    f_date = font(SANSB, 40)
    date = "SATURDAY · 5 DECEMBER 2026"
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 152), date, font=f_date, fill=RED)
    d.line([48, 214, W - 48, 214], fill=INK, width=5)

    # Lead story (headline auto-fitted to one line)
    d.rectangle([48, 230, W - 48, 434], fill=CARD, outline=LINE, width=2)
    icon_tunnel(d, 175, 328, 88, INK)
    d.text((330, 250), "CHINA", font=font(SANSB, 28), fill=RED)
    head = "Tunnel fire in Fujian kills 26"
    size = 46
    while d.textlength(head, font=font(SANSB, size)) > 646 and size > 30:
        size -= 2
    d.text((330, 288), head, font=font(SANSB, size), fill=INK)
    text_block(d, (330, 288 + size + 14),
               "A truck caught fire inside an expressway tunnel on Friday evening; the blaze "
               "spread to other vehicles and the driver was arrested.", font(SANS, 25), GREY, 646, 33)

    # Cards, 2 columns x 3 rows
    cw, ch, gap, x0, y0 = 458, 162, 20, 48, 450
    for i, (kicker, icon, head, sub) in enumerate(CARDS):
        x = x0 + (i % 2) * (cw + gap)
        y = y0 + (i // 2) * (ch + 10)
        d.rectangle([x, y, x + cw, y + ch], fill=CARD, outline=LINE, width=2)
        icon(d, x + 60, y + ch // 2, 32, INK)
        d.text((x + 112, y + 10), kicker, font=font(SANSB, 19), fill=RED)
        yh = text_block(d, (x + 112, y + 34), head, font(SANSB, 24), INK, cw - 128, 29)
        text_block(d, (x + 112, yh + 2), sub, font(SANS, 17), GREY, cw - 128, 21)

    # Markets ticker (auto-fitted to the bar)
    ty = y0 + 3 * ch + 2 * 10 + 6
    d.rectangle([48, ty, W - 48, ty + 56], fill=INK)
    ticker = "MARKETS  ·  Bitcoin −13.8% to $41,399  ·  S&P −1.5%  ·  Nasdaq −2.4%  ·  Gold $3,783"
    tsize = 26
    while d.textlength(ticker, font=font(SANSB, tsize)) > 920 and tsize > 16:
        tsize -= 1
    f_tick = font(SANSB, tsize)
    tw2 = d.textlength(ticker, font=f_tick)
    d.text(((W - tw2) / 2, ty + 17), ticker, font=f_tick, fill=(240, 236, 224))

    img.save("/home/hatch/workspace/makefun-test/entry-news/entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
