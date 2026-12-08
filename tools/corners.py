"""The corners of a layout, found from its AI line."""
import numpy as np


def corners(p, min_turn=25):
    """Runs of the line that keep turning the same way. Returns start, end, signed angle."""
    seg = np.roll(p, -1, 0) - p
    h = np.unwrap(np.arctan2(seg[:, 2], seg[:, 0]))
    win = 12                                    # samples either side
    rate = (np.roll(h, -win) - np.roll(h, win))
    rate[:win] = rate[win]; rate[-win:] = rate[-win - 1]
    turning = np.abs(rate) > np.radians(8)
    out, i, n = [], 0, len(p)
    while i < n:
        if turning[i]:
            j = i
            while j + 1 < n and turning[j + 1] and np.sign(rate[j + 1]) == np.sign(rate[i]):
                j += 1
            ang = np.degrees(h[j] - h[i])
            if abs(ang) >= min_turn:
                out.append((i, j, ang))
            i = j + 1
        else:
            i += 1
    return out
