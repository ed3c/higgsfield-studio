#!/usr/bin/env python3
"""Iteration behaviour: reroll counts (same text, many jobs), revision chains per leaf ordered by created_at, edit deltas."""
import json, sys, re, csv, difflib
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
B = Path(__file__).resolve().parent.parent
src = sys.argv[1] if len(sys.argv) > 1 else B/"snapshot/corpus_full_v2.jsonl"
tag = Path(src).stem
rows = [json.loads(l) for l in open(src)]
CAT = [("animation_principles", r"squash|stretch|anticipation|follow|overlapping|slow in|arcs|secondary|exaggerat|on twos|原则"),
       ("lighting", r"light|shadow|bounce|sun|光"), ("camera_optics", r"camera|lens|mm\b|°|operator|handheld|framing|pan|tilt|dolly|track|镜头|机位"),
       ("timing", r"\d+(?:\.\d+)?\s?s\b|second|秒|frame"), ("references_identity", r"<<<|reference|identity|preserve|参考"),
       ("negatives_locks", r"\bno\b|never|avoid|do not|don't|lock|禁止|不要"), ("physics", r"weight|gravity|mass|physics|重"),
       ("style", r"watercolou?r|gouache|painterly|3d|stylized|render|风格"), ("audio_voice", r"audio|sound|sfx|voice|says|音|台词")]
def cats(lines):
    c = Counter()
    for l in lines:
        for k, p in CAT:
            if re.search(p, l, re.I): c[k] += 1
    return c
byleaf = defaultdict(lambda: defaultdict(list))
for r in rows: byleaf[r["leaf"]][r["sha"]].append(r)
rer = []; chain = []; chg = Counter(); n_edges = 0; ratios = []; len_d = []
for leaf, g in byleaf.items():
    texts = sorted(g.items(), key=lambda kv: min(x["created_at"] or "" for x in kv[1]))
    for sha, rs in texts:
        ts = sorted(x["created_at"] or "" for x in rs)
        rer.append(dict(leaf=leaf, sha12=sha[:12], jobs=len(rs), models="|".join(sorted(set(str(x["model"]) for x in rs))),
                        first=ts[0][:19], last=ts[-1][:19], len=rs[0]["prompt_len"], truncated=int(rs[0]["truncated"]),
                        example_placement=rs[0]["placement_id"]))
    for (s1, a), (s2, b) in zip(texts, texts[1:]):
        A, Bt = a[0]["prompt"].splitlines(), b[0]["prompt"].splitlines()
        sm = difflib.SequenceMatcher(None, a[0]["prompt"], b[0]["prompt"], autojunk=False) if max(len(a[0]["prompt"]), len(b[0]["prompt"])) < 20000 else None
        ratio = round(sm.quick_ratio(), 3) if sm else ""
        add = [l for l in Bt if l not in set(A)]; rem = [l for l in A if l not in set(Bt)]
        cc = cats(add + rem); n_edges += 1; chg.update(cc.keys())
        if ratio != "": ratios.append(ratio)
        len_d.append(b[0]["prompt_len"] - a[0]["prompt_len"])
        chain.append(dict(leaf=leaf, from_placement=a[0]["placement_id"], to_placement=b[0]["placement_id"],
             from_created=min(x["created_at"] or "" for x in a)[:19], to_created=min(x["created_at"] or "" for x in b)[:19],
             len_from=a[0]["prompt_len"], len_to=b[0]["prompt_len"], char_ratio=ratio, lines_added=len(add), lines_removed=len(rem),
             changed_categories="|".join(k for k, _ in cc.most_common())))
for name, data in [("rerolls", rer), ("revision_edges", chain)]:
    with open(B/f"stats_v2/iteration_{name}_{tag}.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(data[0].keys())); w.writeheader(); w.writerows(data)
J = [x["jobs"] for x in rer]
summ = dict(unique_texts=len(rer), jobs=sum(J), jobs_per_text_hist=sorted(Counter(J).items()), revision_edges=n_edges,
            edge_char_ratio_median=sorted(ratios)[len(ratios)//2] if ratios else None,
            edges_near_dup_ge0_8=sum(1 for x in ratios if x >= .8), edges_rewrite_lt0_5=sum(1 for x in ratios if x < .5),
            length_delta_median=sorted(len_d)[len(len_d)//2] if len_d else None, length_grew=sum(1 for d in len_d if d > 0), length_shrank=sum(1 for d in len_d if d < 0),
            changed_category_counts=chg.most_common(),
            favourite=sum(1 for r in rows if r.get("is_favourite")), liked=sum(1 for r in rows if r.get("liked_at")),
            models_per_text_gt1=sum(1 for x in rer if "|" in x["models"]))
json.dump(summ, open(B/f"stats_v2/iteration_summary_{tag}.json", "w"), indent=1); print(json.dumps(summ))
