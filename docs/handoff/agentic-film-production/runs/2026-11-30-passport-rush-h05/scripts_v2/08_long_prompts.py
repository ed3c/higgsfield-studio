#!/usr/bin/env python3
"""Why prompts reach 16k: per-section char share (canonical upper-case headers) for long and truncated unique texts."""
import json, sys, re, csv
from collections import Counter, defaultdict
from pathlib import Path
B = Path(__file__).resolve().parent.parent
src = sys.argv[1] if len(sys.argv) > 1 else B/"snapshot/corpus_full_v2.jsonl"
tag = Path(src).stem
rows = [json.loads(l) for l in open(src)]
U = {}
for r in rows: U.setdefault(r["sha"], r)
H = re.compile(r"^\s*(?:#+\s*|\*\*)?([A-Z][A-Z0-9 /&\-—()',]{3,60}?)(?:\s*[:—–-]|\*\*|$)")
def sections(t):
    cur = "_PREAMBLE"; out = Counter(); order = []
    for ln in t.splitlines():
        s = ln.strip(); m = H.match(s)
        if m and len(s) < 90 and sum(ch.isupper() for ch in m.group(1)) >= 4:
            cur = re.sub(r"\s+", " ", m.group(1)).strip(" —-")
            cur = re.sub(r"^(SHOT|BEAT|SEGMENT) \d+.*", r"\1 n", cur); cur = re.sub(r"^HARD CUT.*", "HARD CUT", cur)
            order.append(cur)
        out[cur] += len(ln) + 1
    return out, order
groups = {"trunc_16384": [r for r in U.values() if r["truncated"]],
          "long_12k_complete": [r for r in U.values() if r["prompt_len"] >= 12000 and not r["truncated"]],
          "mid_4k_12k": [r for r in U.values() if 4000 <= r["prompt_len"] < 12000]}
res = {}; lastsec = Counter()
with open(B/f"stats_v2/long_prompt_sections_{tag}.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["group", "n_unique", "section", "n_prompts_with", "char_share", "mean_chars"])
    for g, rs in groups.items():
        tot = Counter(); cnt = Counter(); T = 0
        for r in rs:
            s, order = sections(r["prompt"]); T += sum(s.values())
            for k, v in s.items(): tot[k] += v; cnt[k] += 1
            if g == "trunc_16384" and order: lastsec[order[-1]] += 1
        top = tot.most_common(25); res[g] = [(k, round(v/T, 3), cnt[k]) for k, v in top[:15]]
        for k, v in top: w.writerow([g, len(rs), k, cnt[k], round(v/T, 3), round(v/cnt[k])])
res["trunc_last_visible_section"] = lastsec.most_common(10)
json.dump(res, open(B/f"stats_v2/long_prompt_summary_{tag}.json", "w"), indent=1); 
for k, v in res.items(): print(k, len(groups.get(k, [])), v)
