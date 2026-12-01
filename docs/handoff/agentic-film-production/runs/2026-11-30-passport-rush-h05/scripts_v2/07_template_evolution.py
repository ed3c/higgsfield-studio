#!/usr/bin/env python3
"""Canonical section-template adoption over time + longest-line analysis of long prompts (unique texts)."""
import json, sys, re, csv
from collections import Counter, defaultdict
from pathlib import Path
B = Path(__file__).resolve().parent.parent
src = sys.argv[1] if len(sys.argv) > 1 else B/"snapshot/corpus_full_v2.jsonl"
tag = Path(src).stem
rows = [json.loads(l) for l in open(src)]
first = {}
for r in rows:
    k = r["sha"]
    if k not in first or (r["created_at"] or "") < (first[k]["created_at"] or ""): first[k] = r
U = list(first.values())
KEYS = ["SCENE CONTEXT", "ACTIVE REFERENCES", "LOCATION MAP", "FIRST FRAME", "FORMAT", "OPTICS", "CAMERA", "ACTION TIMING",
        "PHYSICS", "LIGHTING", "AUDIO", "STYLE", "POSITIVE CONSTRAINTS", "SCREEN-COORDINATE MAP", "HARD CUT", "BEAT ",
        "LOCKS", "ANIMATED ON TWOS", "REFERENCES", "SHOT JOB", "首帧", "末帧", "有效参考", "12条动画原理", "严格遵循动画十二原则", "段1"]
def has(t, k): return bool(re.search(r"(?m)^\s*(?:#+\s*|\*\*)?" + re.escape(k), t))
week = defaultdict(Counter); wn = Counter(); per = []
for r in U:
    t = r["prompt"]; wk = (r["created_at"] or "")[:10]
    wk = wk[:8] + ("01-10" if wk[8:] < "11" else "11-20" if wk[8:] < "21" else "21-31") if wk else "?"
    wn[wk] += 1
    hs = [k for k in KEYS if has(t, k)]
    for k in hs: week[wk][k] += 1
    canon = sum(1 for k in KEYS[:13] if k in hs)
    per.append(dict(placement_id=r["placement_id"], leaf=r["leaf"], created=r["created_at"][:19] if r["created_at"] else "", len=r["prompt_len"], truncated=int(r["truncated"]),
                    canon_sections_of13=canon, lang=("zh" if re.search(r"[\u4e00-\u9fff]", t[:400]) else "en"), lines=t.count("\n")+1,
                    max_line=max((len(x) for x in t.splitlines()), default=0), headers="|".join(hs)))
with open(B/f"stats_v2/template_per_unique_{tag}.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(per[0].keys())); w.writeheader(); w.writerows(per)
with open(B/f"stats_v2/template_by_period_{tag}.csv", "w", newline="") as fh:
    w = csv.writer(fh); ps = sorted(wn); w.writerow(["section"] + [f"{p} (n={wn[p]})" for p in ps])
    for k in KEYS: w.writerow([k] + [week[p][k] for p in ps])
canon_hist = Counter(p["canon_sections_of13"] for p in per)
full = [p for p in per if p["canon_sections_of13"] >= 10]
out = dict(unique=len(per), canon_hist=sorted(canon_hist.items()), canon_ge10=len(full),
           canon_ge10_by_top=Counter(p["leaf"].split("/")[0] for p in full).most_common(),
           canon_ge10_first=min((p["created"] for p in full), default=None), canon_ge10_trunc=sum(p["truncated"] for p in full),
           long_ge12k=sum(1 for p in per if p["len"] >= 12000), long_ge12k_canon_ge10=sum(1 for p in per if p["len"] >= 12000 and p["canon_sections_of13"] >= 10),
           long_ge12k_lines_median=sorted(p["lines"] for p in per if p["len"] >= 12000)[sum(1 for p in per if p["len"] >= 12000)//2])
json.dump(out, open(B/f"stats_v2/template_summary_{tag}.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(out, ensure_ascii=False))
print(open(B/f"stats_v2/template_by_period_{tag}.csv").read())
