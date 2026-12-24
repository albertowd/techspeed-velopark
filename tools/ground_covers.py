"""What covers the ground, for the build to read in place of the satellite photo: source/textures/ground_covers.png (the track
file's ground.covers; the editor goes on showing the photo).

The photo misleads it: the kart tracks' worn grass, their kerbs' and their asphalt's edges it took for bare earth, and the
woods' blue shade for blue ground. The onboard videos (tools/reference/video) show grass up to the kerbs all round the kart
tracks, and the view from the air (tools/reference/site/28_aerial_view_of_the_circuit.png) green all round the car circuit:

- the grass of the kart tracks and the car circuit (LAWNS) is painted grass;
- what is paved beyond them (the track file's areas: the car circuit, its paddock, the car parks and yards, the highway)
  takes the colour of the ground beside it, so no edge of bare earth is left along it;
- the one bare spot the videos show (EARTH), behind a kerb, is earth;
- the greens of the rest, woods and fields, are brought to the grass's hue; the photo's earth is left as it is.

The far land's photos (the terrain's far.pictures, tools/reference/surroundings/far_*.jpg) are as blue in their woods and
fields: their greens are brought to the same hues, the woods dark, with the same lawns and paving, into far_*_covers.jpg beside them.

    python tools/ground_covers.py
"""

import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter, zoom

ROOT = Path(__file__).resolve().parent.parent
TRACK = ROOT / "tools" / "reference" / "track.json"
FAR_LAND = {"far_middle.jpg": 4096, "far_outer.jpg": 16384}  # metres each way from the origin (terrain.json's far.pictures)
OUT = ROOT / "source" / "textures" / "ground_covers.png"

# the grass (x west, z north)
LAWNS = [
    # the kart tracks', inside their fence
    [(214, 14), (210, 50), (203, 110), (195, 150), (182, 185), (165, 225), (150, 260), (140, 290), (130, 303), (0, 303),
     (-160, 301), (-174, 293), (-177, 270), (-160, 250), (-145, 240), (-138, 228), (-140, 212), (-152, 200), (-157, 180),
     (-158, 130), (-157, 100), (-158, 80), (-150, 60), (-140, 35), (-130, 22), (-100, 22), (-75, 30), (-60, 12), (-32, 10),
     (-20, -8), (-2, -42), (14, -40), (20, -27), (116, -8), (120, 2), (208, 12)],
    # the kids'
    [(-28, -55), (-35, -42), (-55, -28), (-78, -22), (-92, -30), (-100, -42), (-118, -48), (-132, -60), (-135, -78),
     (-125, -90), (-112, -93), (-95, -85), (-75, -76), (-35, -76), (-27, -66)],
    # along the drag strip's east side, down to the stands' terraces and the paddock
    [(-388, 238), (-384, 205), (-381, 170), (-379, 120), (-374, 0), (-368, -90), (-364, -131), (-379, -131), (-384, -60),
     (-389, 0), (-392, 60), (-397, 120), (-401, 190), (-402, 212)],
    [(-358, -138), (-384, -138), (-384, -185), (-406, -185), (-404, -240), (-357, -246)],
    # the car circuit's infield, round the paddock
    [(-351, -252), (-440, -254), (-448, -135), (-470, -137), (-466, -245), (-478, -236), (-490, -222), (-503, -210),
     (-510, -110), (-515, -25), (-495, -20), (-491, 0), (-495, 90), (-484, 122), (-502, 150), (-498, 190), (-482, 240),
     (-455, 284), (-480, 285), (-505, 250), (-530, 228), (-570, 222), (-570, 200), (-560, 50), (-551, -110), (-546, -210),
     (-538, -250), (-538, -300), (-530, -350), (-478, -384), (-410, -404), (-377, -470), (-377, -560), (-335, -566),
     (-329, -561), (-336, -448), (-350, -264)],
    # outside it, to its walls
    [(-498, 298), (-550, 298), (-545, 266), (-516, 264)],
    [(-590, 255), (-612, 295), (-612, 235), (-603, 180), (-600, 60), (-594, 0), (-590, -100), (-585, -200), (-590, -235),
     (-598, -255), (-598, -300), (-590, -335), (-570, -370), (-530, -408), (-495, -437), (-478, -430), (-445, -445),
     (-404, -470), (-408, -540), (-411, -560), (-400, -575), (-378, -585), (-372, -700), (-358, -700), (-343, -655),
     (-341, -598), (-365, -580), (-396, -560), (-392, -470), (-431, -406), (-530, -374), (-558, -350), (-562, -300),
     (-558, -245), (-566, -130), (-576, 30), (-589, 220)],
    # its south hairpin, inside and out
    [(-203, -630), (-250, -640), (-262, -600), (-300, -580), (-300, -424), (-215, -456), (-205, -560)],
    # the highway's verges and the junction's islands
    [(530, -440), (400, -440), (345, -435), (318, -400), (300, -350), (290, -290), (262, -290), (258, -330), (262, -420),
     (255, -455), (235, -480), (215, -494), (165, -500), (120, -512), (100, -530), (55, -560), (-10, -590), (-200, -668),
     (-340, -725), (-340, -765), (-200, -715), (-20, -635), (100, -590), (240, -625), (300, -618), (335, -580), (332, -530),
     (420, -520), (530, -490)],
]  # fmt: skip
# the one bare spot the videos show: worn out behind the kerb of the west S
EARTH = [[(175.0, 168.4), (173.8, 171.0), (171.2, 173.2), (170.4, 177.0), (167.6, 177.4), (166.8, 174.5), (168.8, 171.4), (171.4, 168.2)]]
EASE_M = 0.6  # their edges, softened over this
EVEN_M = 14.0  # the photo's grass colour evened over this
BESIDE_M = 1.5  # along what is paved, as far as this out, the colour of the ground beyond
GRASS = np.array([112.0, 126.0, 70.0])  # the videos' grass, as light as the photo's
SOIL = np.array([158.0, 126.0, 92.0])  # its worn earth
FAR = np.array([140.0, 125.0, 108.0])  # under the middle of wide paving, nothing beside it near enough: plain earth
OWN = 0.45  # the share of the photo's own colour in the grass
WOOD = np.array([47.0, 64.0, 39.0])  # a wood from above
WORK = 2000  # pixels a side the wide blurs are made at


