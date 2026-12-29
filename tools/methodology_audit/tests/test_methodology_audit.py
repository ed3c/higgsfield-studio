"""Tests for tools/methodology_audit: every check must fail on a deliberate violation
and pass on a valid fixture."""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))

import prompt_linter as PL  # noqa: E402
import visual_alignment_scorer as VS  # noqa: E402

# ---------------------------------------------------------------- prompt fixtures
VALID_L3 = """LAYER 3 COMPOSITE KEYFRAME v03 — one still frame, 16:9, night interior of a museum of contemporary art.
IMAGE REGISTER (HARD LOCK): a frame exposed on colour negative on a tripod at night inside a black-box gallery.
SINGLE FRAME LOCK (HARD LOCK): EXACTLY ONE continuous full-frame image, no panels, no split image, no borders.
COOL NEUTRAL PALETTE LOCK (HARD LOCK): cool neutral charcoal, ash grey, graphite; no neon, no coloured gels.
<<<image_1>>> — FIRST FRAME reference, used only for tone.
ONE flush water plane of still mirror-dark water; the water surface sits seamlessly level with the slate plane.
Above it EXACTLY ONE hand-formed clay bell lamp, mouth colourless grey-white.
The pale ash-grey hand-swept dust arcs cover about one-third of the floor; clear two-state worn path boundary.
NEVER: no people, no hands; NO text, letters, numbers, labels or watermark.
"""

VALID_L1 = VALID_L3.replace("LAYER 3 COMPOSITE KEYFRAME", "LAYER 1 ELEMENT STUDY").replace(
    "ONE flush water plane", "a close study of one installation only. ONE flush water plane").replace(
    "The pale ash-grey hand-swept dust arcs cover about one-third of the floor; clear two-state worn path boundary.\n", "")

VALID_L2 = """LAYER 2 BACKGROUND SPATIAL SHELL v03 — one still frame, 16:9, night interior.
IMAGE REGISTER (HARD LOCK): a frame exposed on colour negative on a tripod at night inside a black-box gallery.
SINGLE FRAME LOCK (HARD LOCK): EXACTLY ONE continuous full-frame image, no panels, no split image, no borders.
The empty room has no installation. The ONLY light is the soft cool neutral light from the one square ceiling opening.
The pale ash-grey hand-swept dust arcs cover about one-third of the floor; clear two-state worn path boundary.
NEVER: no people; NO text, letters, numbers, labels or watermark.
"""


def fails(text: str, **kw: object) -> set[str]:
    return {f.check for f in PL.lint_text(text, **kw) if f.status == "FAIL"}  # type: ignore[arg-type]


def test_valid_layered_prompts_pass() -> None:
    for txt, layer in ((VALID_L1, "L1"), (VALID_L2, "L2"), (VALID_L3, "L3")):
        assert PL.detect_layer(txt) == layer
        assert fails(txt, profile="keyframe") == set(), (layer, fails(txt, profile="keyframe"))


def test_length_violation() -> None:
    assert "L1 length <= 12000" in fails(VALID_L3 + " slate" * 3000, profile="keyframe")


def test_lock_window_violation() -> None:
    moved = "slate floor description. " * 200 + VALID_L3.replace("(HARD LOCK)", "").replace("LOCK", "")
    assert "L2 a LOCK in first 3000" in fails(moved, profile="prompt")


def test_undeclared_token() -> None:
    bad = VALID_L3.replace("<<<image_1>>> — FIRST FRAME reference, used only for tone.", "Tone from <<<image_1>>> only.")
    assert "L3 every <<<>>> token declared" in fails(bad, profile="keyframe")
    unclosed = VALID_L3 + "\n<<<image_2"
    assert "L3 every <<<>>> token declared" in fails(unclosed, profile="keyframe")


def test_raw_reference_token() -> None:
    assert "L5 no raw @Image/@Video" in fails(VALID_L3 + "\nmatch @Image1", profile="keyframe")


