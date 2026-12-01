#!/usr/bin/env python3
"""H05 v2: polarity of sentences INSIDE 'POSITIVE CONSTRAINTS/LOCKS' blocks (unique texts): are they really phrased positively?"""
import json, re, sys
from pathlib import Path
B = Path(__file__).resolve().parent.parent
src = sys.argv[1] if len(sys.argv) > 1 else B/"snapshot/corpus_full_v2.jsonl"; tag = Path(src).stem
U = {}
for l in open(src):
    r = json.loads(l); U.setdefault(r["sha"], r)
NEG = re.compile(r"(?i)\b(?:no|not|never|without|avoid|don't|do not|nothing|none)\b|绝不|不要|不得|禁止|没有|不")
HDR = re.compile(r"(?m)^\s*(?:\*\*)?[A-Z][A-Z0-9 /&\-()]{2,40}(?:\*\*)?\s*[:：—]")
blocks = 0; sn = 0; sneg = 0; texts_all_pos = 0
for r in U.values():
    t = r["prompt"]
    for m in re.finditer(r"(?m)^\s*(?:\*\*)?POSITIVE (?:CONSTRAINTS|LOCKS)[^\n]*\n?", t):
        rest = t[m.end():]; nx = HDR.search(rest); body = (m.group(0) + rest[:nx.start()] if nx else m.group(0) + rest)
        ss = [s for s in re.split(r"(?<=[.!?。！？;；])\s+|\n+", body) if len(s.strip()) > 8][1:]
        if not ss: continue
        blocks += 1; n = sum(bool(NEG.search(s)) for s in ss); sn += len(ss); sneg += n; texts_all_pos += (n == 0)
out = dict(blocks=blocks, sentences=sn, sentences_with_negation=sneg, negation_share=round(sneg/max(1, sn), 3), blocks_fully_positive=texts_all_pos)
json.dump(out, open(B/f"stats_v2/constraint_block_polarity_{tag}.json", "w"), indent=1); print(out)
