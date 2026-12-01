#!/usr/bin/env python3
"""H05 v2: reference-token system + Element usage + <<<UUID>>> resolution against the official Elements export.
Resolution is STRICT: a UUID counts as resolved only if it equals an Element ID in the export CSV (or a project item/placement/folder id).
Role labels taken from the prompt text next to an unresolved token are reported as `inferred_role` (hypothesis, not resolution)."""
import json, re, csv, sys
from collections import Counter, defaultdict
from pathlib import Path
B = Path(__file__).resolve().parent.parent; PR = B.parent
src = sys.argv[1] if len(sys.argv) > 1 else B/"snapshot/corpus_full_v2.jsonl"
tag = Path(src).stem
rows = [json.loads(l) for l in open(src)]
def load_el(p):
    out = {}
    for r in csv.DictReader(open(p, encoding="utf-8-sig")): out[r["ID"]] = r
    return out
EL = load_el(PR/"official_export_20261130/elements_20261130.csv"); EL27 = load_el(PR/"elements_all_20261127.csv")
assert set(EL) == set(EL27), "element exports differ"
MAPV1 = {m["uuid"]: m for m in json.load(open(PR/"official_export_20261130/UUID_ELEMENT_MAP_v1.json"))["map"]}
V2 = PR/"inventory_mcp_20261130/v2"
state = json.load(open(V2/"crawl_state.json"))
proj_ids = set(state["folders"]) | {r["item_id"] for r in rows} | {r["placement_id"] for r in rows}
UU = re.compile(r"<<<([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})>>>")
ROLE = re.compile(r"<<<([0-9a-f-]{36})>>>\s*(?:[—–\-:=]|is|\()\s*(?:the\s+)?([A-Z][A-Z0-9 /&'\-]{2,40}|[A-Za-z][\w '\-]{2,40}?)(?=[:.,(—–\n])")
first = {}
for r in rows:
    if r["sha"] not in first or (r["created_at"] or "") < (first[r["sha"]]["created_at"] or ""): first[r["sha"]] = r
U = list(first.values())
plc = Counter(); uniq = Counter(); dates = defaultdict(list); leaves = defaultdict(Counter); roles = defaultdict(Counter); trunc_only = Counter()
for r in rows:
    for u in set(UU.findall(r["prompt"])):
        plc[u] += 1; dates[u].append((r["created_at"] or "")[:19]); leaves[u][r["top"]] += 1
for r in U:
    for u in set(UU.findall(r["prompt"])): uniq[u] += 1
    for u, role in ROLE.findall(r["prompt"]): roles[u][role.strip().upper()[:40]] += 1
res = []
for u in sorted(plc, key=lambda x: -plc[x]):
    e = EL.get(u); ds = sorted(d for d in dates[u] if d)
    res.append(dict(uuid=u, resolved=bool(e) or u in proj_ids, resolved_via=("elements_export" if e else "project_ids" if u in proj_ids else ""),
        element_name=e["Name"] if e else "", category=e["Category"] if e else "", element_created=(e["Created at"][:19] if e else ""),
        in_map_v1=u in MAPV1, map_v1_resolved=bool(MAPV1.get(u, {}).get("resolved")),
        placements=plc[u], unique_texts=uniq[u], first_use=ds[0] if ds else "", last_use=ds[-1] if ds else "",
        tops="; ".join(f"{k}:{v}" for k, v in leaves[u].most_common()),
        inferred_role_from_text="; ".join(f"{k}:{v}" for k, v in roles[u].most_common(3)) if not e else ""))
