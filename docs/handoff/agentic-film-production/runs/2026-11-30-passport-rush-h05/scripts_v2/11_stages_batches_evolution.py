#!/usr/bin/env python3
"""H05 v2: pipeline stages, submission batches (batch=4 test), per-sequence templates, weekly evolution,
revision patch sizes, and truncation sensitivity (lower/upper bounds for tail-dependent findings)."""
import json, re, csv, sys, statistics as st
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
B = Path(__file__).resolve().parent.parent
src = sys.argv[1] if len(sys.argv) > 1 else B/"snapshot/corpus_full_v2.jsonl"
tag = Path(src).stem
rows = [json.loads(l) for l in open(src)]
def ts(s): return datetime.fromisoformat(s.replace("Z", "+00:00")) if s else None
def q(xs, p): xs = sorted(xs); return xs[min(len(xs)-1, int(p*(len(xs)-1)))] if xs else None
def stage(r):
    p = r["path"]; k = r["output_kind"]
    if re.search(r"regen|/SH_", p, re.I): return "S5_regen_fix"
    if p.startswith("Art_direction/Assets/4_Vid_Slop_Check"): return "S3_motion_test"
    if p.startswith("Art_direction"):
        if k == "video": return "S3_motion_test"
        if len(r["prompt"]) < 400: return "S1b_image_edit"
        return "S1_element_design_image"
    if p == "(project root)": return "S0_root_tests"
    if k == "image": return "S4i_shot_keyframe_image"
    return "S4_sequence_shot_video"
for r in rows: r["stage"] = stage(r); r["seq"] = r["top"] if r["top"].startswith("Seq") else ("AD" if r["top"].startswith("Art") else "root")
CANON = ["SCENE CONTEXT", "ACTIVE REFERENCES", "LOCATION MAP", "FIRST FRAME", "FORMAT", "OPTICS", "CAMERA", "ACTION TIMING", "PHYSICS", "LIGHTING", "AUDIO", "STYLE", "POSITIVE CONSTRAINTS"]
def has(t, k): return bool(re.search(r"(?m)^\s*(?:#+\s*|\*\*)?" + re.escape(k), t))
def canon(t): return sum(has(t, k) for k in CANON)
def zh(t): return bool(re.search(r"[\u4e00-\u9fff]{20}", t))
first = {}
for r in rows:
    if r["sha"] not in first or (r["created_at"] or "") < (first[r["sha"]]["created_at"] or ""): first[r["sha"]] = r
U = list(first.values())
# 1) stages
stg = defaultdict(list); stgU = defaultdict(list)
for r in rows: stg[r["stage"]].append(r)
for r in U: stgU[r["stage"]].append(r)
out_st = []
for s in sorted(stg):
    rs, us = stg[s], stgU[s]; d = sorted(r["created_at"][:10] for r in rs if r["created_at"])
    out_st.append(dict(stage=s, placements=len(rs), unique_texts=len(us), jobs_per_text=round(len(rs)/max(1, len(us)), 1),
        len_med_unique=q([r["prompt_len"] for r in us], .5), canon_med_unique=q([canon(r["prompt"]) for r in us], .5),
        canon_ge10_unique=sum(canon(r["prompt"]) >= 10 for r in us), zh_unique=sum(zh(r["prompt"]) for r in us),
        ru_unique=sum(bool(re.search(r"[\u0400-\u04FF]{6}", r["prompt"])) for r in us),
        token_unique=sum(bool(re.search(r"<<<[^>]{1,60}>>>", r["prompt"])) for r in us), truncated_plc=sum(r["truncated"] for r in rs),
        models="; ".join(f"{m}:{c}" for m, c in Counter(str(r["model"]) for r in rs).most_common(4)), date_first=d[0] if d else "", date_last=d[-1] if d else "",
        date_p10=q(d, .1), date_p50=q(d, .5)))
