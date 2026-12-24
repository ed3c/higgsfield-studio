# 空間光閾與礦物平面 v03 分層規格：視角 2 Displaced（去識別化，2026-12-24）

狀態：DRAFT，待審核（建立時 0 credits，未出圖）。v01、v02 保留於 `spatial_threshold_element_v01.md`、`spatial_threshold_element_v02_matrix_and_slice.md`。

## 1. 三層
| 層 | 內容 |
|---|---|
| L1 Element | 近看的裝置研究：手捏素燒陶鐘燈、齊平鏡面黑水、手掌寬淺灰乾涸水位帶、斷續歪斜金箔修補線；背景無雜物 |
| L2 Background／Spatial Shell | 約 12.5 m 黑盒展間，較高斜俯角；冷中性炭灰地坪清楚分成淺灰手工掃塵弧、霧面磨損步道與未受觸碰的深色石板；一個天花方形開口；完全沒有裝置 |
| L3 Composite Keyframe | L1＋L2 在視角 2 下合成；較高斜俯角；相對前一版有一眼可辨的變化；無暖偏；水面齊平；單一中性光 |

## 2. 共同硬鎖
單幅；夜間黑盒當代美術館；冷中性色盤；單一光源（L1／L3 一盞燈，L2 一個開口）；地坪乾、霧面、近黑、平坦；near-black 60–75%；無人物、無文字。

## 3. 時間錯位介入（G13）
| 介入 | 規格 | 層 |
|---|---|---|
| 掃塵弧 | 寬而清楚的淺灰乾礦物粉弧，覆蓋約 1/3 地坪，與炭灰有強明度差 | L2、L3 |
| 雙狀態界線 | 較淺霧面磨損步道 vs 未受觸碰近黑石板，界線清楚 | L2、L3 |
| 乾涸水位帶 | 手掌寬、平坦、淺灰，框住水平面 | L1、L3 |
| 金箔修補線 | 清楚可見、斷續歪斜，<1% 畫面 | L1、L3 |
| 機位 | 約 3 m 高、下俯約 30°（25–35°） | 三層 |

## 4. 前一版失敗的修正
| 關卡 | 前一版問題 | v03 寫法 |
|---|---|---|
| G6 | 近側池邊有內壁暗帶 | water surface sits seamlessly level with the slate plane; near edge shows zero inner wall, zero step thickness, zero dark recessed band |
| G4／G5 | 中間調偏暖、飽和度過高 | cool neutral charcoal slate and ash-grey mineral dust, mid-tones neutral grey; no brown, no beige, no tan |
| G3 | 部分燈口偏暖 | lamp mouth colourless grey-white |
| G11／G13 | 痕跡太淡、無明顯變化 | wide, clearly visible, strong brightness separation；較高斜俯角；分層檢查 |

## 5. 驗收關卡
G1–G13 依 `workflows/reverse_element_loop_v03.md`，三層各自與結合都要檢查。G13 以並排比較板判定；無一眼可辨變化即 BLOCKED (FAIL G13)。

```yaml
spec_id: spatial_threshold_v03_displaced_layered
layers: [L1_element, L2_background, L3_composite]
perspective_slot:
  framework: dragonfly-eye-hyperobject
  perspectives: [2 Displaced]
  mode: interventionist
  applied_layers: [L1_element, L2_background, L3_composite]
```

## 6. 已驗證 prompt（純文字、單幅、無佔位 token）
lint：專案 lint v18，KF profile，3/3 無 FAIL；三份的禁用名稱與工業詞皆 0 命中。

