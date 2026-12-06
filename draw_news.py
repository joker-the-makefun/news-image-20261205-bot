#!/usr/bin/env python3
"""Render the 5 December 2026 world-news front page (1024x1024 PNG).

Deterministic Pillow drawing: fixed copy, fixed geometry, no network,
no clock, no randomness, so every run writes identical bytes.
Run:  python3 draw_news.py [out.png]
"""
import sys
from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
MARGIN = 30
CONTENT = PAGE - 2 * MARGIN

PALETTE = {
    "paper": (248, 244, 233),
    "card": (255, 255, 255),
    "ink": (27, 27, 27),
    "muted": (90, 86, 76),
    "red": (179, 38, 30),
    "blue": (31, 78, 121),
    "teal": (20, 101, 90),
    "gold": (201, 162, 39),
    "slate": (62, 92, 118),
    "crimson": (140, 29, 24),
    "edge": (200, 192, 172),
    "dark": (27, 27, 27),
}

FONT_FILES = {
    "serif_b": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "sans_b": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
}


def load_font(kind, size):
    return ImageFont.truetype(FONT_FILES[kind], size)


def wrap_text(canvas, text, fnt, width):
    """Split text into lines that fit width (greedy, by pixel length)."""
    out, current = [], ""
    for word in text.split(" "):
        candidate = (current + " " + word).strip()
        if not current or canvas.textlength(candidate, font=fnt) <= width:
            current = candidate
        else:
            out.append(current)
            current = word
    if current:
        out.append(current)
    return out


def draw_lines(canvas, origin, lines, fnt, colour, step):
    x, y = origin
    for line in lines:
        canvas.text((x, y), line, font=fnt, fill=colour)
        y += step
    return y


def section_label(canvas, x, y, text, colour):
    canvas.text((x, y), text, font=load_font("sans_b", 19), fill=colour)
    return y + 26


def card(canvas, x, y, w, h, accent):
    canvas.rectangle([x, y, x + w - 1, y + h - 1],
                     fill=PALETTE["card"], outline=PALETTE["edge"], width=1)
    canvas.rectangle([x, y, x + 5, y + h - 1], fill=accent)


# ------------------------------------------------------------------ artwork

def art_tunnel(c, x, y, s):
    """Tunnel portal in a hillside, flame and smoke above it."""
    c.polygon([(x, y + s), (x + s * 0.5, y + s * 0.02),
               (x + s, y + s)], fill=(118, 112, 98))
    c.pieslice([x + s * 0.2, y + s * 0.34, x + s * 0.8, y + s],
               180, 360, fill=(38, 38, 44))
    c.rectangle([x + s * 0.2, y + s * 0.66, x + s * 0.8, y + s],
                fill=(38, 38, 44))
    c.line([x + s * 0.36, y + s, x + s * 0.28, y + s * 1.0],
           fill=(255, 255, 255), width=3)
    c.line([x + s * 0.64, y + s, x + s * 0.72, y + s * 1.0],
           fill=(255, 255, 255), width=3)
    c.polygon([(x + s * 0.42, y + s * 0.4), (x + s * 0.58, y + s * 0.14),
               (x + s * 0.64, y + s * 0.36), (x + s * 0.5, y + s * 0.3)],
              fill=(232, 119, 34))
    c.polygon([(x + s * 0.46, y + s * 0.4), (x + s * 0.55, y + s * 0.28),
               (x + s * 0.55, y + s * 0.4)], fill=(255, 200, 40))
    for fx, fy, fr in [(0.28, 0.12, 0.07), (0.46, 0.05, 0.09),
                       (0.64, 0.11, 0.08)]:
        c.ellipse([x + s * (fx - fr), y + s * (fy - fr),
                   x + s * (fx + fr), y + s * (fy + fr)],
                  fill=(150, 146, 136))


