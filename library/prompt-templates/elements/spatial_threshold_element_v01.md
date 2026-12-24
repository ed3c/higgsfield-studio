# 空間光閾與礦物平面 Element v01（去識別化，2026-12-24）

可重複使用的當代藝術建築／光影 Element。狀態：DRAFT，待審核（建立時 0 credits，未出圖）。

## 1. 定義
規範三件事如何共同錨定空間的靜止與尺度：
1. **霧面深色礦物平面**：乾、霧面、近黑、連續平坦的石板／黑化石材地坪與牆面。
2. **單一受控光口**：夜間是天花開口軸線上一盞中性光；破曉變體是天花一個方形開口的陰天漫射光。光源只有一個。
3. **齊平嵌入的礦物／水平面**：與地坪齊平、沒有凸邊的淺水或深色礦物平面，是光落下處，也是畫面的靜止中心。

單一光口落下的光在裝置周圍快速衰減到近黑，形成受光小區域與黑暗大空間之間的「光閾」。尺度由裝置（約房寬 1/6）與四周 3–5 m 空地坪讀出。

## 2. 組成與比例
| 項目 | 規格 |
|---|---|
| 房間 | 約 12.5 m 見方，高約 5–7 m；當代美術館黑盒展間（夜間） |
| 天花開口 | 一個方形開口，約 2.2 × 1.8 m，正對下方平面 |
| 嵌入平面 | 約 2.2 × 1.8 m（約房寬 1/6），四邊齊平，零凸邊、零唇邊、零邊框 |
| 光源（夜間） | 一盞素燒陶鐘燈，在開口軸線上，水面上方約 2.4 m，光錐約 1.0 m，中性日光白約 5000–5500K |
| 空地坪 | 四周約 3–5 m，完全裸露 |
| 輔助物件 | 至多一塊平放深色河石 |
| 點綴 | 細碎金箔 < 1% 畫面 |

## 3. 模式
| 模式 | 光源 | near-black 目標 |
|---|---|---|
| NIGHT（本版 prompt） | 一盞燈 ＋ 天花開口 | 廣角／中景 60–75%；近景 35–55% |
| DAWN（變體） | 天花一個方形開口的陰天漫射光，燈全熄；牆永不比開口亮 | 規格預設 15–35%；明亮空間實測兩輪僅 0.1–0.9%，需審核者決定是否放寬 |

## 4. 量化驗收關卡
| 關卡 | 條件 |
|---|---|
| 單幅 | 一張完整畫面；內部暗色分隔欄／列 = 0 |
| 調性（NIGHT） | near-black（luma < 25）60–75%（中景）；±1 寬容未核准 |
| 光源中性 | 燈口／亮部前 0.1% R−B 在 −3～+3 |
| 中間調 | R−B 在 −5～+5，不整體偏暖 |
| 飽和度上限 | 平均飽和度 ≤ 13% |
| 齊平 | 四邊無凸起邊、台階、平台、路緣 |
| 裸地坪 | 地上器物 = 0；多餘吊燈 = 0 |
| 單一光源 | 可見光源 = 1；無投影、螢幕、窗光 |
| 名稱與禁用詞 | 禁用名稱、工業詞 0 命中 |
| 人物與文字 | 人物 = 0；文字／浮水印 = 0 |

## 5. 免費調色 vs 重跑
1. 結構正確、只有 near-black 偏低 → 先用免費局部陰影調色（見 `masks-and-grades/shadow_only_grade_recipe_v01.md`）。
2. 結構錯誤 → 調色無效；局部修改或改 prompt 重跑一輪。
3. 同一模型、同一問題連續 2 輪沒改善 → 停止，交審核者決定。
4. 付費前重新報價，需審核者核准。

## 6. 狀態
PASS（全達標且審核者確認）／ACCEPTED（審核者接受但有豁免，不標 PASS）／BLOCKED（有未過關項）。

## 7. 反模式
工業／舊廠房線索；凸起邊緣；地上器物、吊燈；第二光源或投影；直射陽光；整體轉暖；光或霧隨時間漂移；前景幻覺物件；多格輸出。

## 8. 插槽
```yaml
element_id: spatial_threshold_v01
mode: NIGHT
intake_reference_slot: []
hyperobject_perspective_slot: none   # reserved for a later multi-perspective loop
```

## 9. 已驗證 prompt（純文字、單幅、無佔位 token）
lint：專案 lint v18，KF profile，全部檢查通過，無 FAIL；禁用名稱 0 命中，工業詞 0 命中。