### L1 Element
```text
LAYER 1 ELEMENT STUDY v03 (TEMPORAL SLIPPAGE SLICE) — one still frame that looks like a single frame of Super 16 colour negative footage, 16:9, that is frame 0 (0.0 s) of a real-time, locked-off night interior in a museum of contemporary art in Bangkok, a 1980s building converted into a museum; the room is dark, quiet and empty, nobody present; a close study of one installation only, seen from a higher oblique downward angle.
IMAGE REGISTER (HARD LOCK): this looks like a frame exposed on Super 16 colour negative on a tripod at night inside a black-box gallery of a museum of contemporary art in Bangkok, a 1980s building converted into a museum; a large, calm, nearly dark room, lit by EXACTLY ONE soft source. Never a 3D asset render, never a product shot, never a game-engine scene, never a void background, never a building site or a workplace; no labels, no wall text, no track spotlights, no added lights. Film grain in mid-tones and shadows; shadows keep grain, never clean digital black.
SINGLE FRAME LOCK (HARD LOCK): EXACTLY ONE continuous full-frame image, no panels, no split image, no diptych, no triptych, no gutters, no frame lines, no borders.
COOL NEUTRAL PALETTE LOCK (HARD LOCK): close to monochrome, a palette of cool neutral charcoal, ash grey, graphite, silver and grey-white. All colour comes from light, not paint: the single light is a neutral daylight-white, about 5000–5500K, its lamp mouth and highlights colourless grey-white; the floor is cool neutral charcoal slate; the mineral dust is ash-grey; the mid-tones are neutral grey; no brown, no beige, no tan, no orange or yellow cast, no golden tone, no sepia, no saturated colour, no neon, no coloured gels, no teal-and-orange grade. The only accent is thin broken gold leaf, under 1% of the frame.
SPACE (HARD LOCK): the room is held to a museum's spacing — one installation on a wide, bare floor of a black-box gallery; crisp, calm, precise architecture; no columns.
INSTALLATION LOCK (HARD LOCK): the room reads as a black-box gallery of a museum of contemporary art, never a workplace. Walls, where visible at the edges, are matt lime plaster in cool neutral graphite grey, flat and unmarked. Floor: cool neutral charcoal slate, dry, matt, near-black, continuous and flat, never shines and never reflects. The installation, seen close and from above at an oblique angle, has three parts:
1. ONE flush water plane: a shallow rectangular plane of perfectly still, mirror-dark water about 2.2 × 1.8 m, set straight into the slate floor; the water surface sits seamlessly level with the slate plane on all four sides; the near edge shows zero inner wall, zero step thickness, zero dark recessed band, zero raised rim, zero lip, zero border and zero curb; the dark slate meets the dark water directly, with only a hairline change of surface.
2. ONE palm-wide dried tide band: a flat band about the width of a hand, of pale ash-grey dried mineral deposit, runs all the way around the water plane on the slate, clearly lighter than the charcoal slate, perfectly flat and flush with the floor, slightly uneven and irregular in width like a mark left where water once stood higher and slowly dried.
3. ONE broken gold-leaf repair line: a clearly visible, broken, crooked line of small irregular gold-leaf pieces running along part of the near edge of the tide band, hand-applied, uneven in spacing, under 1% of the frame.
Above the water, EXACTLY ONE hand-formed unglazed clay bell lamp hangs on a thin black cord, its bell shape slightly irregular, its unglazed surface showing small uneven finger marks and hand-pressed ridges, its open mouth glowing colourless grey-white from inside; the clay shell itself does not glow. The lamp is cut by the top of the frame or hangs in the upper part of the frame, its light falling onto the water and the tide band.
Nothing else is in the frame: no river stone, no pots, no props, no furniture; the background beyond the lit area falls into near-black.
TIME LAYERS LOCK (HARD LOCK): the study shows two speeds of time at once: the FAST, STILL PRESENT is the perfectly still mirror-dark water with no ripples; the SLOW, ACCUMULATED PAST is the pale dried tide band, the broken gold-leaf repair line and the hand-formed clay surface. The slow traces are clearly visible and unmistakable at a glance, never faint, never hidden.
LIGHT THRESHOLD LOCK (HARD LOCK): the lamp light falls on the water, the tide band and the nearby slate; light falls off quickly into near-black beyond. About 60–75% of the frame sits near-black (luma under about 10%), with grain alive in it.
REFERENCES: none attached. This is a single full-frame still described entirely in text; it is never a multi-panel image and never split.
ELEMENT BINDING: no Element token and no reference image is attached; everything is described in the text above.
FIRST FRAME: close, higher oblique downward view, looking down about 30° from about 3 m above the floor, the flush water plane filling the middle of the frame, the pale ash-grey tide band clearly framing it on all visible sides, the broken gold-leaf repair line visible along the near edge, the clay bell lamp and its colourless grey-white mouth in the upper part; the surrounding slate cool neutral charcoal, falling to near-black at the edges.
CAMERA: tripod, about 3 m above the floor, close, oblique, pitched down about 30°, locked-off. OPTICS: about 55° horizontal FOV, no fisheye.
FRAME LOCK (HARD LOCK): one still frame exactly as FIRST FRAME; every count and position in it is EXACT; no person anywhere; no motion blur; nothing is moving.
PROGRESSION (INTIMATE stage): the viewer looks down closely at one installation; the still water and the slow dried and repaired traces are read together at a glance.
SINGLE SOURCE LOCK (HARD LOCK): the ONLY light is the one hand-formed unglazed clay bell lamp; no other lamp, no window light, no screen, no projected image.
CAPTURE: Super 16 colour negative look, 500-speed stock, exposed so highlights never clip; fine-to-medium grain in mid-tones and shadows; gentle halation around the brightest light; older spherical prime with slight corner softness and vignetting; no sharpening, no HDR look, no noise reduction. Grade: neutral black-and-silver grade; very low saturation; mid-tones neutral grey; highlights grey-white; shadows cool neutral charcoal, never brown.
TRANSFORMATION RULE (HARD LOCK): the room and its materials are kept plain and tended, their age kept, never scrubbed to showroom-new: hand-made irregularities, swept traces and a few crooked gold-leaf repairs are kept as they are, never cleaned away and never staged as decoration; never shiny gold paint.
COMPOSITION: a tripod operator who could not move anything: level framing; never a symmetrical product centring; never a three-quarter product view.
NEVER: no studio key, fill or rim light; no glossy clean-render surfaces; no shiny gold paint; no wet sheen on the floor; no direct sun; no people, no hands; NO text, letters, numbers, labels or watermark.
POSITIVE CONSTRAINTS: EXACTLY ONE full-frame image; close element study from a higher oblique downward angle; one hand-formed clay bell lamp as the only light, mouth colourless grey-white; flush mirror-dark water level with the floor, near edge with zero inner wall and zero dark recessed band; palm-wide flat pale ash-grey dried tide band; broken crooked gold-leaf repair line; cool neutral charcoal slate; 60–75% near-black; no text, no people, no watermark.
```

