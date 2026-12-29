# Handoff — Cinematography Contract × Evidence-Driven Agent Context Reduction

Contract ID: HFS-CC-2026-12-29
Date: 2026-12-29 (Asia/Taipei)
Target repository: ed3c/higgsfield-studio
Decision: DECISION_COMPLETE (handoff scope and design policy only)
Implementation: STOPPED_FOR_HUMAN_GO / NOT_AUTHORIZED
Parent Goal: OPEN
Native behavior, generated-film effectiveness, audit claims, ablation, holdout, promotion, production adoption: NOT_RUN unless a specific existing source records its own separate result.
Audience: next Main/Supervisor, NOT a clean-room Runner payload, evaluator answer key or admission receipt.

## 0. Read first: exact authority, handoff placement and stopping boundary

The user explicitly requests: 「使用 soodles thinking route 雙腦反證與 Ponytail，完整保留 Cinematography Contract、12 項維度、文字稽核、中間產物、A/B/C 消融、獨立 Holdout 及既有驗收邊界，直到 Decision-Complete，直接 commit handoff.md 至 higgsfield-studio 並取得 Exact Git Readback，僅交接不實作。」

This authorizes writing ONE new handoff.md and reading back that exact Git commit, not implementation. Use independent branch handoff/cinematography-contract-20261229 rooted at the verified current main and path docs/handoff/cinematography-contract/handoff.md, to preserve the existing root handoff.md and all preceding evidence. Do not merge main, create PR/Issue, modify product code, tests, schemas, rules, skills, budget, or earlier artifacts; do not dispatch a Worker, run benchmarks, install tools, start another runtime, download private media, spend credits, publish assets, or invoke paid generation. No background scheduling. The new conversation shall receive explicit fresh GO before any implementation/experiment; actual paid generation also needs the original current provider, budget, entitlement, and user cost approval. A document never grants runtime/admission/landing authority. Keep the original Owner's guard/next, Frozen stage, STOP, refusal and unknown effect. The handoff's Exact Git Readback is a separate receipt, not a future SHA included in this document. Do not assume this document has already been consumed by any native agent.

