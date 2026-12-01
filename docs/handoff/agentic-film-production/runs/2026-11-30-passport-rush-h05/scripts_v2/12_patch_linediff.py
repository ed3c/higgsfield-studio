#!/usr/bin/env python3
"""H05 v2: accurate revision patch size per edge (line-level SequenceMatcher opcodes; a modified line counts once),
plus changed-char share. Reads stats_v2/iteration_revision_edges_*.csv + snapshot."""
import json, csv, sys, difflib, re
from collections import Counter, defaultdict
from pathlib import Path
B = Path(__file__).resolve().parent.parent
src = sys.argv[1] if len(sys.argv) > 1 else B/"snapshot/corpus_full_v2.jsonl"; tag = Path(src).stem
P = {}
for l in open(src):
    r = json.loads(l); P[r["placement_id"]] = r["prompt"]
E = list(csv.DictReader(open(B/f"stats_v2/iteration_revision_edges_{tag}.csv")))
def q(xs, p): xs = sorted(xs); return xs[min(len(xs)-1, int(p*(len(xs)-1)))] if xs else None
def seqof(leaf): t = leaf.split("/")[0]; return t if t.startswith("Seq") else ("AD" if t.startswith("Art") else "root")
out = []
for e in E:
    a = [x for x in P[e["from_placement"]].splitlines() if x.strip()]; b = [x for x in P[e["to_placement"]].splitlines() if x.strip()]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False); hunks = 0; touched = 0; ch = 0
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal": continue
        hunks += 1; touched += max(i2-i1, j2-j1); ch += sum(len(x) for x in a[i1:i2]) + sum(len(x) for x in b[j1:j2])
    tot = sum(map(len, a)) + sum(map(len, b)) or 1
    out.append(dict(seq=seqof(e["leaf"]), from_placement=e["from_placement"], to_placement=e["to_placement"], lines_from=len(a), lines_to=len(b), hunks=hunks, lines_touched=touched, changed_char_share=round(ch/tot, 3)))
with open(B/f"stats_v2/revision_linediff_{tag}.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
summ = {}
for s in sorted(set(o["seq"] for o in out)) + ["ALL"]:
    os_ = [o for o in out if s == "ALL" or o["seq"] == s]
    T = [o["lines_touched"] for o in os_]; H = [o["hunks"] for o in os_]; C = [o["changed_char_share"] for o in os_]
    summ[s] = dict(edges=len(os_), hunks_med=q(H, .5), hunks_le2=sum(h <= 2 for h in H), lines_touched_p25=q(T, .25), lines_touched_med=q(T, .5), lines_touched_p75=q(T, .75),
        touched_le4=sum(t <= 4 for t in T), touched_le4_share=round(sum(t <= 4 for t in T)/len(T), 3), changed_char_share_med=q(C, .5), changed_char_le10pct=sum(c <= .1 for c in C))
json.dump(summ, open(B/f"stats_v2/revision_linediff_summary_{tag}.json", "w"), indent=1); print(json.dumps(summ, indent=0))