### L2 Background／Spatial Shell
```text
LAYER 2 BACKGROUND SPATIAL SHELL v03 (TEMPORAL SLIPPAGE SLICE) — one still frame that looks like a single frame of Super 16 colour negative footage, 16:9, that is frame 0 (0.0 s) of a real-time, locked-off night interior in a museum of contemporary art in Bangkok, a 1980s building converted into a museum; the room is dark, quiet and empty, nobody present; the empty spatial shell only, with no installation, seen from a higher oblique downward angle.
IMAGE REGISTER (HARD LOCK): this looks like a frame exposed on Super 16 colour negative on a tripod at night inside a black-box gallery of a museum of contemporary art in Bangkok, a 1980s building converted into a museum; a large, calm, nearly dark room, lit by EXACTLY ONE soft source. Never a 3D asset render, never a product shot, never a game-engine scene, never a void background, never a building site or a workplace; no labels, no wall text, no track spotlights, no added lights. Film grain in mid-tones and shadows; shadows keep grain, never clean digital black.
SINGLE FRAME LOCK (HARD LOCK): EXACTLY ONE continuous full-frame image, no panels, no split image, no diptych, no triptych, no gutters, no frame lines, no borders.
COOL NEUTRAL PALETTE LOCK (HARD LOCK): close to monochrome, a palette of cool neutral charcoal, ash grey, graphite, silver and grey-white. All colour comes from light, not paint: the single light is a neutral daylight-white, about 5000–5500K, its lamp mouth and highlights colourless grey-white; the floor is cool neutral charcoal slate; the mineral dust is ash-grey; the mid-tones are neutral grey; no brown, no beige, no tan, no orange or yellow cast, no golden tone, no sepia, no saturated colour, no neon, no coloured gels, no teal-and-orange grade. The only accent is thin broken gold leaf, under 1% of the frame.
SPACE (HARD LOCK): the room is held to a museum's spacing — an empty black-box gallery room about 12.5 m square and about 5–7 m high; crisp, calm, precise architecture with clean wall-to-floor and wall-to-ceiling lines; no columns.
INSTALLATION LOCK (HARD LOCK): the room reads as a black-box gallery of a museum of contemporary art, never a workplace. Walls: matt lime plaster in cool neutral graphite grey, flat and unmarked; no skirting, no wall text, nothing hung. Ceiling: closed, dark and matt, with EXACTLY ONE square opening about 2.2 m across near the centre; the ceiling around it is closed and dark. Floor: the entire floor is dry, matt, cool neutral charcoal slate, continuous and flat to the bottom frame edge, never shines and never reflects; no step, no platform, no ledge, no kerb, no raised edge anywhere.
EMPTY SHELL LOCK (HARD LOCK): the room is completely bare of any installation: NO lamp, NO water plane, NO basin, NO river stone, NO pots, NO props, NO furniture, NO sculpture; only the room, the floor and its traces.
FLOOR TIME LAYERS LOCK (HARD LOCK): the floor carries the slow record of many nights of hand tending, clearly visible and unmistakable at a glance:
1. HAND-SWEPT DUST ARCS: wide, clearly visible arcs of pale ash-grey dry mineral dust, swept by a hand broom, covering about one-third of the floor in the middle of the room, each arc broad, slightly uneven and irregular, curving around an empty central area, with strong brightness separation from the cool charcoal slate.
2. TWO-STATE FLOOR BOUNDARY: one clear boundary runs across the floor: on one side a lighter, matt, worn walking path of slightly paler grey slate, smoothed by years of footsteps, entering from the bottom frame edge toward the centre; on the other side untouched near-black slate; the boundary between the two states is clearly readable.
3. The rest of the floor toward the walls is untouched near-black slate.
The dust arcs and the worn path are never faint, never a grid, never evenly spaced, never printed or mechanical, and they add no object to the floor.
LIGHT THRESHOLD LOCK (HARD LOCK): the ONLY light is soft, cool neutral daylight, about 5000–5500K, falling from the one square ceiling opening onto the middle of the floor, lighting the dust arcs and the worn path; light falls off quickly into near-black toward the walls. About 60–75% of the frame sits near-black (luma under about 10%), with grain alive in it.
REFERENCES: none attached. This is a single full-frame still described entirely in text; it is never a multi-panel image and never split.
ELEMENT BINDING: no Element token and no reference image is attached; everything is described in the text above.
FIRST FRAME: higher oblique downward view from about 3 m above the floor, pitched down about 30°, looking across the empty room; the floor fills most of the frame; the pale ash-grey hand-swept dust arcs cover about one-third of the floor around the empty centre; the lighter worn walking path enters from the bottom edge and meets the untouched near-black slate along one clear boundary; the dark walls and the single square ceiling opening at the top; nothing stands in the room.
CAMERA: tripod, about 3 m above the floor, wide, oblique, pitched down about 30°, locked-off. OPTICS: about 55° horizontal FOV, no fisheye.
FRAME LOCK (HARD LOCK): one still frame exactly as FIRST FRAME; every count and position in it is EXACT; no person anywhere; no motion blur; nothing is moving.
PROGRESSION (INTIMATE stage): the viewer looks down into the empty room; the floor itself shows the slow accumulated traces of hand tending, clearly readable at a glance.
SINGLE SOURCE LOCK (HARD LOCK): the ONLY light is the soft cool neutral daylight from the one square ceiling opening; no lamp, no window light, no screen, no projected image.
CAPTURE: Super 16 colour negative look, 500-speed stock, exposed so highlights never clip; fine-to-medium grain in mid-tones and shadows; gentle halation around the brightest light; older spherical prime with slight corner softness and vignetting; no sharpening, no HDR look, no noise reduction. Grade: neutral black-and-silver grade; very low saturation; mid-tones neutral grey; highlights grey-white; shadows cool neutral charcoal, never brown.
TRANSFORMATION RULE (HARD LOCK): the room and its materials are kept plain and tended, their age kept, never scrubbed to showroom-new: hand-made irregularities, swept traces and a few crooked gold-leaf repairs are kept as they are, never cleaned away and never staged as decoration; never shiny gold paint.
COMPOSITION: a tripod operator who could not move anything: level framing; never a symmetrical product centring; never a three-quarter product view.
NEVER: no studio key, fill or rim light; no glossy clean-render surfaces; no shiny gold paint; no wet sheen on the floor; no direct sun; no people, no hands; NO text, letters, numbers, labels or watermark.
POSITIVE CONSTRAINTS: EXACTLY ONE full-frame image; empty black-box museum room from a higher oblique downward angle; no installation; one square ceiling opening as the only light; cool neutral charcoal slate floor; clearly visible pale ash-grey hand-swept dry mineral dust arcs over about one-third of the floor; clear two-state boundary between a lighter matt worn path and untouched near-black slate; 60–75% near-black; no text, no people, no watermark.
```

