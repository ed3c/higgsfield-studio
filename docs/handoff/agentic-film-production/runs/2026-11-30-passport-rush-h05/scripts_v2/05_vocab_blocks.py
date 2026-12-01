#!/usr/bin/env python3
"""Cinematography/animation vocabulary by top folder (unique texts) + section-block char share in long prompts."""
import json, sys, re, csv
from collections import Counter, defaultdict
from pathlib import Path
B = Path(__file__).resolve().parent.parent
src = sys.argv[1] if len(sys.argv) > 1 else B/"snapshot/corpus_full_v2.jsonl"
tag = Path(src).stem
rows = [json.loads(l) for l in open(src)]
U = {}
for r in rows: U.setdefault(r["sha"], r)
U = list(U.values())
LEX = {
 "shot_size": r"\b(?:extreme close[- ]up|close[- ]up|medium shot|medium close|wide shot|full shot|long shot|establishing|insert shot|ecu|mcu)\b|特写|近景|中景|全景|远景",
 "lens_mm": r"\b\d{2,3}\s?mm\b|\d{2,3}°|焦距",
 "lens_words": r"\b(?:wide[- ]angle|telephoto|fisheye|anamorphic|lens lock|focal length|shallow depth|depth of field|bokeh)\b|广角|长焦",
 "move_dolly_track": r"\b(?:dolly|tracking|track(?:s|ing)? (?:with|alongside)|push[- ]in|pull[- ]back|crane|jib|truck)\b|推|拉镜|跟拍|跟随",
 "move_pan_tilt": r"\b(?:pan(?:s|ning)?|tilt(?:s|ing)?|whip)\b|摇镜",
 "handheld_doc": r"\b(?:handheld|hand-held|documentary|operator|shaky|camera shake)\b|手持",
 "static_locked": r"\b(?:locked[- ]off|static camera|tripod|camera does not move|no camera movement)\b|固定机位|静止",
 "cuts_editing": r"\b(?:hard cut|cut to|jump cut|match cut|no fades|dissolve|multi-shot|single continuous)\b|切到|硬切",
 "timing_sec": r"\b\d+(?:\.\d+)?\s?(?:s|sec|seconds)\b|\d+\s*秒",
 "frame_rate_twos": r"\bon twos\b|\bon ones\b|\b(?:12|24)\s?fps\b|一拍二",
 "12_principles": r"squash|stretch|anticipation|follow[- ]through|overlapping|slow in|slow out|arcs|secondary action|exaggeration|solid drawing|staging|appeal|十二原则",
 "physics_weight": r"\b(?:weight|mass|inertia|momentum|gravity|physics|heel strike)\b|重量|惯性|重力",
 "lighting_key": r"\b(?:key light|rim light|fill light|bounce|backlight|single light|warm/cool|golden hour|terminator)\b|主光|轮廓光",
 "style_painterly": r"\b(?:watercolou?r|gouache|painterly|hand-painted|brush strokes?|paper grain|2d)\b|水彩|水粉|手绘",
 "style_3d_stylized": r"\b(?:3d|stylized|cg|render(?:ed)?|pixar|clay)\b|三维|3D",
 "aspect": r"\b(?:16:9|9:16|2\.39:1|2\.35:1|21:9|4:3|1:1|aspect ratio|widescreen)\b",
 "composition_grid": r"\b(?:rule of thirds|left edge|right edge|screen-left|screen-right|foreground|midground|background|frame edge)\b|画面左|画面右|前景|背景",
 "audio_sfx": r"\b(?:sfx|sound|audio|music|ambience|silence|foley)\b|音效|音乐",
 "dialogue_voice": r"\b(?:says|said|shouts|yells|whispers|dialogue|lip[- ]?sync|speaks|spoken line|voice[- ]?over)\b|台词|对白",  # v2 fix: dropped 'line','vo','voice' 
 "continuity_lock": r"\b(?:lock(?:ed)?|consistent|identical|preserve|same as|never change|do not change|continuity)\b|保持|一致|不变",
 "negation_any": r"\b(?:no|not|never|avoid|without|don't|do not)\b|不要|禁止|避免|不得",
 "negative_section_header": r"(?m)^\s*(?:#+\s*|\*\*)?(?:negative|avoid|do not|don't|forbidden)\b[^\n]{0,30}[:：]",
 "first_last_frame": r"\b(?:first frame|last frame|end frame|start frame|opening frame)\b|首帧|末帧|尾帧",
 "slop_terms": r"\b(?:slop|artifact|morph|glitch|flicker|warp|melting|extra limbs|deform)\w*",
}
tops = sorted(set(r["top"] for r in U)); nt = Counter(r["top"] for r in U)
rate = defaultdict(Counter); tot = Counter()
for r in U:
    t = r["prompt"]
    for k, p in LEX.items():
        if re.search(p, t, re.I): rate[r["top"]][k] += 1; tot[k] += 1
