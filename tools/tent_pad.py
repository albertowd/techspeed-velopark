"""The ground under the tent north of the pit building, level out past the tent's north edge (terrain/tent_pad.npz, a raster
edit after paddock_platform.npz).

The platform (paddock_platform.npz) is level under the tent only as far north as z 133, and falls half a metre in the metre
after: the tent's north end stood over the fall, its floor a slab out of the ground. The 2025 onboard (92 to 94 s) shows the
tent on level ground from the pit building to its north edge, the satellite picture that edge at z 134.4.

This edit adds what the platform lacks there, and nothing else: between the two pit lanes (PAD_X: neither lane's paving is
under it) the ground is as high as the platform is at the same x under the tent's middle (REF_Z), from the tent's south edge
to PAD_NORTH, then eased down to the ground as it was over NORTH_M (a grass bank), and over SIDE_M at its sides.

    python tools/tent_pad.py
"""

from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
TERRAIN = ROOT / "tools" / "reference" / "terrain"
PLATFORM = TERRAIN / "paddock_platform.npz"
OUT = TERRAIN / "tent_pad.npz"

PAD_X = (-47.3, -35.6)  # between the 1000's pit lane (west, its paving from -48.1) and the 1500's (east)
PAD_Z = (126.0, 135.4)  # from under the tent to a metre past its north edge
REF_Z = 131.0  # where the platform is level under the tent
SIDE_M = 0.8  # eased over this at its sides and its south (the ground there is the platform's already)
NORTH_M = 3.5  # and over this north of it: a grass bank, short of the store
CELL = 0.5


def ease(t):
    """1 at 0 down to 0 at 1, smoothly."""
    t = np.clip(t, 0.0, 1.0)
    return 1.0 - t * t * (3.0 - 2.0 * t)


def main():
    p = np.load(PLATFORM)
    px0, pz0, pc, pd = float(p["x0"]), float(p["z0"]), float(p["cell"]), p["d"].astype(float)

    def platform(x, z):
        """The platform's metres at points, read linearly."""
        i = np.clip((x - px0) / pc, 0, pd.shape[1] - 1.001)
        j = np.clip((z - pz0) / pc, 0, pd.shape[0] - 1.001)
        i0, j0 = np.floor(i).astype(int), np.floor(j).astype(int)
        a, b = i - i0, j - j0
        return (
            pd[j0, i0] * (1 - a) * (1 - b)
            + pd[j0, i0 + 1] * a * (1 - b)
            + pd[j0 + 1, i0] * (1 - a) * b
            + pd[j0 + 1, i0 + 1] * a * b
        )

    # (its cells on the platform's own, halved: the two read linearly add up to the level exactly)
    x0, x1 = np.floor(PAD_X[0] - SIDE_M - 1.0), np.ceil(PAD_X[1] + SIDE_M + 1.0)
    z0, z1 = np.floor(PAD_Z[0] - SIDE_M - 1.0), np.ceil(PAD_Z[1] + NORTH_M + 1.0)
    xs = np.arange(x0, x1 + 1e-6, CELL)
    zs = np.arange(z0, z1 + 1e-6, CELL)
    X, Z = np.meshgrid(xs, zs)
    target = platform(np.clip(X, PAD_X[0], PAD_X[1]), np.full_like(Z, REF_Z))
    w = (
        ease((PAD_X[0] - X) / SIDE_M)
        * ease((X - PAD_X[1]) / SIDE_M)
        * ease((PAD_Z[0] - Z) / SIDE_M)
        * ease((Z - PAD_Z[1]) / NORTH_M)
    )
    d = (np.maximum(target - platform(X, Z), 0.0) * w).astype(np.float32)
    d[np.abs(d) < 1e-4] = 0
    np.savez(OUT, x0=np.float64(x0), z0=np.float64(z0), cell=np.float64(CELL), d=d)
    j, i = np.unravel_index(d.argmax(), d.shape)
    print(
        f"{OUT.name}: {d.shape[1]} x {d.shape[0]} cells of {CELL} m from ({x0:.1f}, {z0:.1f}); raised up to {d.max():.2f} m "
        f"(at {xs[i]:.1f}, {zs[j]:.1f}), {int((d > 0.02).sum() * CELL * CELL)} m2 by more than 2 cm"
    )


if __name__ == "__main__":
    main()
