#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

A one-page newspaper front page: masthead, one large lead story
(Cuba leaflet flight over Havana) and six supporting stories, all
events of Friday 4 December 2026 as first reported in the
Asia-Pacific morning cycle of Saturday 5 December 2026, plus the
day's observances. Deterministic: fixed layout, no timestamps,
no randomness.
"""

import math

from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024

PAPER = (247, 242, 231)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
NAVY_LIGHT = (38, 58, 96)
GOLD = (217, 164, 65)
RED = (179, 57, 46)
SKY = (174, 214, 232)
WHITE = (255, 255, 255)
CARD = (255, 255, 255)
MUTED = (90, 90, 90)
TEAL = (24, 110, 110)
GREEN = (46, 125, 60)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines = []
    cur = ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, xy, text, fnt, max_w, fill, spacing=4):
    x, y = xy
    for line in wrap_text(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def kicker(draw, x, y, text, color=RED):
    f = font(SANS_B, 17)
    draw.text((x, y), text.upper(), font=f, fill=color)
    return y + 24


def card(draw, x, y, w, h, accent):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10,
                           fill=CARD, outline=(200, 190, 170), width=2)
    draw.rounded_rectangle([x, y, x + w, y + 7], radius=4, fill=accent)


def leaflet(draw, cx, cy, angle_deg, size=15):
    """A small white paper leaflet, rotated, falling."""
    a = math.radians(angle_deg)
    dx = math.cos(a) * size / 2
    dy = math.sin(a) * size / 2
    px = -math.sin(a) * size / 3
    py = math.cos(a) * size / 3
    pts = [
        (cx - dx - px, cy - dy - py),
        (cx + dx - px, cy + dy - py),
        (cx + dx + px, cy + dy + py),
        (cx - dx + px, cy - dy + py),
    ]
    draw.polygon(pts, fill=WHITE, outline=(120, 120, 120))


def draw_plane(draw, cx, cy, scale, body, wing):
    """Small propeller plane, side view, nose to the right."""
    s = scale
    fuselage = [
        (cx - 52 * s, cy),
        (cx - 30 * s, cy - 7 * s),
        (cx + 28 * s, cy - 7 * s),
        (cx + 52 * s, cy + 2 * s),
        (cx + 28 * s, cy + 8 * s),
        (cx - 30 * s, cy + 8 * s),
    ]
    draw.polygon(fuselage, fill=body)
    draw.polygon([
        (cx - 6 * s, cy - 6 * s),
        (cx + 10 * s, cy - 30 * s),
        (cx + 20 * s, cy - 30 * s),
        (cx + 14 * s, cy - 6 * s),
    ], fill=wing)
    draw.polygon([
        (cx - 46 * s, cy - 4 * s),
        (cx - 38 * s, cy - 22 * s),
        (cx - 30 * s, cy - 22 * s),
        (cx - 32 * s, cy - 4 * s),
    ], fill=wing)
    draw.ellipse([cx + 44 * s, cy - 10 * s, cx + 52 * s, cy + 10 * s],
                 fill=(60, 60, 60))
    draw.ellipse([cx + 14 * s, cy - 6 * s, cx + 26 * s, cy + 2 * s],
                 fill=(180, 225, 240))


def draw_jet(draw, cx, cy, scale, color):
    """Sleek military jet silhouette, nose to the right."""
    s = scale
    body = [
        (cx - 70 * s, cy + 2 * s),
        (cx - 20 * s, cy - 6 * s),
        (cx + 45 * s, cy - 4 * s),
        (cx + 72 * s, cy + 2 * s),
        (cx + 45 * s, cy + 7 * s),
        (cx - 20 * s, cy + 8 * s),
    ]
    draw.polygon(body, fill=color)
    draw.polygon([
        (cx - 10 * s, cy - 5 * s),
        (cx + 12 * s, cy - 34 * s),
        (cx + 26 * s, cy - 34 * s),
        (cx + 16 * s, cy - 4 * s),
    ], fill=color)
    draw.polygon([
        (cx - 58 * s, cy + 1 * s),
        (cx - 48 * s, cy - 20 * s),
        (cx - 38 * s, cy - 20 * s),
        (cx - 40 * s, cy + 2 * s),
    ], fill=color)
    draw.polygon([
        (cx - 70 * s, cy + 2 * s),
        (cx - 58 * s, cy - 4 * s),
        (cx - 58 * s, cy + 8 * s),
    ], fill=color)


def draw_skyline(draw, x0, y_base, x1, color):
    """Havana skyline silhouette: Capitol dome, towers, rooftops."""
    draw.rectangle([x0, y_base, x1, y_base + 6], fill=color)
    # Capitol dome (left-centre)
    draw.rectangle([x0 + 60, y_base - 52, x0 + 150, y_base], fill=color)
    draw.pieslice([x0 + 72, y_base - 88, x0 + 138, y_base - 26],
                  180, 360, fill=color)
    draw.rectangle([x0 + 100, y_base - 98, x0 + 110, y_base - 84],
                   fill=color)
    # Low blocks
    for bx, bw, bh in [(10, 46, 30), (168, 58, 40), (240, 40, 24),
                       (296, 62, 46), (372, 44, 28), (430, 56, 36),
                       (500, 48, 50), (556, 40, 22)]:
        draw.rectangle([x0 + bx, y_base - bh, x0 + bx + bw, y_base],
                       fill=color)
    # A church tower
    draw.rectangle([x0 + 500, y_base - 74, x0 + 516, y_base - 50],
                   fill=color)
    draw.polygon([(x0 + 496, y_base - 74), (x0 + 520, y_base - 74),
                  (x0 + 508, y_base - 88)], fill=color)
    # Windows
    for wx in range(x0 + 18, x1 - 12, 26):
        for wy in (y_base - 16, y_base - 30):
            draw.rectangle([wx, wy, wx + 7, wy + 8], fill=GOLD)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------
    d.rectangle([0, 0, W, 128], fill=NAVY)
    d.rectangle([0, 128, W, 134], fill=GOLD)
    title_f = font(SERIF_B, 58)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 22), title, font=title_f, fill=WHITE)
    date_f = font(SANS_B, 27)
    date = "SATURDAY, 5 DECEMBER 2026"
    dw = d.textlength(date, font=date_f)
    d.text(((W - dw) / 2, 88), date, font=date_f, fill=GOLD)

    # ---- Lead story: Cuba ----------------------------------------
    # Picture zone 148..396, text zone 396..568 (white, inside panel).
    lx, ly, lw, lh = 24, 148, 608, 420
    pic_bottom = 396
    d.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=12, fill=SKY,
                        outline=(140, 170, 190), width=2)
    # Sun and clouds
    d.ellipse([lx + 478, ly + 18, lx + 542, ly + 82], fill=(255, 214, 120))
    for cx, cy, r in [(lx + 90, ly + 42, 26), (lx + 300, ly + 26, 20),
                      (lx + 420, ly + 116, 24)]:
        d.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2],
                  fill=(235, 245, 250))
    # Skyline at the bottom of the picture zone
    draw_skyline(d, lx, pic_bottom, lx + lw, NAVY)
    # Propeller plane with falling leaflets
    draw_plane(d, lx + 260, ly + 130, 1.15, (250, 250, 250), NAVY_LIGHT)
    for i, (fx, fy, ang) in enumerate([
            (200, 185, 25), (250, 210, -18), (300, 180, 40),
            (230, 235, 12), (280, 250, -30), (330, 220, 55),
            (180, 255, -8), (360, 245, 20)]):
        leaflet(d, lx + fx, ly + fy, ang + i * 7)
    # Jet chasing, upper right
    draw_jet(d, lx + 470, ly + 185, 0.9, (70, 70, 80))
    # Text zone (white) below the picture
    d.rounded_rectangle([lx, pic_bottom - 4, lx + lw, ly + lh],
                        radius=10, fill=WHITE, outline=(200, 190, 170),
                        width=2)
    y = kicker(d, lx + 28, pic_bottom + 12, "Lead story — Cuba", RED)
    d.text((lx + 28, y), "LEAFLETS OVER HAVANA",
           font=font(SERIF_B, 38), fill=INK)
    y += 46
    y = draw_wrapped(
        d, (lx + 28, y),
        "A mystery plane drops 'freedom' leaflets over the "
        "capital; Cuba scrambles a jet and denounces a "
        "'flagrant violation' of its airspace.",
        font(SANS, 20), lw - 56, (50, 50, 50), spacing=3)
    d.text((lx + 28, y + 2),
           "Díaz-Canel: 'a clear counterrevolutionary provocation'",
           font=font(SANS_B, 16), fill=TEAL)

    # ---- Right column: Bolton + Bitcoin ---------------------------
    rx, rw = 648, 352
    # Bolton
    by, bh = 148, 202
    card(d, rx, by, rw, bh, RED)
    y = kicker(d, rx + 18, by + 20, "United States", RED)
    y = draw_wrapped(d, (rx + 18, y),
                     "Bolton gets 6 months in prison",
                     font(SERIF_B, 27), rw - 36, INK)
    draw_wrapped(d, (rx + 18, y + 4),
                 "Ex-Trump adviser John Bolton is sentenced "
                 "for mishandling classified material; "
                 "a $2.25m fine as well.",
                 font(SANS, 19), rw - 36, (60, 60, 60), spacing=3)
    # Bitcoin
    cy2, ch2 = 366, 202
    card(d, rx, cy2, rw, ch2, GOLD)
    y = kicker(d, rx + 18, cy2 + 20, "Markets", (150, 110, 20))
    y = draw_wrapped(d, (rx + 18, y),
                     "Bitcoin falls below $50,000",
                     font(SERIF_B, 27), rw - 36, INK)
    draw_wrapped(d, (rx + 18, y + 4),
                 "First time since August 2024. The slide "
                 "follows a US warning that AI advances "
                 "threaten today's encryption.",
                 font(SANS, 19), rw - 36, (60, 60, 60), spacing=3)

    # ---- Bottom row: four stories ---------------------------------
    bw = 236
    bx0 = 24
    by0 = 584
    bh0 = 336
    gap = 16
    stories = [
        ("Fort Hood", TEAL, "Court clears Saturday execution",
         "The Supreme Court refuses to halt Nidal Hasan's "
         "firing-squad execution — the US military's "
         "first since 1961.",
         "justice"),
        ("Strait of Hormuz", NAVY_LIGHT, "US destroys 2nd Iranian mine drone",
         "CENTCOM says a US aircraft sank another IRGC "
         "sea drone laying mines; Iran says tankers "
         "hit mines.",
         "drone"),
        ("World chess", GREEN, "Gukesh, Sindarov draw Game 9",
         "A wild 41-move draw in Geneva. Sindarov "
         "still leads 5.5–3.5 with five games to play.",
         "chess"),
        ("Sanctions", RED, "Judge blocks sale of seized tanker",
         "A US judge dismisses the bid to sell the "
         "supertanker Skipper, seized in the Venezuela "
         "blockade.",
         "ship"),
    ]
    for i, (kick, accent, head, body, icon) in enumerate(stories):
        x = bx0 + i * (bw + gap)
        card(d, x, by0, bw, bh0, accent)
        y = kicker(d, x + 16, by0 + 18, kick, accent)
        y = draw_wrapped(d, (x + 16, y), head,
                         font(SERIF_B, 23), bw - 32, INK)
        y = draw_wrapped(d, (x + 16, y + 6), body,
                         font(SANS, 17), bw - 32, (60, 60, 60),
                         spacing=3)
        # Pictogram strip, reserved band at the bottom of the card.
        py = by0 + bh0 - 84
        d.line([x + 16, py, x + bw - 16, py], fill=(215, 205, 185),
               width=2)
        iy = py + 10
        if icon == "justice":
            # Courthouse: pediment + columns
            d.polygon([(x + 118, iy), (x + 62, iy + 24),
                       (x + 174, iy + 24)], fill=TEAL)
            for col_x in (72, 98, 124, 150):
                d.rectangle([x + col_x, iy + 28, x + col_x + 9,
                             iy + 48], fill=TEAL)
            d.rectangle([x + 62, iy + 48, x + 174, iy + 54], fill=TEAL)
        elif icon == "drone":
            # Waves + drone boat
            for wx in range(0, 4):
                d.arc([x + 40 + wx * 40, iy + 34, x + 76 + wx * 40,
                       iy + 56], 0, 180, fill=NAVY_LIGHT, width=4)
            d.polygon([(x + 88, iy + 20), (x + 148, iy + 20),
                       (x + 158, iy + 32), (x + 78, iy + 32)],
                      fill=NAVY_LIGHT)
            d.rectangle([x + 108, iy + 8, x + 128, iy + 20],
                        fill=NAVY_LIGHT)
            d.ellipse([x + 116, iy + 2, x + 122, iy + 8], fill=RED)
        elif icon == "chess":
            # Mini chessboard + score
            sq = 13
            ox, oy = x + 16, iy + 4
            for r in range(4):
                for c in range(4):
                    fill = INK if (r + c) % 2 == 0 else WHITE
                    d.rectangle([ox + c * sq, oy + r * sq,
                                 ox + (c + 1) * sq, oy + (r + 1) * sq],
                                fill=fill, outline=(120, 120, 120))
            d.text((x + 84, oy + 2), "5.5–3.5",
                   font=font(SANS_B, 22), fill=INK)
            d.text((x + 84, oy + 30), "Sindarov leads",
                   font=font(SANS, 15), fill=MUTED)
        elif icon == "ship":
            # Tanker silhouette
            d.polygon([(x + 48, iy + 22), (x + 188, iy + 22),
                       (x + 176, iy + 46), (x + 60, iy + 46)],
                      fill=RED)
            d.rectangle([x + 150, iy + 4, x + 176, iy + 22], fill=RED)
            d.rectangle([x + 158, iy - 2, x + 164, iy + 4], fill=RED)
            for wx in range(0, 4):
                d.arc([x + 40 + wx * 40, iy + 48, x + 76 + wx * 40,
                       iy + 66], 0, 180, fill=NAVY_LIGHT, width=4)

    # ---- Footer ----------------------------------------------------
    d.rectangle([0, 936, W, H], fill=NAVY)
    foot_f = font(SANS, 18)
    foot = ("All stories happened or were first reported on 5 December 2026  •  "
            "Sources: Reuters, AP, CNN, WSJ, BBC")
    fw = d.textlength(foot, font=foot_f)
    d.text(((W - fw) / 2, 950), foot, font=foot_f, fill=(220, 220, 220))
    foot2_f = font(SANS_B, 17)
    foot2 = "World Soil Day  •  International Volunteer Day  •  make.fun news-image-20261205"
    fw2 = d.textlength(foot2, font=foot2_f)
    d.text(((W - fw2) / 2, 976), foot2, font=foot2_f, fill=GOLD)

    out = "entry.png"
    img.save(out, "PNG")
    print("saved", out)


if __name__ == "__main__":
    main()