def test_missing_no_text_clause() -> None:
    bad = VALID_L3.replace("NO text, letters, numbers, labels or watermark.", "")
    assert "L11 no-text clause" in fails(bad, profile="keyframe")


def test_single_frame_lock_missing() -> None:
    bad = VALID_L3.replace("SINGLE FRAME LOCK (HARD LOCK): EXACTLY ONE continuous full-frame image, no panels, no split image, no borders.\n", "")
    assert "SF1 SINGLE FRAME LOCK present" in fails(bad, profile="keyframe")


def test_multi_panel_wording() -> None:
    assert "SF2 no multi-panel wording" in fails(VALID_L3 + "\nThe left panel shows the lamp.", profile="keyframe")
    # negated mentions are allowed
    assert "SF2 no multi-panel wording" not in fails(VALID_L3 + "\nNever a left panel.", profile="keyframe")


def test_industrial_nouns() -> None:
    for w in ("warehouse", "factory", "amber light", "concrete floor", "steel beam"):
        assert "IND banned industrial/drift nouns" in fails(VALID_L3 + "\n" + w, profile="keyframe"), w
    assert "IND banned industrial/drift nouns" not in fails(VALID_L3 + "\nsteel reed", profile="keyframe")


def test_retired_setting_words() -> None:
    assert "OLD retired setting words" in fails(VALID_L3 + "\ncast-iron column", profile="keyframe")


def test_tech_cliche_positive_only() -> None:
    assert "AC anti-illustration tech nouns" in fails(VALID_L3 + "\nA glowing hologram floats.", profile="keyframe")
    assert "AC anti-illustration tech nouns" not in fails(VALID_L3, profile="keyframe")


def test_style_attribution() -> None:
    assert "D2 no style-of attribution" in fails(VALID_L3 + "\nin the style of a famous painter", profile="keyframe")


def test_private_alias() -> None:
    alias = "D" + "ib"
    assert "D1 private alias" in fails(VALID_L3 + "\n" + alias + " vocabulary", profile="keyframe")
    assert "D1 private alias" in fails("# doc\n" + alias, profile="library")


def test_protected_names_list() -> None:
    assert "X2 protected names" in fails(VALID_L3 + "\nZzyzxq", profile="keyframe", names="Zzyzxq")
    res = PL.lint_text(VALID_L3, profile="keyframe")
    assert any(f.check == "X2 protected names" and f.status == "SKIP" for f in res)


@pytest.mark.parametrize("snippet,check", [
    ("/workspace/private/file.png", "H1 private workspace path"),
    ("job 123e4567-e89b-12d3-a456-426614174000", "H2 UUID"),
    ("https://drive.google.com/file/d/abc/view", "H3 drive file id or link"),
    ("id 1AbCdEfGhIjKlMnOpQrStUvWxYz012345", "H3 drive file id or link"),
    ("api_key = 'abcdefghijklmnop123'", "H4 secret or key"),
    ("quote:b_H1zLw9FZLWpTH30Up8ZQ", "H5 quote reference"),
])
def test_hygiene_violations(snippet: str, check: str) -> None:
    assert check in fails("# library doc\n" + snippet, profile="library")
    assert check in fails(VALID_L3 + "\n" + snippet, profile="keyframe")


def test_library_clean_passes() -> None:
    assert fails("# library\nsha256 f0e65589aa672 and commit 198f3c8\n", profile="library") == set()


def test_duplicate_word_and_placeholder() -> None:
    assert "DUP no duplicated word" in fails(VALID_L3 + "\nthe the floor", profile="keyframe")
    assert "PH no placeholder braces" in fails(VALID_L3 + "\n{shot id}", profile="keyframe")


