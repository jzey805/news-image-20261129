#!/usr/bin/env python3
"""Render the 29 Nov 2026 world-news summary image, 1024x1024, deterministically.
No network, no timestamps, no randomness. Fonts: DejaVu (present on this VM).
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W, H = 1024, 1024
OUT = "/home/hatch/workspace/makefun-news-20261129/asset.png"

NAVY = (16, 32, 64)
RED = (178, 34, 34)
TEAL = (0, 110, 110)
DARKBLUE = (20, 60, 110)
AMBER = (150, 90, 0)
LIGHT = (245, 245, 240)
GREY = (90, 90, 90)
DARK = (30, 30, 30)

def font(name, size):
    p = f"/usr/share/fonts/truetype/dejavu/{name}"
    return ImageFont.truetype(p, size)

F_TITLE = font("DejaVuSerif-Bold.ttf", 64)
F_DATE = font("DejaVuSans-Bold.ttf", 28)
F_KICK = font("DejaVuSans-Bold.ttf", 20)
F_HEAD = font("DejaVuSans-Bold.ttf", 30)
F_BODY = font("DejaVuSans.ttf", 22)
F_SMALL = font("DejaVuSans.ttf", 20)
F_FOOT = font("DejaVuSans-Bold.ttf", 20)

img = Image.new("RGB", (W, H), (255, 255, 255))
d = ImageDraw.Draw(img)

# outer border
d.rectangle([0, 0, W-1, H-1], outline=NAVY, width=6)

# header
d.rectangle([6, 6, W-6, 148], fill=NAVY)
d.text((32, 22), "WORLD NEWS", font=F_TITLE, fill=(255, 255, 255))
d.text((32, 96), "SUNDAY  29  NOVEMBER  2026", font=F_DATE, fill=(255, 210, 90))
d.rectangle([6, 148, W-6, 156], fill=RED)

# panels: 2x2 grid
panels = [
    # x, y, colour, kicker, headline, body, icon
    (24, 176, RED, "SPAIN  •  ELECTION TODAY",
     "Spain votes in a\nsnap election",
     "38.7m voters decide\n350 Congress seats.\nPolls favour the\nconservative PP.", "ballot"),
    (524, 176, TEAL, "TAIWAN  •  LOCAL ELECTIONS",
     "KMT wins 11 of 22\nlocal races",
     "DPP takes 10, one\nindependent wins.\nNuclear referendum\npasses: 62% Yes.", "vote"),
    (24, 556, DARKBLUE, "STRAIT OF HORMUZ",
     "Tankers hit mines,\nfire at sea",
     "Two tankers explode\nnear Khasab port.\nIran says the strait\nstays closed.", "ship"),
    (524, 556, AMBER, "AFGHANISTAN  •  KUNAR",
     "Blast by a school\nkills 10",
     "110 wounded, most\nof them children.\nBlast at a mining-\nexplosives depot.", "school"),
]

for x, y, col, kicker, head, body, icon in panels:
    w, h = 476, 360
    # card
    d.rectangle([x, y, x+w, y+h], outline=(200, 200, 200), width=2, fill=(255, 255, 255))
    d.rectangle([x, y, x+w, y+44], fill=col)
    d.text((x+16, y+10), kicker, font=F_KICK, fill=(255, 255, 255))
    # icon area: simple shapes on right of headline
    # headline
    d.multiline_text((x+16, y+58), head, font=F_HEAD, fill=DARK, spacing=4)
    # body
    d.multiline_text((x+16, y+168), body, font=F_BODY, fill=(50, 50, 50), spacing=6)
    # small icon drawing bottom-right
    ix, iy = x+w-110, y+h-92
    if icon == "ballot":
        d.rectangle([ix, iy+28, ix+84, iy+84], outline=col, width=4)
        d.rectangle([ix+22, iy+14, ix+62, iy+30], fill=col)
        d.text((ix+28, iy+44), "✓", font=font("DejaVuSans-Bold.ttf", 28), fill=col)
    elif icon == "vote":
        d.ellipse([ix, iy+8, ix+84, iy+92], outline=col, width=5)
        d.text((ix+14, iy+28), "62%", font=font("DejaVuSans-Bold.ttf", 30), fill=col)
    elif icon == "ship":
        d.rectangle([ix, iy+48, ix+88, iy+72], fill=col)
        d.rectangle([ix+20, iy+24, ix+48, iy+48], fill=col)
        d.ellipse([ix+58, iy+2, ix+78, iy+22], fill=(230, 120, 0))
        d.ellipse([ix+68, iy+12, ix+88, iy+32], fill=(230, 120, 0))
    elif icon == "school":
        d.polygon([(ix+44, iy+8), (ix+88, iy+40), (ix, iy+40)], fill=col)
        d.rectangle([ix+12, iy+40, ix+76, iy+84], outline=col, width=4)
        d.rectangle([ix+36, iy+58, ix+52, iy+84], fill=col)

# footer
d.rectangle([6, 936, W-6, H-6], fill=LIGHT)
d.rectangle([6, 936, W-6, 942], fill=NAVY)
footer = "ALSO TODAY:  Macy's 100th Thanksgiving Parade steps off after a storm delay  •  Spain reach the Davis Cup final, beating Great Britain 2-0"
# wrap footer manually in two lines
d.text((24, 946), "ALSO TODAY:", font=F_FOOT, fill=NAVY)
d.text((24, 970), "Macy's 100th Thanksgiving Parade steps off after a storm delay.", font=font("DejaVuSans.ttf", 18), fill=DARK)
d.text((24, 992), "Spain reach the Davis Cup final, beating Great Britain 2-0.", font=font("DejaVuSans.ttf", 18), fill=DARK)

img.save(OUT, format="PNG", optimize=True)
print(f"wrote {OUT} {img.size}")
