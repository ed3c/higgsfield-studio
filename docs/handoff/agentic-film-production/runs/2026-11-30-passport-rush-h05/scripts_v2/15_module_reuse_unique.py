#!/usr/bin/env python3
"""H05 v2: modular reuse measured on UNIQUE texts (v1/04 counted placements, which rerolls inflate).
A 'module sentence' = normalised sentence >=40 chars that occurs in >=3 unique texts spanning >=2 folders.
Outputs only hashes, counts and example ids (no prompt text)."""
import json, re, csv, sys, hashlib
from collections import defaultdict, Counter
from pathlib import Path
B = Path(__file__).resolve().parent.parent
src = sys.argv[1] if len(sys.argv) > 1 else B/"snapshot/corpus_full_v2.jsonl"; tag = Path(src).stem
rows = [json.loads(l) for l in open(src)]
first = {}
for r in rows:
    if r["sha"] not in first or (r["created_at"] or "") < (first[r["sha"]]["created_at"] or ""): first[r["sha"]] = r
U = list(first.values()); folders_of = defaultdict(set)
for r in rows: folders_of[r["sha"]].add(r["folder_id"])
def norm(s): return re.sub(r"\d+", "#", re.sub(r"<<<[^>]+>>>", "<REF>", re.sub(r"\s+", " ", s.strip().lower())))
def sents(t): return [s for s in re.split(r"(?<=[.!?。！？])\s+|\n+", re.sub(r"(?<!\n)\n(?!\n)(?=[a-z])", " ", t)) if len(s.strip()) >= 40]
occ = defaultdict(set); fold = defaultdict(set); seqs = defaultdict(set)
def seqof(r): t = r["top"]; return t if t.startswith("Seq") else ("AD" if t.startswith("Art") else "root")
for r in U:
    for s in set(norm(x) for x in sents(r["prompt"])):
        occ[s].add(r["sha"]); fold[s] |= folders_of[r["sha"]]; seqs[s].add(seqof(r))
mods = {s for s in occ if len(occ[s]) >= 3 and len(fold[s]) >= 2}
share = []; byseq = defaultdict(list)
for r in U:
    ss = sents(r["prompt"]); tot = sum(len(x) for x in ss) or 1
    sh = sum(len(x) for x in ss if norm(x) in mods) / tot; share.append(sh); byseq[seqof(r)].append(sh)
def q(xs, p): xs = sorted(xs); return xs[min(len(xs)-1, int(p*(len(xs)-1)))] if xs else None
top = sorted(mods, key=lambda s: (-len(occ[s]), -len(fold[s])))[:300]
with open(B/f"stats_v2/module_sentences_unique_{tag}.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["sent_sha12", "len", "n_unique_texts", "n_folders", "seqs", "example_placement_ids"])
    for s in top: w.writerow([hashlib.sha256(s.encode()).hexdigest()[:12], len(s), len(occ[s]), len(fold[s]), "|".join(sorted(seqs[s])), " ".join(first[x]["placement_id"][:8] for x in sorted(occ[s])[:3])])
summ = dict(unique_texts=len(U), module_sentences=len(mods), cross_seq_modules=sum(1 for s in mods if len(seqs[s]) >= 2),
    share_med=round(q(share, .5), 3), share_p75=round(q(share, .75), 3), texts_with_any_module=sum(1 for x in share if x > 0), texts_share_ge50=sum(1 for x in share if x >= .5),
    share_med_by_seq={k: round(q(v, .5), 3) for k, v in byseq.items()}, texts_ge50_by_seq={k: sum(1 for x in v if x >= .5) for k, v in byseq.items()},
    n_by_seq={k: len(v) for k, v in byseq.items()})
json.dump(summ, open(B/f"stats_v2/module_reuse_unique_{tag}.json", "w"), indent=1); print(json.dumps(summ))