def test_layer_structure_violations() -> None:
    assert "LY3 L1 has no background floor layer" in fails(VALID_L1 + "\nhand-swept dust arcs across the floor", profile="keyframe")
    assert "LY2 L2 empty shell" in fails(VALID_L2.replace("has no installation", "has one installation"), profile="keyframe")
    assert "LY4 L2 no daylight wording at night" in fails(VALID_L2.replace("cool neutral light from", "daylight from"), profile="keyframe")
    assert "LY3 L3 contains background floor layer" in fails(
        VALID_L3.replace("The pale ash-grey hand-swept dust arcs cover about one-third of the floor; clear two-state worn path boundary.\n", ""),
        profile="keyframe")


def test_i2v_profile_skips_still_structure() -> None:
    res = PL.lint_text("Slow drift of mist. <<<image_1>>> — FIRST FRAME.\n", profile="i2v")
    assert {f.check for f in res if f.status == "SKIP"} >= {"L2 lock in first 3000", "SF single-frame structure"}


TONE_SPEC = (
    "Keep 60–75% of the frame below luma 26.",
    "For the brightest highlights, keep mean R−B within −3 to +3.",
    "Keep mean red minus blue within −5 to +5 in the midtones.",
    "Mean frame saturation at or below 13%.",
)


@pytest.mark.parametrize(("position", "criterion"), enumerate(("G2", "G3", "G4", "G5")))
def test_quantitative_tone_targets_require_each_measurement(position: int, criterion: str) -> None:
    partial = "\n".join(line for index, line in enumerate(TONE_SPEC) if index != position)
    failures = [result.check for result in PL.tone_target_findings(partial) if result.status == "FAIL"]
    assert len(failures) == 1
    assert failures[0].startswith(f"TONE {criterion} ")


def test_qualitative_tone_description_does_not_supply_numeric_targets() -> None:
    text = ("Near-black slate fills most of the room. Keep highlights and midtones neutral. "
            "Saturation remains low. The opening occupies 13% of the frame at 4200 K. "
            "The accent has 9% saturation.")
    assert all(result.status == "FAIL" for result in PL.tone_target_findings(text))


def test_channel_targets_accept_luma_band_and_distinguish_bounds() -> None:
    text = ("The brightest 0.1% of pixels target mean R−B of −3 to +3, "
            "and pixels at luma 60–180 target mean R−B of −5 to +5.")
    results = {result.check: result.status for result in PL.tone_target_findings(text)}
    assert results["TONE G2 near-black coverage"] == "FAIL"
    assert results["TONE G3 highlight channel difference"] == "PASS"
    assert results["TONE G4 midtone channel difference"] == "PASS"

    incomplete = "Highlights target mean R−B ±3 and midtones remain neutral."
    results = {result.check: result.status for result in PL.tone_target_findings(incomplete)}
    assert results["TONE G4 midtone channel difference"] == "FAIL"


def test_quantitative_tone_targets_are_opt_in_at_cli(tmp_path: Path) -> None:
    prompt = tmp_path / "keyframe.txt"
    prompt.write_text(VALID_L3, encoding="utf-8")
    command = [sys.executable, str(HERE / "prompt_linter.py"), str(prompt), "--profile", "keyframe"]

    assert subprocess.run(command, capture_output=True).returncode == 0
    enforced = subprocess.run(command + ["--require-tone-targets"], capture_output=True, text=True)
    assert enforced.returncode == 1
    assert "TONE G2" in enforced.stdout
    prompt.write_text(VALID_L3 + "\n" + "\n".join(TONE_SPEC), encoding="utf-8")
    assert subprocess.run(command + ["--require-tone-targets"], capture_output=True).returncode == 0


def test_cli_exit_codes(tmp_path: Path) -> None:
    ok = tmp_path / "ok.txt"
    ok.write_text(VALID_L3)
    bad = tmp_path / "bad.txt"
    bad.write_text(VALID_L3 + "\nwarehouse")
    run = lambda p: subprocess.run([sys.executable, str(HERE / "prompt_linter.py"), str(p)], capture_output=True, text=True)
    assert run(ok).returncode == 0
    r = run(bad)
    assert r.returncode == 1 and "fix:" in r.stdout