def art_jet(c, x, y, s):
    """Jet in profile above stylised waves, with a contrail."""
    for wy in (0.8, 0.9):
        for k in range(3):
            wx = x + s * (0.04 + k * 0.33)
            c.arc([wx, y + s * wy, wx + s * 0.27, y + s * (wy + 0.13)],
                  180, 360, fill=PALETTE["blue"], width=4)
    # contrail trailing behind the jet
    c.line([x + s * 0.02, y + s * 0.46, x + s * 0.3, y + s * 0.42],
           fill=(170, 175, 185), width=3)
    c.line([x + s * 0.06, y + s * 0.52, x + s * 0.3, y + s * 0.5],
           fill=(200, 205, 212), width=2)
    c.polygon([(x + s * 0.94, y + s * 0.4), (x + s * 0.52, y + s * 0.32),
               (x + s * 0.06, y + s * 0.44), (x + s * 0.52, y + s * 0.5)],
              fill=PALETTE["slate"])
    c.polygon([(x + s * 0.5, y + s * 0.38), (x + s * 0.32, y + s * 0.12),
               (x + s * 0.22, y + s * 0.14), (x + s * 0.4, y + s * 0.46)],
              fill=(38, 58, 78))
    c.polygon([(x + s * 0.18, y + s * 0.44), (x + s * 0.06, y + s * 0.22),
               (x + s * 0.02, y + s * 0.26), (x + s * 0.12, y + s * 0.46)],
              fill=(38, 58, 78))
    c.polygon([(x + s * 0.16, y + s * 0.44), (x + s * 0.12, y + s * 0.24),
               (x + s * 0.22, y + s * 0.28), (x + s * 0.26, y + s * 0.44)],
              fill=(38, 58, 78))
    c.ellipse([x + s * 0.62, y + s * 0.35, x + s * 0.74, y + s * 0.43],
              fill=(180, 220, 240))


def art_mine(c, x, y, s):
    """Copper-gold mine: mountain, dark adit, crossed picks."""
    c.polygon([(x, y + s * 0.96), (x + s * 0.5, y + s * 0.06),
               (x + s, y + s * 0.96)], fill=(110, 88, 66))
    c.polygon([(x + s * 0.38, y + s * 0.28), (x + s * 0.5, y + s * 0.06),
               (x + s * 0.62, y + s * 0.28)], fill=(240, 240, 235))
    c.pieslice([x + s * 0.38, y + s * 0.58, x + s * 0.62, y + s * 0.96],
               180, 360, fill=(20, 16, 12))
    c.rectangle([x + s * 0.38, y + s * 0.77, x + s * 0.62, y + s * 0.96],
                fill=(20, 16, 12))
    c.line([x + s * 0.08, y + s * 0.56, x + s * 0.42, y + s * 0.92],
           fill=PALETTE["gold"], width=5)
    c.line([x + s * 0.92, y + s * 0.56, x + s * 0.58, y + s * 0.92],
           fill=PALETTE["gold"], width=5)
    c.arc([x + s * 0.0, y + s * 0.44, x + s * 0.18, y + s * 0.62],
          90, 270, fill=PALETTE["gold"], width=5)
    c.arc([x + s * 0.82, y + s * 0.44, x + s * 1.0, y + s * 0.62],
          270, 90, fill=PALETTE["gold"], width=5)


def art_atom(c, x, y, s):
    """Nucleus circled by three electron orbits."""
    cx, cy = x + s * 0.5, y + s * 0.5
    c.ellipse([x + s * 0.05, y + s * 0.38, x + s * 0.95, y + s * 0.62],
              outline=PALETTE["slate"], width=4)
    c.ellipse([x + s * 0.38, y + s * 0.05, x + s * 0.62, y + s * 0.95],
              outline=PALETTE["slate"], width=4)
    c.ellipse([x + s * 0.15, y + s * 0.15, x + s * 0.85, y + s * 0.85],
              outline=(140, 160, 180), width=3)
    for ex, ey in [(0.92, 0.5), (0.5, 0.08), (0.2, 0.8)]:
        c.ellipse([x + s * ex - 6, y + s * ey - 6,
                   x + s * ex + 6, y + s * ey + 6],
                  fill=PALETTE["red"])
    c.ellipse([cx - 13, cy - 13, cx + 13, cy + 13],
              fill=PALETTE["crimson"])


