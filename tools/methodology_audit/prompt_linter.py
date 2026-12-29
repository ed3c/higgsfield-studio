#!/usr/bin/env python3
"""Prompt / library linter for the methodology library.

Mechanically enforces the text rules that used to live only as prose:
length, lock placement, reference-token declaration, single-frame structure,
layered (L1/L2/L3) structure, banned industrial / drift nouns, de-identification
and secret / private-path hygiene.

Usage:
  python3 prompt_linter.py FILE [FILE ...] [--profile auto|prompt|keyframe|i2v|library]
                          [--layer auto|L1|L2|L3] [--names PRIVATE_REGEX_FILE]
                          [--require-tone-targets] [--json]

Profiles:
  prompt    generic generation prompt (length, token and hygiene checks)
  keyframe  single-frame still prompt (adds single-frame and layer locks)
  i2v       short image-to-video prompt (still-image structure checks skipped)
  library   markdown library document (hygiene only)
  auto      library for .md files, i2v when the text is short and has no
            IMAGE REGISTER, keyframe when SINGLE FRAME LOCK is present,
            otherwise prompt

Protected-name lists are private and never stored in the repository; pass one
with --names. Exit code 1 when any check fails.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, Literal, Sequence

Profile = Literal["auto", "prompt", "keyframe", "i2v", "library"]
Layer = Literal["auto", "L1", "L2", "L3"]

MAX_CHARS = 12000
HARD_MAX_CHARS = 16384
LOCK_WINDOW = 3000


@dataclass(frozen=True)
class Finding:
    check: str
    status: Literal["PASS", "FAIL", "SKIP"]
    detail: str
    fix: str = ""


# --- banned vocabularies (generic nouns only; no personal or artist names) ---
INDUSTRIAL = re.compile(
    r"warehouse|factor(?:y|ies)|industrial|truss|sawtooth|\brust|bolt|anchor|\bslab|workshop|"
    r"machine|\bmill\b|\bracks?\b|\bracking|\brails?\b|polycarbonate|corrugated|work lamp|"
    r"work light|scaffold|girder|\bgates?\b|\bweeds?\b|puddle|turmeric|cinnabar|ochre|"
    r"honey-brown|\bteak|tungsten|amber|terracotta|\byard\b|freight|forklift|concrete|"
    r"construction|work in progress|mid-conversion|(?<![Nn]o )warm(?! brown)|steel(?! reed)",
    re.I,
)
OLD_SETTING = re.compile(
    r"weaving shed|weaving hall|weaving mill|textile mill|1960|cast-iron column|white-enamel|"
    r"enamel conical|winter-monsoon|\bno rain\b|grimy north-light|bolt holes with grey lint|"
    r"cardboard yarn",
    re.I,
)
TECH_CLICHE = re.compile(
    r"\brobots?\b|\bservers?\b|data cent(?:er|re)s?|\bhologra|\bneon\b|\bcyber|\bglitch|"
    r"\bscreens?\b(?! light)|\bcircuit|\bLED\b|progress bar|\bdigit(?:al|s) (?:rain|code)|"
    r"\bmatrix\b|\bAI\b",
)
STYLE_OF = re.compile(r"\b(?:in the style of|style of|inspired by|à la)\b", re.I)
PRIVATE_ALIAS = re.compile(r"\b" + "D" + "ib" + r"\b", re.I)
REPEATED_WORD = re.compile(r"\b(\w+)\s+\1\b", re.I)

# panel-position words that only make sense on a multi-panel sheet
PANEL_WORDS = re.compile(
    r"\b(?:left|centre|center|right|middle|top|bottom)\s+(?:panel|third)\b|"
    r"\bpanel\s+[123]\b|\bP[123]\b(?!\w)|\bthree[- ]panel|\btriptych layout|\bLAYOUT LOCK\b",
    re.I,
)
NEGATED_BEFORE = re.compile(r"(?:\bno|\bnot|\bnever|\bwithout|\bzero)\s+(?:\w+\s+){0,3}$", re.I)

PERCENTAGE = r"\b\d+(?:\.\d+)?\s*(?:%|percent\b)"
LUMA_CUTOFF = re.compile(
    r"\b(?:luma\s*(?:(?:below|under)\s+|<\s*)|(?:below|under)\s+(?:8-bit\s+)?luma\s+)\d+(?:\.\d+)?\b",
    re.I,
)
CHANNEL_DIFFERENCE = re.compile(r"\b(?:R\s*[-−–]\s*B|red\s+minus\s+blue)\b", re.I)
CHANNEL_BOUND = re.compile(
    r"(?:[−-]\s*\d+(?:\.\d+)?\s*(?:to|and|[–—/])\s*\+?\s*\d+(?:\.\d+)?|"
    r"(?:±|\+/-|≤|<=|at most|no more than)\s*\d+(?:\.\d+)?)",
    re.I,
)
CHANNEL_SCOPES = {
    "highlights": re.compile(r"\b(?:brightest|highlights?)\b", re.I),
    # The explicit luma band is also used for G4 by the image scorer.
    "midtones": re.compile(r"\bmid[- ]?tones?\b|\bluma\s+60\s*(?:[-−–—]|to)\s*180\b", re.I),
}
FRAME_SATURATION = r"\b(?:(?:mean|average|overall|global|full[- ]frame|frame|image)\s+)+saturation\b"
SATURATION_TARGET = re.compile(
    rf"{FRAME_SATURATION}[^,.;%]{{0,32}}?{PERCENTAGE}|{PERCENTAGE}\s+{FRAME_SATURATION}",
    re.I,
)


HYGIENE: list[tuple[str, re.Pattern[str], str]] = [
    ("H1 private workspace path", re.compile(r"/workspace/|/home/[a-z0-9_-]+/|/mnt/[a-z]"),
     "replace the local path with a repository-relative path"),
    ("H2 UUID", re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I),
     "remove the job/account UUID; keep it in the private log"),
    ("H3 drive file id or link", re.compile(r"(?:drive|docs)\.google\.com/\S+|(?<![\w./-])(?=[A-Za-z0-9_-]{28,44}(?![\w-]))(?=[A-Za-z0-9_-]*\d)(?=[A-Za-z0-9_-]*[A-Z])(?=[A-Za-z0-9_-]*[a-z])[A-Za-z0-9_-]{28,44}"),
     "remove the Drive id/link; Drive locations stay in the private log"),
    ("H4 secret or key", re.compile(r"\bsk-[A-Za-z0-9_-]{16,}|\bAKIA[0-9A-Z]{16}\b|\bghp_[A-Za-z0-9]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|\b(?:api[_-]?key|secret|token|password)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{12,}", re.I),
     "remove the credential; never commit keys, tokens or credentials.json"),
    ("H5 quote reference", re.compile(r"\bquote:[A-Za-z0-9_-]{8,}"),
     "remove the quote reference; keep it in the private cost log"),
]


def _hits(pattern: re.Pattern[str], text: str) -> list[str]:
    return sorted({m.group(0) for m in pattern.finditer(text)})


def _positive_hits(pattern: re.Pattern[str], text: str) -> list[str]:
    out: list[str] = []
    for m in pattern.finditer(text):
        if NEGATED_BEFORE.search(text[max(0, m.start() - 40): m.start()]):
            continue
        out.append(m.group(0))
    return sorted(set(out))


def tone_target_findings(text: str) -> list[Finding]:
    """Check explicit quantitative specifications; image measurement is a separate check."""
    statements = re.split(r"(?<=[.!?])\s+|;\s*|\n+", text)
    quantified_scopes = set()
    for statement in statements:
        if not CHANNEL_DIFFERENCE.search(statement):
            continue
        scopes = {name for name, pattern in CHANNEL_SCOPES.items() if pattern.search(statement)}
        if len(CHANNEL_BOUND.findall(statement)) >= len(scopes):
            quantified_scopes.update(scopes)
    checks = (
        ("G2 near-black coverage", any(
            LUMA_CUTOFF.search(statement) and re.search(PERCENTAGE, statement, re.I)
            for statement in statements
        ), "specify a percentage of the frame below an explicit luma cutoff"),
        ("G3 highlight channel difference", "highlights" in quantified_scopes,
         "specify a numeric red-minus-blue bound for highlights"),
        ("G4 midtone channel difference", "midtones" in quantified_scopes,
         "specify a numeric red-minus-blue bound for midtones"),
        ("G5 saturation", any(SATURATION_TARGET.search(statement) for statement in statements),
         "specify a percentage limit for mean frame saturation"),
    )
    return [Finding(f"TONE {name}", "PASS" if present else "FAIL", "", "" if present else fix)
            for name, present, fix in checks]


def detect_profile(path: str, text: str) -> Profile:
    if path.endswith(".md"):
        return "library"
    if "SINGLE FRAME LOCK" in text:
        return "keyframe"
    if len(text) < 3000 and "IMAGE REGISTER" not in text:
        return "i2v"
    return "prompt"


def detect_layer(text: str) -> Layer | None:
    m = re.search(r"\bLAYER\s*([123])\b", text[:400])
    return f"L{m.group(1)}" if m else None  # type: ignore[return-value]


def lint_text(
    text: str,
    *,
    path: str = "",
    profile: Profile = "auto",
    layer: Layer = "auto",
    names: str | None = None,
    require_tone_targets: bool = False,
) -> list[Finding]:
    if profile == "auto":
        profile = detect_profile(path, text)
    out: list[Finding] = []

    def add(check: str, ok: bool, detail: str = "", fix: str = "") -> None:
        out.append(Finding(check, "PASS" if ok else "FAIL", detail, "" if ok else fix))

    def skip(check: str, why: str) -> None:
        out.append(Finding(check, "SKIP", why))

    # ---- hygiene: every profile ----
    for name, pat, fix in HYGIENE:
        h = _hits(pat, text)
        add(name, not h, f"{len(h)} hit(s)" + (f": {', '.join(h[:3])}" if h and not name.startswith('H4') else ""), fix)
    h = _hits(PRIVATE_ALIAS, text)
    add("D1 private alias", not h, f"{len(h)} hit(s)", "remove the private alias; describe the reference by its measurable traits")
    if names:
        h = _hits(re.compile(names, re.I), text)
        add("X2 protected names", not h, f"{len(h)} hit(s)", "replace each protected name with a description of the visible trait")
    else:
        skip("X2 protected names", "no --names list given (list stays private)")

    if require_tone_targets:
        out.extend(tone_target_findings(text))

    if profile == "library":
        return out

    # ---- prompt profiles ----
    n = len(text)
    add("L1 length <= 12000", n <= MAX_CHARS, f"len={n} (hard max {HARD_MAX_CHARS})",
        f"cut {max(0, n - MAX_CHARS)} characters; merge repeated locks")
    h = _hits(INDUSTRIAL, text)
    add("IND banned industrial/drift nouns", not h, f"{len(h)} hit(s): {', '.join(h[:6])}" if h else "0 hits",
        "rewrite without these nouns (e.g. 'rack focus' -> 'focus shift', 'amber' -> describe the colour by neutrality)")
    h = _hits(OLD_SETTING, text)
    add("OLD retired setting words", not h, f"{len(h)} hit(s): {', '.join(h[:6])}" if h else "0 hits",
        "delete the retired setting phrase and describe the current setting positively")
    h = _hits(STYLE_OF, text)
    add("D2 no style-of attribution", not h, f"{len(h)} hit(s)", "describe the visual trait instead of attributing a style")
    h = _positive_hits(TECH_CLICHE, text)
    add("AC anti-illustration tech nouns", not h, f"{len(h)} hit(s): {', '.join(h[:6])}" if h else "0 hits",
        "remove the tech/sci-fi noun; express the idea through space, light, material or time traces")
    h = [m.group(0) for m in REPEATED_WORD.finditer(text) if not m.group(1).isdigit()]
    add("DUP no duplicated word", not h, f"{len(h)} hit(s): {', '.join(sorted(set(h))[:4])}" if h else "0 hits",
        "delete the duplicated word left by a mechanical patch")
    add("PH no placeholder braces", not re.search(r"\{[^{}\n]{1,40}\}|\bTBD\b|\bTODO\b|\[PLACEHOLDER\]", text),
        "", "fill or delete the placeholder before submitting")

    toks = set(re.findall(r"<<<([^<>]+)>>>", text))
    decl = {m.group(1) for ln in text.splitlines() for m in [re.match(r"\s*(?:[-*]\s*)?<<<([^<>]+)>>>", ln)] if m}
    unclosed = len(re.findall(r"<<<", text)) != len(re.findall(r">>>", text))
    missing = sorted(toks - decl)
    add("L3 every <<<>>> token declared", not missing and not unclosed,
        ("unclosed token brackets; " if unclosed else "") + (f"undeclared: {missing}" if missing else "all declared"),
        "add a declaration line starting with the token (<<<id>>> ROLE / SCOPE / STRENGTH) or remove the token")
    add("L5 no raw @Image/@Video", not re.search(r"@\s?(Image|Video)\s?\d", text), "",
        "replace @ImageN/@VideoN with a declared <<<>>> token")

    if profile == "i2v":
        skip("L2 lock in first 3000", "i2v profile")
        skip("SF single-frame structure", "i2v profile")
        skip("LY layer structure", "i2v profile")
        return out

    add("L2 a LOCK in first 3000", bool(re.search(r"LOCK|RULE FIRST", text[:LOCK_WINDOW])), "",
        "move the IMAGE REGISTER / SINGLE FRAME LOCK / PALETTE LOCK block into the first 3000 characters")
    add("L11 no-text clause", bool(re.search(r"no text|watermark", text, re.I)), "",
        "add 'NO text, letters, numbers, labels or watermark' to the NEVER line")

    if profile == "keyframe":
        add("SF1 SINGLE FRAME LOCK present", "SINGLE FRAME LOCK" in text, "",
            "add: SINGLE FRAME LOCK (HARD LOCK): EXACTLY ONE continuous full-frame image, no panels, no split image, no diptych, no triptych, no gutters, no frame lines, no borders.")
        ph = _positive_hits(PANEL_WORDS, text)
        add("SF2 no multi-panel wording", not ph, f"{len(ph)} hit(s): {', '.join(ph[:5])}" if ph else "0 hits",
            "delete panel-position words carried over from the three-panel sheet template")
    else:
        skip("SF1 SINGLE FRAME LOCK present", "generic prompt profile")
        skip("SF2 no multi-panel wording", "generic prompt profile")

    lyr: str | None = detect_layer(text) if layer == "auto" else layer
    if profile == "keyframe" and lyr:
        add("LY1 layer header", bool(re.search(rf"\bLAYER\s*{lyr[1]}\b", text[:400])), f"layer={lyr}",
            f"start the prompt with 'LAYER {lyr[1]} ...'")
        if lyr == "L1":
            add("LY2 L1 element study", bool(re.search(r"close study of one installation|element study", text, re.I)), "",
                "state that L1 is a close study of one installation only")
            bad = [w for w in ("dust arcs", "worn path") if _positive_hits(re.compile(rf"\b{w}", re.I), text)]
            add("LY3 L1 has no background floor layer", not bad, f"background-only traces present: {bad}" if bad else "",
                "move floor-wide swept arcs / worn path to L2; L1 keeps only traces on the installation")
        elif lyr == "L2":
            add("LY2 L2 empty shell", bool(re.search(r"no installation", text, re.I)), "",
                "state 'no installation' in L2; the background shell contains no device")
            add("LY3 L2 single opening light", bool(re.search(r"one square ceiling opening", text, re.I)), "",
                "name the one square ceiling opening as the only light in L2")
            add("LY4 L2 no daylight wording at night", not re.search(r"\bdaylight from\b", text, re.I), "",
                "replace 'daylight from' with 'soft cool neutral light from' so the night interior stays dark")
        elif lyr == "L3":
            add("LY2 L3 contains installation", bool(re.search(r"bell lamp", text, re.I)) and bool(re.search(r"water plane", text, re.I)), "",
                "L3 must contain the L1 installation (bell lamp and water plane)")
            add("LY3 L3 contains background floor layer", bool(re.search(r"swept", text, re.I)) and bool(re.search(r"worn path|two-state", text, re.I)), "",
                "L3 must contain the L2 floor time layer (swept arcs and worn-path boundary)")
    else:
        skip("LY layer structure", "no LAYER header")
    return out


def lint_file(path: Path, **kw: object) -> list[Finding]:
    return lint_text(path.read_text(encoding="utf-8"), path=str(path), **kw)  # type: ignore[arg-type]


def main(argv: Sequence[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--profile", default="auto", choices=["auto", "prompt", "keyframe", "i2v", "library"])
    ap.add_argument("--layer", default="auto", choices=["auto", "L1", "L2", "L3"])
    ap.add_argument("--names")
    ap.add_argument("--require-tone-targets", action="store_true",
                    help="require quantitative G2–G5 prompt specifications")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    names = Path(a.names).read_text(encoding="utf-8").strip() if a.names else None
    report = {}
    failed = 0
    for f in a.files:
        res = lint_file(Path(f), profile=a.profile, layer=a.layer, names=names,
                        require_tone_targets=a.require_tone_targets)
        report[f] = [asdict(r) for r in res]
        bad = [r for r in res if r.status == "FAIL"]
        failed += bool(bad)
        if not a.json:
            print(f"== {f}: {'FAIL' if bad else 'PASS'} ({sum(r.status=='PASS' for r in res)} PASS / {len(bad)} FAIL / {sum(r.status=='SKIP' for r in res)} SKIP)")
            for r in res:
                if r.status != "PASS":
                    print(f"  {r.status:4} {r.check} {r.detail}" + (f" -> fix: {r.fix}" if r.fix else ""))
    if a.json:
        print(json.dumps(report, indent=1, ensure_ascii=False))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
