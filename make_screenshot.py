# SPDX-License-Identifier: MIT
"""Render screenshots/gift-tag.png — the tag as found under the tree.

Headless Chromium is unavailable in this sandbox (WebGL domain policy),
so the screenshot is drawn directly with Pillow at 1280x900.
"""

import random
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from main import LINE

W, H = 1280, 900
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = SERIF  # no italic serif in this sandbox; regular stands in


def font(path, size):
    return ImageFont.truetype(path, size)


def centered(draw, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def main():
    img = Image.new("RGB", (W, H), (10, 38, 28))
    d = ImageDraw.Draw(img, "RGBA")
    # vignette glow + snow
    for r in range(520, 0, -20):
        a = int(26 * (1 - r / 520))
        d.ellipse([W / 2 - r, -r * 0.75, W / 2 + r, r * 0.75], fill=(62, 140, 96, a))
    rng = random.Random(25)
    for _ in range(260):
        x, y, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1, 3.2)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, rng.randint(60, 200)))

    y = centered(d, 78, "F O U N D   U N D E R   T H E   T R E E", font(SERIF_B, 21), (233, 196, 106))
    y = centered(d, y + 22, "The Strangest Gift Tag", font(SERIF_B, 58), (253, 246, 227))
    y = centered(d, y + 6, "Under the Christmas Tree", font(SERIF_B, 58), (253, 246, 227))
    y = centered(d, y + 20, "One tag. One household mystery, solved.", font(SERIF_I, 25), (207, 227, 212))

    # string
    sx, top = W // 2, y + 36
    for yy in range(top, top + 70, 12):
        d.line([sx, yy, sx, yy + 7], fill=(233, 196, 106), width=3)

    # tag with pointed left end
    tx0, ty0, tx1, ty1 = 190, top + 70, 1090, top + 330
    d.polygon([(tx0 + 70, ty0), (tx1, ty0), (tx1, ty1), (tx0 + 70, ty1), (tx0, (ty0 + ty1) // 2)],
              fill=(255, 248, 231))
    d.polygon([(tx0 + 70, ty0), (tx1, ty0), (tx1, ty1), (tx0 + 70, ty1), (tx0, (ty0 + ty1) // 2)],
              outline=(201, 164, 76), width=4)
    hx, hy = tx0 + 62, (ty0 + ty1) // 2
    d.ellipse([hx - 17, hy - 17, hx + 17, hy + 17], fill=(10, 38, 28), outline=(201, 164, 76), width=5)

    lines = textwrap.wrap(LINE, width=38)
    ty = ty0 + 52
    for line in lines:
        w = d.textlength(line, font=font(SERIF, 36))
        d.text(((W - w) / 2 + 30, ty), line, font=font(SERIF, 36), fill=(74, 44, 20))
        ty += 52

    meta = f"{len(LINE)} / 120 characters   ·   gate: 1-120 UTF-8 chars   ·   writes /output/entry.txt"
    centered(d, ty1 + 42, meta, font(SERIF, 22), (207, 227, 212))
    centered(d, ty1 + 86, "A make.fun one-line entry", font(SERIF_I, 20), (143, 181, 157))

    out = Path(__file__).parent / "screenshots" / "gift-tag.png"
    out.parent.mkdir(exist_ok=True)
    img.save(out)
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