### L3 Composite Keyframe
```text
LAYER 3 COMPOSITE KEYFRAME v03 (TEMPORAL SLIPPAGE SLICE) — one still frame that looks like a single frame of Super 16 colour negative footage, 16:9, that is frame 0 (0.0 s) of a real-time, locked-off night interior in a museum of contemporary art in Bangkok, a 1980s building converted into a museum; the room is dark, quiet and empty, nobody present; one installation in its spatial shell, seen from a higher oblique downward angle.
IMAGE REGISTER (HARD LOCK): this looks like a frame exposed on Super 16 colour negative on a tripod at night inside a black-box gallery of a museum of contemporary art in Bangkok, a 1980s building converted into a museum; a large, calm, nearly dark room, lit by EXACTLY ONE soft source. Never a 3D asset render, never a product shot, never a game-engine scene, never a void background, never a building site or a workplace; no labels, no wall text, no track spotlights, no added lights. Film grain in mid-tones and shadows; shadows keep grain, never clean digital black.
SINGLE FRAME LOCK (HARD LOCK): EXACTLY ONE continuous full-frame image, no panels, no split image, no diptych, no triptych, no gutters, no frame lines, no borders.
COOL NEUTRAL PALETTE LOCK (HARD LOCK): close to monochrome, a palette of cool neutral charcoal, ash grey, graphite, silver and grey-white. All colour comes from light, not paint: the single light is a neutral daylight-white, about 5000–5500K, its lamp mouth and highlights colourless grey-white; the floor is cool neutral charcoal slate; the mineral dust is ash-grey; the mid-tones are neutral grey; no brown, no beige, no tan, no orange or yellow cast, no golden tone, no sepia, no saturated colour, no neon, no coloured gels, no teal-and-orange grade. The only accent is thin broken gold leaf, under 1% of the frame.
SPACE (HARD LOCK): the room is held to a museum's spacing — one installation in a black-box gallery room about 12.5 m square and about 5–7 m high, generous floor around it; crisp, calm, precise architecture with clean wall-to-floor and wall-to-ceiling lines; no columns.
SHELL LOCK (HARD LOCK): the room reads as a black-box gallery of a museum of contemporary art, never a workplace. Walls: matt lime plaster in cool neutral graphite grey, flat and unmarked; no skirting, no wall text, nothing hung. Ceiling: closed, dark and matt, with EXACTLY ONE square opening about 2.2 m across directly above the installation. Floor: dry, matt, cool neutral charcoal slate, continuous and flat to the bottom frame edge, never shines and never reflects; no step, no platform, no ledge, no kerb, no raised edge anywhere.
INSTALLATION LOCK (HARD LOCK): the installation is one flush water plane: a shallow rectangular plane of perfectly still, mirror-dark water about 2.2 × 1.8 m, about one-sixth of the room width, set straight into the slate floor; the water surface sits seamlessly level with the slate plane on all four sides; the near edge shows zero inner wall, zero step thickness, zero dark recessed band, zero raised rim, zero lip, zero border and zero curb; the dark slate meets the dark water directly, with only a hairline change of surface. Above the water, EXACTLY ONE hand-formed unglazed clay bell lamp hangs on the axis of the ceiling opening, about 2.4 m above the water, slightly irregular, its unglazed surface showing small uneven finger marks, its open mouth glowing colourless grey-white; the clay shell itself does not glow. Beside the installation, at most one smooth dark river stone lies flat on the floor. Nothing else stands in the room.
TIME LAYERS LOCK (HARD LOCK): the composite shows two speeds of time at once, clearly visible and unmistakable at a glance. FAST, STILL PRESENT: the water is perfectly still and mirror-dark, with no ripples, and the light is steady. SLOW, ACCUMULATED PAST, on the floor around the plane:
1. HAND-SWEPT DUST ARCS: wide, clearly visible arcs of pale ash-grey dry mineral dust, swept by a hand broom, covering about one-third of the floor around the plane, each arc broad, slightly uneven and irregular, with strong brightness separation from the cool charcoal slate.
2. TWO-STATE FLOOR BOUNDARY: one clear boundary on the floor: on one side a lighter, matt, worn walking path of slightly paler grey slate, smoothed by years of footsteps, entering from the bottom frame edge toward the plane; on the other side untouched near-black slate.
3. TIDE BAND: a flat band about the width of a hand, of pale ash-grey dried mineral deposit, frames the water plane on the slate, clearly lighter than the charcoal, perfectly flat and flush.
4. GOLD-LEAF REPAIR LINE: a clearly visible, broken, crooked line of small irregular gold-leaf pieces along part of the near edge of the plane, under 1% of the frame.
5. The clay bell lamp is hand-formed and slightly irregular.
These traces are never faint, never a grid, never evenly spaced, never printed or mechanical, and they add no object to the floor. The floor around the traces is completely bare.
LIGHT THRESHOLD LOCK (HARD LOCK): the ONLY light is the one clay bell lamp under the one ceiling opening; its light falls on the water, the tide band, the dust arcs and the worn path, and falls off quickly into near-black toward the walls; the walls stay dark and are never brighter than the lit water. About 60–75% of the frame sits near-black (luma under about 10%), with grain alive in it.
REFERENCES: none attached. This is a single full-frame still described entirely in text; it is never a multi-panel image and never split.
ELEMENT BINDING: no Element token and no reference image is attached; everything is described in the text above.
FIRST FRAME: higher oblique downward view from about 3 m above the floor, pitched down about 30°, the flush water plane slightly left of centre, framed by its pale ash-grey tide band; the clay bell lamp above it with its colourless grey-white mouth; the pale ash-grey hand-swept dust arcs covering about one-third of the floor around the plane; the lighter worn walking path entering from the bottom edge and meeting untouched near-black slate along one clear boundary; the broken gold-leaf repair line along the near edge; the floor and its time layers filling most of the frame; dark walls falling to near-black.
CAMERA: tripod, about 3 m above the floor, medium-wide, oblique, pitched down about 30°, locked-off. OPTICS: about 55° horizontal FOV, no fisheye.
FRAME LOCK (HARD LOCK): one still frame exactly as FIRST FRAME; every count and position in it is EXACT; no person anywhere; no motion blur; nothing is moving.
PROGRESSION (INTIMATE stage): the viewer looks down into the dark room; the still present water and the slow accumulated floor traces are read together, unmistakably, at a glance.
SINGLE SOURCE LOCK (HARD LOCK): the ONLY light is the one hand-formed unglazed clay bell lamp under the one ceiling opening; no other lamp, no window light, no screen, no projected image.
CAPTURE: Super 16 colour negative look, 500-speed stock, exposed so highlights never clip; fine-to-medium grain in mid-tones and shadows; gentle halation around the brightest light; older spherical prime with slight corner softness and vignetting; no sharpening, no HDR look, no noise reduction. Grade: neutral black-and-silver grade; very low saturation; mid-tones neutral grey; highlights grey-white; shadows cool neutral charcoal, never brown.
TRANSFORMATION RULE (HARD LOCK): the room and its materials are kept plain and tended, their age kept, never scrubbed to showroom-new: hand-made irregularities, swept traces and a few crooked gold-leaf repairs are kept as they are, never cleaned away and never staged as decoration; never shiny gold paint.
COMPOSITION: a tripod operator who could not move anything: level framing; never a symmetrical product centring; never a three-quarter product view.
NEVER: no studio key, fill or rim light; no glossy clean-render surfaces; no shiny gold paint; no wet sheen on the floor; no direct sun; no people, no hands; NO text, letters, numbers, labels or watermark.
POSITIVE CONSTRAINTS: EXACTLY ONE full-frame image; dark museum room at night from a higher oblique downward angle; one clay bell lamp as the only light, mouth colourless grey-white; flush mirror-dark water level with the floor, near edge with zero inner wall and zero dark recessed band; palm-wide flat pale tide band; broken gold-leaf repair line; pale ash-grey hand-swept dust arcs over about one-third of the floor; clear two-state worn path boundary; cool neutral charcoal slate; 60–75% near-black; no text, no people, no watermark.
```

建議參數（需審核者核准後才送出）：gpt_image_2_6，quality high，resolution 2k，aspect_ratio 16:9，count 4，use_unlim false，不給 batch_size。

## 紀錄
- v03：分層重設計，修正前一版的 G3、G4、G5、G6、G11、G13 問題。