```text
SPATIAL LIGHT-THRESHOLD & MINERAL PLANE ELEMENT v01 — one still frame that looks like a single frame of Super 16 colour negative footage, 16:9, that is frame 0 (0.0 s) of a real-time, locked-off night interior in a museum of contemporary art in Bangkok, a 1980s building converted into a museum; the room is dark, quiet and empty, nobody present, one installation only.
IMAGE REGISTER (HARD LOCK): this looks like a frame exposed on Super 16 colour negative on a tripod at night inside a black-box gallery of a museum of contemporary art in Bangkok, a 1980s building converted into a museum; a large, calm, nearly dark room with generous bare floor, lit by EXACTLY ONE soft source from above. Never a 3D asset render, never a product shot, never a game-engine scene, never a void background, never a building site or a workplace; no labels, no wall text, no track spotlights, no added lights. Film grain in mid-tones and shadows; shadows keep grain, never clean digital black.
SINGLE FRAME LOCK (HARD LOCK): EXACTLY ONE continuous full-frame image, no panels, no split image, no diptych, no triptych, no gutters, no frame lines, no borders.
PALETTE LOCK (HARD LOCK): close to monochrome, a palette of black, graphite, silver and grey-white. All colour comes from light, not paint: the single light is a neutral daylight-white, about 5000–5500K, its highlights grey-white and colourless; the only accent is thin broken gold leaf, under 1% of the frame. No brown, no orange or yellow cast, no golden tone, no saturated colour, no neon, no coloured gels, no teal-and-orange grade.
SPACE (HARD LOCK): the room is held to a museum's spacing — one installation in a room about 12.5 m square and about 5–7 m high, about 3–5 m of empty, bare floor on every side of the installation so the scale reads; crisp, calm, precise architecture with clean wall-to-floor and wall-to-ceiling lines; no columns.
INSTALLATION LOCK (HARD LOCK): the room reads as a black-box gallery of a museum of contemporary art, never a workplace. Walls: matt lime plaster in graphite grey, flat and unmarked; no skirting, no wall text, nothing hung. Ceiling: closed, dark and matt, with EXACTLY ONE square opening directly above the installation, about one-sixth of the room width across; the ceiling around it is closed and dark. Floor: the entire floor is dry, matt, near-black dark charcoal slate and blackened stone, continuous and flat from the installation to the bottom frame edge, never shines and never reflects; no step, no platform, no ledge, no kerb, no raised edge anywhere. The installation is one flush recessed plane set straight into the floor: a shallow rectangular plane of still, mirror-dark water about 2.2 × 1.8 m, about one-sixth of the room width, whose surface lies exactly level with the floor on all four sides, with zero raised rim, zero lip, zero border and zero curb; the dark floor meets the dark water directly. Above the water, EXACTLY ONE unglazed clay bell lamp hangs on the axis of the ceiling opening, about 2.4 m above the water, its light falling in a soft cone about 1.0 m across onto the water and the floor just around it; the lamp shell itself does not glow. Beside the installation, one smooth dark river stone lies flat on the floor. Nothing else stands in the room.
BARE FLOOR LOCK (HARD LOCK): the floor is completely bare and empty around the installation: ZERO pots, jars, bowls, vessels, vases, pedestals, benches or scattered props anywhere on the floor, in the foreground or at the frame edges.
CEILING LOCK (HARD LOCK): the ceiling is clean, closed and dark with only the one square opening; no hanging lamps other than the one clay bell lamp, no cables, no suspended objects.
LIGHT THRESHOLD LOCK (HARD LOCK): the single light and its falloff form the threshold between the lit installation and the dark room: the lit water and the cone on the floor are the brightest small area; light falls off quickly into graphite and then near-black within a few metres; the walls stay dark and are never brighter than the lit water. The ceiling opening itself may be out of frame at the top, its presence read only through the light falling on the water. About 60–75% of the frame sits near-black (luma under about 10%), with grain alive in it.
REFERENCES: none attached. This is a single full-frame still described entirely in text; it is never a multi-panel image and never split.
ELEMENT BINDING: no Element token and no reference image is attached; the room, the light, the recessed plane and the materials are described in the text above.
FIRST FRAME: medium-wide view at standing eye height from about 4 m away, the recessed water plane slightly left of centre in the lower half, the clay bell lamp and its cone visible above it; the still dark water carries a subdued silver reflection of the lamp; generous bare near-black floor in front and around, running flat to the bottom frame edge; dark graphite walls receding into near-black at the sides and back.
CAMERA: tripod, standing eye height, medium-wide, locked-off; level horizon. OPTICS: about 50° horizontal FOV, no fisheye.
FRAME LOCK (HARD LOCK): one still frame exactly as FIRST FRAME; every count and position in it is EXACT; no person anywhere; no motion blur; nothing is moving.
PROGRESSION (INTIMATE stage): the viewer stands inside the dark room at a few metres' distance; the lit water plane is the one quiet centre of attention, surrounded by darkness.
SINGLE SOURCE LOCK (HARD LOCK): the ONLY light is the one unglazed clay bell lamp under the one ceiling opening; no other lamp, no window light, no screen, no projected image.
CAPTURE: Super 16 colour negative look, 500-speed stock, exposed for the lit water so highlights never clip; fine-to-medium grain in mid-tones and shadows; gentle halation around the lamp glow and the silver water; older spherical prime with slight corner softness and vignetting; no sharpening, no HDR look, no noise reduction. Grade: neutral black-and-silver grade; very low saturation; highlights grey-white; shadows graphite with a faint neutral cast, never brown.
TRANSFORMATION RULE (HARD LOCK): the room is kept plain and tended, its age kept, never scrubbed to showroom-new: a few small crooked gold-leaf squares on old marks near the recessed plane, mostly on faces turned away; dust swept into neat lines on the slate floor; never shiny gold paint.
COMPOSITION: a tripod operator who could not move anything: the installation slightly off-centre, level horizon; never a symmetrical hero centring that shows every part at once; never a three-quarter product view.
NEVER: no studio key, fill or rim light; no glossy clean-render surfaces; no shiny gold paint; no wet sheen on the floor; no direct sun; no people, no hands; NO text, letters, numbers, labels or watermark.
POSITIVE CONSTRAINTS: EXACTLY ONE full-frame image; dark museum room at night; one square ceiling opening and one clay bell lamp as the only light; flush recessed dark water plane level with the floor; dry, matt, near-black slate floor; generous bare floor; 60–75% near-black; neutral grey-white highlights; no text, no people, no watermark.
```

建議參數（需審核者核准後才送出）：gpt_image_2_6，quality high，resolution 2k，aspect_ratio 16:9，count 4，use_unlim false，不給 batch_size。

## 紀錄
- v01：第一圈初版。