with open(B/f"stats_v2/uuid_resolution_{tag}.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(res[0].keys())); w.writeheader(); w.writerows(res)
# element usage (all 17 elements) by UUID token and @handle
el_use = []
for eid, e in EL.items():
    nm = e["Name"]; hp = re.compile(r"(?<![\w.])@" + re.escape(nm) + r"\b")
    h_plc = sum(1 for r in rows if hp.search(r["prompt"])); h_u = sum(1 for r in U if hp.search(r["prompt"]))
    el_use.append(dict(element=nm, category=e["Category"], created=e["Created at"][:19], uuid_placements=plc.get(eid, 0), uuid_unique_texts=uniq.get(eid, 0),
        handle_placements=h_plc, handle_unique_texts=h_u, first_uuid_use=(sorted(d for d in dates[eid] if d) or [""])[0], desc_lang=("ru" if re.search(r"[\u0400-\u04FF]", e["Description"]) else "en"), desc_len=len(e["Description"])))
with open(B/f"stats_v2/element_usage_{tag}.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(el_use[0].keys())); w.writeheader(); w.writerows(el_use)
# token system overview by top (unique texts)
def has(rx, t): return bool(re.search(rx, t))
tops = sorted(set(r["top"] for r in U)); tok = defaultdict(Counter); nt = Counter(r["top"] for r in U)
for r in U:
    t = r["prompt"]; k = r["top"]
    tok[k]["image_N"] += has(r"<<<image_\d+>>>", t); tok[k]["video_N"] += has(r"<<<video_\d+>>>", t)
    tok[k]["uuid"] += has(UU.pattern, t); tok[k]["uuid_resolved"] += any(u in EL for u in UU.findall(t))
    tok[k]["uuid_unresolved"] += any(u not in EL and u not in proj_ids for u in UU.findall(t))
    tok[k]["any_token"] += has(r"<<<[^>]{1,60}>>>", t); tok[k]["at_handle"] += has(r"(?<![\w.])@[A-Za-z_][\w\-]*", t)
    tok[k]["role_decl"] += has(r"<<<[^>]{1,60}>>>\s*[—–-]\s*[A-Z][A-Z /&'-]{2,40}:", t)
    tok[k]["scope_clause"] += has(r"(?i)(only|仅|只取)[^.\n]{0,40}(motion|timing|style|appearance|画风|运动)|appearance only|reference only|do not reproduce|不取内容", t)
    tok[k]["sole_source"] += has(r"(?i)source of truth|sole source|only source|唯一来源|唯一参考", t)
    tok[k]["max_image_slot_ge5"] += max([int(x) for x in re.findall(r"<<<image_(\d+)>>>", t)] or [0]) >= 5
with open(B/f"stats_v2/ref_tokens_by_top_unique_{tag}.csv", "w", newline="") as fh:
    keys = ["any_token", "image_N", "video_N", "uuid", "uuid_resolved", "uuid_unresolved", "at_handle", "role_decl", "scope_clause", "sole_source", "max_image_slot_ge5"]
    w = csv.writer(fh); w.writerow(["top", "n_unique"] + keys)
    for k in tops: w.writerow([k, nt[k]] + [tok[k][x] for x in keys])
    w.writerow(["ALL", len(U)] + [sum(tok[k][x] for k in tops) for x in keys])
slots = Counter(); 
for r in U:
    for x in set(re.findall(r"<<<(image|video)_(\d+)>>>", r["prompt"])): slots[f"{x[0]}_{x[1]}"] += 1
nres = sum(1 for x in res if x["resolved"]); tot_pl = sum(plc.values())
summ = dict(distinct_uuids=len(res), resolved=nres, unresolved=len(res)-nres, resolution_rate=round(nres/len(res), 3),
    placement_refs=tot_pl, placement_refs_resolved=sum(x["placements"] for x in res if x["resolved"]),
    unique_text_refs=sum(uniq.values()), unique_text_refs_resolved=sum(x["unique_texts"] for x in res if x["resolved"]),
    map_v1_distinct=len(MAPV1), map_v1_resolved=sum(1 for m in MAPV1.values() if m["resolved"]), new_vs_map_v1=[x["uuid"][:8] for x in res if not x["in_map_v1"]],
    elements_total=len(EL), elements_referenced_by_uuid=sum(1 for e in el_use if e["uuid_placements"]), elements_never_referenced=[e["element"] for e in el_use if not e["uuid_placements"] and not e["handle_placements"]],
    slot_usage_top=slots.most_common(20), unique_texts=len(U))
json.dump(summ, open(B/f"stats_v2/uuid_element_summary_{tag}.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(summ, ensure_ascii=False)); print(open(B/f"stats_v2/ref_tokens_by_top_unique_{tag}.csv").read())
for x in res: print(x["uuid"][:8], x["resolved"], x["element_name"], x["placements"], x["unique_texts"], x["first_use"][:10], x["tops"][:60], "|", x["inferred_role_from_text"][:90])
for e in el_use: print(e)