def evened(rgb, weight, metres, px):
    """rgb averaged over metres round each place, where weight says."""
    step = max(1, round(rgb.shape[0] / WORK))
    w = weight[::step, ::step]
    s = metres * px / step
    total = gaussian_filter(w, s) + 1e-3
    small = np.stack([(gaussian_filter(rgb[::step, ::step, k] * w, s) + 1e-3 * FAR[k]) / total for k in range(3)], axis=-1)
    return np.stack([zoom(small[..., k], step, order=1)[: rgb.shape[0], : rgb.shape[1]] for k in range(3)], axis=-1)


def painted(rings, size, span, grow=0.0, ease=EASE_M):
    """The share of each pixel of a picture, span metres a side round the origin, in the rings (metres), grown and softened."""
    px = size / span
    image = Image.new("L", (size, size), 0)
    draw = ImageDraw.Draw(image)
    for ring in rings:
        draw.polygon([((span / 2 - x) * px, (span / 2 - z) * px) for x, z in ring], fill=255)
    if grow:
        image = image.filter(ImageFilter.MaxFilter(2 * max(1, round(grow * px)) + 1))
    return gaussian_filter(np.asarray(image).astype(np.float32) / 255, ease * px)[..., None]


def far_covers(path, span, paved):
    """A far land's photo, span metres a side, with its woods and its fields' greens in the near ground's hues, the lawns grass
    and the paved areas the ground beside them, beside it as <name>_covers.jpg."""
    photo = Image.open(path).convert("RGB")
    rgb = np.asarray(photo).astype(np.float32)
    size = photo.width
    under = painted(paved, size, span, 6.0, 2.0)
    rgb = rgb * (1 - under) + evened(rgb, 1 - np.minimum(under[..., 0] * 1.02, 1), 20.0, size / span) * under
    r, g, b = (gaussian_filter(rgb[..., k], 1.0) for k in range(3))
    light = 0.299 * r + 0.587 * g + 0.114 * b
    # (a wood as the build tells one: dark, or a green as blue as it is red)
    wood = (light < 62) | ((g > r + 4) & (b >= r - 2) & (light < 125))
    field = ~wood & (g > r + 3)
    shade = np.clip(0.9 + (light - 50) / 250, 0.85, 1.1)[..., None]
    level = np.clip((r + g + b) / GRASS.sum(), 0.82, 1.12)[..., None]
    out = np.where(wood[..., None], WOOD * shade, np.where(field[..., None], GRASS * level, rgb))
    lawn = painted(LAWNS, size, span, 0.0, 2.0)
    out = out * (1 - lawn) + GRASS * lawn
    name = path.with_name(path.stem + "_covers.jpg")
    Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8)).save(name, quality=88, optimize=True)
    print(f"{name.name}: {wood.mean():.0%} of it woods, {field.mean():.0%} fields")


def main():
    track = json.loads(TRACK.read_text(encoding="utf-8"))
    paved = [a["points"] for a in track["objects"]["areas"]]
    for name, half in FAR_LAND.items():
        far_covers(ROOT / "tools" / "reference" / "surroundings" / name, 2 * half, paved)
    span = track["satellite_span"]
    photo = Image.open(ROOT / track["satellite"]).convert("RGB")
    size = photo.width
    px = size / span  # pixels a metre
    rgb = np.asarray(photo).astype(np.float32)
    # what is paved beyond the kart tracks: the colour of the ground beside it
    under = painted(paved, size, span, BESIDE_M)
    rgb = rgb * (1 - under) + evened(rgb, 1 - np.minimum(under[..., 0] * 1.02, 1), 5.0, px) * under
    # the greens, to the grass's hue: as dark as they are in the fields, the woods' shade lit
    soft = np.stack([gaussian_filter(rgb[..., k], 1.5 * px) for k in range(3)], axis=-1)
    r, g, b = soft[..., 0], soft[..., 1], soft[..., 2]
    green = np.clip((g - r - 3) / 6, 0, 1)[..., None]
    level = np.clip(soft.sum(axis=-1) / GRASS.sum(), 0.82, 1.12)[..., None]
    rgb = rgb * (1 - green) + GRASS * level * green
    # the lawns, and the bare spot in them
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    own = evened(rgb, ((g > r + 6) & (g > b + 20)).astype(np.float32), EVEN_M, px)
    lawn = painted(LAWNS, size, span)
    rgb = rgb * (1 - lawn) + (GRASS * (1 - OWN) + own * OWN) * lawn
    earth = painted(EARTH, size, span)
    rgb = rgb * (1 - earth) + SOIL * earth
    Image.fromarray(np.clip(rgb + 0.5, 0, 255).astype(np.uint8)).save(OUT, optimize=True)
    print(f"{OUT.name}: {size} px, {(lawn > 0.5).sum() / px**2:.0f} m2 of it the tracks' grass")


if __name__ == "__main__":
    main()
