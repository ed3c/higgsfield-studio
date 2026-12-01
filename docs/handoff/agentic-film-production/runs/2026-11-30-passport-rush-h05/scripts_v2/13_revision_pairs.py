#!/usr/bin/env python3
"""H05 v2: proper revision pairing. v1/06 paired time-adjacent unique texts in a leaf and used difflib quick_ratio
(an upper bound that is ~0.9 even for unrelated English texts). Here each unique text is paired with its MOST SIMILAR
earlier unique text in the same folder (word 5-gram Jaccard); pairs with J>=0.5 are revisions. Patch size is measured
on sentence units (split on sentence ends and newlines, whitespace-normalised), so hard-wrapped lines don't inflate counts."""
import json, re, csv, sys, difflib
from collections import defaultdict, Counter
from datetime import datetime
from pathlib import Path
B = Path(__file__).resolve().parent.parent
src = sys.argv[1] if len(sys.argv) > 1 else B/"snapshot/corpus_full_v2.jsonl"; tag = Path(src).stem
rows = [json.loads(l) for l in open(src)]
first = {}
for r in rows:
    k = (r["folder_id"], r["sha"])
    if k not in first or (r["created_at"] or "") < (first[k]["created_at"] or ""): first[k] = r
byf = defaultdict(list)
for r in first.values(): byf[r["folder_id"]].append(r)
def sh(t): w = re.findall(r"\w+", t.lower()); return set(" ".join(w[i:i+5]) for i in range(max(0, len(w)-4)))
def sents(t): return [re.sub(r"\s+", " ", s).strip() for s in re.split(r"(?<=[.!?。！？])\s+|\n+", re.sub(r"(?<!\n)\n(?!\n)(?=[a-z])", " ", t)) if s.strip()]
def ts(s): return datetime.fromisoformat(s.replace("Z", "+00:00"))
def q(xs, p): xs = sorted(xs); return xs[min(len(xs)-1, int(p*(len(xs)-1)))] if xs else None
def seqof(r): t = r["top"]; return t if t.startswith("Seq") else ("AD" if t.startswith("Art") else "root")
CAT = [("references", r"<<<|reference|参考|match"), ("camera_optics", r"camera|lens|°|mm\b|shot size|close-up|wide|镜头|机位"), ("timing", r"\d+(?:\.\d+)?\s?s\b|秒|beat|segment|段"),
       ("lighting", r"light|shadow|sun|光"), ("physics", r"weight|gravity|physics|inertia|重"), ("negation_lock", r"\bno\b|never|not\b|lock|不|禁止"),
       ("style", r"watercolou?r|gouache|painterly|3d|style|风格|手绘"), ("audio", r"audio|sound|sfx|voice|says|音|台词"), ("action_blocking", r"left|right|frame|foreground|runs|jumps|walks|左|右|前景")]
out = []
for fid, rs in byf.items():
    rs.sort(key=lambda r: r["created_at"] or ""); S = [sh(r["prompt"]) for r in rs]
    for i in range(1, len(rs)):
        best, bj = None, 0.0
        for j in range(i):
            if S[i] and S[j]:
                jac = len(S[i] & S[j]) / len(S[i] | S[j])
                if jac > bj: bj, best = jac, j
        if best is None or bj < 0.5: continue
        a, b = sents(rs[best]["prompt"]), sents(rs[i]["prompt"]); sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        hunks = touched = added = removed = 0; ch = 0; cats = Counter()
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal": continue
            hunks += 1; touched += max(i2-i1, j2-j1); added += j2-j1; removed += i2-i1
            for s in a[i1:i2] + b[j1:j2]:
                ch += len(s)
                for c, p in CAT:
                    if re.search(p, s, re.I): cats[c] += 1
        tot = sum(map(len, a)) + sum(map(len, b)) or 1
        gap = (ts(rs[i]["created_at"]) - ts(rs[best]["created_at"])).total_seconds()/60 if rs[i]["created_at"] and rs[best]["created_at"] else None
        out.append(dict(seq=seqof(rs[i]), leaf=rs[i]["leaf"], from_placement=rs[best]["placement_id"], to_placement=rs[i]["placement_id"], jaccard=round(bj, 3),
            sents_from=len(a), sents_to=len(b), hunks=hunks, sents_touched=touched, sents_added=added, sents_removed=removed,
            changed_char_share=round(ch/tot, 3), len_delta=len(rs[i]["prompt"]) - len(rs[best]["prompt"]), gap_min=round(gap, 1) if gap is not None else "",
            truncated_any=int(rs[i]["truncated"] or rs[best]["truncated"]), categories="|".join(k for k, _ in cats.most_common())))
with open(B/f"stats_v2/revision_pairs_{tag}.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
n_unique_folder = len(first); summ = dict(unique_texts_in_folders=n_unique_folder, revision_pairs_J_ge_0_5=len(out),
    non_first_texts=sum(len(v)-1 for v in byf.values()), new_drafts_J_lt_0_5=sum(len(v)-1 for v in byf.values()) - len(out))
for s in sorted(set(o["seq"] for o in out)) + ["ALL"]:
    os_ = [o for o in out if s == "ALL" or o["seq"] == s]; T = [o["sents_touched"] for o in os_]; H = [o["hunks"] for o in os_]
    C = [o["changed_char_share"] for o in os_]; G = [o["gap_min"] for o in os_ if o["gap_min"] != ""]; D = [o["len_delta"] for o in os_]
    cat = Counter(c for o in os_ for c in o["categories"].split("|") if c)
    summ[s] = dict(pairs=len(os_), jaccard_med=q([o["jaccard"] for o in os_], .5), hunks_med=q(H, .5), hunks_le2=sum(h <= 2 for h in H),
        sents_touched_p25=q(T, .25), sents_touched_med=q(T, .5), sents_touched_p75=q(T, .75), touched_le4=sum(t <= 4 for t in T), touched_le4_share=round(sum(t <= 4 for t in T)/len(T), 3),
        changed_char_share_med=q(C, .5), changed_le20pct=sum(c <= .2 for c in C), len_delta_med=q(D, .5), grew=sum(d > 0 for d in D), shrank=sum(d < 0 for d in D),
        gap_min_med=q(G, .5), gap_le30=sum(g <= 30 for g in G), changed_category_share=[(k, round(v/len(os_), 2)) for k, v in cat.most_common()])
json.dump(summ, open(B/f"stats_v2/revision_pairs_summary_{tag}.json", "w"), indent=1); print(json.dumps(summ, indent=0))
print("examples small:", [(o["from_placement"][:8], o["to_placement"][:8], o["sents_touched"]) for o in out if o["sents_touched"] <= 2][:6])
