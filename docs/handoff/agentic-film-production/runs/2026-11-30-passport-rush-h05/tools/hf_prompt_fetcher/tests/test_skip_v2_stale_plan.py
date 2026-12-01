#!/usr/bin/env python3
"""v0.1.7: --skip-v2 must ignore a stale next_batch.json plan and only skip actually stored prompts."""
import json, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import hfpf  # noqa: E402

EXCL = "01M8NE7DND81MZBJZ9J2SAN6T5"


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))


d = Path(tempfile.mkdtemp())
store = d / "store"
store.mkdir()
(store / "prompts").mkdir()
(store / "config.json").write_text(json.dumps({
    "schema": 1, "tool": "hfpf/0.1.7", "exclude_ids": [EXCL],
}))
# Four catalog placements: one stored in v2, one only planned in a stale next_batch,
# one truly missing, and the hard-excluded id (must never be planned).
write_jsonl(store / "placements.jsonl", [
    {"placement_id": "pid-stored", "item_id": "src-stored", "folder_id": "f1"},
    {"placement_id": "pid-planned", "item_id": "src-planned", "folder_id": "f1"},
    {"placement_id": "pid-missing", "item_id": "src-missing", "folder_id": "f2"},
    {"placement_id": EXCL, "item_id": "src-excl", "folder_id": "f2"},
])
(store / "index.jsonl").write_text("")

v2 = d / "v2"
(v2 / "raw" / "prompts").mkdir(parents=True)
(v2 / "raw" / "prompts" / "pid-stored.json").write_text("{}")
write_jsonl(v2 / "raw" / "prompt_index.jsonl", [
    {"placement_id": "pid-stored", "item_id": "src-stored"},
])
# Stale plan: pid-planned is listed but has no stored file/index row.
# pid-stored is also listed in next_batch; being stored, it must still be skipped.
(v2 / "next_batch.json").write_text(json.dumps({
    "calls": [
        {"arguments": {"placement_id": "pid-planned"}},
        {"arguments": {"placement_id": "pid-stored"}},
    ]
}))

st = hfpf.Store(store)
f_pids, f_srcs = hfpf.foreign_done(v2)
batch = hfpf.plan_batch(st, 100, False, skip_v2=v2)
planned = [x["placement_id"] for x in batch]

ok_foreign = (
    "pid-stored" in f_pids
    and "src-stored" in f_srcs
    and "pid-planned" not in f_pids
    and "src-planned" not in f_srcs
)
ok_plan = set(planned) == {"pid-planned", "pid-missing"}
ok_excl = EXCL not in planned
ok_version = hfpf.VERSION == "0.1.7"

# Without skip_v2, stored+planned+missing are all planned (excluded still omitted).
batch_all = hfpf.plan_batch(st, 100, False, skip_v2=None)
ok_noskip = set(x["placement_id"] for x in batch_all) == {"pid-stored", "pid-planned", "pid-missing"}

ok = ok_foreign and ok_plan and ok_excl and ok_version and ok_noskip
print(json.dumps({
    "VERSION": hfpf.VERSION,
    "foreign_pids": sorted(f_pids),
    "foreign_srcs": sorted(s for s in f_srcs if s),
    "planned": planned,
    "planned_without_skip_v2": [x["placement_id"] for x in batch_all],
    "ok_foreign": ok_foreign,
    "ok_plan": ok_plan,
    "ok_excl": ok_excl,
    "ok_version": ok_version,
    "ok_noskip": ok_noskip,
    "PASS": ok,
}, ensure_ascii=False))
sys.exit(0 if ok else 1)
