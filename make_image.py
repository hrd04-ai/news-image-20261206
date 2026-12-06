#!/usr/bin/env python3
"""Draw a 1024x1024 newspaper front page summarising world news
for Sunday, 6 December 2026. Deterministic: fixed layout, fixed
colours, no randomness, no timestamps. Output: entry.png next to
this file."""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PAPER = (250, 246, 236)
INK = (22, 22, 26)
NAVY = (16, 42, 92)
RED = (178, 24, 24)
GOLD = (184, 134, 11)
GREY = (90, 90, 96)
LINE = (180, 172, 155)

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_wrapped(draw, x, y, text, fnt, max_w, fill, leading):
    for ln in wrap(draw, text, fnt, max_w):
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y

def kicker(draw, x, y, text, colour):
    f = font(SANS_B, 15)
    draw.rectangle([x, y + 2, x + 10, y + 17], fill=colour)
    draw.text((x + 16, y), text.upper(), font=f, fill=colour)

# ---- pictograms (simple shapes only) ----
def pic_jet(d, cx, cy, s):
    d.polygon([(cx - s, cy + s // 3), (cx + s, cy - s // 3),
               (cx + s // 3, cy + s // 2), (cx - s // 3, cy + s // 2)], fill=NAVY)
    d.line([(cx - s, cy + s), (cx + s, cy + s)], fill=(60, 130, 200), width=5)

def pic_mine(d, cx, cy, s):
    d.polygon([(cx - s, cy + s), (cx, cy - s), (cx + s, cy + s)], outline=INK, width=4)
    d.rectangle([cx - s // 3, cy + s // 3, cx + s // 3, cy + s], fill=INK)

def pic_fire(d, cx, cy, s):
    d.polygon([(cx, cy - s), (cx + s * 2 // 3, cy + s // 2),
               (cx + s // 3, cy + s), (cx - s // 3, cy + s),
               (cx - s * 2 // 3, cy + s // 2)], fill=(230, 90, 20))
    d.polygon([(cx, cy - s // 3), (cx + s // 3, cy + s),
               (cx - s // 3, cy + s)], fill=(250, 190, 40))

def pic_scales(d, cx, cy, s):
    d.line([(cx, cy - s), (cx, cy + s)], fill=INK, width=5)
    d.line([(cx - s, cy - s * 2 // 3), (cx + s, cy - s * 2 // 3)], fill=INK, width=5)
    for sx in (-s, s):
        d.line([(cx + sx, cy - s * 2 // 3), (cx + sx - s // 3, cy + s // 4)], fill=INK, width=3)
        d.line([(cx + sx, cy - s * 2 // 3), (cx + sx + s // 3, cy + s // 4)], fill=INK, width=3)
        d.arc([cx + sx - s // 3, cy, cx + sx + s // 3, cy + s // 2], 0, 180, fill=INK, width=4)

def pic_mic(d, cx, cy, s):
    d.rounded_rectangle([cx - s // 3, cy - s, cx + s // 3, cy + s // 4], s // 3, fill=INK)
    d.arc([cx - s * 2 // 3, cy - s // 2, cx + s * 2 // 3, cy + s // 2], 0, 180, fill=INK, width=4)
    d.line([(cx, cy + s // 2), (cx, cy + s)], fill=INK, width=4)

def pic_boat(d, cx, cy, s):
    d.polygon([(cx - s, cy), (cx + s, cy), (cx + s * 2 // 3, cy + s // 2),
               (cx - s * 2 // 3, cy + s // 2)], fill=(30, 90, 160))
    d.line([(cx, cy), (cx, cy - s)], fill=INK, width=4)
    d.polygon([(cx, cy - s), (cx, cy), (cx + s * 2 // 3, cy)], fill=(220, 220, 220), outline=INK)

def pic_hand(d, cx, cy, s):
    d.ellipse([cx - s * 2 // 3, cy - s // 3, cx + s * 2 // 3, cy + s], outline=(150, 70, 20), width=4)
    for i, dx in enumerate((-s // 2, -s // 6, s // 6, s // 2)):
        d.line([(cx + dx, cy - s // 4), (cx + dx, cy - s)], fill=(150, 70, 20), width=4)
    d.ellipse([cx - s // 5, cy + s // 5, cx + s // 5, cy + s * 3 // 5], fill=(150, 70, 20))

def pic_chip(d, cx, cy, s):
    d.rectangle([cx - s * 2 // 3, cy - s * 2 // 3, cx + s * 2 // 3, cy + s * 2 // 3],
                fill=(40, 120, 70))
    d.rectangle([cx - s // 3, cy - s // 3, cx + s // 3, cy + s // 3], fill=(200, 240, 210))
    for i in (-1, 0, 1):
        d.line([(cx + i * s // 3, cy - s * 2 // 3), (cx + i * s // 3, cy - s)], fill=INK, width=3)
        d.line([(cx + i * s // 3, cy + s * 2 // 3), (cx + i * s // 3, cy + s)], fill=INK, width=3)

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin

    # ---------- masthead ----------
    d.text((W // 2, 18), "THE WORLD TODAY", font=font(SERIF_B, 58),
           fill=INK, anchor="ma")
    d.line([(M, 92), (W - M, 92)], fill=INK, width=3)
    d.text((W // 2, 100), "Sunday, 6 December 2026", font=font(SERIF_B, 44),
           fill=RED, anchor="ma")
    d.text((W // 2, 148), "World news summary  •  one day, every region",
           font=font(SANS, 19), fill=GREY, anchor="ma")
    d.line([(M, 176), (W - M, 176)], fill=INK, width=2)

    # ---------- lead story ----------
    y = 188
    kicker(d, M, y, "Lead story — Middle East", RED)
    pic_jet(d, W - M - 55, y + 55, 42)
    y = draw_wrapped(d, M, y + 24,
                     "US F-16 down near Strait of Hormuz; pilot rescued by drone boat",
                     font(SERIF_B, 34), 800, INK, 40)
    y = draw_wrapped(d, M, y + 2,
                     "Washington probes possible friendly fire as Iran war passes nine months. Pilot reported in good shape.",
                     font(SANS, 20), 800, (50, 50, 56), 25)
    d.line([(M, y + 8), (W - M, y + 8)], fill=LINE, width=2)
    y += 22

    # ---------- story grid (2 columns x 3 rows) ----------
    stories = [
        ("Asia — Security", pic_mine,
         "Militants storm Pakistan mine; 8 killed",
         "Reko Diq copper-gold camp attacked; 3 foreigners among dead, hostages seized."),
        ("Asia — Disaster", pic_fire,
         "China tunnel fire kills 26",
         "Truck blaze in Fujian expressway tunnel late Friday, state media report."),
        ("Americas — Justice", pic_scales,
         "US executes Fort Hood shooter",
         "Nidal Hasan put to death by firing squad for 2009 attack that killed 13."),
        ("Americas — Politics", pic_mic,
         "Trump picks Waltz as press secretary",
         "UN ambassador Mike Waltz to become White House spokesman from 1 Jan 2027."),
        ("Africa — Migration", pic_boat,
         "23 migrants die off Tunisia",
         "Boat sinks in Mediterranean crossing; at least 23 confirmed dead."),
        ("Culture — UNESCO", pic_hand,
         "Henna wins UNESCO heritage listing",
         "India joins 16 nations in shared henna inscription decided in Xiamen."),
    ]
    col_w = (W - 2 * M - 24) // 2
    row_h = 132
    for i, (kick, pic, head, body) in enumerate(stories):
        cx0 = M + (i % 2) * (col_w + 24)
        cy0 = y + (i // 2) * row_h
        if i % 2 == 1:
            d.line([(cx0 - 12, cy0), (cx0 - 12, cy0 + row_h - 16)], fill=LINE, width=2)
        kicker(d, cx0, cy0, kick, NAVY)
        pic(d, cx0 + col_w - 34, cy0 + 62, 26)
        yy = draw_wrapped(d, cx0, cy0 + 23, head, font(SERIF_B, 23),
                          col_w - 78, INK, 26)
        draw_wrapped(d, cx0, yy + 1, body, font(SANS, 16), col_w - 78,
                     (55, 55, 62), 19)
        if i // 2 < 2:
            d.line([(M, cy0 + row_h - 10), (W - M, cy0 + row_h - 10)], fill=LINE, width=2)

    y = y + 3 * row_h + 4
    d.line([(M, y), (W - M, y)], fill=INK, width=2)

    # ---------- tech strip ----------
    y += 12
    kicker(d, M, y, "Technology — United States", (40, 120, 70))
    pic_chip(d, W - M - 40, y + 40, 28)
    y = draw_wrapped(d, M, y + 24,
                     "Nvidia delays filing, discloses control weaknesses",
                     font(SERIF_B, 26), 830, INK, 31)
    y = draw_wrapped(d, M, y + 2,
                     "CEO Jensen Huang faces Congress over chip smuggling claims.",
                     font(SANS, 18), 830, (55, 55, 62), 22)
    d.line([(M, y + 8), (W - M, y + 8)], fill=LINE, width=2)

    # ---------- in brief ----------
    y += 16
    d.text((M, y), "IN BRIEF", font=font(SANS_B, 18), fill=RED)
    y += 24
    briefs = [
        "Indonesia showcases $194B investment pipeline at New Asia Forum in Bali.",
        "India and Angola sign seven MoUs after joint commission meeting.",
        "World chess: Gukesh draws Sindarov in game eight of title match.",
        "Australia swelters in heatwave; trains delayed, pools free.",
    ]
    bf = font(SANS, 17)
    for b in briefs:
        d.ellipse([M + 2, y + 6, M + 10, y + 14], fill=RED)
        y = draw_wrapped(d, M + 20, y, b, bf, W - 2 * M - 20, (40, 40, 46), 20)

    # ---------- footer ----------
    d.line([(M, H - 44), (W - M, H - 44)], fill=INK, width=2)
    d.text((W // 2, H - 36),
           "Sunday, 6 December 2026  •  Sources: CNN, BBC, AP, WSJ, PIB India",
           font=font(SANS, 16), fill=GREY, anchor="ma")

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")

if __name__ == "__main__":
    main()
