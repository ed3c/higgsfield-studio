#!/usr/bin/env python3
"""Prompt anatomy: section headers, delimiters, structured formats, handles, negatives."""
import json, sys, re, csv
from collections import Counter, defaultdict
from pathlib import Path
B = Path(__file__).resolve().parent.parent
src = sys.argv[1] if len(sys.argv) > 1 else B/"snapshot/corpus_full_v2.jsonl"
tag = Path(src).stem
rows = [json.loads(l) for l in open(src)]
HDR = re.compile(r"^\s*(?:#{1,6}\s*|\*\*|\[)?([A-Z\u4e00-\u9fff][A-Za-z0-9 /&\-\u4e00-\u9fff()]{1,40}?)(?:\*\*)?\s*[:：\]]")
def headers(t):
    hs = []
    for ln in t.splitlines():
        m = HDR.match(ln)
        if m: hs.append(re.sub(r"\s+", " ", m.group(1).strip().upper()))
    return hs
hc = Counter(); hc_by = defaultdict(Counter); order = Counter()
feat = Counter(); feat_by = defaultdict(Counter); handles = Counter(); handle_docs = defaultdict(set)
per = []
for r in rows:
    t = r["prompt"]; hs = headers(t); u = list(dict.fromkeys(hs))
    for h in u: hc[h] += 1; hc_by[r["top"]][h] += 1
    order[" > ".join(u[:8])] += 1
    f = {
      "json_obj": t.lstrip().startswith("{") or t.lstrip().startswith("["),
      "md_header": bool(re.search(r"^#{1,6} ", t, re.M)),
      "bullets": bool(re.search(r"^\s*[-•*] ", t, re.M)),
      "timecode": bool(re.search(r"\b\d{1,2}(?:\.\d)?\s*[-–~]\s*\d{1,2}(?:\.\d)?\s*s\b|\b0?\d:\d\d\b|\d+\s*秒|\[\d", t)),
      "shot_numbering": bool(re.search(r"\b(?:shot|SHOT|Shot)\s*\d+|镜头\s*\d|分镜", t)),
      "negative": bool(re.search(r"\b(?:no |avoid|do not|don't|never|without|negative)", t, re.I)) or "不要" in t or "避免" in t,
      "negative_block": bool(re.search(r"^\s*(?:#+\s*|\*\*)?(?:negative|avoid|don'?t|do not|forbidden|restrictions?)\b[^\n]{0,30}[:：]|^\s*(?:禁止|避免|负面)[^\n]{0,20}[:：]", t, re.I|re.M)),  # v2 fix: 'constraints' removed (POSITIVE CONSTRAINTS is not a negative block)
      "positive_constraints_block": bool(re.search(r"^\s*(?:#+\s*|\*\*)?POSITIVE (?:CONSTRAINTS|LOCKS)", t, re.M)),
      "handle": bool(re.search(r"(?<![\w.])@[A-Za-z_][\w\-]*", t)),
      "image_ref": bool(re.search(r"\b(?:image|img|reference|ref)\s*\d|图\s*\d|@image", t, re.I)),
      "aspect_ratio": bool(re.search(r"\b(?:16:9|9:16|2\.39|2\.35|1:1|4:3|21:9|aspect)", t, re.I)),
      "caps_heavy": sum(1 for w in re.findall(r"\b[A-Z]{3,}\b", t)) > 15,
      "dialogue": bool(re.search(r"\b(?:says|said|shouts|yells|whispers|dialogue|lip[- ]?sync|voice[- ]?over)\b|台词|对白", t, re.I) or re.search(r"\bV\.O\.|\bVO:", t)),  # v2 fix: no bare quotes / line / voice
      "sfx_audio": bool(re.search(r"\b(?:SFX|sound|audio|music)\b|音效", t, re.I)),
    }
    for k, v in f.items():
        if v: feat[k] += 1; feat_by[r["top"]][k] += 1
    hl = set(m.lower() for m in re.findall(r"(?<![\w.])@([A-Za-z_][\w\-]*)", t))
    for h in hl: handles[h] += 1; handle_docs[h].add(r["placement_id"])
    per.append(dict(placement_id=r["placement_id"], leaf=r["leaf"], n_headers=len(u), headers="|".join(u[:20]), handles="|".join(sorted(hl)), **{k:int(v) for k,v in f.items()}))
tops = sorted(set(r["top"] for r in rows)); ntop = Counter(r["top"] for r in rows)
with open(B/f"stats_v2/anatomy_per_prompt_{tag}.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(per[0].keys())); w.writeheader(); w.writerows(per)
with open(B/f"stats_v2/headers_{tag}.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["header", "n_prompts"] + tops)
    for h, c in hc.most_common(300): w.writerow([h, c] + [hc_by[t][h] for t in tops])
with open(B/f"stats_v2/features_{tag}.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["feature", "n_prompts"] + [f"{t} (n={ntop[t]})" for t in tops])
    for k, c in feat.most_common(): w.writerow([k, c] + [feat_by[t][k] for t in tops])
with open(B/f"stats_v2/handles_{tag}.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["handle", "n_prompts", "example_placement_ids"])
    for h, c in handles.most_common(): w.writerow([h, c, " ".join(sorted(handle_docs[h])[:5])])
json.dump(dict(order_top=order.most_common(40)), open(B/f"stats_v2/header_orders_{tag}.json", "w"), indent=1, ensure_ascii=False)
print("FEATURES", feat.most_common()); print("HANDLES", handles.most_common(40))
print("HEADERS", hc.most_common(70)); print("ORDERS", order.most_common(15))
