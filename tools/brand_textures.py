"""Techspeed's lettering on the start gantry's board: its two end panels, the red T over TECHSPEED in the
wordmark's face and VELOPARK in red under it (techspeed_brand.py), where the 0.5.0 track had TECHSPEED in a
condensed grotesque.

    python tools/brand_textures.py

Rewrites source/textures/GantryBoard.png and GantryStill.png (the same picture: the board lit and still). Each
end panel's black trapezoid is filled again row by row, from its edges, before the lettering goes on, so run
again it gives the same pictures.
"""
import os

import numpy as np
from PIL import Image

import techspeed_brand as brand

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEX = os.path.join(ROOT, 'source', 'textures')
FILES = ('GantryBoard.png', 'GantryStill.png')
ENDS = ((0, 300), (1748, 2048))     # the end panels' columns, either side of the screen
ROWS = (60, 262)                   # the rows the lettering is in, all inside the trapezoids
BLACK = (12, 11, 14)
VELOPARK_RED = (214, 32, 39)


def _clear(a, x0, x1):
    """Fill each row of an end panel black between its trapezoid's edges (the first and last black pixels in
    from the panel's sides, the red round it left)."""
    for y in range(*ROWS):
        row = a[y, x0:x1, :3].astype(int)
        black = np.nonzero((row.max(-1) < 40) & (np.abs(row - BLACK).max(-1) < 14))[0]
        if len(black) < 2:
            continue
        a[y, x0 + black[0]:x0 + black[-1] + 1, :3] = BLACK


def _letter(img, x0, x1):
    cx = (x0 + x1) / 2
    w = x1 - x0
    t = brand.t_logo(76, brand.T_RED, margin=0.06)        # its bar under the trapezoid's slanting top
    img.alpha_composite(t, (int(cx - t.width / 2), 94))
    mark = brand.fit(lambda h: brand.wordmark(h, brand.WHITE), int(w * .86), 26)
    img.alpha_composite(mark, (int(cx - mark.width / 2), 176))
    sub = brand.fit(lambda h: brand.subline('VELOPARK', h, VELOPARK_RED), int(w * .55), 18)
    img.alpha_composite(sub, (int(cx - sub.width / 2), 176 + mark.height + 12))


def main():
    a = np.array(Image.open(os.path.join(TEX, FILES[0])).convert('RGBA'))
    for x0, x1 in ENDS:
        _clear(a, x0, x1)
    img = Image.fromarray(a)
    for x0, x1 in ENDS:
        _letter(img, x0, x1)
    for f in FILES:
        img.save(os.path.join(TEX, f))
        print('wrote', os.path.join('source', 'textures', f))


if __name__ == '__main__':
    main()