def art_kyiv(c, x, y, s):
    """Mourning candle beside a flag flown at half-mast."""
    pole = x + s * 0.64
    c.rectangle([pole, y + s * 0.04, pole + 4, y + s * 0.96],
                fill=PALETTE["ink"])
    c.rectangle([pole + 4, y + s * 0.3, pole + s * 0.38, y + s * 0.52],
                fill=(0, 87, 183))
    c.rectangle([pole + 4, y + s * 0.52, pole + s * 0.38, y + s * 0.74],
                fill=(255, 215, 0))
    cx = x + s * 0.08
    c.polygon([(cx + s * 0.1, y + s * 0.02), (cx + s * 0.22, y + s * 0.16),
               (cx + s * 0.1, y + s * 0.3), (cx - s * 0.02, y + s * 0.16)],
              fill=(255, 170, 0))
    c.rectangle([cx, y + s * 0.34, cx + s * 0.2, y + s * 0.92],
                fill=(240, 235, 220), outline=PALETTE["ink"], width=2)
    c.rectangle([cx - s * 0.06, y + s * 0.92, cx + s * 0.26, y + s * 0.97],
                fill=PALETTE["ink"])


# ------------------------------------------------------------------ stories

LEAD = {
    "label": "CHINA  ·  DISASTER",
    "colour": PALETTE["red"],
    "headline": "Tunnel fire kills 26 in Fujian",
    "body": ("A truck catches fire in a highway tunnel in Fujian province; "
             "26 people are killed in one of China's worst tunnel disasters."),
    "art": art_tunnel,
    "figure": "26",
    "figure_note": "KILLED",
}

STORIES = [
    {
        "label": "USA  ·  DEFENCE",
        "colour": PALETTE["blue"],
        "headline": "F-16 down in the Strait of Hormuz",
        "body": ("A US fighter crashes near the strait; its pilot is rescued "
                 "as US-Iran tensions run high."),
        "art": art_jet,
    },
    {
        "label": "PAKISTAN  ·  SECURITY",
        "colour": PALETTE["crimson"],
        "headline": "Gunmen storm Reko Diq mine",
        "body": ("Five killed and hostages seized at a copper-gold mine in "
                 "Balochistan, two of them Australian."),
        "art": art_mine,
    },
    {
        "label": "RUSSIA  ·  NUCLEAR",
        "colour": PALETTE["teal"],
        "headline": "Blast kills five at nuclear centre",
        "body": ("An explosion at the Sarov weapons research centre kills "
                 "five; cause under investigation."),
        "art": art_atom,
    },
    {
        "label": "UKRAINE  ·  WAR",
        "colour": PALETTE["slate"],
        "headline": "Missile hits Kyiv shopping mall",
        "body": ("A Russian strike on the Oasis mall kills four and wounds "
                 "12 in the capital."),
        "art": art_kyiv,
    },
]

TICKER = [
    ("SPACE", "China's Tianwen-2 samples asteroid Kamo'oalewa"),
    ("HEALTH", "HIV drug lenacapavir reaches Zambia at about $40 a year"),
    ("MARKETS", "Stocks slide worldwide: Nasdaq -2.4%, Nikkei -2.7%, "
                "S&P 500 -1.5%"),
]


