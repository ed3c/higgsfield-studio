---
name: reverse-art-element-loop
description: Recursively reverse-engineer contemporary art, spatial and lighting references into measurable laws, versioned layered assets (Element → Background → Composite Keyframe), and lint/rubric updates — applying industrialized engineering discipline to anti-scale artistic outputs, full-stack G1–G13 gating (including Visible Keyframe Delta), and interventionist multi-perspective (Dragonfly Eye / Hyperobject) frameworks. Use when turning films, documentaries, exhibitions, architecture, essays, or design references into reusable visual Elements and layered keyframes through a gated loop that clarifies scope first, stays at 0 credits until review, and feeds review results back into the next methodology version.
---

# Reverse Art → Element Loop (v03)

A four-step recursive loop. Each loop turns references into measurable laws, produces versioned layered assets (Element → Background → Composite Keyframe) for review, and writes the review result back as a new methodology version. Old versions are kept; history is never overwritten.

## Core rules
- Clarify scope before doing any work. Do not execute while open scope questions remain.
- Default to the shortest closed loop: one reference set → one layered Element/Background/Composite set → one review. Do not build multi-part frameworks before the loop is proven.
- Keep the loop at 0 credits (analysis, spec, prompt, lint) until the reviewer approves a paid step. Quote before any paid generation; stop if the price differs or the model is downgraded.
- Separate private research from reusable output. Private notes may name sources; reusable files, prompts and shared libraries are de-identified: no living artist names, work titles, exhibition or institution names, protected names, private links, IDs, secrets or private paths.
- Version everything with `_vNN`. Record each change as a diff entry.
- **Industrialized yet Anti-Scale Intelligence (v02):** apply strict industrial-grade engineering discipline underneath (quantitative gates, automated lint, versioned diffs, 2-round stop gates, zero-waste budgets), while refusing mass-production scale at the output. Concentrate compute and rigor into a single, non-replicable, high-perceptual-density spatial Element or work — inheriting the art-historical lineage of industrial precision turned toward singular presence (Minimalism's industrial materials without mass reproduction, Arte Povera / Mono-ha's material restraint under economic expansion, and early video/electronic art's embrace of delay, noise, and stillness).
- **Interventionist, Not Illustrative (v02):** when plugging in curatorial or societal perspectives (such as a multi-perspective Hyperobject reading), treat the artist as an active intervenor, never a passive illustrator of headlines. Translate each perspective into bodily, spatial, material, light, or temporal conditions that can confront, slow down, or expose the underlying system.
- **Full-Stack Layered Audit (v03):** apply the exact same review standard across **every layer** — **Layer 1 (Element)**, **Layer 2 (Background / Spatial Shell)**, and **Layer 3 (Composite Keyframe)** — both individually and after combining layers. No layer may bypass de-identification, anti-scale restraint, interventionist perspective legibility, or quantitative gates.
- **Visible Keyframe Delta Gate — G13 (v03):** whenever any layer or composite keyframe advances to a new version or attaches a new perspective, visually compare the generated image side-by-side against prior-version masters and lower layers. If there is no unmistakable, immediately readable visual change at a glance, automatically mark it **BLOCKED (FAIL G13)** and rewrite the prompt's spatial, compositional, or material intervention boldly rather than making micro-edits.

## Step 1 — Intake & Clarification (Soodles × Ambitious × Ponytail)

**Intake slot** (fill one or more):
```yaml
intake:
  existing_materials: []   # local analyses, teardowns, measured results already on disk
  new_references: []       # URLs or files: film, documentary, exhibition, architecture, design, essays
  reviewer_goal: ""        # what the reviewer wants to see at the end of this loop
  budget: {credits_cap: 0, loop_credits: 0}
  perspective_slot: none   # optional curatorial framework, see Step 4
```
For each new reference record: source, rights (reference-only vs usable), what is verified vs inferred.

**Clarification rounds** — repeat until no open questions remain:
- **Soodles (decompose):** split the goal into layers (engine vs application, Element vs Background vs Composite, private vs reusable). Ask which layer this loop locks.
- **Ambitious (push to the frontier):** name the fullest version of the goal, then ask which part belongs to this loop and which waits.
- **Ponytail (shortest closed loop):** find the shortest path that proves the loop works end to end; cut anything not needed for that proof.

Ask at most a few questions per round, each with concrete options. Summarise the locked scope and get confirmation before Step 2.

## Step 2 — De-identified Reverse Breakdown

Extract measurable laws across five axes. Each law gets a checkable condition and an evidence tag (measured / source / inferred).

| Axis | Extract | Typical measures |
|---|---|---|
| (a) Space & proportion | room scale, device-to-room ratio, empty floor around the device, ceiling aperture, embedded vs raised elements, conversion of an older building type into a gallery | ratios, counts, flush vs raised edges |
| (b) Light & tone | number of sources, source colour temperature, wall vs source brightness, tonal bands per time of day and shot size, colour cast | near-black share (luma < threshold), highlight/midtone R−B, mean luma |
| (c) Material & surface | matte mineral, clay, slate, plaster, water; reflectance; accent limits; industrial bleed | saturation, sheen, object counts |
| (d) Camera & motion | locked vs moving camera, shot length, stillness, drift over time | displacement in px, cuts, first-to-last luma and R−B drift |
| (e) Feedback → rule | how earlier failures became rules | rule versions, stop-gate history |

Also list anti-patterns: things the reviewer rejected (wrong building character, extra objects, extra light sources, hallucinated foreground objects, warm casts, illustrative clichés, mass-produced visual gloss, sunken rims, invisible/unreadable version deltas).

Output: a breakdown document with the law tables and the evidence for each law.

## Step 3 — Layered Synthesis & Gate Check (0 credits)

1. Choose the Element, Background spatial shell, and Composite keyframe structure that carry the most stable laws across the axes and avoid known model limits.
2. Write a versioned **Layered Spec** covering:
   - **Layer 1 (Element):** isolated physical/material object or device laws.
   - **Layer 2 (Background / Spatial Shell):** architectural proportion, floor/wall/ceiling envelope, single light aperture.
   - **Layer 3 (Composite Keyframe):** how Element + Background combine under the active perspective so the intervention is unmistakably legible at a glance (passing G13).
   - Include quantitative acceptance gates (G1–G13), free-fix vs rerun decision rule, status labels, anti-patterns, and slots.
3. Write versioned **pure-text prompts** for each active layer: one full frame declared explicitly; no placeholder tokens unless a reference is attached and declared; no names of people, works or protected terms; no banned vocabulary even inside negations (rewrite instead).
4. Run the project lint on every prompt. Required: 0 hits on protected names, 0 banned/industrial nouns, all applicable structural checks pass. Record the exact report. Save each prompt revision as a new version.
5. **Gate:** deliver breakdown + layered spec + prompts + lint reports to the reviewer. Stop here until the reviewer decides whether to spend credits.

Status labels after any generation (applied per layer AND to every composite):
- **PASS** — all gates met (including G13 Visible Keyframe Delta on version upgrades / layer combinations) and the reviewer confirmed visually.
- **ACCEPTED** — reviewer accepted with listed waivers; never labelled PASS.
- **BLOCKED** — at least one gate failed (including no obvious visual change from the prior keyframe or lower layer).

Decision rule after generation:
- Only tone is off and structure + G13 delta are clearly passed → try a free local shadow grade (only pixels below a knee are darkened) before any rerun, then re-verify trace visibility.
- Structure, color cast, flush-edge, perspective legibility, or G13 Visible Delta failed → grade cannot fix it; rewrite the prompt's spatial/compositional/material intervention boldly for the next version.
- Same model, same problem, 2 rounds without improvement → stop that line and ask the reviewer.

## Step 4 — Empirical Feedback → Versioned Methodology Diff

1. Compare metrics, side-by-side prior-master & cross-layer delta boards, and reviewer comments against G1–G13. Label each item PASS / ACCEPTED / BLOCKED.
2. Turn each failure into a rule: prompt wording, lint check, rubric threshold, or a known model limit.
3. Write a diff entry (`methodology_vNN → vNN+1`) listing added, changed and retired rules with the evidence. Keep earlier versions.
4. Update the Skill only when a lesson generalises beyond one project.
5. Prepare the next loop: what improved, what is paused, what the next shortest closed loop is.

**Perspective plug-in slot (v03 — Interventionist Hyperobject Matrix)** — multi-perspective curatorial frameworks attach across Layer 1, Layer 2, and Layer 3 without breaking core locks:
```yaml
perspective_slot:
  framework: dragonfly-eye-hyperobject # or none
  perspectives: []                     # 1–9 viewpoints active in this loop
  mode: interventionist                # never illustrative
  applied_layers: [L1_element, L2_background, L3_composite]
  mapping: {}                          # viewpoint → space / light / material / temporal rule per layer
```

Reference interventionist translation table (9 viewpoints of an AI Hyperobject):
| Viewpoint | Interventionist Spatial / Material / Temporal Move (Not Illustration) |
|---|---|
| 1. Builders | Pull black-box compute speed back into slow physical matter (water, mineral, dim light, sound) so the body feels the friction between acceleration and stillness. |
| 2. Displaced | Make temporal slippage (asynchronous human vs exponential time) physically legible by preserving non-automatable human trace, repetition, wear, and imperfection. |
| 3. Geopolitical Hawks | Break binary "who won" narratives by placing transnational supply chains, energy, minerals, and local urban space into one inseparable spatial slice. |
| 4. Power Critics | Intervene in the toolchain itself (reverse datasets, counter-surveillance geometry, small private models, anti-scale protocols) rather than hanging slogans on a wall. |
| 5. Disruptors | Redirect rapid iteration from commercial KPIs into aesthetic/institutional hacks, claiming non-commercial corners of alien machine problem-solving ("AI Taste 2"). |
| 6. Truth Defenders | Stage how truth is manufactured: juxtapose drift, hallucination residuals, failed frames, and physical records so verification becomes the perceptual subject. |
| 7. Environmental Critics | Give invisible compute weight, heat, water, power draw, and mineral decay as direct physical conditions of the gallery room. |
| 8. Safety Community | Pull laboratory guardrails, drift thresholds, and stop-gates into public sensory experience so viewers feel where a system holds or breaks. |
| 9. Humanists | Counter agent-optimized standardization ("AI Taste 1") by defending non-optimizable, aged, contingent, anti-efficiency taste and spatial quietude. |

Rule: a perspective may shift which spatial, material, light, or temporal laws are emphasised on any layer, never the de-identification, lint, budget, anti-scale, G13 visible-delta, or stop-gate rules.

## Loop output checklist
- [ ] Locked scope recorded with reviewer confirmation
- [ ] Breakdown with five axes, measures and evidence
- [ ] Versioned Layered Spec (L1 Element, L2 Background, L3 Composite) with G1–G13 gates
- [ ] Versioned pure-text prompts per layer with lint reports (0 protected names, 0 banned nouns)
- [ ] 0 credits spent unless the reviewer approved a paid step
- [ ] Reusable copies de-identified and audited
- [ ] Diff entry for the methodology version
