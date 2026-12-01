#!/usr/bin/env python3
"""H05 v2: language mix and constraint-header variants by sequence x 10-day period (unique video texts, UTC dates)."""
import json, re, sys
from collections import Counter, defaultdict
from pathlib import Path
B = Path(__file__).resolve().parent.parent
src = sys.argv[1] if len(sys.argv) > 1 else B/"snapshot/corpus_full_v2.jsonl"; tag = Path(src).stem
rows = [json.loads(l) for l in open(src)]
first = {}
for r in rows:
    if r["sha"] not in first or (r["created_at"] or "") < (first[r["sha"]]["created_at"] or ""): first[r["sha"]] = r
U = [r for r in first.values() if r["output_kind"] == "video" and r["created_at"]]
def per(d): return d[:8] + ("01-10" if d[8:10] < "11" else "11-20" if d[8:10] < "21" else "21-31")
def seqof(r): t = r["top"]; return t if t.startswith("Seq") else ("AD" if t.startswith("Art") else "root")
lang = defaultdict(Counter); var = defaultdict(Counter)
for r in U:
    k = (seqof(r), per(r["created_at"][:10])); t = r["prompt"]
    lang[k]["n"] += 1; lang[k]["zh"] += bool(re.search(r"[\u4e00-\u9fff]{20}", t))
    for name, rx in [("POSITIVE LOCKS", r"(?m)^\s*(?:\*\*)?POSITIVE LOCKS"), ("POSITIVE CONSTRAINTS", r"(?m)^\s*(?:\*\*)?POSITIVE CONSTRAINTS"),
                     ("LOCKS (bare header)", r"(?m)^\s*(?:\*\*)?LOCKS\b"), ("HARD LOCK", r"HARD LOCK"), ("铁律", r"铁律"), ("绝不", r"绝不")]:
        var[per(r["created_at"][:10])][name] += bool(re.search(rx, t))
    var[per(r["created_at"][:10])]["n"] += 1
out = dict(lang_by_seq_period={f"{a}|{b}": dict(v) for (a, b), v in sorted(lang.items())}, constraint_variants_by_period={k: dict(v) for k, v in sorted(var.items())})
json.dump(out, open(B/f"stats_v2/lang_constraint_periods_{tag}.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(out, ensure_ascii=False, indent=0))
