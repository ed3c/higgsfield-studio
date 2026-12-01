#!/usr/bin/env python3
"""Targeted counts used in the report (unique texts unless stated)."""
import json, sys, re
from collections import Counter
from pathlib import Path
B = Path(__file__).resolve().parent.parent
src = sys.argv[1] if len(sys.argv) > 1 else B/"snapshot/corpus_full_v2.jsonl"
tag = Path(src).stem
rows = [json.loads(l) for l in open(src)]
U = {}
for r in rows: U.setdefault(r["sha"], r)
U = list(U.values())
OFF = ["taxi_final","cop2_v2_noglasses","taxi_noroof_v2","cop1_v2","driver_v2","girl_v2","taxi_noroof","suburb","cop2","cop1","driver2","cabin_back","cabin_front","girl","driver","highway","taxi"]
def n(pred, rs=U): return sum(1 for r in rs if pred(r))
def ex(pred, rs=U, k=4): return [r["placement_id"] for r in rs if pred(r)][:k]
AD = [r for r in U if r["top"].startswith("Art_direction") and r["output_kind"] == "image"]
SEQ = [r for r in U if r["top"].startswith("Seq") and r["output_kind"] == "video"]
VSC = [r for r in U if "Vid_Slop_Check" in r["top"]]
P = lambda rx, fl=re.I: (lambda r: bool(re.search(rx, r["prompt"], fl)))
out = {
 "official_handle_at_usage": {h: n(P(r"(?<![\w.])@" + re.escape(h) + r"\b")) for h in OFF if n(P(r"(?<![\w.])@" + re.escape(h) + r"\b"))},
 "at_interior_unique": n(P(r"@interior\b")), "at_interior_examples": ex(P(r"@interior\b")),
 "image_token_unique": n(P(r"<<<image_\d+>>>")), "video_token_unique": n(P(r"<<<video_\d+>>>")),
 "uuid_token_unique": n(P(r"<<<[0-9a-f]{8}-[0-9a-f-]{27}>>>")),
 "ref_role_only_clause": n(P(r"(only|仅|只取)[^.\n]{0,40}(motion|timing|style|appearance|画风|运动)|appearance only|reference only|do not reproduce|不取内容")),
 "ref_role_only_examples": ex(P(r"appearance only|reference only|do not reproduce|不取内容")),
 "single_source_of_truth": n(P(r"source of truth|sole source|only source|唯一来源|唯一参考")),
 "AD_image_n": len(AD), "AD_white_bg": n(P(r"white background|pure white|plain white|白色背景|白底"), AD),
 "AD_on_its_own": n(P(r"on (?:its|his|her|their) own|nothing else in the frame|isolated"), AD),
 "AD_turnaround_sheet": n(P(r"turnaround|three views|model sheet|front view|side view|back view"), AD),
 "AD_ru_edit_instructions": n(lambda r: bool(re.search(r"[\u0400-\u04FF]", r["prompt"])), AD),
 "AD_len_median": sorted(r["prompt_len"] for r in AD)[len(AD)//2],
 "SEQ_video_n": len(SEQ), "SEQ_len_median": sorted(r["prompt_len"] for r in SEQ)[len(SEQ)//2],
 "SEQ_first_frame": n(P(r"first frame|frame one|首帧|第一帧"), SEQ),
 "SEQ_coord_percent": n(P(r"\bx\s?\d{1,3}%|\d{1,3}% (?:left|right|top|bottom)|x: 0%"), SEQ),
 "SEQ_hard_cut": n(P(r"hard cut|硬切"), SEQ), "SEQ_single_take": n(P(r"single continuous|one continuous|no cuts|一镜到底"), SEQ),
 "SEQ_watercolor_over_3d": n(P(r"(watercolou?r|painterly|gouache)[^.\n]{0,80}3d|3d[^.\n]{0,80}(watercolou?r|painterly|gouache)|水彩[^。\n]{0,40}三维|三维[^。\n]{0,40}水彩"), SEQ),
 "SEQ_on_twos": n(P(r"on twos|一拍二|每两帧"), SEQ), "SEQ_12_principles": n(P(r"twelve principles|12 principles|十二原则|12条动画原理|squash"), SEQ),
 "SEQ_positive_constraints": n(P(r"positive constraints|positive locks"), SEQ),
 "SEQ_negative_section": n(P(r"(?m)^\s*(?:#+\s*|\*\*)?(?:negative|avoid|do not|don't|forbidden)\b[^\n]{0,30}[:：]|^\s*(?:禁止|避免|负面)[^\n]{0,20}[:：]"), SEQ),
 "SEQ_zh": n(lambda r: bool(re.search(r"[\u4e00-\u9fff]{20}", r["prompt"])), SEQ),
 "SEQ_audio_section": n(P(r"(?m)^\s*AUDIO|音效|声音"), SEQ),
 "SEQ_dialogue_quoted": n(P(r"(?:says|shouts|yells|whispers)[:,]? [\"“]|[\"“][^\"”]{2,60}[\"”]\s*(?:she|he|they) (?:says|shouts|yells|whispers)|台词|对白"), SEQ),
 "SEQ_lens_lock": n(P(r"lens lock|no lens drift|focal length (?:stays|locked)|焦距锁定"), SEQ),
 "SEQ_lighting_locked": n(P(r"lighting[^\n]{0,30}lock|single light setup|never change"), SEQ),
 "VSC_n": len(VSC), "VSC_zh": n(lambda r: bool(re.search(r"[\u4e00-\u9fff]{20}", r["prompt"])), VSC),
 "VSC_models": Counter(r["model"] for r in VSC).most_common(),
}
json.dump(out, open(B/f"stats_v2/misc_checks_{tag}.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(out, ensure_ascii=False))
