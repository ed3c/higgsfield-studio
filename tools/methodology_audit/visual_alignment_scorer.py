#!/usr/bin/env python3
"""Visual-to-Methodology Alignment Scorer and Scoreboard.

Measures how closely generated images match the quantitative look gates of the
methodology, and how far a new version moved away from the prior master (G13).

Gates measured from pixels:
  G1  single frame: no internal panel gutter and no letterbox/border band
  G2  near-black share (luma < 26): mid band 60-75 %, close band 35-55 %
  G3  highlight R-B (top 0.1 % luma): -3 .. +3
  G4  mid-tone R-B (luma 60-180): -5 .. +5
  G5  mean saturation <= 13 %
  G13 visible keyframe delta vs prior master(s): fails when the candidate is
      too close to a prior master. Multi-panel masters are split at their dark
      gutters and the candidate is compared with every panel. Similarity is the
      SSIM of 336x190 luminance plus the correlation of 16x16 block means.

Gates that need semantic judgement (G6 flush edge, G7 props, G8 sources,
G10 people/text, G11 hand traces, G12 anti-illustration) are reported as
NOT_MEASURED and must be checked by a human reviewer; the verdict is never PASS.

Alignment score 0-100 = weighted share of measured gates passed:
  G1 10, G2 15, G3 15, G4 15, G5 15, G13 30.

Usage:
  python3 visual_alignment_scorer.py IMAGE [IMAGE ...] --prior MASTER [MASTER ...]
      [--band mid|close] [--label NAME ...] [--json OUT.json] [--md OUT.md]
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Literal, Sequence

import numpy as np
from numpy.typing import NDArray
from PIL import Image

Band = Literal["mid", "close"]
Status = Literal["PASS", "FAIL", "NOT_MEASURED"]

NEAR_BLACK_LUMA = 26.0
BANDS: dict[str, tuple[float, float]] = {"mid": (60.0, 75.0), "close": (35.0, 55.0)}
G3_RANGE = (-3.0, 3.0)
G4_RANGE = (-5.0, 5.0)
G5_MAX = 13.0
# G13: "too close" when SSIM >= 0.62 and block correlation >= 0.28, or near-duplicate SSIM >= 0.80.
G13_SSIM_MIN = 0.62
G13_NCC_MIN = 0.28
G13_SSIM_DUP = 0.80
WEIGHTS: dict[str, int] = {"G1": 10, "G2": 15, "G3": 15, "G4": 15, "G5": 15, "G13": 30}
SEMANTIC_GATES = ("G6", "G7", "G8", "G10", "G11", "G12")

Arr = NDArray[np.float32]


@dataclass
class GateResult:
    gate: str
    status: Status
    value: float | None
    target: str
    note: str = ""


@dataclass
class ImageScore:
    label: str
    path: str
    size: list[int]
    score: float
    verdict: Literal["BLOCKED", "MEASURED_OK_PENDING_REVIEW"]
    gates: list[GateResult] = field(default_factory=list)
    g13_detail: list[dict[str, float | str]] = field(default_factory=list)


def load_rgb(path: str | Path) -> Arr:
    return np.asarray(Image.open(path).convert("RGB")).astype(np.float32)


def luma(rgb: Arr) -> Arr:
    return (0.2126 * rgb[..., 0] + 0.7152 * rgb[..., 1] + 0.0722 * rgb[..., 2]).astype(np.float32)


def _dark_runs(v: Arr, thr: float = 3.0) -> list[tuple[int, int]]:
    runs: list[tuple[int, int]] = []
    start: int | None = None
    for i, x in enumerate(v < thr):
        if x and start is None:
            start = i
        if (not x or i == len(v) - 1) and start is not None:
            runs.append((start, i if not x else i + 1))
            start = None
    return runs


def split_panels(img: Image.Image) -> tuple[list[Image.Image], list[tuple[int, int]], list[tuple[int, int]], int]:
    """Split at internal near-black gutters; also return gutter list and outer border thickness."""
    rgb = img.convert("RGB")
    L = luma(np.asarray(rgb).astype(np.float32))
    h, w = L.shape
    cols, rows = L.mean(0), L.mean(1)

    def inner(runs: list[tuple[int, int]], n: int) -> list[tuple[int, int]]:
        return [r for r in runs if r[0] > 0.03 * n and r[1] < 0.97 * n and (r[1] - r[0]) >= 2]

    vg, hg = inner(_dark_runs(cols), w), inner(_dark_runs(rows), h)

    def trim(v: Arr) -> tuple[int, int]:
        runs = _dark_runs(v)
        lo, hi = 0, len(v)
        if runs and runs[0][0] == 0:
            lo = runs[0][1]
        if runs and runs[-1][1] == len(v):
            hi = runs[-1][0]
        return lo, hi

    x0, x1 = trim(cols)
    y0, y1 = trim(rows)
    border = max(x0, w - x1, y0, h - y1)
    xs = [0] + [(a + b) // 2 for a, b in vg] + [w]
    ys = [0] + [(a + b) // 2 for a, b in hg] + [h]
    panels: list[Image.Image] = []
    for j in range(len(ys) - 1):
        for i in range(len(xs) - 1):
            xa, xb = max(xs[i], x0), min(xs[i + 1], x1)
            ya, yb = max(ys[j], y0), min(ys[j + 1], y1)
            if xb - xa > 0.1 * w and yb - ya > 0.1 * h:
                panels.append(rgb.crop((xa, ya, xb, yb)))
    return panels or [rgb], vg, hg, border


def _small(img: Image.Image, size: tuple[int, int] = (336, 190)) -> Arr:
    return luma(np.asarray(img.convert("RGB").resize(size, Image.LANCZOS)).astype(np.float32))


def _blocks(x: Arr, g: int = 16) -> Arr:
    h, w = x.shape
    bh, bw = h // g, w // g
    return x[: bh * g, : bw * g].reshape(g, bh, g, bw).mean((1, 3))


def _ncc(a: Arr, b: Arr) -> float:
    a = a - a.mean()
    b = b - b.mean()
    return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum() + 1e-9))


def _box(x: Arr, k: int = 7) -> Arr:
    p = np.pad(x, k // 2, mode="edge")
    c = np.pad(np.cumsum(np.cumsum(p, 0), 1), ((1, 0), (1, 0)))
    return ((c[k:, k:] - c[:-k, k:] - c[k:, :-k] + c[:-k, :-k]) / (k * k)).astype(np.float32)


def ssim(a: Arr, b: Arr) -> float:
    c1, c2 = 6.5025, 58.5225
    ma, mb = _box(a), _box(b)
    va, vb = _box(a * a) - ma * ma, _box(b * b) - mb * mb
    cab = _box(a * b) - ma * mb
    s = ((2 * ma * mb + c1) * (2 * cab + c2)) / ((ma * ma + mb * mb + c1) * (va + vb + c2))
    return float(s.mean())


def hist_intersection(a: Arr, b: Arr, bins: int = 64) -> float:
    ha, _ = np.histogram(a, bins=bins, range=(0, 256))
    hb, _ = np.histogram(b, bins=bins, range=(0, 256))
    return float(np.minimum(ha / ha.sum(), hb / hb.sum()).sum())


def measure_look(rgb: Arr, band: Band = "mid") -> list[GateResult]:
    L = luma(rgb)
    rb = rgb[..., 0] - rgb[..., 2]
    panels, vg, hg, border = split_panels(Image.fromarray(rgb.astype(np.uint8)))
    g1_ok = not vg and not hg and border <= 2
    out = [GateResult("G1", "PASS" if g1_ok else "FAIL", float(len(vg) + len(hg)),
                      "1 panel, no gutter, no border",
                      f"vertical gutters {len(vg)}, horizontal gutters {len(hg)}, border {border}px")]
    nb = float((L < NEAR_BLACK_LUMA).mean() * 100)
    lo, hi = BANDS[band]
    out.append(GateResult("G2", "PASS" if lo <= nb <= hi else "FAIL", round(nb, 2), f"{lo:g}-{hi:g}% ({band})"))
    hl = float(rb[L >= np.percentile(L, 99.9)].mean())
    out.append(GateResult("G3", "PASS" if G3_RANGE[0] <= hl <= G3_RANGE[1] else "FAIL", round(hl, 2), "-3..+3"))
    mm = (L >= 60) & (L <= 180)
    mid = float(rb[mm].mean()) if mm.any() else 0.0
    out.append(GateResult("G4", "PASS" if mm.any() and G4_RANGE[0] <= mid <= G4_RANGE[1] else "FAIL",
                          round(mid, 2), "-5..+5", f"mid-tone share {mm.mean() * 100:.1f}%"))
    mx = rgb.max(2)
    sat = float(np.where(mx > 0, (mx - rgb.min(2)) / np.maximum(mx, 1), 0).mean() * 100)
    out.append(GateResult("G5", "PASS" if sat <= G5_MAX else "FAIL", round(sat, 2), "<=13%"))
    return out


def measure_g13(cand: Image.Image, priors: Sequence[tuple[str, Image.Image]]) -> tuple[GateResult, list[dict[str, float | str]]]:
    cpanels = split_panels(cand)[0]
    detail: list[dict[str, float | str]] = []
    too_close = False
    for name, p in priors:
        for pi, pp in enumerate(split_panels(p)[0]):
            for cp in cpanels:
                a, b = _small(pp), _small(cp)
                s = ssim(a, b)
                n = _ncc(_blocks(a), _blocks(b))
                close = (s >= G13_SSIM_MIN and n >= G13_NCC_MIN) or s >= G13_SSIM_DUP
                too_close |= close
                detail.append({"prior": name, "prior_panel": pi, "ssim": round(s, 3), "block_ncc": round(n, 3),
                               "hist_intersection": round(hist_intersection(a, b), 3),
                               "block_mae": round(float(np.abs(_blocks(a) - _blocks(b)).mean()), 2),
                               "too_close": bool(close)})
    if not priors:
        return GateResult("G13", "NOT_MEASURED", None, "visible delta vs prior master", "no prior master given"), detail
    worst = max(detail, key=lambda d: float(d["ssim"]))
    note = (f"closest prior {worst['prior']} panel {worst['prior_panel']}: SSIM {worst['ssim']}, "
            f"block NCC {worst['block_ncc']}")
    if too_close:
        note = "FAIL G13 - no visible keyframe delta; " + note
    return GateResult("G13", "FAIL" if too_close else "PASS", float(worst["ssim"]),
                      f"not too close: SSIM < {G13_SSIM_MIN} or block NCC < {G13_NCC_MIN} (duplicate if SSIM >= {G13_SSIM_DUP})",
                      note), detail


def score_image(path: str | Path, priors: Sequence[tuple[str, Image.Image]], *, band: Band = "mid",
                label: str | None = None) -> ImageScore:
    rgb = load_rgb(path)
    gates = measure_look(rgb, band)
    g13, detail = measure_g13(Image.open(path).convert("RGB"), priors)
    gates.append(g13)
    for g in SEMANTIC_GATES:
        gates.append(GateResult(g, "NOT_MEASURED", None, "human review", "semantic gate; not measurable from pixels alone"))
    measured = [g for g in gates if g.gate in WEIGHTS and g.status != "NOT_MEASURED"]
    total_w = sum(WEIGHTS[g.gate] for g in measured)
    got = sum(WEIGHTS[g.gate] for g in measured if g.status == "PASS")
    score = round(100.0 * got / total_w, 1) if total_w else 0.0
    blocked = any(g.status == "FAIL" for g in gates)
    h, w = rgb.shape[:2]
    return ImageScore(label or Path(path).stem, str(path), [w, h], score,
                      "BLOCKED" if blocked else "MEASURED_OK_PENDING_REVIEW", gates, detail)


def scoreboard_markdown(results: Sequence[ImageScore], title: str = "Visual-to-Methodology Alignment Scoreboard") -> str:
    lines = [f"# {title}", "",
             "Verdict rule: any FAIL among measured gates -> BLOCKED. Semantic gates (G6, G7, G8, G10, G11, G12) "
             "are NOT_MEASURED here and need human review, so this tool never outputs PASS.", "",
             "| Candidate | Score /100 | Verdict | " + " | ".join(WEIGHTS) + " |",
             "|---|---|---|" + "---|" * len(WEIGHTS)]
    for r in results:
        cells = []
        for gname in WEIGHTS:
            g = next(x for x in r.gates if x.gate == gname)
            v = "" if g.value is None else (f" {g.value:g}" + ("%" if gname in ("G2", "G5") else ""))
            cells.append(("✓" if g.status == "PASS" else "✗" if g.status == "FAIL" else "–") + v)
        lines.append(f"| {r.label} | {r.score:g} | {r.verdict} | " + " | ".join(cells) + " |")
    lines += ["", "## G13 detail (candidate vs prior master panels)", "",
              "| Candidate | Prior | Prior panel | SSIM | Block NCC | Hist. intersection | Block MAE | Too close |",
              "|---|---|---|---|---|---|---|---|"]
    for r in results:
        for d in r.g13_detail:
            lines.append(f"| {r.label} | {d['prior']} | {d['prior_panel']} | {d['ssim']} | {d['block_ncc']} | "
                         f"{d['hist_intersection']} | {d['block_mae']} | {'yes' if d['too_close'] else 'no'} |")
    lines += ["", "## Failures", ""]
    for r in results:
        fails = [f"{g.gate} ({g.note or ''} value {g.value}, target {g.target})".replace("( value", "(value")
                 for g in r.gates if g.status == "FAIL"]
        lines.append(f"- **{r.label}**: " + ("; ".join(fails) if fails else "no measured failure"))
    return "\n".join(lines) + "\n"


def main(argv: Sequence[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("images", nargs="+")
    ap.add_argument("--prior", nargs="*", default=[])
    ap.add_argument("--band", choices=["mid", "close"], default="mid")
    ap.add_argument("--label", nargs="*")
    ap.add_argument("--json")
    ap.add_argument("--md")
    ap.add_argument("--title", default="Visual-to-Methodology Alignment Scoreboard")
    a = ap.parse_args(argv)
    priors = [(Path(p).stem, Image.open(p).convert("RGB")) for p in a.prior]
    labels = a.label or [None] * len(a.images)
    results = [score_image(p, priors, band=a.band, label=lb) for p, lb in zip(a.images, labels)]
    md = scoreboard_markdown(results, a.title)
    if a.md:
        Path(a.md).write_text(md, encoding="utf-8")
    if a.json:
        Path(a.json).write_text(json.dumps([asdict(r) for r in results], indent=1), encoding="utf-8")
    print(md)
    return 1 if any(r.verdict == "BLOCKED" for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