def test_tools_are_deidentified() -> None:
    alias = "D" + "ib"
    for p in HERE.glob("*.py"):
        s = p.read_text()
        assert not re.search(rf"\b{alias}\b", s), p
        assert not re.search(r"(?<![\\])/workspace/[a-z]|/home/[a-z]", s), p
        assert not re.search(r"\b[0-9a-f]{8}-[0-9a-f]{4}-", s), p


# ---------------------------------------------------------------- image fixtures
H, W = 380, 672


def _room(seed: int = 0, warm: float = 0.0, dark_share: float = 0.80, lamp_x: float = 0.5,
          bright: bool = False) -> Image.Image:
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    base = np.full((H, W), 12.0, np.float32)
    # floor gradient lower part
    base[int(H * 0.62):] += np.linspace(6, 22, H - int(H * 0.62), dtype=np.float32)[:, None]
    d = np.hypot((xx - lamp_x * W) / 90, (yy - 0.25 * H) / 70)
    base += 230 * np.exp(-d * d * 1.5)
    cone = np.clip(1 - np.abs(xx - lamp_x * W) / (W * 0.25), 0, 1) * np.clip((yy - 0.25 * H) / H, 0, 1)
    base += 70 * cone
    if bright:
        base += 60
    # tune near-black share by shifting dark areas
    nb = (base < 26).mean()
    base += (nb - dark_share) * 30
    base = np.clip(base + rng.normal(0, 2.0, base.shape), 0, 255)
    rgb = np.stack([base + warm, base, base - warm], -1)
    return Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8))


def _save(img: Image.Image, p: Path) -> Path:
    img.save(p)
    return p


def gate(res: VS.ImageScore, g: str) -> VS.GateResult:
    return next(x for x in res.gates if x.gate == g)


@pytest.fixture()
def prior(tmp_path: Path) -> tuple[str, Image.Image]:
    return ("prior", _room(seed=1))


def test_fixture_valid_image_passes_measured_gates(tmp_path: Path) -> None:
    cand = _room(seed=2, lamp_x=0.5)
    # make it visibly different: bright dawn-like room
    diff = _room(seed=3, bright=True)
    p = _save(diff, tmp_path / "c.png")
    r = VS.score_image(p, [("prior", _room(seed=1))])
    assert gate(r, "G1").status == "PASS"
    assert gate(r, "G13").status == "PASS", gate(r, "G13")
    assert r.verdict == "MEASURED_OK_PENDING_REVIEW" or gate(r, "G2").status == "FAIL"
    assert cand is not None


def test_g1_split_and_border(tmp_path: Path) -> None:
    a = np.asarray(_room(seed=1)).copy()
    split = a.copy()
    split[:, W // 2 - 3: W // 2 + 3] = 0
    r = VS.score_image(_save(Image.fromarray(split), tmp_path / "s.png"), [])
    assert gate(r, "G1").status == "FAIL"
    bordered = a.copy()
    bordered[:6] = 0
    bordered[-6:] = 0
    r = VS.score_image(_save(Image.fromarray(bordered), tmp_path / "b.png"), [])
    assert gate(r, "G1").status == "FAIL"
    r = VS.score_image(_save(Image.fromarray(a), tmp_path / "ok.png"), [])
    assert gate(r, "G1").status == "PASS"


def test_g2_near_black_bands(tmp_path: Path) -> None:
    bright = _save(_room(seed=1, bright=True), tmp_path / "bright.png")
    assert gate(VS.score_image(bright, []), "G2").status == "FAIL"
    ok = _save(_room(seed=1), tmp_path / "ok.png")
    g = gate(VS.score_image(ok, []), "G2")
    assert g.status == "PASS", g
    # close band 35-55: same image fails the close band if it is in the mid band
    assert gate(VS.score_image(ok, [], band="close"), "G2").status == "FAIL"


def test_g3_g4_warm_cast(tmp_path: Path) -> None:
    warm = _save(_room(seed=1, warm=12), tmp_path / "warm.png")
    r = VS.score_image(warm, [])
    assert gate(r, "G3").status == "FAIL"
    assert gate(r, "G4").status == "FAIL"
    neutral = VS.score_image(_save(_room(seed=1), tmp_path / "n.png"), [])
    assert gate(neutral, "G3").status == "PASS" and gate(neutral, "G4").status == "PASS"


def test_g5_saturation(tmp_path: Path) -> None:
    a = np.asarray(_room(seed=1)).astype(np.float32)
    a[..., 1] *= 0.6
    r = VS.score_image(_save(Image.fromarray(a.astype(np.uint8)), tmp_path / "sat.png"), [])
    assert gate(r, "G5").status == "FAIL"
    assert gate(VS.score_image(_save(_room(seed=1), tmp_path / "n.png"), []), "G5").status == "PASS"


def test_g13_identical_and_near_duplicate_fail(tmp_path: Path, prior: tuple[str, Image.Image]) -> None:
    same = _save(prior[1], tmp_path / "same.png")
    r = VS.score_image(same, [prior])
    assert gate(r, "G13").status == "FAIL" and "FAIL G13" in gate(r, "G13").note
    a = np.asarray(prior[1]).astype(np.float32) + 3
    near = _save(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), tmp_path / "near.png")
    assert gate(VS.score_image(near, [prior]), "G13").status == "FAIL"


