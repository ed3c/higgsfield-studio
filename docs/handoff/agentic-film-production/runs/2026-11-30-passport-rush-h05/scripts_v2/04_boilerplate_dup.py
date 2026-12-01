#!/usr/bin/env python3
"""Exact/near-duplicate structure and shared boilerplate blocks (line-level + 8-gram shingles)."""
import json, sys, re, csv, itertools, hashlib
from collections import Counter, defaultdict
from pathlib import Path
B = Path(__file__).resolve().parent.parent
src = sys.argv[1] if len(sys.argv) > 1 else B/"snapshot/corpus_full_v2.jsonl"
tag = Path(src).stem
rows = [json.loads(l) for l in open(src)]
def norm(l): return re.sub(r"\d+", "#", re.sub(r"\s+", " ", l.strip().lower()))
def sh(t, k=8):
    w = re.findall(r"\w+", t.lower()); return set(" ".join(w[i:i+k]) for i in range(max(0, len(w)-k+1)))
# 1) line blocks
lp = defaultdict(set); ll = defaultdict(set); lchars = {}
for r in rows:
    for ln in set(norm(x) for x in r["prompt"].splitlines() if len(x.strip()) >= 40):
        lp[ln].add(r["placement_id"]); ll[ln].add(r["leaf"])
blk = sorted(((len(lp[k]), len(ll[k]), k) for k in lp if len(lp[k]) >= 5), reverse=True)
with open(B/f"stats_v2/boilerplate_lines_{tag}.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["n_prompts", "n_leaves", "len", "line_sha12", "example_placement_ids"])
    for n, nl, k in blk[:500]: w.writerow([n, nl, len(k), hashlib.sha256(k.encode()).hexdigest()[:12], " ".join(sorted(lp[k])[:3])])
# boilerplate share per prompt: fraction of chars in lines shared by >=5 prompts across >=2 leaves
common = {k for n, nl, k in blk if nl >= 2}
share = []
for r in rows:
    ls = [x for x in r["prompt"].splitlines() if x.strip()]
    tot = sum(len(x) for x in ls) or 1
    s = sum(len(x) for x in ls if norm(x) in common)
    share.append((r["placement_id"], r["leaf"], r["top"], round(s/tot, 3)))
with open(B/f"stats_v2/boilerplate_share_{tag}.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["placement_id", "leaf", "top", "shared_line_char_share"]); w.writerows(share)
bytop = defaultdict(list)
for _, _, t, s in share: bytop[t].append(s)
# 2) per-leaf duplication
out = []
import random; random.seed(7)
SU = {}
for r in rows:
    if r["sha"] not in SU: SU[r["sha"]] = sh(r["prompt"])
byleaf = defaultdict(list)
for r in rows: byleaf[r["leaf"]].append(r)
for leaf, rs in sorted(byleaf.items()):
    uniq = len(set(r["sha"] for r in rs))
    js = []
    us = sorted(set(r["sha"] for r in rs)); us = random.sample(us, 200) if len(us) > 200 else us  # v2: unique texts only
    for a, b in itertools.combinations(us, 2):
        A, Bs = SU[a], SU[b]
        if A and Bs: js.append(len(A & Bs)/len(A | Bs))
    js.sort()
    out.append(dict(leaf=leaf, n=len(rs), unique_text=uniq, exact_dup_share=round(1-uniq/len(rs), 3),
        jacc_med=round(js[len(js)//2], 3) if js else "", near_dup_pairs_ge0_8=sum(1 for j in js if j >= .8), pairs=len(js), note="jaccard over unique texts in leaf"))
with open(B/f"stats_v2/leaf_duplication_{tag}.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
tu = len(set(r["sha"] for r in rows))
summ = dict(n=len(rows), unique_texts=tu, boilerplate_lines_ge5=len(blk), cross_leaf_lines=len(common),
            share_median_by_top={t: sorted(v)[len(v)//2] for t, v in bytop.items()},
            leaves_exact_dup_gt50pct=sum(1 for o in out if o["exact_dup_share"] > .5))
json.dump(summ, open(B/f"stats_v2/dup_summary_{tag}.json", "w"), indent=1)
print(json.dumps(summ))
for o in out: print(o["leaf"][:45], o["n"], o["unique_text"], o["jacc_med"], o["near_dup_pairs_ge0_8"])
print("TOP BLOCKS")
for n, nl, k in blk[:25]: print(n, nl, k[:140])
