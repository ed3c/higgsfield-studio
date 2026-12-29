# Reverse Art → Element Loop (v05)

Turn art, spatial and lighting references into measurable laws, then into versioned layered assets (L1 Element → L2 Background → L3 Composite Keyframe). Each review writes back a new methodology version. Older versions stay; history is never overwritten.

**v05 evidence rule.** A blinded 9-run ablation (3 conditions × 3 replicates, pre-registered with a ≥ +2.0 median gain and zero probe regressions) showed that extra instruction prose did not help. Medians were 95 for full text, 96 for domain-only and 96 for a minimal root, and the earlier version of this skill was never opened by any run. So this skill keeps only judgment that code cannot check. Every checkable rule lives in executable tools, which you run instead of rereading prose.

## Run the tools, don't restate them
- Prompt checks: `tools/methodology_audit/prompt_linter.py`, with profiles for prompt, keyframe, i2v and library, plus `--names` for the protected-name list and `--require-tone-targets` when a prompt must carry quantitative G2–G5 targets.
- Image checks: `tools/methodology_audit/visual_alignment_scorer.py` measures G1–G5 and G13 and writes the Markdown/JSON scoreboard. Gates it cannot measure stay `NOT_MEASURED`, so the verdict is never PASS without a human.
- CI: `.github/workflows/methodology-audit.yml`.
- A recurring failure becomes a new lint check, scorer threshold or test, never a new paragraph here.
- A probe that only matches one word gives false negatives (for example, requiring the literal word `flush`). Write probes on meaning or measurement, not on a single word.

## Judgment that code cannot check (keep)
1. **Clarify before acting.** Go through Soodles (split layers and the private-vs-reusable boundary), Ambitious (the fullest goal, then what belongs in this loop) and Ponytail (the shortest closed loop that proves it). Keep asking until no open question changes scope or implementation.
2. **Stay at 0 credits until approved.** Analysis, spec, prompt, lint and scoring cost nothing. Quote the price before any paid step, and stop if the price or model differs.
3. **Industrialized yet anti-scale.** Apply industrial engineering discipline underneath (gates, lint, versioned diffs, stop rules) and refuse mass-production gloss in the output. Put the rigor into one singular, dense spatial work.
4. **Interventionist, not illustrative.** A curatorial perspective becomes a bodily, spatial, material, light or temporal condition that confronts or slows the system, never a headline pasted onto an image.
5. **Visible delta (G13) is a judgment of boldness.** When a version or perspective changes and the result reads the same at a glance, rewrite the spatial, compositional or material intervention boldly. Do not micro-edit.
6. **Decide what to fix after generation.**
   - Tone off but structure and delta pass: try a free local shadow grade first.
   - Structure, cast, edge, legibility or delta fails: rewrite the prompt.
   - Same model fails the same way 2 rounds in a row: stop and ask.
7. **Labels mean what they say.** PASS needs every gate plus reviewer confirmation. ACCEPTED is used with listed waivers. Otherwise use BLOCKED or NOT_RUN.
8. **Keep private and public apart.** Private notes may name sources. Reusable files are de-identified, and the linter enforces that.

## Cinematography Contract (CC01–CC12)
Shot intent and continuity extend the existing canonical Shot IR, Optical IR and Elements. There is no competing IR.

| ID | Dimension |
|---|---|
| CC01 | Camera geometry |
| CC02 | Lens & optics |
| CC03 | Lighting |
| CC04 | Material |
| CC05 | Physical dynamics |
| CC06 | Camera kinematics |
| CC07 | Exposure & motion blur |
| CC08 | Spatial consistency |
| CC09 | Temporal consistency |
| CC10 | Identity continuity |
| CC11 | Color continuity |
| CC12 | Creative intent (human owner decides subjective tradeoffs) |

Measure each dimension with real media or authored settings. Never infer exact optical values from prompt words.

Accepted decisions HOF-CC-01..06 = A:
- Extend the existing IR and Elements, adding only a minimal typed interface where a real gap is proven.
- Higgsfield Studio owns the cinematography domain, and Soodles owns Swarm, Eval, Cognitive Evolution and the single Prompt Delta.
- The experiment allocation and causal controls are fixed.
- Clean-room minimal context goes to runners.
- Removal follows the stated order, and immutable docs and evidence are moved, not deleted.
- Native and product acceptance stay separate from benchmark results.

## Layered loop (L1 → L2 → L3)
1. **Intake.** List existing measured materials, new references (with rights noted as reference-only or usable, and with verified vs inferred), the reviewer goal, budget, and an optional perspective slot.
2. **Reverse breakdown on five axes.** Cover space and proportion, light and tone, material and surface, camera and motion, and the feedback-to-rule history. Each law gets a measure and an evidence tag. List the rejected anti-patterns.
3. **Layered spec plus pure-text prompts.** Write one per layer, then run the linter.
4. **Review gate.** Deliver to the reviewer and stop until a paid step is approved.
5. **After generation.** Run the scorer, build the side-by-side prior-master board, label every layer and composite, turn failures into tools, and write a `methodology_vNN → vNN+1` diff.

**Perspective slot (Dragonfly Eye, 9 viewpoints, interventionist).**
1. Builders: slow matter against compute speed.
2. Displaced: human trace and temporal slippage.
3. Geopolitical: supply chain, energy and minerals in one spatial slice.
4. Power critics: intervene in the toolchain itself.
5. Disruptors: aesthetic and institutional hacks.
6. Truth defenders: stage verification, drift and failed frames.
7. Environmental: compute weight, heat and water as room conditions.
8. Safety: guardrails and stop gates you can feel.
9. Humanists: defend non-optimizable taste and quiet.

A perspective changes emphasis only. It never relaxes de-identification, lint, budget, G13 or stop rules.

## Prose audit and blinded ablation (Step 5)
Run this whenever agent-facing prose grows.
1. **Inventory.** Record per-file bytes, then sort every claim into restates code (delete), enforceable (move to tool, then delete), or irreducible judgment (candidate to keep).
2. **Enforce and prune.** Move checks into CI, lint and tests, then cut the prose.
3. **Pre-registered ablation.**
   - Use 1–2 real tasks with objective rubrics and probes.
   - Lock the prune rule first.
   - Run three conditions on clean commits that differ only in the tested text, with 3 fresh isolated replicates each: A is the full text, B is domain-only, C is a minimal root.
   - Audit transcripts for what was actually read.
   - Blind the packs by stripping branch, SHA and labels.
   - Use an independent judge plus automated probes.
4. **Report.** Give the scorecard and the files that were never opened, delete what failed the rule, and encode repeated failures as tests or lint.

The canonical user request for this protocol is kept verbatim in the repo handoff (`docs/handoff/reverse-art-and-ablation/handoff.md` §5).

## Output checklist
- [ ] Scope locked with the reviewer
- [ ] Five-axis breakdown with evidence
- [ ] Layered spec and prompts, linter 0 FAIL (with `--names`; `--require-tone-targets` where tone targets apply)
- [ ] Scorer run on every generated frame before human review
- [ ] 0 credits unless approved
- [ ] De-identified reusable copies
- [ ] Recurring failures encoded as tools, not prose
- [ ] Methodology version diff