with open(B/f"stats_v2/vocab_by_top_unique_{tag}.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["category", f"all_unique (n={len(U)})"] + [f"{t} (n={nt[t]})" for t in tops])
    for k in LEX: w.writerow([k, tot[k]] + [rate[t][k] for t in tops])
# block composition: classify lines into categories by header context
CAT = [("animation_principles", r"squash|stretch|anticipation|follow|overlapping|slow in|arcs|secondary|exaggeration|solid drawing|staging|appeal|straight-ahead|animated on twos|animation rule|原则|动画"),
       ("lighting", r"light|shadow|bounce|warm/cool|atmosphere|glass|sun|光"),
       ("camera_optics", r"camera|optic|lens|operator|handheld|composition|layout|framing|镜头|机位|摄影"),
       ("shot_action_timing", r"shot|segment|action|timing|first frame|last frame|beat|段|帧|秒"),
       ("references_identity", r"reference|<<<|identity|channel|character|clothing|costume|the girl|driver|cop|ninja|参考"),
       ("environment", r"scene|location|environment|background|geography|map|场景|环境"),
       ("physics", r"physics|weight|gravity|mass|fall|物理|重量"),
       ("style_render", r"style|render|watercolou?r|gouache|painterly|quality|format|风格|渲染"),
       ("audio_voice", r"audio|sound|sfx|voice|music|音"),
       ("negatives_locks", r"lock|never|avoid|do not|don't|no |禁止|不要")]
def cat(line):
    l = line.lower()
    for c, p in CAT:
        if re.search(p, l[:80]): return c
    return "other"
HDR = re.compile(r"^\s*(?:#{1,6}\s*|\*\*|\[)?([A-Z\u4e00-\u9fff<][^:：\n]{1,48})[:：]")
agg = defaultdict(Counter); nlong = Counter()
for r in U:
    L = r["prompt_len"]; band = "ge12k" if L >= 12000 else ("4k-12k" if L >= 4000 else "lt4k")
    nlong[band] += 1; cur = "other"
    for ln in r["prompt"].splitlines():
        m = HDR.match(ln)
        if m: cur = cat(m.group(1))
        c = cur if cur != "other" else cat(ln)
        agg[band][c] += len(ln)
with open(B/f"stats_v2/block_share_by_length_unique_{tag}.csv", "w", newline="") as fh:
    w = csv.writer(fh); cats = [c for c, _ in CAT] + ["other"]
    w.writerow(["band", "n_unique"] + cats)
    for b in ["lt4k", "4k-12k", "ge12k"]:
        s = sum(agg[b].values()) or 1; w.writerow([b, nlong[b]] + [round(agg[b][c]/s, 3) for c in cats])
print(open(B/f"stats_v2/vocab_by_top_unique_{tag}.csv").read()); print(open(B/f"stats_v2/block_share_by_length_unique_{tag}.csv").read())