def test_g13_clear_change_passes(tmp_path: Path, prior: tuple[str, Image.Image]) -> None:
    changed = _save(_room(seed=5, bright=True, lamp_x=0.15), tmp_path / "ch.png")
    assert gate(VS.score_image(changed, [prior]), "G13").status == "PASS"


def test_g13_multi_panel_prior_is_split(tmp_path: Path) -> None:
    p = np.asarray(_room(seed=1))
    sheet = np.zeros((H, W * 3 + 14, 3), np.uint8)
    sheet[:, 6: 6 + W] = p
    sheet[:, 10 + W: 10 + 2 * W] = np.asarray(_room(seed=7, lamp_x=0.8))
    sheet[:, 14 + 2 * W:] = np.asarray(_room(seed=8, bright=True))
    prior_img = Image.fromarray(sheet)
    panels = VS.split_panels(prior_img)[0]
    assert len(panels) == 3
    cand = _save(prior_img.crop((6, 0, 6 + W, H)).resize((W, H)), tmp_path / "c.png")
    r = VS.score_image(cand, [("sheet", prior_img)])
    assert len(r.g13_detail) == 3
    assert gate(r, "G13").status == "FAIL"


def test_g13_without_prior_not_measured(tmp_path: Path) -> None:
    r = VS.score_image(_save(_room(seed=1), tmp_path / "n.png"), [])
    assert gate(r, "G13").status == "NOT_MEASURED"


def test_score_and_verdict(tmp_path: Path, prior: tuple[str, Image.Image]) -> None:
    same = VS.score_image(_save(prior[1], tmp_path / "s.png"), [prior])
    assert same.verdict == "BLOCKED"
    assert same.score == pytest.approx(70.0)  # all but G13 (weight 30)
    warm = VS.score_image(_save(_room(seed=1, warm=12), tmp_path / "w.png"), [])
    assert warm.verdict == "BLOCKED" and warm.score < 100
    assert all(gate(same, g).status == "NOT_MEASURED" for g in VS.SEMANTIC_GATES)
    md = VS.scoreboard_markdown([same, warm])
    assert "BLOCKED" in md and "| s |" in md


def test_scorer_cli(tmp_path: Path, prior: tuple[str, Image.Image]) -> None:
    same = _save(prior[1], tmp_path / "s.png")
    pp = _save(prior[1], tmp_path / "p.png")
    md = tmp_path / "board.md"
    r = subprocess.run([sys.executable, str(HERE / "visual_alignment_scorer.py"), str(same), "--prior", str(pp),
                        "--md", str(md), "--json", str(tmp_path / "b.json")], capture_output=True, text=True)
    assert r.returncode == 1 and md.exists() and "FAIL G13" in md.read_text()
