"""Draw Assetto Corsa's map of each layout, the one its track map app shows: python tools/ac_map.py [layout ...]
(all of them where none is named). Writes source/track/<layout>/map.png and data/map.ini from the layout's lines
and timing gates in track.json: the lap in white with its start line and its sectors' lines. Drawn x
across and z down, as the game reads it. Run it again when a layout's lines or timing gates change, then build
the track."""
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRACK = os.path.join(ROOT, 'tools', 'reference', 'track.json')
OUT = os.path.join(ROOT, 'source', 'track')
METRES = .5           # metres a pixel (SCALE_FACTOR)
MARGIN = 20           # metres round the lap
WIDTH = 18            # pixels: the lap's width
PIT_WIDTH = 0         # pixels: the pit lane's (0: not drawn)
NAMES = 20            # pixels: the size of the start's and the sectors' names
EDGE = 1.5            # pixels: the dark edge round both, to read over any picture
FINE = 4              # drawn this many times larger, then reduced: smooth edges
WHITE, GREY, DARK, YELLOW = (255, 255, 255, 255), (153, 153, 153, 255), (0, 0, 0, 255), (255, 190, 30, 255)


def line(curve, closed, steps=24):
    """A line's points (x, z) along its Bezier curve."""
    out = []
    t = np.linspace(0, 1, steps, endpoint=False)[:, None]
    for a, b in zip(curve, curve[1:] + curve[:1] if closed else curve[1:], strict=False):
        p, q = np.array(a['p']), np.array(b['p'])
        u, v = p + a['out'], q + b['in']
        out.append((1 - t) ** 3 * p + 3 * (1 - t) ** 2 * t * u + 3 * (1 - t) * t ** 2 * v + t ** 3 * q)
    out.append(np.array([(curve[0] if closed else curve[-1])['p']]))
    return np.vstack(out)


def stroke(d, pts, width, colour):
    """A round line through pts, pixels."""
    d.line([tuple(p) for p in pts], fill=colour, width=round(width))
    for x, y in pts:
        d.ellipse((x - width / 2, y - width / 2, x + width / 2, y + width / 2), fill=colour)


def font(size):
    for name in ('arialbd.ttf', 'DejaVuSans-Bold.ttf'):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default(size)


def crossing(gate, lap):
    """Where the lap crosses a timing gate, and the lap's way there."""
    a, b = (np.array([gate[s]['x'], gate[s]['z']]) for s in ('left', 'right'))
    way = b - a
    off = (lap - a) @ np.array([-way[1], way[0]])
    u = (lap - a) @ way / (way @ way)
    i = next(i for i in range(len(lap) - 1) if off[i] * off[i + 1] <= 0 and 0 <= u[i] <= 1)
    ahead = lap[i + 1] - lap[i]
    return (lap[i] + lap[i + 1]) / 2, ahead / np.hypot(*ahead)


def gates(d, layout, lap, px):
    """The start line, chequered, and the sectors' lines, yellow, across the lap, each with its name beside it."""
    every = px(lap)
    f = font(NAMES * FINE)
    taken = []
    for gate, name in zip(layout['timing'], ('START', 'S2', 'S3'), strict=False):
        at, ahead = crossing(gate, lap)
        at, across = px(at), np.array([-ahead[1], ahead[0]])
        half, colour = (WIDTH / 2 + 3) * FINE, WHITE if name == 'START' else YELLOW
        box = [at + across * half * i + ahead * 2.5 * FINE * j for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        d.polygon([tuple(p) for p in box], fill=colour, outline=DARK, width=FINE)
        if name == 'START':
            n = 6
            for i in range(n):
                for j in (0, 1):
                    if (i + j) % 2:
                        c = [at + across * half * (2 * (i + u) / n - 1) + ahead * 2.5 * FINE * (j + v - 1)
                             for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))]
                        d.polygon([tuple(p) for p in c], fill=DARK)
        # (its name where it covers least of the lap and no other name, nearest first)
        w, h = d.textlength(name, font=f) / 2 + 4 * FINE, (NAMES / 2 + 2.5) * FINE
        best = None
        for far in range(round(WIDTH / 2) + 11, 80, 4):
            for t in range(16):
                c = at + np.array([np.cos(t * np.pi / 8), np.sin(t * np.pi / 8)]) * far * FINE
                edge = WIDTH / 2 * FINE + 3 * FINE
                on = np.sum((np.abs(every[:, 0] - c[0]) < w + edge) & (np.abs(every[:, 1] - c[1]) < h + edge))
                on += 1000 * sum(abs(c[0] - q[0]) < w + q[2] and abs(c[1] - q[1]) < h + q[3] for q in taken)
                on += 1000 * (c[0] < w or c[1] < h or c[0] > d.im.size[0] - w or c[1] > d.im.size[1] - h)
                if best is None or on * 100 + far < best[0]:
                    best = (on * 100 + far, c)
        c = best[1]
        taken.append((*c, w, h))
        d.rounded_rectangle((c[0] - w, c[1] - h, c[0] + w, c[1] + h), 4 * FINE, fill=DARK, outline=colour, width=FINE)
        d.text(tuple(c), name, font=f, fill=colour, anchor='mm')


def draw(layout):
    """A layout's map and what its map.ini says."""
    lap = line(layout['lines']['fast']['curve'], True)
    pit = line(layout['lines']['pit']['curve'], False) if PIT_WIDTH else lap[:0]
    every = np.vstack([lap, pit])
    low, size = every.min(0) - MARGIN, np.ceil(np.ptp(every, axis=0) + 2 * MARGIN)

    def px(p):
        return (np.asarray(p) - low) / METRES * FINE

    im = Image.new('RGBA', tuple(int(v) for v in size / METRES * FINE), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for pts, width, colour in ((pit, PIT_WIDTH, GREY), (lap, WIDTH, WHITE)):
        if len(pts):
            stroke(d, px(pts), (width + 2 * EDGE) * FINE, DARK)
            stroke(d, px(pts), width * FINE, colour)
    gates(d, layout, lap, px)
    im = im.resize((im.width // FINE, im.height // FINE), Image.Resampling.LANCZOS)
    ini = {'WIDTH': f'{size[0]:g}', 'HEIGHT': f'{size[1]:g}', 'MARGIN': MARGIN, 'SCALE_FACTOR': METRES, 'MAX_SIZE': 1600,
           'X_OFFSET': f'{-low[0]:.3f}', 'Z_OFFSET': f'{-low[1]:.3f}', 'DRAWING_SIZE': 10}
    return im, ini


def main():
    with open(TRACK, encoding='utf-8') as f:
        layouts = json.load(f)['objects']['layouts']
    for name in sys.argv[1:] or layouts:
        im, ini = draw(layouts[name])
        os.makedirs(os.path.join(OUT, name, 'data'), exist_ok=True)
        im.save(os.path.join(OUT, name, 'map.png'))
        with open(os.path.join(OUT, name, 'data', 'map.ini'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('[PARAMETERS]\n' + ''.join(f'{k}={v}\n' for k, v in ini.items()))
        print(name, im.size, ini)


if __name__ == '__main__':
    main()
