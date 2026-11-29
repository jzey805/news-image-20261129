#!/usr/bin/env python3
"""Render the 29 Nov 2026 world-news summary as a poster, 1024x1024.
Poster layout: big header, one hero story (half the image), two stories below.
Only 3 stories; every fact comes from the previous version of this image.
Deterministic: no network, no timestamps, no randomness.
Note: 29 November 2026 is a Sunday.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "/home/hatch/workspace/makefun-news-20261129/asset.png"

NAVY = (16, 32, 64)
RED = (178, 34, 34)
TEAL = (0, 110, 110)
DARKBLUE = (20, 60, 110)
AMBER = (255, 210, 90)
WHITE = (255, 255, 255)
DARK = (30, 30, 30)
GREY = (80, 80, 80)
PALE = (255, 235, 225)

def font(name, size):
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)

F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_SANS = lambda s: font("DejaVuSans-Bold.ttf", s)
F_BODY = lambda s: font("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), WHITE)
d = ImageDraw.Draw(img)

def wrap(text, fnt, max_w):
    """Greedy word wrap by measured pixel width; asserts every line fits."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    for line in lines:
        assert d.textlength(line, font=fnt) <= max_w, f"overflow: {line!r}"
    return lines

def draw_lines(x, y, lines, fnt, fill, spacing=8):
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y

# ---- outer border ----
d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=6)

# ---- header: WORLD NEWS + date, large ----
d.rectangle([6, 6, W - 6, 150], fill=NAVY)
d.text((32, 16), "WORLD NEWS", font=F_SERIF(76), fill=WHITE)
d.text((32, 102), "SUNDAY  29  NOVEMBER  2026", font=F_SANS(30), fill=AMBER)
d.rectangle([6, 150, W - 6, 158], fill=RED)

# ---- HERO: Spain votes (about half the image) ----
hx, hy, hw, hh = 24, 172, 976, 424
d.rectangle([hx, hy, hx + hw, hy + hh], fill=RED)
d.rectangle([hx, hy, hx + hw, hy + hh], outline=NAVY, width=2)
d.text((hx + 28, hy + 20), "SPAIN  •  ELECTION TODAY", font=F_SANS(26), fill=AMBER)
# big "38.7m" in a white ring, right side
cx, cy, r = 856, 340, 108
d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=WHITE, width=7)
num = "38.7m"
nw = d.textlength(num, font=F_SANS(54))
d.text((cx - nw / 2, cy - 36), num, font=F_SANS(54), fill=WHITE)
d.text((cx - 48, cy + 52), "ELIGIBLE", font=F_SANS(22), fill=WHITE)
# hero headline, huge, left side (max width 600 so it never hits the ring)
head = wrap("Spain votes in a snap election", F_SANS(62), 600)
draw_lines(hx + 28, hy + 66, head, F_SANS(62), WHITE, spacing=6)
# hero body, two short lines
body = wrap("350 Congress seats at stake. Polls favour the People's Party.",
            F_BODY(26), 920)
draw_lines(hx + 28, hy + 300, body, F_BODY(26), PALE, spacing=8)

# ---- lower panels ----
def lower_panel(x, y, col, kicker, headline, big_num, big_label, body_text):
    w, h = 476, 380
    d.rectangle([x, y, x + w, y + h], outline=(200, 200, 200), width=2, fill=WHITE)
    d.rectangle([x, y, x + w, y + 48], fill=col)
    d.text((x + 18, y + 11), kicker, font=F_SANS(22), fill=WHITE)
    # headline
    hl = wrap(headline, F_SANS(40), w - 36)
    y2 = draw_lines(x + 18, y + 64, hl, F_SANS(40), DARK, spacing=4)
    # big number + label
    d.text((x + 18, y2 + 8), big_num, font=F_SANS(92), fill=col)
    lab = wrap(big_label, F_SANS(22), w - 36)
    y3 = draw_lines(x + 18, y2 + 112, lab, F_SANS(22), col, spacing=4)
    # one short body line
    bl = wrap(body_text, F_BODY(22), w - 36)
    draw_lines(x + 18, y3 + 6, bl, F_BODY(22), GREY, spacing=6)

lower_panel(24, 620, TEAL, "TAIWAN  •  LOCAL ELECTIONS",
            "KMT wins 11 of 22 local races", "62%",
            "YES IN THE NUCLEAR REFERENDUM",
            "DPP takes 10, one independent wins. Yes 7,434,677, No 4,557,768.")

lower_panel(524, 620, DARKBLUE, "STRAIT OF HORMUZ",
            "Tankers explode at sea", "2",
            "TANKERS HIT BY MINES NEAR KHASAB",
            "Iran says the strait will \u201cremain closed\u201d.")

img.save(OUT, format="PNG", optimize=True)
print(f"wrote {OUT} {img.size}")
