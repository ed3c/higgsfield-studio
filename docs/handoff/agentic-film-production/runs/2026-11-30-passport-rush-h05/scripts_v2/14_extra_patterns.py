#!/usr/bin/env python3
"""H05 v2: extra full-set patterns surfaced while reading revision pairs (unique texts; counts + example ids only)."""
import json, re, sys
from collections import Counter
from pathlib import Path
B = Path(__file__).resolve().parent.parent
src = sys.argv[1] if len(sys.argv) > 1 else B/"snapshot/corpus_full_v2.jsonl"; tag = Path(src).stem
rows = [json.loads(l) for l in open(src)]
first = {}
for r in rows:
    if r["sha"] not in first or (r["created_at"] or "") < (first[r["sha"]]["created_at"] or ""): first[r["sha"]] = r
U = list(first.values())
def seqof(r): t = r["top"]; return t if t.startswith("Seq") else ("AD" if t.startswith("Art") else "root")
P = {
 "pct_reference_weight": r"\d{2,3}\s?%\s?(?:参考|reference|ref\b)|(?:参考|reference)[^\n。.]{0,12}\d{2,3}\s?%|只作约?\d{2,3}%",
 "previs_lowpoly_video_ref": r"(?i)previs|previz|pre-vis|blockout|block-out|animatic|low[- ]poly|低模|预演|白模",
 "raw_ui_token_at_image_video": r"@(?:Image|Video|image|video)\s?\d",
 "studio_style_names": r"(?i)the bad guys|spider-?verse|arcane|pixar|mitchells|puss in boots|dreamworks|ghibli|klaus",
 "element_card_phrase": r"卡内|卡：|按 <<<[^>]+>>> 卡|this element|使用此元素|element card",
 "version_lock_phrase": r"不使用其他[^\n]{0,10}版本|this exact version|exact version|此版",
 "smear_frames": r"(?i)smear(?: frame)?s?|拖影|涂抹帧",
 "dutch_angle": r"(?i)dutch (?:angle|tilt)|荷兰角",
 "no_text_watermark": r"(?i)no (?:text|watermark|captions|subtitles)|不添加任何文字|水印|无字幕",
 "real_speed_no_slowmo": r"(?i)no slow[- ]?motion|real[- ]time speed|实速|没有慢动作",
 "duration_seconds_header": r"(?m)^\s*(?:\d{1,2}\s?(?:s|秒)|DURATION)",
 "sole_speaker_line_count": r"唯一一句台词|only line|one line of dialogue",
}
out = {}
for k, rx in P.items():
    hits = [r for r in U if re.search(rx, r["prompt"])]
    ds = sorted((r["created_at"] or "")[:10] for r in hits if r["created_at"])
    out[k] = dict(unique=len(hits), placements=sum(1 for r in rows if re.search(rx, r["prompt"])) if len(hits) < 400 else None,
                  by_seq=Counter(seqof(r) for r in hits).most_common(), first=ds[0] if ds else "", last=ds[-1] if ds else "", example_ids=[r["placement_id"][:8] for r in hits[:3]])
json.dump(out, open(B/f"stats_v2/extra_patterns_{tag}.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(out, ensure_ascii=False, indent=0))
