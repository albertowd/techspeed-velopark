"""The cloth banner on the grass by the pit tent: red and black, TECHSPEED across it in white, as the 2025 onboard
shows it from the 1500's straight (92.6 to 93.6 s; the 2024 onboards have its like in other places).

The banner is the editor's model velopark_banner (its scripts/velopark.ts), plain and dark there; this is the track's
own picture of its cloth, in source/textures/models, the whole of it (8 m by 1 m):

    python tools/banner_picture.py

The word is cut from source/textures/OUT_pit_signs.png, the pit building's signs' picture, so both read the same.
"""

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "source" / "textures" / "OUT_pit_signs.png"
OUT = ROOT / "source" / "textures" / "models" / "VpBanner.png"
SIZE = (2048, 256)      # pixels, for the cloth's 8 m by 1 m
LONG = 8.0
RED = (172, 32, 36)
WORDMARK = (255, 90, 990, 166)  # TECHSPEED in the art (left, top, right, bottom)
WIDE = 4.3              # metres the word is wide
SS = 3                  # drawn this many times over and scaled down, for smooth edges


def main():
    art = Image.open(ART).convert("RGB")
    ground = tuple(int(v) for v in np.median(np.asarray(art).reshape(-1, 3), axis=0))
    w, h = SIZE[0] * SS, SIZE[1] * SS
    img = Image.new("RGB", (w, h), ground)
    draw = ImageDraw.Draw(img)
    m = w / LONG  # pixels a metre
    # a red sweep at each end, wide at the cloth's end and thinning to a point toward the word
    for end in (0, 1):
        x = (lambda d: d * m) if end == 0 else (lambda d: w - d * m)  # noqa: E731
        draw.polygon([(x(0), 0.12 * h), (x(1.55), 0.42 * h), (x(0), 0.9 * h)], fill=RED)
        draw.polygon([(x(0.25), 0.02 * h), (x(1.75), 0.34 * h), (x(0.75), 0.02 * h)], fill=RED)
    cut = art.crop(WORDMARK)
    box = (int(round(WIDE * m)), int(round(WIDE * m * cut.height / cut.width)))
    cut = cut.resize(box, Image.LANCZOS)
    img.paste(cut, ((w - box[0]) // 2, (h - box[1]) // 2))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.resize(SIZE, Image.LANCZOS).save(OUT, optimize=True)
    print("wrote", OUT.relative_to(ROOT).as_posix())


if __name__ == "__main__":
    main()
