"""The lettering on the pit building's gables: the four dark panels over its open bays, as the onboard videos show
them (2025's from the 1500, 2024's from the 1000) and the site's photograph of its front
(tools/reference/site/16_pit_building_front.jpg): each fills the gable from the columns' tops up to the roof, curta
VENCER on the west ones and TECHSPEED on the east ones, an orange and red stroke under the roof's edge at the
workshop's end of each.

The panels are the editor's model velopark_pit_gables (its scripts/velopark.ts), plain and dark there; these are the
track's own pictures of them, in source/textures/models, each the whole of its panel's box (its length by its height at
its tall end; the roof's arc cuts its top, so the words keep to its lower part):

    python tools/pit_gable_signs.py

The words are cut from source/textures/OUT_pit_signs.png, the thin signs' picture the panels cover, so both read the
same. The north gable's east panel is on no video: it is lettered as the south's.
"""

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "source" / "textures" / "OUT_pit_signs.png"
OUT = ROOT / "source" / "textures" / "models"
# the roof's underside along the gable, metres up by metres west of the building's origin, and the panels' ends and
# foot: the editor's scripts/velopark.ts (ARC_X, ARC_Y, GABLE)
ARC_X = (-17.6, -14.9, -13.6, -12.2, -10.9, -9.6, -8.2, -6.9, -5.5, -4.2, -2.8, -1.5,
         -0.2, 1.2, 2.5, 3.9, 5.2, 6.6, 7.9, 9.2, 10.6, 11.9, 13.3, 14.6)
ARC_Y = (4.49, 4.95, 5.15, 5.33, 5.49, 5.62, 5.74, 5.83, 5.9, 5.96, 5.99, 6, 5.99, 5.96, 5.9, 5.83, 5.74, 5.62, 5.49,
         5.33, 5.15, 4.95, 4.73, 4.49)
FOOT = 3.75
LONG = (-17.0, -5.9)    # the panel over the wide bay: its tall end (the workshop's) on the left as it is read
SHORT = (8.39, 14.2)    # the one over the narrow bay: its tall end on the right
ORANGE = (222, 92, 38)
RED = (172, 32, 36)
SS = 3                  # drawn this many times over and scaled down, for smooth edges
# the words in the thin signs' picture: TECHSPEED, and curta over VENCER (left, top, right, bottom)
WORDMARK = (255, 90, 990, 166)
SLOGAN = (280, 292, 750, 456)


def _panel(ends, tall_left, size, words, at):
    """A panel's picture: its ends (metres west), its size in pixels, the words' box in the art, and where they go
    (metres from its left, metres up from its foot, metres wide)."""
    x0, x1 = ends
    length = x1 - x0
    # the roof over the panel, by metres from its left as it is read from outside (its west end, the south gable's)
    high_at = lambda d: np.interp(x1 - d, ARC_X, ARC_Y) - FOOT  # noqa: E731
    high = max(high_at(0), high_at(length))
    art = Image.open(ART).convert("RGB")
    ground = tuple(int(v) for v in np.median(np.asarray(art).reshape(-1, 3), axis=0))
    w, h = size[0] * SS, size[1] * SS
    img = Image.new("RGB", (w, h), ground)
    px = lambda d, y: (d / length * w, (high - y) / high * h)  # noqa: E731
    # the strokes under the roof's edge, from the workshop's end: an orange one thinning out, a red one under it
    draw = ImageDraw.Draw(img)
    reach = 0.42 * length
    steps = np.linspace(0.3, reach, 40)
    from_tall = (lambda s: s) if tall_left else (lambda s: length - s)
    thick = lambda s: 0.30 * (1 - (s - 0.3) / (reach - 0.3)) ** 0.8  # noqa: E731
    for colour, below, share in ((ORANGE, 0.10, 1.0), (RED, 0.16, 0.45)):
        top = [(from_tall(s), high_at(from_tall(s)) - below - (thick(s) if colour == RED else 0)) for s in steps]
        foot = [(d, y - share * thick(s)) for (d, y), s in zip(top, steps, strict=True)]
        draw.polygon([px(*p) for p in top] + [px(*p) for p in reversed(foot)], fill=colour)
    # the words
    left, up, wide = at
    cut = art.crop(words)
    tall = wide * cut.height / cut.width  # metres
    box = (int(round(wide / length * w)), int(round(tall / high * h)))
    cut = cut.resize(box, Image.LANCZOS)
    x, y = px(left, up)
    img.paste(cut, (int(round(x)), int(round(y)) - cut.height))
    return img.resize(size, Image.LANCZOS)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    panels = {
        # the south gable: TECHSPEED over the wide (east) bay, curta VENCER over the narrow (west) one
        "VpGableSouthEast": (LONG, True, (2048, 512), WORDMARK, (1.1, 0.42, 4.8)),
        "VpGableSouthWest": (SHORT, False, (1024, 512), SLOGAN, (2.6, 0.1, 2.6)),
        # the north gable, the building turned half round: curta VENCER over the wide (west) bay, TECHSPEED over the other
        "VpGableNorthWest": (LONG, True, (2048, 512), SLOGAN, (1.0, 0.22, 3.4)),
        "VpGableNorthEast": (SHORT, False, (1024, 512), WORDMARK, (1.75, 0.3, 3.6)),
    }
    for name, (ends, tall_left, size, words, at) in panels.items():
        _panel(ends, tall_left, size, words, at).save(OUT / f"{name}.png", optimize=True)
        print("wrote", (OUT / f"{name}.png").relative_to(ROOT).as_posix())


if __name__ == "__main__":
    main()
