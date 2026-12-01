#!/usr/bin/env python3
"""Corpus profile per top folder and per leaf. Usage: 02_profile.py [snapshot.jsonl]"""
import json, sys, csv, re, statistics as st
from collections import Counter, defaultdict
from pathlib import Path
B = Path(__file__).resolve().parent.parent
src = sys.argv[1] if len(sys.argv) > 1 else B/"snapshot/corpus_full_v2.jsonl"
rows = [json.loads(l) for l in open(src)]
def lang(t):
    c = len(re.findall(r"[\u0400-\u04FF]", t)); j = len(re.findall(r"[\u4e00-\u9fff\u3040-\u30ff]", t)); l = len(re.findall(r"[A-Za-z]", t))
    if c > l and c > j: return "ru"
    if j > l: return "cjk"
    return "en" if l else "none"
def q(xs, p):
    xs = sorted(xs); return xs[min(len(xs)-1, int(p*(len(xs)-1)))] if xs else 0
for r in rows: r["lang"] = lang(r["prompt"])
def prof(group):
    out = []
    g = defaultdict(list)
    for r in rows: g[r[group]].append(r)
    for k, rs in sorted(g.items()):
        L = [r["prompt_len"] for r in rs]; d = sorted(r["created_at"] or "" for r in rs if r["created_at"])
        out.append(dict(group=k, n=len(rs), models=";".join(f"{m}:{c}" for m, c in Counter(r["model"] for r in rs).most_common()),
            kinds=";".join(f"{m}:{c}" for m, c in Counter(r["output_kind"] for r in rs).most_common()),
            len_min=min(L), len_p25=q(L,.25), len_med=q(L,.5), len_p75=q(L,.75), len_max=max(L), len_mean=round(st.mean(L)),
            trunc_n=sum(r["truncated"] for r in rs), trunc_share=round(sum(r["truncated"] for r in rs)/len(rs),3),
            langs=";".join(f"{m}:{c}" for m, c in Counter(r["lang"] for r in rs).most_common()),
            fav=sum(1 for r in rs if r.get("is_favourite")), liked=sum(1 for r in rs if r.get("liked_at")),
            date_min=(d[0][:10] if d else ""), date_max=(d[-1][:10] if d else "")))
    return out
tag = Path(src).stem
for grp in ["top", "leaf"]:
    res = prof(grp)
    with open(B/f"stats_v2/profile_{grp}_{tag}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(res[0].keys())); w.writeheader(); w.writerows(res)
allr = prof("top")
tot = dict(n=len(rows), models=Counter(r["model"] for r in rows).most_common(), kinds=Counter(r["output_kind"] for r in rows).most_common(),
           langs=Counter(r["lang"] for r in rows).most_common(), trunc=sum(r["truncated"] for r in rows),
           fav=sum(1 for r in rows if r.get("is_favourite")), liked=sum(1 for r in rows if r.get("liked_at")))
json.dump(tot, open(B/f"stats_v2/profile_total_{tag}.json", "w"), indent=1)
print(json.dumps(tot)); 
for r in allr: print(r)
