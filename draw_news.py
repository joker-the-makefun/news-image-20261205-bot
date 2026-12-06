#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news image (1024x1024 PNG).

Pure PIL, no network, no clock, no randomness: the same input always
produces the same bytes. Run:  python3 draw_news.py [out.png]
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
CARD = (255, 255, 255)
INK = (27, 27, 27)
MUTED = (90, 86, 76)
RED = (179, 38, 30)
BLUE = (31, 78, 121)
TEAL = (20, 101, 90)
GOLD = (201, 162, 39)
SLATE = (62, 92, 118)
PURPLE = (107, 79, 161)
CRIMSON = (140, 29, 24)
RULE = (180, 172, 156)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, lines, fnt, fill, leading):
    x, y = xy
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, label, color):
    f = font(SANS_B, 19)
    draw.text((x, y), label, font=f, fill=color)
    return y + 26


def panel(draw, x, y, w, h, accent):
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=CARD,
                   outline=(200, 192, 172), width=1)
    draw.rectangle([x, y, x + 5, y + h - 1], fill=accent)


# ---------------------------------------------------------------- icons

def icon_tunnel(d, x, y, s):
    """Highway tunnel mouth with flame and smoke, scaled to box s x s."""
    # mountain around the portal
    d.polygon([(x, y + s * 0.95), (x + s * 0.50, y + s * 0.05),
               (x + s, y + s * 0.95)], fill=(120, 116, 104))
    # portal arch
    d.pieslice([x + s * 0.22, y + s * 0.30, x + s * 0.78, y + s * 0.95],
               180, 360, fill=(40, 40, 46))
    d.rectangle([x + s * 0.22, y + s * 0.62, x + s * 0.78, y + s * 0.95],
                fill=(40, 40, 46))
    # road lines out of the tunnel
    d.line([x + s * 0.38, y + s * 0.95, x + s * 0.30, y + s],
           fill=(255, 255, 255), width=3)
    d.line([x + s * 0.62, y + s * 0.95, x + s * 0.70, y + s],
           fill=(255, 255, 255), width=3)
    # flame rising from the portal
    d.polygon([(x + s * 0.44, y + s * 0.42), (x + s * 0.56, y + s * 0.22),
               (x + s * 0.62, y + s * 0.40), (x + s * 0.56, y + s * 0.42),
               (x + s * 0.50, y + s * 0.30)], fill=(232, 119, 34))
    d.polygon([(x + s * 0.46, y + s * 0.42), (x + s * 0.54, y + s * 0.32),
               (x + s * 0.54, y + s * 0.42)], fill=(255, 200, 40))
    # smoke
    for cx, cy, r in [(0.30, 0.12, 0.07), (0.44, 0.06, 0.09),
                      (0.62, 0.10, 0.08)]:
        d.ellipse([x + s * (cx - r), y + s * (cy - r),
                   x + s * (cx + r), y + s * (cy + r)], fill=(150, 146, 136))


def icon_jet(d, x, y, s):
    """Fighter jet over sea waves, scaled to box s x s."""
    # waves
    for wy in [0.78, 0.88]:
        for k in range(3):
            wx = x + s * (0.05 + k * 0.32)
            d.arc([wx, y + s * wy, wx + s * 0.28, y + s * (wy + 0.14)],
                  180, 360, fill=BLUE, width=4)
    # fuselage
    d.polygon([(x + s * 0.92, y + s * 0.42), (x + s * 0.55, y + s * 0.34),
               (x + s * 0.08, y + s * 0.44), (x + s * 0.55, y + s * 0.50)],
              fill=SLATE)
    # main wing
    d.polygon([(x + s * 0.48, y + s * 0.40), (x + s * 0.30, y + s * 0.14),
               (x + s * 0.20, y + s * 0.16), (x + s * 0.38, y + s * 0.46)],
              fill=(40, 60, 80))
    # tail wing
    d.polygon([(x + s * 0.16, y + s * 0.44), (x + s * 0.05, y + s * 0.24),
               (x + s * 0.02, y + s * 0.26), (x + s * 0.10, y + s * 0.46)],
              fill=(40, 60, 80))
    # tail fin
    d.polygon([(x + s * 0.14, y + s * 0.44), (x + s * 0.10, y + s * 0.26),
               (x + s * 0.20, y + s * 0.28), (x + s * 0.24, y + s * 0.44)],
              fill=(40, 60, 80))
    # canopy
    d.ellipse([x + s * 0.62, y + s * 0.36, x + s * 0.74, y + s * 0.44],
              fill=(180, 220, 240))