Current exact source readbacks:
- Higgsfield Studio main: f2e54aed36a509eeb64215569579cf3cf0fb09a7; commit tree d34e012fa240799f3cd48ed4038518f431f9b6ff. [Commit](https://github.com/ed3c/higgsfield-studio/commit/f2e54aed36a509eeb64215569579cf3cf0fb09a7).
- Soodles main: 1818c3a0089c7918a9c19d359e8cc9b277dac3c4; commit tree d0de869c92425225c7acb4e8ec7e00086ad1206d. [Commit](https://github.com/ed3c/soodles/commit/1818c3a0089c7918a9c19d359e8cc9b277dac3c4).
- Both heads freshly re-read in this handoff turn. Re-read actual main and Owner/provider state after GO. Pin original historical sources; do not reconstruct old evidence from new main.
- Studio is PUBLIC. This file contains public-safe method, Git references, sanitized placeholder examples, and aggregate inventory only. Never write credentials, account/private paths, private prompt corpus, restricted media, hidden oracle key, personally identifying reference data, or private asset locators into it. Store authorized private bytes in the existing Owner-controlled artifact store, with redacted content hash/manifest only as permitted.

Method source, exact Soodles versions:
- [Thinking Router](https://github.com/ed3c/soodles/blob/1818c3a0089c7918a9c19d359e8cc9b277dac3c4/.agents/skills/thinking-router/SKILL.md), blob 042d438f32937aedc281dfc85425fde05e5278cd.
- [Think](https://github.com/ed3c/soodles/blob/1818c3a0089c7918a9c19d359e8cc9b277dac3c4/.agents/skills/think/SKILL.md), blob bd58c9f3f11595c7b1a342c37b330b51bfad9593.
- [Dual brain model](https://github.com/ed3c/soodles/blob/1818c3a0089c7918a9c19d359e8cc9b277dac3c4/.agents/skills/thinking-router/references/dual-brain-model.md), blob 06f16c214264a6313d9777d0edf4b3c014b0f442.
- [Ponytail](https://github.com/ed3c/soodles/blob/1818c3a0089c7918a9c19d359e8cc9b277dac3c4/.agents/skills/ponytail/SKILL.md), blob b76922f76ec6f4db532203c55d710b749fa1f6af.
- [Handoff](https://github.com/ed3c/soodles/blob/1818c3a0089c7918a9c19d359e8cc9b277dac3c4/.agents/skills/handoff/SKILL.md), blob a224edc643a20ddb989f9bca1547440169159810; original manual entry, disable-model-invocation true, default OS temp, user expressly overrides destination to Git.
- [Codex Swarm](https://github.com/ed3c/soodles/blob/1818c3a0089c7918a9c19d359e8cc9b277dac3c4/.agents/skills/codex-swarm/SKILL.md), blob 3b36e834a8e7bcf0c53e31e8a5f6293e4de46dae; [coordination](https://github.com/ed3c/soodles/blob/1818c3a0089c7918a9c19d359e8cc9b277dac3c4/.agents/skills/codex-swarm/references/coordination.md).
- [Soodles AGENTS](https://github.com/ed3c/soodles/blob/1818c3a0089c7918a9c19d359e8cc9b277dac3c4/AGENTS.md), [Test Manager](https://github.com/ed3c/soodles/blob/1818c3a0089c7918a9c19d359e8cc9b277dac3c4/.agents/skills/test-manager/SKILL.md), [Test Manager process](https://github.com/ed3c/soodles/blob/1818c3a0089c7918a9c19d359e8cc9b277dac3c4/contracts/test-manager-process.md), [Harness² protocol](https://github.com/ed3c/soodles/blob/1818c3a0089c7918a9c19d359e8cc9b277dac3c4/docs/pclass-harness-optimization-protocol.md), [Cognitive Evolution handoff](https://github.com/ed3c/soodles/blob/1818c3a0089c7918a9c19d359e8cc9b277dac3c4/docs/cognitive-evolution/handoff.md) blob c4f155b78299b4eb5955df0354b8693ed8b50760; [Skill Composition with Eval fixed method](https://github.com/ed3c/soodles/blob/37e41302e361249848e1013a7c8267ad3c1c33f0/.agents/skills/thinking-router/SKILL.md#思考對象skill-composition-with-eval).
- [Original Codex Swarm handoff](https://github.com/ed3c/soodles/blob/6aac226bd00298cd72fb53b69b7124264d3910cb/docs/codex-swarm/handoff.md). Preserve original SW-E01–SW-E28/SW-EXP-01, Dispatch/PR #498, AESVL, SC01–SC10, and separate native owner acceptance. This is NOT a new acceptance of any of those original controls.

The Session used source-read methodology in the same Session, not a native Skill-tool invocation or two independent agents. User authorized this specific handoff, not implementation. V2 default; scoped V3 used for genuine multi-interface/causal issues (see §15); no transcript of private reasoning, no extra method state. Do not re-open already settled scope unless new evidence materially changes Scope, Owner, Oracle, authority or acceptance. Preserve source-bound single intent-compile.prompt_delta relative to full next consumer baseline, or NOOP; do not create a second Prompt Delta mechanism, scheduler, Manager, or global gate.

## 1. Original goal and requirements (semantic conservation)

Goal: AI-generated cinematic film should be observationally comparable to live-action photography when live-action is the intended aesthetic. Convert cinematography knowledge into a verifiable Domain Contract with typed constraints, independently judged artistic outcomes, reproducible intermediate artifacts, compiled target prompts, per-shot/sequence acceptance, and feedback. Improve accepted film quality per actual token/credit/time, not raw resolution, prompt length, or number of takes. Preserve HFS prior accepted-film-seconds/Million Tokens and accepted-film-seconds/Higgsfield Credit; cost denominator includes failed attempts, verifier overhead, actual provider receipts; zero credits does not imply zero total cost. No new Manager or second Harness.

Original observation: 8K/ultra-realistic/cinematic adjectives are not sufficient. The seven photography techniques in the conversation are (1) focal length plus camera position/distance, (2) motivated light source and shadow, (3) natural skin pores/peach fuzz/tone variation/specular detail, (4) object weight and secondary motion, (5) camera inertia/handheld/focus/shutter blur, (6) optical rendering (highlight roll-off, optional halation/grain/DoF, controlled sharpness), (7) cross-shot color and light continuity. Full semantic corrections: 24/35/50/85/135mm are indicative on a stated sensor; perspective compression is primarily camera-subject distance at matched framing, not focal length alone. Skin/material consistency must persist over time. Realistic digital cinema does not require grain/halation; avoid blanket filters, artificial HDR, retouching, over-sharpening. 24 fps/180 degrees = 1/48 s is one example, not mandatory. ACES is color management, not one look. Photographic judgment depends on intended style. Additional gaps from the conversation: Temporal Consistency, Spatial Consistency, Contact Physics, Camera Parallax, Shot Continuity. Intentional stylization or anti-physics must be declared up front rather than flagged mechanically as a realism defect.

The user then requested, verbatim in substance: establish a verifiable Cinematography Contract converting cinematography into generation constraints and independent evaluations, including intermediate artifacts and target prompt settings; Session uses $codex-swarm to preregister controls and holdout validation for agent-driven pipeline; integrate existing Skill Composition with Eval, Cognitive Evolution, Prompt Delta. Audit every agent-facing unstructured text in this repo (AGENTS.md, skills, rules, architecture/spec Markdown) and replace as much as possible by executable code, types, lint and tests, then prove which text deserves context.
1. Inventory: list every document, rule and skill with bytes; classify each claim as redundant restatement (remove), mechanizable (convert to linter/compiler/type API/test then remove prose), irreducible judgment (retain candidate only if concise).
2. First move enforceable rules into CI/lint/tests and remove redundant prose; minimal root instructions retain only what automation cannot catch. No blanket deletion of evidence or upstream source.
3. Before retaining any remaining directions/skills, run blinded ablation: one or two representative real repo tasks, objective rubric and stress tests; preregister pruning rule (larger text group must have median at least 2 points better than smaller or discard larger), fresh isolated clean commits with only tested text differing, 3 new runs per condition; A full current instructions/skills, B domain-only instructions, C minimal root only (zero skills/extra docs). Audit actual dialogue/file-open and injected-System-Prompt leakage. Score only blind diffs and build artifacts after removing branch names, SHA, labels, notes; independent reviewer model plus automated probes.
4. Report scorecard, files/skills never opened, where additional text hurt/helped, remove everything failing prereg pruning, and convert recurring failures into tests/lint rather than more prose.

Latest user request is to preserve ALL of the above, the previous architecture and 12 dimensions, intermediate artifacts, A/B/C, independent Holdout and existing acceptance boundaries, implement NOTHING, and commit/read back this handoff only. The next Session may not turn this handoff into new scope, private media access, provider spend, production deployment, a blanket root rewrite or new swarm.

Measurement: exact source inventory; deterministic schema/compiler/lint and controls; independent physical/semantic/trajectory/adversarial/Golden evidence; effect isolation, real blind evaluation; measured context tokens/cost/quality; actual readback and preserved original oracle. Effort Horizon for this turn: one document and git readback only. Future run horizon, exact provider, assets, entitlement, limits, model/version and run costs must be selected and SEALED before any dispatch, from actual Owner evidence under fresh GO. They are execution prerequisites, not silent assumptions and not this turn's authorization.

## 2. Source baseline and preservation boundaries

Relevant Studio fixed artifacts (all at f2e54aed36a509eeb64215569579cf3cf0fb09a7 unless indicated):
- [Existing ROOT HFS handoff](https://github.com/ed3c/higgsfield-studio/blob/f2e54aed36a509eeb64215569579cf3cf0fb09a7/handoff.md), blob 2a5d2b48b4a189cf6e1f78eddc09d3764d11c69c: HFS-Q01–Q06=A; HFS-H01–H36; original Antigravity Native Swarm / Gemini Neon primary film-production direction, Blender-first when applicable, MAGI-2 candidate, only complementary skills, no imported strong Claude Code runtime, original Artwork IR/Shot IR/Optical IR/Elements/Asset Registry/Budget/Managers, artistic quality and original Oracle. Preserve exact earlier obligations and research, no overwrite. Current CC codex-swarm is Soodles engineering experiment/verification orchestration, not replacement for Antigravity film-production runtime. Where a real native integration is necessary, confirm actual supported interface and Owner before any experiment.
- [Agentic Film Production prior handoff](https://github.com/ed3c/higgsfield-studio/blob/f2e54aed36a509eeb64215569579cf3cf0fb09a7/docs/handoff/agentic-film-production/handoff.md), blob a2f724e49f1869abd6c29ac9a031fc219a8a5ecf. Preserve prior original obligations HF-Q01–06/H01–32, private research rights, asset scopes, source acquisition, original Oracle/three flywheels, historical status, exact readbacks.
- [Current Studio guide](https://github.com/ed3c/higgsfield-studio/blob/f2e54aed36a509eeb64215569579cf3cf0fb09a7/README.md), blob 2933b19ca993160fb7651afeb33ae829adc6237c. Existing language conventions, cost ledger, budget 80% exit 2, project templates, no media in Git, official vendor MIT snapshot 27000402070db19d958789d05b3b52b6f4718d7c; source paths budget/track.py, budget/test_track.py, budget/ledger.csv, projects/_template/generations.csv and skills/UPSTREAM.md. Monthly planning 9,000 credits with distinct buckets (methodology 2520, daily-life 2250, trends 1980, retry 1620, rnd 630); not current account proof. Existing limits and current provider UI/entitlement are separately authoritative.
- [Skills index](https://github.com/ed3c/higgsfield-studio/blob/f2e54aed36a509eeb64215569579cf3cf0fb09a7/skills/README.md), [Higgsfield Prompt Methodology](https://github.com/ed3c/higgsfield-studio/blob/f2e54aed36a509eeb64215569579cf3cf0fb09a7/skills/higgsfield-prompt-methodology/SKILL.md), blob cf7347ed54da4e3ed1eeb6466cee7945ee5b5a80. Preserve existing DESIGN/MOTION TEST/SHOT/KEYFRAME/REGEN, T-A–T-H, active references role/scope/exclude/strength, Elements/Reference tokens role, sequence locks, batch cards, patch vs redraft vs Element version vs stop, revision logs, budget/approval. Existing claims such as 4-take batching, 12k preferred length, 16,384 character provider limit require source/version/route verification and applicability, not universal behavior. Current skill is evidence PARTIAL, not proven fully effective.
- [Prompt Library](https://github.com/ed3c/higgsfield-studio/blob/f2e54aed36a509eeb64215569579cf3cf0fb09a7/prompts/README.md) and [generator](https://github.com/ed3c/higgsfield-studio/blob/f2e54aed36a509eeb64215569579cf3cf0fb09a7/prompts/_render_library.py), domain film and by-shot camera-moves/shot-sizes. Generated Markdown derives from source entries; do not hand-edit generated outputs or duplicate them in new text.
- [S13 Dot Handoff](https://github.com/ed3c/higgsfield-studio/blob/f2e54aed36a509eeb64215569579cf3cf0fb09a7/projects/j4-async-succession/J4-S13-Dot-Handoff.md). Original S13/J4 reference/shot-quality and zero-credit still A/B protocol remain Frozen; prior blind result INCONCLUSIVE; no permission for new video studies, no re-use of best answers as hidden test.
- [Reverse Skill Benchmark v2](https://github.com/ed3c/higgsfield-studio/blob/f2e54aed36a509eeb64215569579cf3cf0fb09a7/research/reverse-skill-benchmark/v2/README.md). Preserve v1 history and v2 manifest/validate_spec.py, P1 faithful reconstruction/P2 style transfer, original 3 references/3 candidate skills, BLOCKED_ENTITLEMENT_RECHECK/NOT_RUN. Website Unlimited 0 credits is route-specific and requires live verification; API/MCP/CLI/Canvas not interchangeable.
- [S1 V2 closeout](https://github.com/ed3c/higgsfield-studio/blob/f2e54aed36a509eeb64215569579cf3cf0fb09a7/docs/handoff/agentic-film-production/runs/2026-11-28-s1-closeout/S1_V2_CLOSEOUT_2026-11-28.md). Source records rounds 1,2,3,4b mechanical FAIL and reported INCONCLUSIVE (same author/reviewer identity), r4 VOID. Stage A leakage, missing evidence, detector limitations, finite source sample pool, O/R controls, F-01–F-44, claims v8 retained. No PASS and no new revision of historical thresholds. Reuse review-pack/sealed hash/staged scoring and negative controls where appropriate; never transfer sealed answers to candidate.
- [H05 Phase B report](https://github.com/ed3c/higgsfield-studio/blob/f2e54aed36a509eeb64215569579cf3cf0fb09a7/docs/handoff/agentic-film-production/runs/2026-11-30-passport-rush-h05/PHASE_B_H05_RUN_2026-11-30.md) and H05 full v2 methodology/playbook. Inventory 14,358 unique sources, 13,220 complete, 1,138 server-truncated; overall PARTIAL (Element resolution partial, selected-film timecode mapping NOT_RUN). Private prompts and assets not copied; public aggregate only. This is historical evidence, not proof of universal provider limits or validated effectiveness.
- Existing studio/reverse/assemble_pack.py, evidence_checks.py, film_baseline.py, ext_analyses.py, seg_v2.py, seg_v3.py, v2r2/v2r3/v2r4 build and score scripts, studio/source/yt_gates.py, studio/importer, studio/tests, existing schemas/full-project-inventory.v1.schema.json, reverse-ir.json, shot segments, keyframes, claims/evidence, source-manifests and timelines referenced in historical run packs. Verify actual functions/consumers and test coverage after GO; source files existing is not evidence that CC is implemented.

External research/material (source trail, not new model benchmark result or permission to fetch protected media): [ARRI Ultra Prime 8R brochure](https://www.arri.com/resource/blob/178222/b15c478e3fc4eb27ab9ef998ea51fcb9/ultra-prime-8r-product-brochure-data.pdf), [ARRI Electronic and Mirror Shutter white paper](https://www.arri.com/resource/blob/178016/ad23969317dafff402f0902d47bb4ab7/alexa-studio-electronic-and-mirror-shutter-white-paper-data.pdf), [Blender Cameras](https://docs.blender.org/manual/en/latest/render/cameras.html), [Kodak Capturing Information on Film](https://www.kodak.com/content/products-brochures/Film/Capturing-Information-on-Film.pdf), [Academy ACES](https://acescentral.com/what-is-academy-aces/), [PhyWorldBench](https://research.nvidia.com/labs/cosmos-lab/phyworldbench/), [MotionPhys](https://arxiv.org/abs/2608.20770), [HumanScore](https://arxiv.org/abs/2604.20157), [PVBench](https://arxiv.org/abs/2610.26711), [Physion-Eval](https://arxiv.org/abs/2603.19607), [GeoFlip](https://arxiv.org/abs/2610.42002), [CRONOS](https://pure.mpg.de/rest/items/item_3712271_1/component/file_3712272/content). Read current original licenses, methods, actual availability, calibration and applicable domain before adoption. No copyrighted source music reconstruction/download, no copying protected film assets or unlicensed corpus; user-authorized original compositions/scenes and allowed references only. Do not treat research rankings or theoretical scores as native HFS improvement.

## 3. Exact repository inventory, observed vs unknown

A read-only recursive Git tree at the fixed HFS main returned 574 total tree entries, 479 blobs, 219 Markdown files totaling 1,849,765 bytes; candidate text scan marked 230 paths (including all Markdown and additional .txt/config/agent descriptors). Not truncated. No root AGENTS.md, no root CLAUDE.md, and no first-party root instructions auto-load verified. The current tree DOES contain existing root handoff.md. These are metadata, not proof of actual file usage, injectability, or per-claim classification. A standalone inventory report was previously generated from this tree (higgsfield-studio-text-inventory.csv, 479 rows, unique paths, repo, source commit, blob SHA, bytes, provisional surface class/audit flag, NOT_AUDITED_CLAIMS); no need to rely on a private attachment: regenerate on exact ref from Git. Do not add the CSV to this one-file handoff commit.

| Markdown group | number | bytes |
|---|---:|---:|
| Root README | 1 | 4,985 |
| budget/plan | 3 | 22,513 |
| creators index/queue | 3 | 134,753 |
| docs/handoff, root handoff, J4 historical handoff | 62 | 509,946 |
| projects/templates | 12 | 12,637 |
| prompt library | 11 | 47,535 |
| research/benchmarks | 8 | 52,299 |
| first-party skill docs | 9 | 69,164 |
| skills/vendor | 110 | 995,933 |
| Total | 219 | 1,849,765 |

First-party SKILL.md: daily-life-remix 3,620; draft-to-final-upscale 4,505; higgsfield-prompt-methodology 38,814; image-reverse-benchmark 3,404; methodology-breakdown 4,089; social-creator-intelligence 3,755; trend-jacking 3,047 (total 61,234 bytes). The remaining two first-party docs are skills/README.md 3,931 and skills/UPSTREAM.md 3,999. Vendor SKILL.md: brandkit 12,693, faceless-video 3,577, generate 25,621, marketplace-cards 3,754, product-photoshoot 9,438, soul-id 3,621, video-explainer 768, websites 14,951, youtube-thumbnail 12,011. Official vendor CLAUDE.md 11,092; .claude-plugin/marketplace.json 805, plugin.json 792, .codex-plugin/plugin.json 2,186, .cursor-plugin/plugin.json 902, CODEOWNERS 1,276, brandkit agents/openai.yaml 231, youtube-thumbnail agents/openai.yaml 230. Include vendor references, hidden rules, model descriptors, generated indexes, handoff/rubric/spec/history, prose in config/script strings or other actual context-bearing files discovered; do NOT limit audit to *.md.

For reproducibility, after GO use git ls-tree -r -l --full-tree EXACT_SHA (or provider tree with exact ref) and git show EXACT_SHA:path to recover sizes and exact claims. Generate a deterministic inventory table with exact hash, bytes, type, provenance, audience, actual load policy, path, claim catalog status; reconcile 479/219/230 against the pinned snapshot, not new head. Re-scan current head separately and record drift. All claims currently NOT_AUDITED_CLAIMS unless specifically observed above; no global text deletion, pass, or actual context-token count has been observed.

## 4. Architecture and responsibilities (single source of truth)

No second framework. Logical flow (interface labels, not permission or newly implemented paths):

  Creative intent + authorized references + existing reverse evidence + original IR/Elements
      -> one typed Cinematography Contract (Domain projection/extension of canonical existing Shot/Optical IR when confirmed)
      -> existing scene/Blender Previz only when suitable; deterministic compiler to target prompt and provider-specific request
      -> validation + budget/entitlement + existing generation Owner/admission
      -> generation receipt, media hash, existing ledger
      -> mechanical probes plus independent blinded visual/judgment
      -> immutable scoped eval, regression/holdout evidence -> Cognitive Evolution
      -> one original source-bound prompt_delta or NOOP -> next legal non-Frozen Consumer

Domain additions only if gap proven: (i) typed CC fields and applicability/oracle mapping, (ii) one Compiler/Validator or extension of original compiler/lint, (iii) thin Cinematography Eval Adapter into original Test Manager/eval tools. Start with minimal Python/JSON Schema/stdlib in existing Studio stack; prefer existing files/helpers; no new config knobs/services, duplicate ledger, duplicate IR, registry, scheduler, provider adapter, dedicated manager, duplicate prompts, or universal gates. Existing Artwork/Shot/Optical IR paths not confirmed complete in current main: resolve originals first, extend canonical owner instead of inventing parallel state. If a canonical syntax truly does not exist, add minimal typed Domain extension in original Owner repo and reference exact existing IDs; demonstrate no overlap. Proposed filenames below are artifact interfaces, not an order to create files regardless of existing equivalents.

Ownership:
- Studio Main and existing project/asset/budget/provider Owners own creative intent, canonical shot spec, media rights, request, costs, original production state and quality acceptance. Actual film-production runtime remains original HFS Antigravity direction; Codex Swarm owns only formal engineering and controlled experiment orchestration here, not a replacement runtime.
- Session owns semantic decisions, scope, grading demand and choice of meaningful experiment; typed code/CLI owns deterministic schema, unit/range/contradiction check, computed selection, valid transitions and readback; preserve provider truth outside model.
- Soodles Main preserves original Goal/measurement/effort and target binding, LoopManager/Host admission, Test Manager exact controls, harness evidence, actual owner next and landing. Soodles implementation is outside this one-doc write; future changes require original Soodles scope and GO separately.
- Curator owns exact case/policy manifest/sealed answers/holdout; isolated candidate Worker only sees permitted brief and artifacts; independent Auditor examines context injection/trace; independent Reviewer + mechanical Oracle examine blind outputs, no author answers before seal; Main aggregates after all required receipts; provider Owner alone authorizes generation; Owner may withdraw/stop.
- P-class judgment about creative/uncertainty only when necessary. No text instruction authorizes a provider call; no native result inferred from source or schema.

## 5. Cinematography Contract: CC01–CC12 and intent settings

All 12 dimensions are atomic acceptance obligations, not 12 Managers or always-applicable fields. Each shot/sequence identifies target, source/provenance, applicable unit and coordinate frame, intended effect, tolerance/calibration, severity, evidence method, independent Oracle and explicit status. Represent hard must vs soft prefer vs not_applicable vs unknown; no unsupported/estimated data promoted as direct measurement. Differentiate authored intent, derived prompt, requested parameter, provider-accepted parameter, observed artifacts and judgment. Mark provider capability as enforceable / supported hint / unsupported or UNKNOWN. A hard target needs a valid measurement and observable control. If only perceptual estimate exists, grade its stated perceptual property, not a fake camera readback. Preserve creative intent as human-authorized domain knowledge; do not reduce the whole film to mechanical physics or force an aesthetic.

| Dimension | Required target / observations | Mechanical or perceptual evidence |
|---|---|---|
| CC01 Camera Geometry | sensor/field of view, focal length, distance, camera pose/height/framing, perspective | directly inspect Blender when applicable; generated video estimate/reference with uncertainty, coherent parallax |
| CC02 Lens & Optics | aperture/focus, depth of field, blur, highlight roll-off, optional lens/glass characteristics | declared camera and relative focus plane, optical consistency, no unnecessary filter |
| CC03 Lighting | motivated source position, direction, size, color/exposure, shadow/reflection/falloff, continuity | source where visible, shadow orientation, temporal change; avoid hallucinating unseen source |
| CC04 Material | texture, roughness, natural skin pores/peach fuzz/tone/specular, cloth/metal, persistent material | multiframe patch/identity observations, surface appearance; no cosmetic prescription for stylized shot |
| CC05 Physical Dynamics | inertia, weight transfer, grounded foot/hand contact, collisions, deformation, secondary hair/cloth motion | trajectories, contact/occlusion-aware probes and judged plausibility; respect declared intended physics |
| CC06 Camera Kinematics | trajectory, bounded acceleration/deceleration, camera inertia, handheld/stability, parallax | actual camera transform/optical flow when reliable, relative foreground/background motion |
| CC07 Exposure & Motion Blur | frame rate, shutter angle/time, motion blur, temporal exposure, contrast/highlight behavior | media-probe and direct authored settings; observed blur/temporal result; not infer exact shutter from prompted value |
| CC08 Spatial Consistency | stable scene geometry/scale/object positions, spatial layout and coherent viewpoint | reference/geometry tracks, landmarks, relative trajectories |
| CC09 Temporal Consistency | stable identity/texture/geometry across frames, no unwarranted flicker/drift | multiframe measurements and observation; no single-frame photorealism proxy |
| CC10 Identity Continuity | character/wardrobe/props/Elements/ref version, separation of identity from shot state | canonical Element/ref resolution, across-shot visual identity and declared state changes |
| CC11 Color Continuity | WB, light direction, highlight/shadow colors, color profile, saturation/contrast, skin | existing color management/ACES if actually supported, sequence matching; not a fixed LUT |
| CC12 Creative Intent | shot purpose, narrative/emotion, style, visual priorities and approved exceptions | independent scene/sequence review; human owner where subjective authority or tradeoff needed |

Example illustrative shot only, no real S13 production values or hidden answers:
~~~yaml
shot_id: S013
contract_version: 1
intent:
  purpose: "Reveal restrained emotional tension"
  realism_target: live_action
  duration_s: 6
camera:
  sensor: full_frame
  focal_length_mm: 35
  subject_distance_m: 2
  position: eye_level
  aperture_f: 2.8
  fps: 24
  shutter_angle_deg: 180
lighting:
  key_direction: camera_left
  source: window
  character: soft
  shadow_direction: camera_right
  fill: reflected_environment
motion:
  subject: natural_weight_transfer
  camera: dolly_in
  acceleration: smooth
  contact: grounded
continuity:
  character_ref: protagonist_v2
  location_ref: interior_v1
  color_profile_ref: sequence_02
constraints:
  must: [stable_identity, consistent_light_direction, coherent_parallax]
  prefer: [subtle_film_grain, smooth_highlight_rolloff]
evaluation:
  mechanical_probes: [frame_geometry, temporal_consistency, motion_trajectory]
  independent_judgment: [photographic_realism, emotional_intent]
~~~
This is a design example, not canonical accepted schema or actual provider-supported values. Scope and units/tolerances/applicability must be explicitly typed. The prior UI prototype exposed 24/35/50/85/135mm, subject distance 0.5–10m, side-window/golden-hour/low-key practical light, dolly-in/locked-off/controlled handheld/orbit and free creative intent; its parameters are examples for compiler behavior, not an obligation to implement a UI or choose fixed limits.

Target prompt compilation example (illustrative, original text):
"Creative intent: restrained emotional tension. Camera: full-frame cinema camera, 35mm lens, subject distance 2 meters, eye-level framing, 24 fps, 180-degree shutter. Lighting: soft natural window light from camera-left, natural shadows on camera-right. Camera movement: slow dolly-in with smooth acceleration and deceleration. Maintain physically plausible perspective, consistent identity, coherent parallax, natural material texture, and grounded motion. Avoid texture flicker, geometry morphing, artificial sharpening, and inconsistent shadows."
Preserve shot-specific target settings, Camera/Lighting/Material/Physical motion/Camera movement/Optics/Continuity/Avoid, task-specific Elements, active refs and sequence locks. Compile exact provider-specific target prompt from accepted Contract and declared model capabilities. No independent opinion-based prompt mutation after acceptance; changes require revision with parent/oracle and regenerated mapping. Resolve actual unsupported fields as explicit hint, alternative or UNKNOWN. Prompt length, language, ordering, repeated Hard Lock or batching claims are model-specific, measured against actual request, not universal rule. Natural language describing artistic target or user data is not automatically removable Agent instruction; hold constant task data across A/B/C.

## 6. Intermediate artifacts and evidence chain

Reuse existing equivalents (verify exact canonical paths/fields after GO). Each generated artifact carries source/ref hash, version, job/request/attempt/shot identity as applicable, parent/revision, owner, applicability/status, units, timestamps/trace, manifest and reference to independent oracle; separate authored target from actual readback.

| Step | logical intermediate artifact | Acceptance |
|---|---|---|
| Reverse analysis | original reverse-ir.json, source-manifest, shots/segments, keyframe index, claims-evidence, timeline, rights | existing reverse evidence/verified rights, measured vs inferred vs unknown; no invented footage |
| Creative intent | shot_intent.json or canonical existing Shot IR | human-approved shot/sequence objective, source, exceptions |
| Contract | cinematography.contract.json OR typed extension of original canonical Shot/Optical IR | schema, semantic invariants, stable IDs, references, source binding |
| Previs | existing .blend/scene/Python config, camera trajectory, preview/render hashes | when applicable actual Blender readback geometry, motion, frame rate; can skip if direct generation meets requirements; prior HFS Blender-first when applicable and direct final accepted if passes |
| Prompt | prompt.txt, compiled prompt/hash + mapping | deterministic/stable recompile, model capability, length/refs/locks and actual request equivalence |
| Provider request + output | original generation manifest/generations.csv, budget/ledger.csv, provider request/attempt/receipt, approved cost, media/probe/hash | exact request, accepted provider route, output, immutable revision; no duplicate registry/ledger, no media in Git |
| Mechanical observation | measurements.json or existing schema, probes, control failures, clip/evidence locations | independent calibrated probes and explicit uncertainty |
| Blind review | anonymous package manifest, independent judge_result.json, sealed oracle/rubric hashes, stage-A seal | no condition/SHA labels or prior answers; per-dimension score + evidence |
| Eval & report | original eval_result/scorecard, claim ledger, trace and failure cases, unique bridge for feedback | prereg rules, exact immutable candidate version, independent gates, holdout state |
| Feedback | original prompt_delta or NOOP, Regression/holdout new case references, owner next | one fused necessary delta to next legal non-Frozen Consumer; no silent rewrite |

The source reverse pipeline already has many artifacts; do not create replacements merely to match names. Private media or licensed references remain external; retain redacted hashes/manifest and necessary provenance. If all intermediate data cannot be measured, stop only dependent claim, not fabricate evidence. Do not force Blender to generate every shot or full batch regardless of cost.

## 7. Text inventory and mechanization protocol

Audit ATOMIC CLAIM, not whole file. Enumerate every candidate file/rule/skill and byte count including AGENTS.md/CLAUDE.md/rules/architecture/spec Markdown, generated docs, registered skill descriptors, references, hidden instructions and actual dynamic injection paths discovered. Trace each claim to exact source blob/line/paragraph or range, meaning, applicability, negation, exceptions, Owner, Consumer, existing enforcement, evidence and risk. Ledger fields: claim_id, source hash/path/span, text hash or minimal redacted paraphrase, audience, current load/injection routing, claimed behavior, scope, class (R/M/J/E), existing or target executable owner/control, verification ID/source, dependency/exception, retirement/promotion status, actual exposure/tokens/diff effect, historical link. Do not silently drop semantic qualifiers. If file contains a mix, split by claim; classification is candidate until checked.

R Redundant: remove active prose only when authoritative code/schema/typed API represents exactly same requirement including failures and condition. M Mechanizable: first move claim into CI, lint, compiler check, typed API, or independent tests with positive and negative controls demonstrating same protection; only then remove active prose. J Judgment: cannot be fully mechanized; concise candidate only, preregister blind ablation before retaining. E Evidence/Source: role is historical record, immutable data, source/license, sealed oracle, documentary not runtime instruction. Preserve bytes and provenance and exclude from automatic agent context; controlled demand-loading only where legitimately needed by correct Owner. Vendor originals stay pinned/unmodified, original evidence, review rubrics and frozen handoffs preserved. E is additive archive category, not workaround retaining unnecessary runtime instructions. Original user three classes R/M/J remain fully applied to actionable claims.

Mechanical example mappings:
- Provider length (historic 16,384 hard cap/12k preferred as source observation) -> verified provider/version/interface-specific validator including encoding/length unit, truncation detection where observable. No hardcode unknown provider.
- Batch/phase limits, approved retries and ledger registration -> typed batch receipt, budget/approval admission. Existing budget/track.py and tests first; do not invent second budget.
- ROLE/SCOPE/EXCLUDE/STRENGTH, unresolved Element tokens and references -> typed reference resolver/compiler/lint, verify actual token availability/current provider truth. Preserve semantics identity vs per-shot state.
- Sequence Hard Lock, light direction, continuity -> contract invariant/compiler test; actual visual compliance separately evaluated; repeat instructions only if proven necessary.
- Versioning/parent history -> immutable revision refs and required provenance/success/failure handling, no overwrite.
- Camera physical motion/lighting etc -> calibrated motion/visual probes and stress tests; subjective emotional shot judgment, artistic tradeoffs remain J, empirical comparison.
- Secrets/private media handling and owner constraints -> deterministic validated boundaries where possible; do NOT remove protection first, or broaden access to test prose.
- Existing prompts/_render_library.py generates prompt library: derive files from one source, do not maintain prose duplicates. Creator generated index remains a data/reference artifact, not injected context.
- Existing first-party 38,814-byte Higgsfield Prompt Methodology is priority candidate, not predetermined deletion. History and vendor documents can retain data but must not take runtime context without demonstrated need.

Order after GO: complete audit at pinned version; identify canonical enforcement & proof; implement most local necessary enforcement and tests (separate authorized candidate) BEFORE text removal; freeze common enforcement baseline; construct A/B/C conditions preserving only difference tested agent text. Baseline includes common executable policy, data, tests, target constraints. A uses full pre-agreed current eligible instruction/skill text (retain exposure conditions, not concatenate archives or whole vendor tree); B retains domain-only judged candidates; C minimal root directives, if any, zero active skills/extra instruction docs. Studio has no root AGENTS.md today: C is allowed empty/root minimal; do not add large root guide just to make C look complete. Mechanization must not render test task data unavailable or alter code only in B/C. After accepted blind evidence delete active unproven text; archive source with exact reference, not automatic context. If incomplete or invalid evidence, no active promotion; preserve historical source and stop dependent irreversible removal rather than falsely claiming PASS. Group ablation cannot prove each file's contribution; if a larger group wins, isolate minimal necessary claim group(s) with pre-registered follow-up and holdout, not blanket retain.

## 8. Two orthogonal experiments, preregistration and controls

Do NOT conflate better Contract with extra prose. Same underlying cinematography goal, provider/reference/settings/cost and evaluator fixed. Use sequential multi-fidelity experiments, not indiscriminate full factorial matrix.

EXP-CC-X: Contract Effectiveness. X0 = existing unstructured original target prompt workflow; X1 = contract-compiled target prompt. Fix Agent instruction condition and common data/reference/model/budget, objective tolerances, task/seed block and review. If baseline and candidate legitimately differ in parts besides Contract, record and constrain attribution or label INCONCLUSIVE. Observe pass rate, 0–10 score, repeatable fix cycle, tokens, credits, accepted seconds and Time-to-Verified-Improvement. Offline deterministic/Blender cases first; paid native visual comparison only after actual GO/approval. No claimed efficacy unless independent measured result, no necessary hard regression. Preserve original baseline, do not replace previously frozen protocol.

EXP-CC-ABC: Instruction Ablation. Freeze common mechanized baseline after equivalent enforcement. A = full current eligible directions/skills. B = domain-only directions. C = minimal root directive only, zero active skills/extra instruction text. All effective code, types, tests, provider/cost, reference inputs, task facts, Agent/Harness/model version, tool permissions, expected deliverable/evaluation, budget and effort equal; only allowed text differs. Ensure exact tree comparison/allowlist and effective injection difference. A is actual explicit exposure design, not dumping 1.85MB raw Markdown; evidence/archive/vendor access restrictions must be identical and safe. B/C cannot retrieve withheld text through Git history, other branches, caches, remote repo or global skill path. Same source prompts that are TASK DATA permitted in all arms; if common code stores duplicated imperative text, document it as common exposure, not hidden confound. No experimental removal of safeguards from live production. If exact actual agent exposure cannot be observed/enforced, label invalid/inconclusive, not pretend clean-room.

Real task choices fixed by kind from prior design, actual case IDs/assets/hashes/rubric selected by authorized Main/Curator and sealed before any candidate sees them:
T1 real J4-style S13 shot prompt/Contract/render/revision using authorized repo task requirements; stress identity/material/flicker/light contradictions/Element binding. Existing S13 historical answers/original frozen 0-credit still benchmark withheld; use authorized new case/variant not reconstruct best answer or count old score as fresh.
T2 multi-shot film/camera-move template sequence, temporal continuity and camera motion/space. Stress fast motion, occlusion, parallax, transitions, conflicting constraints and intentional artistic exception. Select exact authorized scenario from film and camera-move templates, freeze shot spec and comparison ground truth before dispatch. If required real assets/provider/unseen variants inaccessible, report NOT_RUN/UNKNOWN; do not invent footage or substitute a synthetic claim for real task. Synthetic seeded positives/negatives may calibrate mechanical probe but separately marked.

Primary A/B/C = 2 representative real tasks × 3 conditions × 3 new replicates = 18 isolated Session runs, one isolated run = one fresh context/clean checkout/first response measurement, not three followups. The original request allowed 1–2 tasks; design chooses 2 for coverage, not more. Randomize run order and opaque condition IDs/seed blocks; paired case and model settings where possible; provider nondeterminism observed not claimed controlled. Predeclare rerun policy; failed/invalid/unknown attempts retained, never discard unfavorable trial; only replace a void under original pre-registered rule and record original failure. 3 reps is screening, not sufficient statistical proof/SOTA.

Preregistration manifest before any run must contain source commits/trees/blob allowlist, exact condition text and actual load policy, task/asset hashes and rights, model and Harness version, provider route/capabilities and allowed costs, seed or block/order assignment, experiment math, accepted outputs, objective oracle/rubric version/hash, calibrated stress/decoy cases, isolation and leak controls, metrics and scoring threshold, invalid/stop criteria, explicit planned runs and holdout protocol/owner. Separate reviewer-only key and holdout from all runner payloads. Hash-seal before first attempt, store source/experiment/prereg readback and authorized private key custody. Never edit thresholds after seeing results; corrections require pre-registered new experiment version preserving failed history.

## 9. Independent Holdout and freshness

Holdout is a separate unseen versioned dataset, not a later rerun of exposed T1/T2, not historical frozen test, and not a regression set. Before primary A/B/C starts, Curator selects/sanitizes two independent real cases or independent materially distinct case variants matching the two task kinds and stress distributions, deduplicate by underlying scene, asset lineage, target semantics and prompt near-duplicates; seal case/input/oracle hashes, planned comparator function, run counts, rubric, prior exposure list, zero-access evidence. No candidate/adaptive prompt/code/skills author, evaluator of the primary outcome, or public handoff leaks labels/answers. Runners get necessary task brief only on release. For primary selection winner, test C vs B if selecting C or B; for A, compare A against both B and C to verify both retention claims. Use three fresh replicates per arm per independent holdout case (two arms 12 runs or three arms 18 runs), under the prereg comparator rule and separate implementation/credit approval. This conditional allocation is recommended least-sufficient design; no actual sealed case or run-count receipt yet. If independent cases unavailable, stop promotion at INCONCLUSIVE / NOT_RUN, no post-hoc substituted holdout. If the original authorized resource horizon cannot support the necessary comparison, preserve the gap rather than lower criteria.

Regression set may contain exposed failures and calibrated controls, indexed by failure class and dedup; add only minimum independently useful coverage. Do not train, tune thresholds, change skills/Prompt Delta or select takes with holdout results while continuing to call it independent. A revealed holdout becomes consumed, can later enter Regression with provenance, and a genuinely new independently sealed holdout is required for subsequent promotion. Freeze candidate version before holdout. Never mix scores across versions or combine partial pass from different builds into whole-candidate pass. Report HOLDOUT_LEAK, VOID or INCONCLUSIVE when appropriate; cannot claim Golden from dataset cardinality or author scores.

## 10. Clean-room, traffic and trace audit

Fresh context alone is insufficient. Build isolated clean candidate snapshots from one fixed mechanized source; ensure source tree/code/hash equivalence except eligible instruction allowlist. Separate clean commits/workdirs (prefer separate shallow/exported snapshots with no historical text accessible when necessary); preserve canonical ancestry/blob provenance OUTSIDE runner, not a full old Git history which exposes A docs to C via git show. No competing condition branch names, caches, tmp dirs, trace, shared skill store or hidden answers; controlled external access identical; verify actual loaded model/System/Developer content via lawful observable receipts, no system-private data extraction. If host cannot expose necessary injector metadata or enforce isolation, explicitly UNKNOWN/INCONCLUSIVE, not infer zero. Do not treat moving/removing .md as proof of absent content; code/template/source text, user task data and allowed references may be common. Use file-level hash, size, opened and delivered bounds, cache/source of prompt assembly and actual token telemetry when available. Inspect logs with privacy-safe scope, evidence preservation and no credential/PII/raw private media leaks.

Audit each file/claim: Available (visible), Injected (system/developer/session prompt), Opened (tool read or agent access), Delivered (bytes/lines actually returned to model), Truncated (known omission), Tokens (actual measured, not estimate asserted as actual), outcome delta (only supported by comparison), content source/sha, timing, run ID, valid visibility. Trace file opened but no use not proof useless; absent explicit open but system injection, generated lookup or code embedding could affect outcome. Report both never-opened AND never-injected evidence separately. Unknown injection/cost = unknown. Preserve transcript audit and runner raw diff separate from anonymized score package; only reviewer sees randomized opaque artifacts, rubric and necessary common creative target. Strip branch/SHA/condition annotations or other metadata identifying arms; preserve semantic output and blind mapping controlled by Curator. Audit reviewer disclosures, embedded watermark/naming hints and author identity sharing. Same model identity as author or leakage that violates prereg independence triggers invalid/capped result per existing Oracle, not a meaningful PASS. Model alone is never a human Oracle.

## 11. Verification contract, scoring and prune policy

Required Mechanical Hard Gates G1–G8 (when applicable; confirm non-applicability before dispatch, no retrospective waiving):
G1 Contract Schema validity, correct types/ranges/units/provenance and no contradictions;
G2 Prompt deterministic or repeatably equivalent compilation, correct model/capability and request binding;
G3 References/Elements/revision and scene/sequence constraint linkage;
G4 actual provider route, user approval, budget and original entitlement/policy;
G5 required intermediate artifacts/probes/manifest and exact source/shot/attempt identity;
G6 no contamination/leak and validated clean-room/text-only-difference controls;
G7 independent mechanical+semantic/visual oracle, correct version, calibrated evidence and sealed prereg;
G8 no critical cinematography/physics/continuity violation relative to declared creative intent and observable requirement.
Any necessary hard gate fail precludes passing regardless of aesthetic score. Missing evidence = UNKNOWN/NOT_RUN/INCONCLUSIVE, scoped according to original rubric; no fabricated values. If artifact gate fails, retain as candidate outcome where prereg says score/fail, never repair candidate silently before scoring. Distinguish source/CI PASS, native trace, physical visual quality, delivered media, parent completion.

Independent Judge 0–10: 0–2 each Camera/Optics/Kinematics; Lighting/Material/Exposure; Physics/Contact/Dynamics; Spatial/Temporal/Identity/Color Continuity; Creative Intent. Require per-dimension observable clip/frame/time range, source/applicability, rubric anchors (0 material miss, 1 partial/mixed, 2 meets declared target), reasons and uncertainty. Calibrate rubric with positives/negative synthetic controls/decoys and actual reference where rights allow; judge input separate from candidate and not full author trace. Mechanical tests objectively inspect compile constraints and measurements; judge assesses perceptual/creative outcome independently. Do not compare source code prose scores alone; score anonymous output/build diffs and visual artifacts, preserving necessary output content.

Pruning rule (predeclared primary):
- With all necessary gates valid, compute median 0–10 per condition from like task/replicate blocks; record per-task medians and full distributions (scores by task and run, not cherry-picked takes). Larger text must have median at least 2 points better than the smaller alternative(s) and no material quality regression/hard failure for an important task. If two smaller groups comparable, default smallest. Explicit rule for valid comparable scores: A candidate only if A-B >=2 and A-C >=2; otherwise B only if B-C >=2; otherwise C. Apply required task-level non-regression and gates first. If comparison missing/invalid, report INCONCLUSIVE (do not fabricate a winner or infer missing group scored 0). In hypothetical scoring examples all gates pass; no real score observed. Holdout confirms comparator(s) and no material regression before promotion; failure blocks promotion, not license for threshold tuning. Record actual tokens, load and read evidence, time/cost, accepted film seconds, regression, failures. Use low-N appropriately, no false significance.
- If A/B group survives, not proof every member file is useful. Perform smallest necessary preregistered claim-group ablation with untouched holdout/appropriate independent confirmation to identify minimal marginal text. If no independent value, remove from active instruction and default context; preserve historical/source/rights records. Never delete original vendor snapshots, sealed oracle artifacts, previous handoffs or true domain task data merely because not opened. Unproven candidate not promoted; necessary existing protections only removed after equivalent mechanical proof or valid non-regression selection.
- Publish Scorecard of score, hard gates, tokens, costs, never-opened/injected files, harmful/helpful text, trace, failed controls, source hashes, anonymized blind comparison, holdout results and dispositions. Any recurring mechanically checkable defect becomes regression/lint/test rather than larger prose. For creative judgment retain only concise necessary P-class that passed. If evidence suggests reducing test text but safety/contract still needed, keep executable guard.

Measured quality score, total cost, accepted seconds/million actual tokens, accepted seconds/credit, Time-to-Verified-Improvement, time-to-first accepted delivery, first-attempt success/rerolls and total context bytes/tokens are separate metrics; no ratio with zero/unknown denominator. Record attribution baseline and model/provider version. Claims comparative only within tested scope, no SOTA or universal model inference.

## 12. Stress, negative and regression acceptance obligations

The minimum independent test set is selected by original Test Manager after legitimate GO (not a new global suite); use existing controls first, new local controls only for missing independent behavior. Positive and negative pair for each new validated guard, unchanged protected behavior and exact-head readback. Candidate implementation must protect these scopes:
E01 Inventory all tracked paths/byte sizes/source SHA and claim identifiers reproducibly; diff current and fixed sources.
E02 Correct R/M/J/E classification and semantic conservation including exceptions and archive/provenance; no false physical deletion.
E03 Equivalent enforcement before removing prose, positive and rejection cases.
E04 CC01–CC12 schema and all units, required/optional roles, constraints, explicit unknown/not-applicable; invalid/inconsistent refs fail.
E05 Prompt compile reproducibility, canonical mapping, version-specific provider capabilities; unsupported not mislabeled as enforced.
E06 Reference roles/name/identity/Element locks, dangling reference and wrong version controls.
E07 Existing budget approval/80% stop/provider entitlement mismatch/unknown and no unapproved generation or duplicate ledger.
E08 Generated library/compiler source identity, no output drift after regeneration, no second source.
E09 Previs when applicable: geometry, camera/focal/wb units, smooth motion; wrong distance or contradictory light negative; generation output separately verified.
E10 Direct-frame/time/media probe correctness; camera target vs observed separation; missing clip/timed evidence not PASS.
E11 Lighting direction/shadow/falloff; contradictory target and scene control, not arbitrary aesthetic.
E12 Material/temporal/identity stable or declared change; deliberately injected flicker/unspecified identity swap.
E13 Physics/contact/occlusion/secondary motion, foot slide, geometry warp, virtual camera parallax failures; declared stylization exception.
E14 Color/shot continuity, sequence direction/reference; matched shots and deliberate drift.
E15 Creative intent blind rubric, legitimate stylistic alternative vs wrong narrative/result.
E16 Canonical intermediate artifacts source/parent/request/version trace and valid rights manifest; no private material or oracle leaked.
E17 Exact common baseline tree/code parity and only text allowlist differing A/B/C.
E18 Fresh 3-replicate isolation per condition; first-run IDs, no shared cache/global skill/old Git text, allowlisted tools.
E19 Prereg sealed before first run; fixed task, scoring, masks, provider, seed/block, controls, cost/void policy, holdout.
E20 Reviewer anonymity, diffs/build/media stripped of condition hints; positive decoy and negative leak tests; no reviewer-only data in Runner.
E21 Independent reviewer and independent mechanical oracle calibration, evidence/identity separation, same-author cap and known failure control.
E22 Actual file open/inject/deliver/truncation metrics; implicit injection without open, open without delivery, unavailable readback UNKNOWN.
E23 Correct median threshold, no quality-regression/gate waiver; full per-task/replicate scores, hypothesis/causal attribution; equal ties pick shorter.
E24 Never-opened report separate system-injected status and actual tokens; harm/help attributed only within evidence.
E25 Immutable version and holdout separation, asset/prompt/semantic dedup, sealed before use, exposure rotation (not revalidate same revealed holdout).
E26 Independent holdout promotion rule and failures NOT_RUN/INCONCLUSIVE as appropriate.
E27 Recurring failure -> smallest independent regression/lint/test, avoid unbounded duplication/test inflation/prompt bloat.
E28 One original SC/CE/Prompt Delta route and neutral NOOP, no second router/state/manager, Frozen not rewritten.
E29 Codex Swarm formal child admission/worker isolate/receipt/return/acceptance/release owner, native child receipts distinguished, nine-host seat rule and no bypass.
E30 Existing HFS native Antigravity production and original per-project artistic/technical/rights/credits acceptance preserved; old HFS, S1, J4, H05, v2 image benchmarks unchanged.
E31 Explicit separate X0/X1 contract effect vs A/B/C prose effect, compare same inputs and provider; impossible/noise attribution INCONCLUSIVE.
E32 Exact Git candidate/source/test/readback, no false parent closure/merge/landing/policy advantage; readbacks scoped to owner and version.

For independent oracle controls prefer original studio/tests/test_full_project_importer.py, test_yt_gates.py, test_v2r2_score.py, test_v2r3_score.py, test_v2r4_score.py and actual budget tests where applicable, not blanket full suite. After GO, check actual entry points/target-binding and command results; e.g. original budget/track.py as preflight in current project; validate_spec.py only covers its own manifest/status not generated footage. No new code or command execution in current handoff. Test Manager canonical verification selects named target controls and exact head; local probe or formal PASS not equivalent to native effect or product acceptance.

## 13. $codex-swarm controlled experiment execution (after GO only)

Source skill's Main retains complete original Goal and one prompt_delta. Use direct Main for a single necessary action; independent tasks partition by nonoverlapping write scope; the blinded experiment uses Race/contrast/hybrid with fixed ranking/stop. Preregistration and independent holdout custody belong to Curator; no Worker sees comparison key/control answers. Formal Soodles tasks only via original LoopManager contract, original Host admission from soodles_loop_prepare/new Host default when actually available; consume existing request's original next rather than duplicate/recreate. No manual bypass, no new scheduler. Fix each formal subtask's source/obligation/target binding/writes/dependencies/independent oracle; release next wave only after independent acceptance. Nine seats at most per original host-wide formal worker ledger; 3x3 for one task is theoretical, never claim available capacity. In two waves for T1/T2 when authorized and admitted, each candidate has fresh isolated write scope and auditable single-run receipts. Actual concurrency and subsequent review separate by owner/capacity, no guarantee nine simultaneous. Native Codex children may be used only when actual host/authorization supports, have distinct child_id/lifecycle/return proof; not formal Soodles admission and not interchangeable nine-seat cap. Worker return, independent acceptance, capacity returned, assembly and Parent completion all separate. STOP or exhausted authorized effort stops dependent action; unknown effect first read original reservation/request/attempt/owner next; refused work not automatically rerouted; no duplicate completed/running/unknown task.

Role separation: Main/Curator sees full prereg/condition map/holdout; Candidate Worker receives only task brief/input, fixed condition text, canonical machine contract, scoped write authority; Auditor gets access/injection/trajectory logs but no authority to change evaluation; independent Reviewer sees anonymous outputs, common rubric/intent and needed actual evidence, not SHA/condition, author self-score, future holdout; Test Manager sees exact fixed controls/receipt; Main assembles after independent adjudication; product Owner retains native generation approval and release. The original SW-E01–SW-E28 and SW-EXP-01 and CE/SC01–10 acceptance are not satisfied by this design, source check, or ordinary document commit.

## 14. Skill Composition with Eval, Cognitive Evolution, single Prompt Delta

Reuse existing source-bound methods, original CE-Q01–Q08/A, H01–H25, SC01–SC10, original oracle/failure history, frozen old results and separate new regression/holdout. Source-observed code/skill presence doesn't establish native activation/consumer qualification, CE still NOT_RUN / INCONCLUSIVE where original source lacks evidence. Five layers (original Cognitive Evolution): L1 deterministic (schema/compiler/lint/budget/refs); L2 semantic/visual (intent/photographic plausibility, independent reviewer); L3 trajectory (file injection/read, use, retries, tokens and causal path); L4 adversarial (declared contradictions/decoys, geometry/lighting/motion/occlusion/identity, hope not evidence); L5 immutable Golden Benchmark (independently sourced, calibrated, de-duplicated holdout with exposure lifecycle). Daily Eval for local corrections vs frozen Benchmark for releasing a version; not every change runs all five full suites. Track native behavior separately, existing Harness²/Test Manager/oracle responsibility.

Failure feedback route:
- Format/range/units/references -> typed schema or linter/compiler, exact reproduction and regression.
- Repeated mechanical rule violation -> executable test/lint; remove redundant prose after proof.
- Compiler omission -> minimal compiler regression, source-bound fix.
- Unsupported model setting -> actual capability mapping and explicit unavailable/UNKNOWN; no provider-switch invention.
- Visual/physical quality -> scoped Contract target/failure case; observed target vs seen output; no free prompt expansion.
- Wrong Skill or method -> original Skill Composition with Eval trigger/selection/combination/native consumption and independent comparison.
- Artistic decision -> J claim candidate only if concise and after blinded contribution/holdout, otherwise no active text; no new universal rule.
- Reviewer/Oracle defect or data leakage -> preserve failed evidence, independently repair/calibrate or pre-register new round, never retroactively tune old outcome.
- Legitimate provider refusal/unknown effects -> original owner readback and legal next, not workaround or prompt rewrite. Unknown remains unknown.

Unique route: Original Goal/Contract/Reference -> verified independent failure/protection gap -> source-bound root cause/Thinking Router (grilling only if real decision; no wrappers) -> smallest eligible mechanical fix or irreducible judgment with Skill Composition with Eval -> covered regression + held-out evidence under original owner -> Main m3 original intent-compile.prompt_delta relative to next legal non-Frozen consumer complete original input; if no materially necessary difference, NOOP. Keep original semantic conservation/constraints/negative condition/applicability/Frozen/authority/unknown/stop/next/oracle. No separate Cinematography Delta mechanism or second manager. Storage/projection and native consumption are separately evidenced. Do not distribute this whole handoff, earlier answers, history or oracle to Clean-Room Worker.

## 15. Decision-Complete: same-session dual-brain counterexamples and Ponytail

This is a decision-complete HANDOFF, not completed research; no user decisions left which change this handoff scope/placement/oracle. Concrete experiment cases, actual native tools/payload/provider capability, entitlement/approval/budgets/sealed hashes are execution-time source observations owned by Curator/Provider/Host under future GO. They cannot be invented now. If a real unresolved conflict later impacts source/authority/acceptance, re-open only that issue, stop dependent action. Do not request redundant approval for this handoff-only write.

| Ref | Original premise / alternative | Counterexample or discriminating check | Final handoff decision |
|---|---|---|---|
| DC01 | Film realism = high resolution/keywords vs physical and photographic contract | beautiful individual frames with skin/geometry drift or impossible trajectories | CC01–12 with differentiated deterministic, estimated and independent semantic evidence; artistic exceptions explicit |
| DC02 | New CC owns everything vs existing Shot/Optical IR/Elements and registries | two IDs/states or one request two ledgers cause divergent truth | extend canonical existing owner; thin compiler/validator/eval adapter only for actual gap |
| DC03 | All prose replaceable vs irreducible judgment / task data | exact encoded constraints pass but wrong emotional framing; generated library and private history not policy | R/M/J plus E evidence classification; positive/negative proof before active deletion; keep concise J only after evidence |
| DC04 | 1.85 MB in Git = context cost vs exposure | file never opened but system injected, opened but not delivered, generated file not injected | actual exposure trace separate from metadata; no false token claim; UNKNOWN if not observable |
| DC05 | Improve prompt and remove skills simultaneously | quality change cannot identify causal effect | separate X0/X1 CC effect from common-code text-only A/B/C; pre-register all conditions and gates |
| DC06 | Three runs per arm statistically prove generalization | high stochastic variance, repeated source scene, cherry-picked artifacts | 18 fresh primary screening runs; fixed blocks, complete scores, independent sealed Holdout, no SOTA/overclaim |
| DC07 | New worktree = clean-room | C reads prior A via git show, globally installed skill or another session/cache | isolated clean snapshots+tree/exposure audit and negative leak control; invalid if unable to prove |
| DC08 | Reviewer independent via fresh prompt | known S1 author/reviewer identity contamination; stage-A leakage | separate Curator/Candidate/Auditor/Reviewer, sealed oracle, blind packages and model identity/trace; old S1 caps remain |
| DC09 | A wins => retain all A; unopened => delete | group-level interaction, rare tasks or injector without file open | threshold gates, minimal claim-group follow-up, holdout and exposure evidence; no naive deletion of vendor/evidence |
| DC10 | Native runtime/Swarm can be replaced by codex-swarm | older HFS-Q03 constrains Antigravity film-production runtime | keep original HFS runtime; Codex Swarm coordinates bounded engineering experiments/validation only; actual host/provider receipts required |
| DC11 | Prompt writes 35mm/180 degrees => measured camera | generated output physically plausible without known exact sensor/focal/shutter metadata | status/provenance and applicability, provider-supported vs hint vs observed, no false precision |
| DC12 | New Context auditor or eval manager mandatory | already-existing Soodles/test manager and HFS reverse/score/budget code support scoped checks | reuse originals; each new type/control must close demonstrated gap, no parallel framework |
| DC13 | Holdout can be tuned to improve current model | revealed answer contaminates future evaluation | seal before primary, dedup, retire exposed to regression, new independent holdout for new promotion |
| DC14 | Direct root handoff replacement | existing root handoff contains HFS-H01–36 and prior decisions | isolated branch/new scoped handoff.md, no overwrite and no merge |
| DC15 | Source inventory/commit proves runtime or grants budget | source observation/setup not actual native/media/credit outcome | one-doc readback only, future GO and real owner admission/cost authority, all unobserved NOT_RUN |
| DC16 | One giant handoff fed to every Worker or more rules after each failure | creates Context contamination and defeats experiment | Main-only handoff, minimal scoped Runner brief, regression/lint first, one source-bound delta or NOOP |

Rejected alternatives: monolithic new Cinematography skill or 12 separate agents; universal film-style prompt; replace all HFS project instructions with 0 text without evidence; duplicate scene ledger/IR/provider or write new manager/dispatcher; full factorial of all skills and providers; synthetic-only visual benchmark claimed real; automatic destructive removal of archived/vendor docs; self-review scores; paid generations without current approval; merge main. Chosen minimal complete path: existing audit/manifest + a typed CC projection/extension, compiler/validator, thin eval binding; freeze one common baseline plus two causally isolated comparisons and independent holdout. The minimal brute option "add more prose to current skill" rejected because it cannot enforce constraints or prove marginal value. Conditional Blender Previz and selective multi-fidelity preserve direct generation and existing HFS best-result/minimal-change direction. No new commands/config/env/services proposed until actual source gap established. No dependency installation required for this document.

Four-way obligation conservation: KEEP mandatory, MOVE reference existing owner/source without copying or replacing, CHECK source/measurement uncertain, UNWIRED future implementation. These are handoff treatment labels (not claim-audit R/M/J/E, not passes, not permission to delete). Each obligation remains represented below.
| ID | Obligation / classification | Source section / consumer |
|---|---|---|
| CC-H01 | KEEP original live-action goal/seven photography techniques and corrections | §1,5 |
| CC-H02 | KEEP all 12 CC dimensions and five missing consistency concerns | §5 |
| CC-H03 | KEEP creative intent and explicit artistic exceptions | §5,11 |
| CC-H04 | KEEP hard/soft/unknown/N/A and target vs observed; CHECK capability/tolerances | §5 |
| CC-H05 | KEEP original focal/sensor/distance, lens/light/material/physics/camera/exposure/spatial/temporal/identity/color | §5 |
| CC-H06 | KEEP example structured shot and target prompt as illustrative, not frozen S13 | §5 |
| CC-H07 | KEEP compiler deterministic provider mapping; UNWIRED actual canonical integration | §4–6 |
| CC-H08 | MOVE exact existing Shot/Optical/Artwork IR/Elements/registries; CHECK actual canonical paths | §2,4 |
| CC-H09 | MOVE existing reverse artifact/hashes/keyframes/evidence/rights | §2,6 |
| CC-H10 | KEEP intermediate artifacts, provenance/readback/immutable revision | §6 |
| CC-H11 | KEEP Blender when applicable/direct final if passes, original HFS oracle | §2,6 |
| CC-H12 | KEEP original budget/route/credentials/entitlement/approval and ledger | §2,4,6 |
| CC-H13 | KEEP inventory exhaustive file/bytes and exact source; CHECK full actual claim audit | §3,7 |
| CC-H14 | KEEP per-claim R/M/J and E archive, semantic conservation | §7 |
| CC-H15 | KEEP executable enforcement before prose removal; UNWIRED CI/type/lint/tests | §7,12 |
| CC-H16 | KEEP minimal root/no new AGENTS bloat, C zero skills | §3,7,8 |
| CC-H17 | MOVE vendor snapshots, license, historical/frozen evidence unchanged | §2,7 |
| CC-H18 | KEEP generated library as one source/no drift | §2,7 |
| CC-H19 | KEEP independent EXP-CC-X contract effectiveness X0/X1; UNWIRED | §8 |
| CC-H20 | KEEP A/B/C exactly text-only eligible conditions and 3 replicates | §8 |
| CC-H21 | KEEP 2 representative real tasks T1/T2 and stress, exact case prereg owner CHECK | §8–9 |
| CC-H22 | KEEP exact clean source/code/test/case equality, no Git/cached leakage | §8,10 |
| CC-H23 | KEEP prereg sealing, immutable rubric, failure/void policies | §8,11 |
| CC-H24 | KEEP 18 fresh primary runs and low-N limit; UNWIRED | §8 |
| CC-H25 | KEEP independent Holdout, separate data custody/exposure rotation; UNWIRED | §9 |
| CC-H26 | KEEP mechanical hard gates G1–8 and independent 0–10 judge | §11 |
| CC-H27 | KEEP median >=2 threshold, smaller preference, gate/nonregression/holdout | §11 |
| CC-H28 | KEEP Context Available/Injected/Opened/Delivered/Truncated/Tokens/Outcome Delta; CHECK instrumentation | §10 |
| CC-H29 | KEEP exact scorecard never-opened/help/harm/cost, independent caveats | §10–11 |
| CC-H30 | KEEP retire unproven active prose, follow-up claim-group ablation | §7,11 |
| CC-H31 | KEEP recurring failure -> regression/lint not prose; avoid test inflation | §12,14 |
| CC-H32 | MOVE original codex-swarm admission/LoopManager/nine-seat/owner trace | §13 |
| CC-H33 | KEEP Antigravity original film-runtime boundary; no replacement | §2,4,13 |
| CC-H34 | MOVE SC01–10, Cognitive Evolution CE-Q01–08/H01–25, five-layer Evals, original Harness²/Oracle | §14 |
| CC-H35 | KEEP unique m3 source-bound prompt_delta / NOOP and no re-writing Frozen | §14 |
| CC-H36 | MOVE original HFS-Q01–06/H01–36, previous J4/S1/H05/v2 failures and exact sources | §2 |
| CC-H37 | KEEP original artistic quality, accepted film seconds per tokens/credits; CHECK actual metrics | §1,11 |
| CC-H38 | KEEP source-only research and licenses, private/public split; no new access/spend | §0,2 |
| CC-H39 | KEEP all E01–E32 verification obligations, separate static/native/media/parent | §12 |
| CC-H40 | KEEP one-document Git commit+exact readback, no implementation/worker/merge, new GO | §0,16 |

No new material choice that blocks this handoff remains. Scope-level Decision-Complete now; no need to ask already settled questions. Unverified production, native behavior, provider capability, task materials, detailed claims, independent experiments, actual scores, Context tokens, credits, source compatibility, actual adoption remain NOT_RUN/UNKNOWN; historical INCONCLUSIVE/FAIL/VOID/BLOCKED untouched.

## 16. Execution ordering, phases, suggested skills and fresh-Session next

Next Main: read exact committed document by commit SHA, refresh both mains/original Owner states, check prior HFS/Agentic Film Production/CE/Codex Swarm fixed requirements, root guide and nearest actual source. Await explicit GO. Do NOT re-open settled decisions, do NOT treat this public handoff as a prompt loaded into experiment or authority to act. Do not copy the complete document to Runner. If GO covers only a subset, deliver that subset independently with protected boundaries; unresolved data remains named.

Cost-minimal staged plan (no work executed by this handoff):
- P0 current-source complete per-file/per-claim audit, review/classify against actual code; exact inventory and risk report independently useful; no removal or edits yet unless separately authorized.
- P1 machine-enforce equivalent high-value redundant/mechanizable claims using existing CI/lint/types/tests; retain original protection and evidence, independently test before candidate text removal. Keep runnable pipeline if no future phase; protect source version.
- P2 resolve existing IR owner, typed CC projection/ext and minimal validation; confirm all 12 dimensions and schema applicability, examples as tests; preserve old direct workflow if not using CC.
- P3 compile target prompt, actual provider capability/reference mapping and existing intermediate artifact/receipt linkage; free deterministic compile/probe and, where applicable, approved Blender Previz first; do not generate without approved budget/current entitlement.
- P4 seal original X0/X1 efficacy and A/B/C baseline/controls/holdout, verify actual isolation and measurement affordance. Prepare only after GO, before dispatch; no hidden answers in candidate. Use original Test Manager selection and negative controls; baseline/metrics are scoped.
- P5 on authorized actual host, use existing $codex-swarm bounded isolation/dispatch and legal next, 18 primary A/B/C runs and separate appropriate X0/X1 comparison; first validate low-cost unit/fixture/Blender behavior, then authorized native visual output. Need actual model/route/budget estimate and approval before any cost. Stop at scope failures subject to original rules.
- P6 independent blind diff+artifact judgment/mechanical probes, scorecard, sealed holdout comparator validation; if uncertain stop promotion and preserve evidence, report exact statuses. No retuning revealed holdout.
- P7 apply only proven active instruction reductions under original Owner; preserve archives/immutable sources and equivalent enforcement, check post-edit exact diff/consumer protection. Require holdout validation for promotion; rollback to prior accepted exact version if nonregression fails. Do not auto-delete unknown evidence.
- P8 route confirmed defects to minimal Regression/lint/test, reuse original CE/SC/m3 single prompt_delta or NOOP, exact consumer/readback; no new manager/scheduler. Parent remains OPEN unless complete original acceptance, native and delivery established; this doc never closes it.

Suggested skills (read pinned source then actual installed availability; invoke only on appropriate native host when authorized): thinking-router/think and Ponytail for design decisions; grilling only if a new material user decision; codex-swarm for authorized formal isolated contrasts, admissions and returns; test-manager, eval-audit, validate-evaluator, write-code-eval, write-judge-prompt, existing Skill Composition with Eval / Cognitive Evolution / Harness² for prereg, independent Oracle, qualification; existing HFS method and budget controls, prompt methodology, image-reverse-benchmark only at appropriate declared task and route; reverse-route/Formal Route only for named causal or evidence gap (no fixed unnecessary formal suite); original handoff native manual entry when available. No grill-me/to-spec/to-ticket wrapper, no new rule layering.

Rollback/failure: preserve exact original base and candidate revision; compare affected consumer against exact source, tests, oracle and necessary native proof; if any negative control fails, revert candidate or retain source and named blocked dependent claim, not rewrite threshold. If prior request effect unknown, use original Owner readback before retry. If paid/asset tool unavailable, free authorized offline stages may continue and native visual outcome remains NOT_RUN. No new external dependencies/credentials in this handoff. Any future required accounts/tools/capability must be read-only checked and owned by proper provider; no credential capture or posting. Stop at human STOP, authorized effort/budget reached, or a necessary prerequisite unavailable; record first causal breakpoint and next legitimate action.

Acceptance FOR THIS HANDOFF ONLY: verify all CC-H01–H40, CC01–CC12, G1–G8, E01–E32, X0/X1, A/B/C/18 runs, independent Holdout, R/M/J/E, intermediate artifacts, target prompt, $codex-swarm/CE/SC/one Delta, source & older Oracle/authority/failure history represented exactly; verify new file on independent branch only, no other file modifications or merge. Fresh Git readback: branch ref = resulting commit, parent = freshly verified base, exactly one added handoff.md, content byte-for-byte equal to authored text and blob hash, main unchanged; return immutable commit URL and blob SHA, no self-referential future SHA. If write is ambiguous, inspect existing branch/commit and exact file rather than retrying blindly. No product/benchmark PASS from handoff acceptance.

End state: HANDOFF DECISION_COMPLETE; product/automation/agent experiments/paid generation/text deletion NOT_AUTHORIZED / NOT_RUN. Await fresh human GO.
