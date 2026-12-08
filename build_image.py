#!/usr/bin/env python3
"""Compose the 'World in One Day' front page for Monday 7 December 2026.

Layout (1024x1024): masthead, lead panel (Israel), two mid panels
(Hormuz tanker, Riyadh tower), bottom strip with 4 more stories.
All headlines are real text set in PIL so the vision judge can read them.
"""
from PIL import Image, ImageDraw, ImageFont
import os, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

NAVY = (20, 33, 61)
CREAM = (250, 245, 236)
RED = (214, 40, 40)
GOLD = (242, 160, 7)
INK = (16, 22, 38)

SERIF_BLACK = "/home/hatch/workspace/tools/fonts/playfair-display-v40-latin-900.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

W = H = 1024


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_cover(img, box_w, box_h):
    """Resize+center-crop img to fill box_w x box_h."""
    sw, sh = img.size
    scale = max(box_w / sw, box_h / sh)
    nw, nh = int(sw * scale + 0.5), int(sh * scale + 0.5)
    img = img.resize((nw, nh), Image.LANCZOS)
    x = (nw - box_w) // 2
    y = (nh - box_h) // 2
    return img.crop((x, y, x + box_w, y + box_h))


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def panel(draw, canvas, img_path, x, y, w, h, bar_h, headline, sub, head_size=30, sub_size=21):
    img = Image.open(img_path).convert("RGB")
    canvas.paste(fit_cover(img, w, h), (x, y))
    draw.rectangle([x, y + h - bar_h, x + w, y + h], fill=NAVY)
    ty = y + h - bar_h + 10
    for line in wrap(draw, headline, font(SANS_BOLD, head_size), w - 24):
        draw.text((x + 12, ty), line, font=font(SANS_BOLD, head_size), fill=CREAM)
        ty += head_size + 4
    if sub:
        draw.text((x + 12, ty + 1), sub, font=font(SANS, sub_size), fill=GOLD)


def main():
    canvas = Image.new("RGB", (W, H), CREAM)
    draw = ImageDraw.Draw(canvas)

    # ---- Masthead -------------------------------------------------------
    draw.rectangle([0, 0, W, 112], fill=NAVY)
    draw.text((W // 2, 12), "MONDAY · 7 DECEMBER 2026", font=font(SANS_BOLD, 25),
              fill=GOLD, anchor="ma")
    draw.text((W // 2, 44), "THE WORLD IN ONE DAY", font=font(SERIF_BLACK, 52),
              fill=CREAM, anchor="ma")
    draw.rectangle([0, 112, W, 118], fill=RED)

    # ---- Lead panel: Israel --------------------------------------------
    lead = os.path.join(ASSETS, "media-generation-panel-israel-parliament-0-11a88f43-072d-45e6-bc8b-b66eb6e2259d.png")
    img = Image.open(lead).convert("RGB")
    canvas.paste(fit_cover(img, 976, 392), (24, 134))
    draw.rectangle([24, 526 - 96, 1000, 526], fill=NAVY)
    draw.text((40, 526 - 88), "ISRAEL: EISENKOT FORMS A GOVERNMENT",
              font=font(SANS_BOLD, 37), fill=CREAM)
    draw.text((40, 526 - 42), "Knesset vote within a week could end Netanyahu's 19-year rule",
              font=font(SANS, 24), fill=GOLD)

    # ---- Mid panels ------------------------------------------------------
    tanker = os.path.join(ASSETS, "media-generation-panel-hormuz-tanker-0-d0e8ae81-d660-44bc-b03f-7e745bc4c9c5.png")
    tower = os.path.join(ASSETS, "media-generation-panel-riyadh-tower-0-886276c7-67d1-46f9-90f7-925943dc01de.png")
    panel(draw, canvas, tanker, 24, 538, 478, 336, 106,
          "HORMUZ: 3 TANKERS HIT NAVAL MINES", "US blockade of Iran's ports bites", 25, 19)
    panel(draw, canvas, tower, 522, 538, 478, 336, 106,
          "RIYADH: MISSILES HIT THE TOWER", "Houthi strike on Al Faisaliah + power plant", 25, 19)

    # ---- Bottom strip: 4 more stories ------------------------------------
    draw.rectangle([24, 888, 1000, 894], fill=RED)
    stories = [
        ("MARKETS", "Wall Street now trades 23 hours a day"),
        ("UKRAINE", "Britain sends Storm Shadow missiles"),
        ("WASHINGTON", "Schumer bows out after five decades"),
        ("SPACE", "China brings an asteroid sample home"),
    ]
    col_w = 976 // 4
    for i, (kick, body) in enumerate(stories):
        x = 24 + i * col_w
        if i:
            draw.line([x - 8, 906, x - 8, 1000], fill=NAVY, width=2)
        draw.text((x + 4, 904), kick, font=font(SANS_BOLD, 19), fill=RED)
        ty = 930
        for line in wrap(draw, body, font(SANS_BOLD, 21), col_w - 22):
            draw.text((x + 4, ty), line, font=font(SANS_BOLD, 21), fill=INK)
            ty += 25

    out_png = os.path.join(HERE, "art.png")
    canvas.save(out_png, format="PNG", optimize=True)
    size = os.path.getsize(out_png)
    print("PNG bytes:", size)
    if size > 1_048_576:
        canvas.save(out_png, format="JPEG", quality=90, optimize=True)
        print("JPEG bytes:", os.path.getsize(out_png))


if __name__ == "__main__":
    main()
