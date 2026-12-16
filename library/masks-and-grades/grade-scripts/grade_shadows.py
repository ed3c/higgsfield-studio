"""Deterministic shadow grade for a region. Usage:
python3 grade_shadows.py in.png out.png x0 y0 x1 y1 gamma knee [feather_px]
Darkens luma below knee (0-255) with gamma (>1 darker), keeps highlights; colour ratios preserved."""
import sys

import numpy as np
from PIL import Image


def grade(a, box, g, knee, feather=0):
    x0, y0, x1, y1 = box
    p = a[y0:y1, x0:x1]
    lum = (0.299 * p[..., 0] + 0.587 * p[..., 1] + 0.114 * p[..., 2]) / 255
    k = knee / 255
    curved = np.where(lum < k, np.clip(lum / k, 0, 1) ** g * k, lum)
    w = np.clip((k - lum) / (0.2 * k), 0, 1)
    new = lum * (1 - w) + curved * w
    if feather:
        fy = np.clip(np.arange(y1 - y0) / feather, 0, 1)[:, None]
        new = lum * (1 - fy) + new * fy
    s = np.where(lum > 1e-4, new / np.maximum(lum, 1e-4), 1)
    out = a.copy()
    out[y0:y1, x0:x1] = p * s[..., None]
    return np.clip(np.round(out), 0, 255).astype(np.uint8)


if __name__ == "__main__":
    i, o, x0, y0, x1, y1, g, knee = sys.argv[1:9]
    f = int(sys.argv[9]) if len(sys.argv) > 9 else 0
    a = np.asarray(Image.open(i).convert("RGB")).astype(float)
    Image.fromarray(grade(a, (int(x0), int(y0), int(x1), int(y1)), float(g), float(knee), f)).save(o)