def icon_mine(d, x, y, s):
    """Mountain with a mine entrance and crossed pickaxes, scaled s x s."""
    # mountain
    d.polygon([(x, y + s * 0.95), (x + s * 0.50, y + s * 0.08),
               (x + s, y + s * 0.95)], fill=(110, 88, 66))
    d.polygon([(x + s * 0.38, y + s * 0.30), (x + s * 0.50, y + s * 0.08),
               (x + s * 0.62, y + s * 0.30)], fill=(240, 240, 235))
    # mine entrance
    d.pieslice([x + s * 0.38, y + s * 0.58, x + s * 0.62, y + s * 0.95],
               180, 360, fill=(20, 16, 12))
    d.rectangle([x + s * 0.38, y + s * 0.76, x + s * 0.62, y + s * 0.95],
                fill=(20, 16, 12))
    # crossed pickaxes
    d.line([x + s * 0.10, y + s * 0.55, x + s * 0.42, y + s * 0.90],
           fill=GOLD, width=5)
    d.line([x + s * 0.90, y + s * 0.55, x + s * 0.58, y + s * 0.90],
           fill=GOLD, width=5)
    d.arc([x + s * 0.02, y + s * 0.44, x + s * 0.20, y + s * 0.62],
          90, 270, fill=GOLD, width=5)
    d.arc([x + s * 0.80, y + s * 0.44, x + s * 0.98, y + s * 0.62],
          270, 90, fill=GOLD, width=5)


def icon_atom(d, x, y, s):
    """Atom: nucleus with three orbits, scaled to box s x s."""
    cx, cy = x + s * 0.50, y + s * 0.50
    # orbits
    d.ellipse([x + s * 0.06, y + s * 0.38, x + s * 0.94, y + s * 0.62],
              outline=SLATE, width=4)
    d.ellipse([x + s * 0.38, y + s * 0.06, x + s * 0.62, y + s * 0.94],
              outline=SLATE, width=4)
    d.ellipse([x + s * 0.16, y + s * 0.16, x + s * 0.84, y + s * 0.84],
              outline=(140, 160, 180), width=3)
    # electrons
    for ex, ey in [(0.90, 0.50), (0.50, 0.10), (0.22, 0.78)]:
        d.ellipse([x + s * ex - 6, y + s * ey - 6,
                   x + s * ex + 6, y + s * ey + 6], fill=RED)
    # nucleus
    d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=CRIMSON)


def icon_ukraine(d, x, y, s):
    """Candle flame + flag at half-mast (blue over yellow)."""
    # flag pole, flag lowered to half
    px = x + s * 0.62
    d.rectangle([px, y + s * 0.05, px + 4, y + s * 0.95], fill=INK)
    d.polygon([(px + 4, y + s * 0.30), (px + s * 0.38, y + s * 0.30),
               (px + s * 0.38, y + s * 0.52), (px + 4, y + s * 0.52)],
              fill=(0, 87, 183))
    d.polygon([(px + 4, y + s * 0.52), (px + s * 0.38, y + s * 0.52),
               (px + s * 0.38, y + s * 0.74), (px + 4, y + s * 0.74)],
              fill=(255, 215, 0))
    # candle
    cx = x + s * 0.10
    d.polygon([(cx + s * 0.10, y + s * 0.02), (cx + s * 0.22, y + s * 0.16),
               (cx + s * 0.10, y + s * 0.30), (cx - s * 0.02, y + s * 0.16)],
              fill=(255, 170, 0))
    d.rectangle([cx, y + s * 0.34, cx + s * 0.20, y + s * 0.92],
                fill=(240, 235, 220), outline=INK, width=2)
    d.rectangle([cx - s * 0.06, y + s * 0.92, cx + s * 0.26, y + s * 0.97],
                fill=INK)