def build_page():
    img = Image.new("RGB", (PAGE, PAGE), PALETTE["paper"])
    c = ImageDraw.Draw(img)
    ink = PALETTE["ink"]

    # ---------------------------------------------------------- masthead
    top = 26
    c.text((PAGE // 2, top), "THE WORLD IN ONE PICTURE",
           font=load_font("sans_b", 25), fill=PALETTE["red"], anchor="ma")
    top += 34
    c.text((PAGE // 2, top), "SATURDAY, 5 DECEMBER 2026",
           font=load_font("serif_b", 56), fill=ink, anchor="ma")
    top += 72
    c.text((PAGE // 2, top),
           "The day's world news — as reported on 5 December 2026",
           font=load_font("sans", 22), fill=PALETTE["muted"], anchor="ma")
    top += 36
    c.line([MARGIN, top, PAGE - MARGIN, top], fill=ink, width=3)
    c.line([MARGIN, top + 6, PAGE - MARGIN, top + 6], fill=ink, width=1)

    # ---------------------------------------------------------- lead story
    lead_y = 186
    lead_h = 272
    card(c, MARGIN, lead_y, CONTENT, lead_h, LEAD["colour"])
    tx = MARGIN + 26
    ty = lead_y + 16
    ty = section_label(c, tx, ty, LEAD["label"], LEAD["colour"])
    head_f = load_font("sans_b", 42)
    for line in wrap_text(c, LEAD["headline"], head_f, 590):
        c.text((tx, ty), line, font=head_f, fill=ink)
        ty += 50
    body_f = load_font("sans", 23)
    ty += 4
    draw_lines(c, (tx, ty), wrap_text(c, LEAD["body"], body_f, 590),
               body_f, ink, 30)
    art_x = MARGIN + CONTENT - 330
    LEAD["art"](c, art_x, lead_y + 20, 170)
    c.text((art_x + 10, lead_y + 198), LEAD["figure"],
           font=load_font("sans_b", 44), fill=PALETTE["red"])
    c.text((art_x + 14, lead_y + 250), LEAD["figure_note"],
           font=load_font("sans_b", 16), fill=PALETTE["muted"])

    # ---------------------------------------------------------- story grid
    cell_w = (CONTENT - 20) // 2
    cell_h = 214
    grid_y = lead_y + lead_h + 14
    for i, story in enumerate(STORIES):
        col, row = i % 2, i // 2
        sx = MARGIN + col * (cell_w + 20)
        sy = grid_y + row * (cell_h + 14)
        card(c, sx, sy, cell_w, cell_h, story["colour"])
        tx2 = sx + 24
        ty2 = section_label(c, tx2, sy + 14, story["label"],
                            story["colour"])
        h_f = load_font("sans_b", 27)
        for line in wrap_text(c, story["headline"], h_f,
                              cell_w - 190)[:3]:
            c.text((tx2, ty2), line, font=h_f, fill=ink)
            ty2 += 33
        b_f = load_font("sans", 19)
        draw_lines(c, (tx2, ty2 + 2),
                   wrap_text(c, story["body"], b_f, cell_w - 190)[:3],
                   b_f, ink, 24)
        story["art"](c, sx + cell_w - 150, sy + cell_h - 122, 116)

    # ---------------------------------------------------------- ticker strip
    tick_y = grid_y + 2 * cell_h + 14
    tick_h = 72
    c.rectangle([MARGIN, tick_y, MARGIN + CONTENT - 1, tick_y + tick_h - 1],
                fill=PALETTE["dark"])
    col_w = CONTENT // 3
    tag_f = load_font("sans_b", 16)
    txt_f = load_font("sans", 16)
    for i, (tag, txt) in enumerate(TICKER):
        cx = MARGIN + i * col_w + 16
        if i:
            c.line([MARGIN + i * col_w, tick_y + 10,
                    MARGIN + i * col_w, tick_y + tick_h - 10],
                   fill=(90, 90, 90), width=1)
        ly = tick_y + 10
        c.text((cx, ly), tag, font=tag_f, fill=PALETTE["gold"])
        draw_lines(c, (cx, ly + 21),
                   wrap_text(c, txt, txt_f, col_w - 32)[:2],
                   txt_f, (240, 240, 240), 19)

    c.text((PAGE // 2, tick_y + tick_h + 8),
           "All stories as reported on Saturday 5 December 2026",
           font=load_font("sans", 15), fill=PALETTE["muted"], anchor="ma")
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    build_page().save(out, format="PNG", compress_level=6)
    print(out)


if __name__ == "__main__":
    main()
