#!/usr/bin/env python3
"""H05 v2 snapshot: every stored prompt from the READ-ONLY Phase B v2 store (14,361 placements -> 14,358 sources).
Writes snapshot/corpus_full_v2.jsonl (new file; never overwrites v1 snapshots).
Fix vs v1: `leaf` is unique per folder_id (duplicate path names get a ' [fid8]' suffix), so grouping = folder_id."""
import json, hashlib
from collections import defaultdict
from pathlib import Path
V2 = Path("/workspace/afp-private/passport_rush/inventory_mcp_20261130/v2")
OUT = Path(__file__).resolve().parent.parent / "snapshot" / "corpus_full_v2.jsonl"
FORBID = "01M8NE7DND81MZBJZ9J2SAN6T5"
assert not OUT.exists(), f"{OUT} exists; refuse to overwrite"
state = json.load(open(V2/"crawl_state.json")); folders = state["folders"]
idx_by_item = {}
for l in open(V2/"raw/prompt_index.jsonl"):
    r = json.loads(l); idx_by_item[r["item_id"]] = r
assets = [json.loads(l) for l in open(V2/"assets_items.jsonl")]
path_fids = defaultdict(set)
for a in assets: path_fids[(folders.get(a["folder_id"]) or {}).get("path", "(project root)")].add(a["folder_id"])
rows, miss = [], []
for a in assets:
    pid = a["placement_id"]
    if FORBID in pid or FORBID in (a.get("item_id") or ""): continue
    fid = a["folder_id"]; path = (folders.get(fid) or {}).get("path", "(project root)")
    leaf = path if len(path_fids[path]) == 1 else f"{path} [{fid[:8]}]"
    ix = idx_by_item.get(a["item_id"])
    if not ix: miss.append(pid); continue
    doc = json.loads((V2/"raw/prompts"/f"{ix['placement_id']}.json").read_text())
    det = (doc.get("details") or [{}])[0]; pr = det.get("prompt") or ""
    tr = det.get("prompt_truncated"); tr = (str(tr).lower() == "true") if not isinstance(tr, bool) else tr
    top = path.split("/")[0] if not path.startswith("Art_direction") else "/".join(path.split("/")[:3])
    rows.append(dict(placement_id=pid, store_file=ix["placement_id"], leaf=leaf, path=path, folder_id=fid, top=top,
        item_id=a["item_id"], model=a.get("model_id"), output_kind=a.get("output_kind"), media_type=det.get("media_type"),
        created_at=a.get("created_at"), added_at=a.get("added_at"), liked_at=a.get("liked_at"), is_favourite=a.get("is_favourite"),
        status=a.get("status"), source=ix.get("from"), prompt=pr, prompt_len=len(pr), truncated=bool(tr) or len(pr) >= 16384,
        sha=hashlib.sha256(pr.encode()).hexdigest()))
with open(OUT, "w") as f:
    for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")
print(json.dumps(dict(n=len(rows), missing=len(miss), truncated=sum(r["truncated"] for r in rows),
    unique_sources=len({r["item_id"] for r in rows}), unique_text=len({r["sha"] for r in rows}),
    leaves=len({r["leaf"] for r in rows}), folder_ids=len({r["folder_id"] for r in rows}), paths=len({r["path"] for r in rows}),
    dup_paths={p: len(v) for p, v in path_fids.items() if len(v) > 1})))