def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 30  # side margin
    CW = W - 2 * MX  # 964

    # ---------------------------------------------------------- masthead
    y = 26
    d.text((W // 2, y), "THE WORLD IN ONE PICTURE",
           font=font(SANS_B, 25), fill=RED, anchor="ma")
    y += 34
    d.text((W // 2, y), "SATURDAY, 5 DECEMBER 2026",
           font=font(SERIF_B, 56), fill=INK, anchor="ma")
    y += 72
    d.text((W // 2, y), "The day's world news — as reported on 5 December 2026",
           font=font(SANS, 22), fill=MUTED, anchor="ma")
    y += 36
    d.line([MX, y, W - MX, y], fill=INK, width=3)
    d.line([MX, y + 6, W - MX, y + 6], fill=INK, width=1)

    # ---------------------------------------------------------- lead: Fujian
    y = 186
    LH = 272
    panel(d, MX, y, CW, LH, RED)
    tx = MX + 26
    ty = y + 16
    ty = kicker(d, tx, ty, "CHINA  ·  DISASTER", RED)
    hf = font(SANS_B, 42)
    for ln in wrap(d, "Tunnel fire kills 26 in Fujian", hf, 590):
        d.text((tx, ty), ln, font=hf, fill=INK)
        ty += 50
    bf = font(SANS, 23)
    body = ("A truck catches fire in a highway tunnel in Fujian province; "
            "26 people are killed in one of China's worst tunnel disasters.")
    ty += 4
    text_block(d, (tx, ty), wrap(d, body, bf, 590), bf, INK, 30)
    # illustration + death toll
    ix = MX + CW - 330
    icon_tunnel(d, ix, y + 20, 170)
    d.text((ix + 10, y + 198), "26",
           font=font(SANS_B, 44), fill=RED)
    d.text((ix + 14, y + 198 + 52), "KILLED",
           font=font(SANS_B, 16), fill=MUTED)

    # ---------------------------------------------------------- rows of two
    def story(x, yy, w, h, accent, kick, head, body, icon):
        panel(d, x, yy, w, h, accent)
        tx2 = x + 24
        ty2 = yy + 14
        ty2 = kicker(d, tx2, ty2, kick, accent)
        hf2 = font(SANS_B, 27)
        for ln in wrap(d, head, hf2, w - 190)[:3]:
            d.text((tx2, ty2), ln, font=hf2, fill=INK)
            ty2 += 33
        bf2 = font(SANS, 19)
        ty2 += 2
        text_block(d, (tx2, ty2), wrap(d, body, bf2, w - 190)[:3], bf2,
                   INK, 24)
        icon(d, x + w - 150, yy + h - 122, 116)

    PW = (CW - 20) // 2  # 472
    PH = 214
    y2 = y + LH + 14
    story(MX, y2, PW, PH, BLUE, "USA  ·  DEFENCE",
          "F-16 down in the Strait of Hormuz",
          "A US fighter crashes near the strait; its pilot is rescued "
          "as US-Iran tensions run high.",
          icon_jet)
    story(MX + PW + 20, y2, PW, PH, CRIMSON, "PAKISTAN  ·  SECURITY",
          "Gunmen storm Reko Diq mine",
          "Five killed and hostages seized at a copper-gold mine in "
          "Balochistan, two of them Australian.",
          icon_mine)
    y3 = y2 + PH + 14
    story(MX, y3, PW, PH, TEAL, "RUSSIA  ·  NUCLEAR",
          "Blast kills five at nuclear centre",
          "An explosion at the Sarov weapons research centre kills "
          "five; cause under investigation.",
          icon_atom)
    story(MX + PW + 20, y3, PW, PH, SLATE, "UKRAINE  ·  WAR",
          "Missile hits Kyiv shopping mall",
          "A Russian strike on the Oasis mall kills four and wounds "
          "12 in the capital.",
          icon_ukraine)

    # ---------------------------------------------------------- ticker strip
    y4 = y3 + PH + 14
    TH = 72
    d.rectangle([MX, y4, MX + CW - 1, y4 + TH - 1], fill=(27, 27, 27))
    items = [
        ("SPACE", "China's Tianwen-2 samples asteroid Kamo'oalewa"),
        ("HEALTH", "HIV drug lenacapavir reaches Zambia at about "
                   "$40 a year"),
        ("MARKETS", "Stocks slide worldwide: Nasdaq -2.4%, Nikkei "
                    "-2.7%, S&P 500 -1.5%"),
    ]
    col_w = CW // 3
    tf = font(SANS, 16)
    tfb = font(SANS_B, 16)
    for i, (tag, txt) in enumerate(items):
        cx = MX + i * col_w + 16
        if i:
            d.line([MX + i * col_w, y4 + 10, MX + i * col_w, y4 + TH - 10],
                   fill=(90, 90, 90), width=1)
        lines = wrap(d, txt, tf, col_w - 32)
        ly = y4 + 10
        d.text((cx, ly), tag, font=tfb, fill=GOLD)
        ly += 21
        text_block(d, (cx, ly), lines[:2], tf, (240, 240, 240), 19)

    # footer
    d.text((W // 2, y4 + TH + 8),
           "All stories as reported on Saturday 5 December 2026",
           font=font(SANS, 15), fill=MUTED, anchor="ma")
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = draw()
    img.save(out, format="PNG", compress_level=6)
    print(out)


if __name__ == "__main__":
    main()