with open(B/f"stats_v2/stages_{tag}.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(out_st[0].keys())); w.writeheader(); w.writerows(out_st)
# 2) submission batches: same (folder_id, sha), created_at within 3 s
grp = defaultdict(list)
for r in rows:
    if r["created_at"]: grp[(r["folder_id"], r["sha"])].append(ts(r["created_at"]))
bsz = Counter(); reps = Counter(); bsz_by_seq = defaultdict(Counter)
seq_of = {}
for r in rows: seq_of[(r["folder_id"], r["sha"])] = r["seq"]
for k, tl in grp.items():
    tl.sort(); reps[len(tl)] += 1; cur = 1
    for a, b in zip(tl, tl[1:]):
        if (b - a).total_seconds() <= 3: cur += 1
        else: bsz[cur] += 1; bsz_by_seq[seq_of[k]][cur] += 1; cur = 1
    bsz[cur] += 1; bsz_by_seq[seq_of[k]][cur] += 1
nb = sum(bsz.values()); nj = sum(k*v for k, v in bsz.items())
batch = dict(groups_folder_x_text=len(grp), batches=nb, jobs=nj, batch_size_hist=sorted(bsz.items()),
    batches_size4=bsz[4], batches_size4_share=round(bsz[4]/nb, 3), jobs_in_size4=4*bsz[4], jobs_in_size4_share=round(4*bsz[4]/nj, 3),
    batches_size1=bsz[1], repeat_hist=sorted(reps.items()), repeats_mult4=sum(v for k, v in reps.items() if k % 4 == 0), repeats_total=len(reps) and sum(reps.values()),
    repeats_mult4_share=round(sum(v for k, v in reps.items() if k % 4 == 0)/sum(reps.values()), 3),
    by_seq={s: dict(batches=sum(c.values()), size4=c[4], size1=c[1], size2=c[2], size_other=sum(v for k, v in c.items() if k not in (1, 2, 4))) for s, c in bsz_by_seq.items()})
# same-second siblings regardless of text (one submit producing N jobs?)
sec = Counter((r["folder_id"], (r["created_at"] or "")[:19]) for r in rows if r["created_at"])
batch["same_second_cluster_size_hist"] = sorted(Counter(sec.values()).items())
json.dump(batch, open(B/f"stats_v2/batches_{tag}.json", "w"), indent=1)
# 3) per-seq header fingerprints (first 6 canonical-like headers) on unique texts
H = re.compile(r"^\s*(?:#+\s*|\*\*)?([A-Z][A-Z0-9 /&\-()]{2,40}?|[\u4e00-\u9fff]{2,10})\s*(?:\*\*)?\s*[:：—]")
fp = defaultdict(Counter)
for r in U:
    hs = []
    for ln in r["prompt"].splitlines():
        m = H.match(ln)
        if m:
            h = re.sub(r"\s+", " ", m.group(1)).strip(); h = re.sub(r"^(SHOT|BEAT|SEGMENT) ?\d+.*", r"\1 n", h); h = re.sub(r"^段\d+", "段n", h)
            if h not in hs: hs.append(h)
    fp[r["seq"]][" > ".join(hs[:6]) or "(no headers)"] += 1
json.dump({k: v.most_common(8) for k, v in fp.items()}, open(B/f"stats_v2/seq_header_fingerprints_{tag}.json", "w"), indent=1, ensure_ascii=False)
# 4) weekly evolution (unique texts by first appearance, ISO week, UTC)
wk = defaultdict(list)
for r in U:
    if r["created_at"]: d = ts(r["created_at"]); wk[f"{d.isocalendar()[0]}-W{d.isocalendar()[1]:02d}"].append(r)
ev = []
for w_, rs in sorted(wk.items()):
    v = [r for r in rs if r["output_kind"] == "video"]
    ev.append(dict(week=w_, unique=len(rs), video_unique=len(v), len_med_video=q([r["prompt_len"] for r in v], .5),
        canon_ge10_video=sum(canon(r["prompt"]) >= 10 for r in v), zh_video=sum(zh(r["prompt"]) for r in v),
        positive_constraints=sum(bool(re.search(r"(?m)^\s*(?:\*\*)?POSITIVE (?:CONSTRAINTS|LOCKS)", r["prompt"])) for r in v),
        locks_header=sum(has(r["prompt"], "LOCKS") for r in v), uuid_token=sum(bool(re.search(r"<<<[0-9a-f]{8}-", r["prompt"])) for r in v),
        image_token=sum(bool(re.search(r"<<<image_\d+>>>", r["prompt"])) for r in v), hard_cut=sum(bool(re.search(r"(?i)hard cut|硬切", r["prompt"])) for r in v),
        match_ref_100=sum("100%匹配" in r["prompt"] or "100% match" in r["prompt"].lower() for r in v), truncated=sum(r["truncated"] for r in v)))
with open(B/f"stats_v2/evolution_weekly_{tag}.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(ev[0].keys())); w.writeheader(); w.writerows(ev)
# 5) revision patch sizes from 06 output
E = list(csv.DictReader(open(B/f"stats_v2/iteration_revision_edges_{tag}.csv")))
def seqof(leaf): t = leaf.split("/")[0]; return t if t.startswith("Seq") else ("AD" if t.startswith("Art") else "root")
patch = {}
for s in sorted(set(seqof(e["leaf"]) for e in E)) + ["ALL"]:
    es = [e for e in E if s == "ALL" or seqof(e["leaf"]) == s]
    ch = [int(e["lines_added"]) + int(e["lines_removed"]) for e in es]; rt = [float(e["char_ratio"]) for e in es if e["char_ratio"]]
    gaps = []
    for e in es:
        a, b = ts(e["from_created"] + "+00:00" if e["from_created"] else ""), ts(e["to_created"] + "+00:00" if e["to_created"] else "")
        if a and b: gaps.append((b - a).total_seconds()/60)
    patch[s] = dict(edges=len(es), lines_changed_p25=q(ch, .25), lines_changed_med=q(ch, .5), lines_changed_p75=q(ch, .75),
        le4_lines=sum(c <= 4 for c in ch), le8_lines=sum(c <= 8 for c in ch), ratio_med=q(rt, .5), ratio_ge08=sum(x >= .8 for x in rt), ratio_lt05=sum(x < .5 for x in rt),
        gap_min_med=round(q(gaps, .5), 1) if gaps else None, gap_le30=sum(g <= 30 for g in gaps))
json.dump(patch, open(B/f"stats_v2/revision_patch_sizes_{tag}.json", "w"), indent=1)
# 6) truncation sensitivity on SEQ video unique texts
SEQ = [r for r in U if r["seq"].startswith("Seq") and r["output_kind"] == "video"]
TAIL = {"AUDIO": r"(?m)^\s*(?:\*\*)?AUDIO|音频|音效", "STYLE": r"(?m)^\s*(?:\*\*)?STYLE|风格", "POSITIVE_CONSTRAINTS": r"(?m)^\s*(?:\*\*)?POSITIVE (?:CONSTRAINTS|LOCKS)",
        "LIGHTING": r"(?m)^\s*(?:\*\*)?LIGHTING|光", "PHYSICS": r"(?m)^\s*(?:\*\*)?PHYSICS|物理", "canon_ge10": None, "negative_section": r"(?m)^\s*(?:\*\*)?(?:NEGATIVE|AVOID|DO NOT)\b[^\n]{0,30}[:：]"}
sens = {}
comp = [r for r in SEQ if not r["truncated"]]; tr = [r for r in SEQ if r["truncated"]]
for k, rx in TAIL.items():
    f = (lambda r: canon(r["prompt"]) >= 10) if rx is None else (lambda r, rx=rx: bool(re.search(rx, r["prompt"])))
    c1 = sum(f(r) for r in comp); t1 = sum(f(r) for r in tr)
    sens[k] = dict(complete_n=len(comp), complete_has=c1, complete_rate=round(c1/len(comp), 3), trunc_n=len(tr), trunc_visible_has=t1,
        all_lower_bound=round((c1 + t1)/len(SEQ), 3), all_upper_bound=round((c1 + len(tr))/len(SEQ), 3))
sens["_note"] = "lower bound = truncated tail assumed absent; upper bound = truncated tail assumed present"
sens["trunc_unique_by_seq"] = Counter(r["seq"] for r in tr).most_common()
sens["trunc_placements_by_seq"] = Counter(r["seq"] for r in rows if r["truncated"]).most_common()
json.dump(sens, open(B/f"stats_v2/truncation_sensitivity_{tag}.json", "w"), indent=1)
# 7) misc phrase counts on unique texts
P = {"match_ref_100pct": r"100%匹配|100% match", "zero_dialogue": r"零台词|no dialogue|without dialogue", "animated_on_twos": r"(?i)animated on twos|一拍二",
     "real_weight": r"(?i)real weight", "single_light_source": r"(?i)single (?:key )?light|单一光源|唯一光源", "lens_lock": r"(?i)lens lock|焦距锁定|镜头锁定",
     "screen_coords_pct": r"\bx\s?\d{1,3}%|x: 0%|\d{1,3}% from (?:the )?(?:left|right|top|bottom)", "first_frame_in_motion": r"(?i)already (?:in|mid)[- ]?(?:motion|action)|已经在动作中|动作进行中",
     "hard_lock_header": r"(?m)^\s*[A-Z][A-Z \-]{2,30} LOCK \(HARD LOCK\)", "rule_first_header": r"(?m)^\s*(?:ANIMATION|LANDING|PERFORMANCE) RULE FIRST",
     "russian_dialogue_line": r"[\"“][^\"”]*[\u0400-\u04FF]{3,}[^\"”]*[\"”]"}
misc = {}
for k, rx in P.items():
    hits = [r for r in U if re.search(rx, r["prompt"])]
    misc[k] = dict(unique=len(hits), by_seq=Counter(r["seq"] for r in hits).most_common(), example_ids=[r["placement_id"][:8] for r in hits[:3]])
json.dump(misc, open(B/f"stats_v2/phrase_counts_{tag}.json", "w"), indent=1, ensure_ascii=False)
for o in out_st: print(o)
print(json.dumps(batch)[:1500]); print(json.dumps(patch)); print(json.dumps(sens)); print(json.dumps(misc, ensure_ascii=False))
for e in ev: print(e)
for k, v in fp.items(): print(k, v.most_common(3))
