# Prompt 方法論 Playbook v1（由 H05 full v2 全量證據整理）

- **狀態：PARTIAL**（不是 PASS）。這份是「從 Passport Rush 14,361 次生成反推出來的寫法」，可以直接拿來用，但有三個已知缺口（§8）。
  - Inventory：PASS（14,358/14,358 sources，Phase B v2 verify `ok=true, n_issues=0`）。
  - 完整原文：**BLOCKED**，1,138 sources（104 段 unique）被伺服器截在 16,384 字元。
  - `<<<UUID>>>` 解析：**PARTIAL**，17/33（以引用量算 84.6%）。
  - 成片選片 timecode 對位：**NOT_RUN**，所以「哪個 take 被選進成片」這層證據沒有，本文所有「好做法」都是**作者的行為模式**，不是經過成片驗證的效果。
- 產出：2026-11-30 約 22:40–22:55（台北時間，UTC+8）。新檔，沒有覆蓋 H05 v1/v2 任何檔案。
- 證據來源：
  - `H05_PROMPT_METHODOLOGY_full_v2.md`、`stats_v2/*`（含 `H05_full_v2_findings.json`）、`scripts_v2/*`。
  - 本次新增的補充分析：`scripts_playbook_v1/18_playbook_supplement.py` → `stats_playbook_v1/playbook_supplement.json`（唯讀 snapshot，不碰 v2 store、不呼叫 Higgsfield）。
  - 實際 prompt 抽讀：`snapshot/corpus_full_v2.jsonl`（只在 box，不打包、不上傳）。本文引用的 ID 是 **placement_id 前 8 碼**。
- 計數單位：除非註明，以 unique text 計；「plc」= placements（含重抽）。時間 `created_at` 是 UTC。
- 對應的 skill 草稿：`skill_draft/SKILL_BODY_v1.md`（通用版，不含本專案 ID/UUID/原文）。

---

## 0. 一頁摘要（六個方法 + 16k）

| # | 方法 | 一句話 | 關鍵數字 |
|---|---|---|---|
| 1 | 重複提交 / batch | 一版 prompt 連送 2–3 批 × 4 張，看完再決定改版或重寫；越後期抽越少 | 4-job 同秒群 2,841（79.1% jobs）；同文字連送間隔中位 0.1 分；S4 每段 8 張（中位）、regen 2 張（中位，平均 4.5） |
| 2 | Elements | 先建最小 Element 組，建好 1 小時內就丟進 video 測；造型大改就建新版並換 token | 17/17 Elements 被引用；15/17 在約 1 小時內首用；v2 版只用在 Seq3 |
| 3 | 參照 | 每個 reference 宣告 ROLE + scope（只取X不取Y）+ 強度（100% / ≈40%），previs 當動作骨架 | 100%匹配 573 段；scope 245；百分比 115；previs 295；sole source 93 |
| 4 | 鐵律模板 | 通用骨架 + 本序列最易崩的 1–3 條 HARD LOCK / RULE FIRST / 铁律，放在最前面 | ≥10/13 段骨架 250 段；HARD LOCK 28（全在 Seq4）；RULE FIRST 40 |
| 5 | 改版 | 59% 是重寫新草稿；改版平均動 11 句、+121 字元、約 15 分鐘一輪，主要加 lock、改 blocking、改參照 | 484 改版 / 706 新草稿；≤4 句只佔 22.7% |
| 6 | 階段重疊 | 動態壓測、Element 設計、正式鏡頭、regen 同時跑，互相回饋 | 23 個活動日中 13 天同時 ≥3 個階段（各 ≥10 plc） |
| 16k | 長度上限 | 伺服器只收 16,384 字元，尾端 lock 會被吃掉；拆鏡、壓參照、lock 前置 | 截斷 104 段 unique；截斷文中 ≥3 鏡佔 46.2%（完整文 20.4%） |

---

## 1. 重複提交與 batch 模板

### 1.1 證據
- **批次大小 = 4 是硬上限**：同 folder 同一秒建立的 job 群大小只有 1–4：1→1,384、2→595、3→141、**4→2,841**，沒有 >4 的群；4-job 群涵蓋 11,364/14,361 jobs（79.1%）。（`batches_corpus_full_v2.json`）
- **同文字的總張數集中在 4 的倍數**：4 次 167 段、8 次 157、12 次 200、16 次 80、24 次 49；4 的倍數 751/1,270（59.1%，隨機約 25%）。最多一段 310 次。
- **連送而不是隔很久再送**（新補充分析，`playbook_supplement.json`）：同 folder 內批次 timeline 的「下一批」：
  - 同一段文字再送一批：1,932 次（60.0%），間隔中位數 **0.1 分**（p75 0.4 分）→ 也就是一次排 2–3 批（8–12 張）。
  - 改版（Jaccard ≥0.5）：382；新草稿：808；回頭用較舊的文字：98（3.0%）。
  - 換文字前的間隔中位數 **8.8 分**（p25 3.0、p75 21.3）→ 看完結果才動手改。
- **每段文字的張數依階段遞減**（folder × text，中位數 / p75 / 平均）：

  | 階段 | 中位 | p75 | 平均 | 批數中位 |
  |---|---|---|---|---|
  | S1 Element 設計圖（image） | 12 | 24 | 20.0 | 2 |
  | S3 動態壓測（video） | 8 | 15 | 12.1 | 3 |
  | S4 正式鏡頭 video | 8 | 12 | 10.2 | 2 |
  | S4i 鏡頭 keyframe image | 4 | 8 | 5.7 | 2 |
  | S5 regen / SH_ 修正 | **2** | 4 | 4.5 | 1 |

  （H05 v2 表中「regen 4.6」是 placements/unique 的比值；這裡的平均 4.5 用 folder × text 計，同一件事。全體平均 11.5 = 14,361/1,245。）
- **各 Seq 的批次習慣不同**：Seq4 498/774 批是 4 張；Seq3 以單張為主（239/403）；Seq1（171/381）、Seq5（102/139）以 2 張為主。Seq3 單張多、改版間隔又最長（18.4 分）→ 推測是「prompt 已經很精準、只需單張確認」的寫法（**hypothesis**）。
- favourite / liked 全是 0，所以「4 張中哪張好」沒有被標記；選片紀錄 NOT_RUN。

### 1.2 規則
1. **一次送 4 張**（平台單次上限）。設計圖、壓測這種「要看變異」的階段，連送 2–3 批（8–12 張）再判斷；正式鏡頭 1–2 批；regen 1 批，甚至 1–2 張。
2. **同一段文字再送**的條件：4 張裡的失敗**分散、不一致**（每張壞在不同地方 → 屬於抽樣變異），或 4 張裡已有 1 張接近、只想多找幾個候選。
3. **要改 prompt** 的條件：4 張**壞在同一點**（同一種錯誤 ≥2/4 → 是 prompt 的問題，不是運氣）。這時再送同文字只是燒點數。
4. **要重寫（新草稿）** 的條件：鏡頭目的、機位或 blocking 本身要換；或連續 2 輪改版還在壞同一點。
5. **回頭用舊版**只是少數（3.0%）：保留每版文字，才有得回頭。
6. 越後期越少抽：到 regen 階段，prompt 應該已經長、完整（canonical 中位數 7、長度中位數 6,762），每段 1 批以內。

### 1.3 Fill-in 模板（提交紀錄 / batch card）
```
BATCH CARD
- shot_id / folder: {Seq?_name/shot}
- stage: {S1 design | S3 motion test | S4 shot | S4i keyframe | S5 regen}
- prompt_version: {v03}（parent: {v02} | new draft）
- model / aspect / duration: {model} / {16:9} / {Ns}
- planned takes: {4 | 4×2 | 4×3}（S1/S3: 8–12；S4: 4–8；S5: 1–4）
- what this batch tests: {一句話，例：剎車後是否真的停住一拍}
- pass criteria: {可觀察的 2–3 條}
- result: {x/4 pass}；failure pattern: {same-point | scattered}
- decision: {resubmit same | patch → v04 | redraft → new | promote take | stop}
```

---

## 2. Elements 方法論

### 2.1 證據
- **Token 形式**：API 文字中 Element 以 `<<<UUID>>>` 出現（179 段 unique、4,937 plc 次）；一般上傳圖 / 影片是 `<<<image_N>>>`（789 段）、`<<<video_N>>>`（544 段）。官方 `@handle` 幾乎沒用（@girl 7 段、@suburb 1 段）。→ Element 是透過 UI 插入，而不是手打 @handle。
- 有 74 段直接留著 `@Image1 / @Video1` 字樣（Seq3 64），之後改版會換成 `<<<image_1>>>`（例 83c5d2ee → 55e368c1）。推測是 UI 有沒有成功轉成 token 的差別（**hypothesis**）。
- **17/17 Elements 全部被引用**，可解析引用 4,179/4,937 plc（84.6%）。用 Element 的 prompt 中位數引用 **6 個不同 Element**（p75 6、最多 10）；用 slot 的 prompt 中位數 5 個 slot（最多 14）。
- **建好就用**（`playbook_supplement.json` → `element_create_to_first_use_min`）：girl 0.9 分、taxi_noroof / girl_v2 3.6 分、taxi_final 4.5、cop2_v2_noglasses 5.0、cabin_back 11.4、driver 18.5、highway 22.7、taxi 23.8、suburb / cop2 26.4、cop1_v2 / driver_v2 60.2。**15/17 在約 1 小時內首用**；例外是兩個 `auto:character`（cop1 約 2 天、driver2 約 21 天）。
- **第一批 Element 和第一個完整骨架同一分鐘出現**：girl/driver/taxi/highway 在 08-20 22:58–23:20 建立，23:21 被第一個 ≥10 段骨架的 prompt 使用。
- **版本化**：
  - 第 1 版（08-20/21）：girl、driver、taxi、highway、cabin_front/back → 服務 Seq2 和 root 測試。
  - 第 2 版（09-03/04）為 Seq3 重建：`girl_v2`、`driver_v2`、`cop1_v2`、`suburb`、`taxi_noroof` → `taxi_noroof_v2` → `taxi_final`、`cop2_v2_noglasses`。命名尾碼直接寫出差異（`_v2`、`_final`、`_noroof`、`_noglasses`）。
  - Export 的描述是俄文「КАНОН（定稿）」說明（例：taxi_final＝無頂、固定車號的版本）。第 1 版 Elements 描述是空的（desc_len 0），第 2 版都有 140–307 字描述 → **第 2 版開始把 Element 當「定稿卡」寫說明**。
  - **升版後舊版還用了多少**：girl→girl_v2 之後舊版只再用 9 次（都在 Seq2 收尾）；driver 12；taxi 12；cop2→cop2_v2_noglasses 0；taxi_noroof→v2 0；taxi_noroof_v2→taxi_final 1。例外 cop1→cop1_v2：cop1 是同一天 16:13 才首用、16:36 建 v2，之後 cop1 仍用了 56 次 → 升版**不是瞬間切換**，有一段新舊並行測試。
  - 升版就是一種 revision：直接換 token，並在文字加一句版本鎖（例 7d1fa77c → e0cd3c84，taxi_noroof_v2 → taxi_final，加「严格保持此版车身造型…不使用其他出租车版本」）。這種明寫版本鎖的句子只有 1 段（`version_lock_phrase`），多數升版只換 token。
- **哪些序列不用 Element**：Seq4、Seq5 **0 段 UUID**，全靠 image/video slot。Seq1 少量、Seq2/Seq3 大量。可能原因（**hypothesis，未證實**）：
  1. Seq4 角色（忍者、氣球）多、造型由 AD turnaround 圖定稿後直接當 `<<<image_N>>>` 上傳，每個 slot 再附長描述（例 9ae9df5c 有 10 個 image slot）。
  2. Seq4/5 大量依賴 blocking/previs video（`<<<video_1>>>` 控制構圖），身分則靠「100% matches the reference」+ 外觀摘要。
  3. 16 個未解析 UUID 全部首見於 08-20~28 的 Seq1/Seq2/root，對應 AD folder 都存在 → 推測早期 Elements 被刪除或改成一般上傳圖。
- **Element 設計圖長什麼樣**（S1，4,008 plc / 193 段，soul_v2 3,573）：白底 76、on its own 60、turnaround 59；典型是「三格 turnaround：正面全身 / 背面全身 / 胸像特寫，共用視平線與地平線」，以 LAYOUT / THE CHARACTER 分段，衣物逐件描述。修圖用短的俄文 edit 指令（35 段，<400 字，seedream 289 plc）。

### 2.2 規則
1. **最小 Element 組先行**：主角、主載具/主道具、主場景先做成 Element（每個一張白底 turnaround 或定稿圖），不要等全部角色設計完。
2. **建好 1 小時內拿去跑 video**（動態壓測），用壓測結果決定設計要不要改。
3. **Element 負責「身分」，文字負責「這一鏡的狀態」**：token 後面只寫 1–2 句外觀摘要（辨識特徵）＋本鏡狀態（姿勢、手上拿什麼、受光），不要把設計整段重寫進 prompt。
4. **造型有重大改變就建新版**（`_v2`、`_final`、`_{差異}`），不要在 prompt 裡用文字硬改舊 Element。新版要寫 Element 描述（定稿說明）。
5. **升版流程**：新版建立 → 同一鏡新舊並行跑 1 批比較 → 確認後在該序列全面換 token → 舊版只留給已完成的序列收尾。必要時加一句版本鎖。
6. **不適合用 Element 的情況**：一次性道具/群眾、只出現在一個鏡頭的角色、需要 blocking 影片同時控制構圖時 → 用 `<<<image_N>>>` slot + 外觀摘要 + 「100% matches the reference」。
7. **避免手打 @handle**：在 UI 用 Element 選擇器插入，送出前確認文字裡是 token，不是殘留的 `@Image1` 字樣。

### 2.3 Element 使用 checklist
```
[ ] 這個角色/道具/場景會出現在 ≥3 個鏡頭？→ 建 Element；否則用 image slot
[ ] 設計圖：白底、單一主體、turnaround（正/背/胸像）、共用視平線
[ ] Element 名稱帶版本與差異尾碼（name_v2 / name_final / name_noX）
[ ] Element 描述寫「定稿說明」：辨識特徵 3–5 條、不可變的部分
[ ] 建好 ≤1 小時內跑一次動態壓測
[ ] prompt 中 token 後 1–2 句摘要 + 本鏡狀態；不重寫整份設計
[ ] 一個 prompt 的 Element ≲6 個（中位數 6、最多 10）
[ ] 升版：新舊並行 1 批 → 全面換 token → 加版本鎖（必要時）
[ ] 送出前確認沒有殘留 @Image/@Video 字樣
```

---

## 3. 參照（reference）方法論

### 3.1 證據
- **最常見的參照語是「100% match」**：「100%匹配参考 / 100% matches the reference」573 段，是全量最常出現的參照語。
- **role + 權限宣告**：`<<<ref>>> — ROLE:` 96 段；scope 子句（appearance only / 只取…不取…）245 段；sole source of truth / 唯一来源 93 段。
- **強度百分比**：「只作约40%参考」這類 115 段（Seq3 107；例 50922fcb、8af94255、ed5cb2a3），首見 08-31、末見 09-16，是**後期才發展出來的寫法**。
- **previs / 低模預演 / blockout 當動作骨架**：295 段（3,176 plc；Seq3 117、Seq4 112、Seq2 46；例 a469fc7b、f45ac2d8、919134c2）。
- 實際句型（抽讀 snapshot，次數 = 出現在幾段 unique）：
  - 「IGNORE its low-poly placeholder look」17；「The layout is STATIC — IGNORE its low-poly placeholder look; it controls layout only, never style」7（例 9ae9df5c）。
  - 「take ONLY her design from it — never the reference video's camera, framing, lighting or action」5（例 7558265a）。
  - 「NEW blocking layout, controls CAMERA and RHYTHM only」21（例 2437ce0d）。
  - 「无材质3D预演视频：镜头路径、构图与节奏的唯一真理来源，逐帧跟随；所有低模几何替换为下述世界」15（例 c27bda80）。
  - 「…只作约40%的参考：五个分段的机位、构图与剪切点一比一对应、时长按本时间轴拉伸；方向覆盖：…」6+6+4（含「方向覆盖」「环境替换」子句）。
  - 「只取这个姿态，不取它的构图、镜子与色调」7；「绘画与调子的唯一来源…只取画风，不取内容」6；「电影光的唯一来源——光向、色温、空气透视都由它定」6–9。
  - 「Replaces the GREEN blockout figure in <<<video_1>>>」類（以色塊對應角色）多段（例 9ae9df5c、29967cf0）。
- **宣告區塊的位置與排序**：canonical 骨架中 `ACTIVE REFERENCES` 緊跟 `SCENE CONTEXT`，在所有鏡頭描述之前；有的寫成 `ACTIVE REFERENCES (in this exact order)` 並編號 1–5，連空 slot 也寫「— (no sixth reference)」（例 1eded460）。多鏡 prompt 用 `GLOBAL ACTIVE REFERENCES`（例 2437ce0d），各 SHOT 只寫差異。
- 常見排序（抽讀歸納，**inferred**）：① 控制構圖/節奏的 video（previs/blocking）→ ② 主角 → ③ 其他角色 → ④ 載具/道具 → ⑤ 場景/光/畫風錨點 → ⑥ 比例或特殊用途參照（例 9ae9df5c 的 SCALE REFERENCE）。Seq3 中文模板則是載具 → 角色 → 環境（b26137d7）。
- **ACTIVE REFERENCES 區塊長度**：中位數 2,263 字元（p75 3,383，n=389）。在截斷的 104 段中，`ACTIVE REFERENCES` + `GLOBAL ACTIVE REFERENCES` 佔字元 19.9%。
- **把片名風格翻成規則**：直接點名片廠/片名 68 段；有改版把片名刪掉、只留動作規則（4bfc2fca → 33da0f75）。

### 3.2 規則（精準寫法）
每一條 reference 都寫四件事：**ROLE（它是誰/什麼）→ SCOPE（只取什麼）→ EXCLUDE（不取什麼）→ STRENGTH（多強）**，必要時再加 **OVERRIDE（文字蓋過參照的地方）** 和 **MAPPING（previs 色塊 = 哪個角色）**。

強度分三級（作者實際使用的兩個極端 + 中間的 scope 寫法）：
| 強度 | 用語 | 用在 |
|---|---|---|
| 鎖定 | `100% matches the reference` / `100%匹配参考` / `the ONLY ground truth for…` / `唯一真理来源` | 角色身分、服裝、載具設計、定稿場景 |
| 部分（scope） | `take ONLY {X} — never its {Y}` / `只取{X}，不取{Y}` / `IGNORE its {Y}` | 只借姿勢、只借光、只借畫風、只借地理 |
| 弱（比例） | `只作约40%参考（{X}/{Y}）` / `use as ~40% reference for {X}` | previs 的機位/剪切點/軌跡；動作靈感 |

### 3.3 片語模板（直接填）
```
── 角色（鎖定） ──
<<<{ref}>>> — {ROLE 大寫}: {3–6 個辨識特徵}. 100% matches the reference for identity, design, wardrobe and proportions; take ONLY {her/his} design from it — never the reference's camera, framing, lighting or action. {本鏡狀態：手上拿什麼、在哪、受本場景的光}.
<<<{ref}>>> — {角色}：{辨識特徵}。100%匹配参考。

── 道具/載具（鎖定 + 融入場景） ──
<<<{ref}>>> — THE {PROP}. 100% matches the reference for design. {擺放位置}, built into the location plate and lit by the scene's own light — never a cut-out on white, never floating.

── 場景/光/畫風（唯一來源 + scope） ──
<<<{ref}>>> — THE LOCATION AND ITS LIGHT: {地理摘要}. The single ground truth for {architecture, materials, palette}. IGNORE its {framing / camera angle}.
<<<{ref}>>>：{光/画风}的唯一来源——{光向、色温、空气透视 | 纸纹、水彩晕染、线条}；只取{画风}，不取内容。

── previs / blocking video（動作骨架） ──
<<<video_1>>> — blocking layout video ONLY: controls {CAMERA path, framing, shot order, pacing, screen positions}. {COLOR} figure = {角色A}; {COLOR} figure = {角色B}. IGNORE its low-poly placeholder look; it controls layout only, never style. Blockout figures never appear in the final render.
<<<video_1>>>（{N}秒低模预演，含{K}次硬切）只作约40%的参考：{机位、构图与剪切点}一比一对应、时长按本时间轴拉伸；方向覆盖：{预演里X，生成中改为Y}；环境替换：{预演的A在生成中是B}；预演色块是占位——只取位置与节拍。

── 姿勢/局部參照 ──
<<<{ref}>>> — 只提供{角色}{起幅}的{姿态}参考：{姿態描述}——只取姿态，不取构图与色调。

── 比例參照 ──
<<<{ref}>>> — SCALE REFERENCE: defines the relative size of {A} vs {B} ONLY; nothing else from it.

── 宣告區塊外框 ──
ACTIVE REFERENCES (in this exact order)
1. <<<video_1>>> — {layout/previs}
2. <<<{hero}>>> — {主角}
3. … 
N. — (no further reference)
```

### 3.4 參照 checklist
```
[ ] 每個 reference 都有 ROLE / SCOPE / EXCLUDE / STRENGTH
[ ] 身分類一律 100% + 「只取設計、不取鏡頭/光/動作」
[ ] previs 寫清：控制什麼、色塊對應誰、IGNORE 低模外觀、方向/環境覆蓋
[ ] 光/畫風錨點只能有一個「唯一來源」
[ ] 排序：layout video → 主角 → 配角 → 道具 → 場景/光/畫風 → 比例
[ ] 編號與 slot 一致（換 slot 編號時全文同步；改版常見錯誤）
[ ] 宣告區塊 ≤ ~3,500 字元（中位 2,263、p75 3,383）
[ ] 不寫片名風格；改寫成可執行的動作/畫面規則
```

---

## 4. 各序列鐵律模板

### 4.1 證據（`seq_header_fingerprints_corpus_full_v2.json`、抽讀）
| 序列 | 主流標題序列（段數） | 代表例 |
|---|---|---|
| Seq4 Ninja | `ANIMATION RULE FIRST > SHOT n`（27）；`SHOT n > ORIENTATION > BRIDE SWORD LOCK (HARD LOCK) > ANGER LOCK (HARD LOCK) > FIRST FRAME > ACTION TIMING`（15）；`CAST LOCK (HARD LOCK) > SHOT n > LOCATION MAP > CAMERA > FIRST FRAME > ACTION TIMING`（9）；`SEGMENT n > BEAT n`（14） | 0fa921d6、2437ce0d、2362738b、9ae9df5c |
| Seq3 Cop | 中文 `两名警察的铁律区分 > 正午日光`（11）、`两人的辨识 > 正午日光`（10）、`铁律 > 机位 > 镜头一`（9）、`座椅铁律 > 挤压拉伸`（6）；英文 `BEAT n > LIGHTING (LOCKED …)`（14）、canonical 13 段（29 段全有） | b26137d7、ffc0b14a、1eded460 |
| Seq2 TaxiDriver | 中文 `全片单一光源 > 手绘逐帧动画质感`（11）、`第一帧 > 全片单一光源 > 空气可见 > 玻璃像玻璃 > 地面反光 > 镜头专属`（8）；英文 `STYLE > FIRST FRAME > BEAT n > CAMERA > PHYSICS AND ACTION > STYLE BUDGET`（7） | c27bda80、3b239abd、29967cf0 |
| Seq1 Aeroport | `FORMAT > REFERENCES > VOICES > S1 > S2 > S3`（18）；中文單鏡 `单镜头 > BEAT n > 女孩 > 柜台工作人员 > 每一帧只有一处最亮点 > 每一帧只有一处最深黑`（4）；RULE FIRST 長版（7558265a） | 929c2bb9、9a97e00b、7558265a |
| Seq5 Home | `FORMAT > REFERENCES > CAMERA > ACTION > AUDIO > LOCKS`（11） | abbe37ba |
| AD 動態壓測 | `CABIN LOCK (NEVER CHANGES) > INERTIA LOCK (LAW OF THE SHOT) > COUNT LOCK > SPEED LOCK > CAMERA LOCK > EMOTION LOCK`（4）；中文 `主光 > 层级 > 第一帧即定稿静帧 > 呼吸式手持`（4） | 3acb769b、600a0fd2 |
| AD 設計圖 | 196/352 段無標題；turnaround 的 `LAYOUT: / THE CHARACTER:` | Ninjas turnaround（78 plc 的那段） |
| regen | canonical 13 段 + `QUALITY` + `POSITIVE CONSTRAINTS`；canonical 中位 7 | f08f7eb8 |

- Lock 標題的共同點：**把「這個序列最容易崩的點」升級成獨立標題，放在最前面**——劍一定在手上（BRIDE SWORD LOCK）、怒氣表情（ANGER LOCK）、兩名警察特徵不可互換（两名警察的铁律区分）、全片單一光源（全片单一光源）、車廂內慣性方向（INERTIA LOCK）、把手只斷一次（COUNT LOCK）。
- `POSITIVE CONSTRAINTS/LOCKS` 區塊裡 36.5% 的句子含否定詞；中文「绝不」256 段；獨立 negative 段只有 10/828（例外：c27bda80 有「绝对禁止（负面锁定）」段）。→ lock 寫成「必須成立的事」為主，必要時直接寫 never / 绝不。
- 13 段骨架：≥10 段 250/1,245（20.1%），13 段全有 72；SEQ video ≥10 段 27.6–35.6%。是主流模板之一，不是唯一。

### 4.2 模板（完整版 + 精簡版）
> 標題保留原 prompt 的用字（英文大寫、中文簡體），方便直接貼進生成器。`{}` 是要填的欄位。

#### T-A｜RULE FIRST 多鏡動作版（Seq4 主流；也見於 Seq1 長版）
適用：多角色動作、需要嚴格的動畫語法與表演規則、2–3 鏡硬切。
```
{GENRE LINE}: STYLIZED 3D ANIMATED-FILM SEQUENCE, {tone}. Controlled {N}-shot sequence, each shot one continuous take, real-time speed, NO slow motion, animation ON TWOS, {aspect}.
ANIMATION RULE FIRST: {on twos / 12 principles / secondary action — governs every shot}. ACTING RULE: {表情永遠在線；情緒變化要有畫面上的原因}. COMPOSITION LAW: {off-center thirds, one attention magnet}. VOICE RULE: {exactly N lines, language, who}. TEXT RULE: NO text, letters, subtitles or UI. CAMERA RULE: {documentary-alive; camera moves only with a dramatic job}. CUT STRUCTURE — {K} hard cuts, {N} shots ({T}s): SHOT 1 {…}; CUT 1; SHOT 2 {…}.
GLOBAL ACTIVE REFERENCES
<<<video_1>>> — {blocking layout, controls CAMERA and RHYTHM only; color = character mapping}
<<<{hero}>>> — {ROLE}: {特徵}. 100% matches the reference.
… 
SHOT 1 — {TITLE} (~{t}s, per <<<video_1>>>'s {first} read)
CAMERA: {…}   ORIENTATION: {前後左右定義}
{X} LOCK (HARD LOCK): {最易崩的點，每一幀都要成立}
FIRST FRAME: {首幀定稿：誰在哪、朝哪}
ACTION TIMING: 1) {…} 2) {…} 3) {…}
MICRO-ACTING: {每個角色的細表演}
PHYSICS: {重量、落地、回彈}   OPTICS: {°/mm}; lens locked.   AUDIO: {SFX; no music}
HARD CUT
SHOT 2 — …
POSITIVE CONSTRAINTS: {全片必須成立的 3–6 條}; no text / watermark.
```
精簡版：
```
{GENRE LINE}. ANIMATION RULE FIRST: {1 句}. CUT STRUCTURE: {N} shots / {T}s.
GLOBAL ACTIVE REFERENCES: <<<video_1>>> layout (camera+rhythm only); <<<hero>>> 100% match; …
SHOT n — CAMERA | {X} LOCK (HARD LOCK) | FIRST FRAME | ACTION TIMING | AUDIO → HARD CUT
POSITIVE CONSTRAINTS: {3 條}.
```

#### T-B｜HARD LOCK 疊加版（Seq4 34-50、AD 壓測）
適用：道具/表情/數量/方向必須跨幀一致；容易「劍不見」「把手斷兩次」「人往錯的方向甩」。
```
FORMAT / GENRE: {…} ONE continuous take, {T}s, real-time, {aspect}.
REFERENCE MAP: <<<{ref}>>> — {ROLE} and the ONLY ground truth for {…}. …
STYLE: {…}
HARD LOCKS
{SPACE} LOCK (NEVER CHANGES): {角色只存在於哪個空間}
{PHYSICS} LOCK (LAW OF THE SHOT): {慣性/方向規則：A → 一定 B}
COUNT LOCK: EXACTLY {n} {物件}; each {事件} happens EXACTLY ONCE; after it, {狀態} never reverts.
SPEED LOCK: {速度永遠…；never brakes}
CAMERA LOCK: one camera, {mount}, never cuts, never pans, never re-frames.
EMOTION LOCK: {角色的情緒/注意力只放在…；never performs at the lens}
{PROP} LOCK (HARD LOCK): {道具每一幀都在手上}
FIRST FRAME: {…}
BEAT 1 — {…} ({t0–t1}s, ~{%} of the take): {…}
BEAT 2 — …
CAMERA + OPTICS: {FOV°; mount}   PHYSICS & RELATIVE MOTION: {…}   12 PRINCIPLES (applied): {…}
LIGHTING: One key light only: {…}   COLOR: {…}   AUDIO: {…}
POSITIVE LOCKS: {單鏡、無剪、全程成立的事}.
```
精簡版：`FORMAT | REFERENCE MAP | HARD LOCKS（3–6 條 *_LOCK）| FIRST FRAME | BEAT 1–3 | CAMERA | LIGHTING | POSITIVE LOCKS`

#### T-C｜中文铁律單鏡版（Seq3 主流，「铁律 / 正午日光」）
適用：單鏡 3–5 秒、兩個容易混淆的角色、需要固定機位與日光；長度短（Seq3 中位 3,170）。
```
场景背景
{N}秒单镜头：{一句话讲完镜头里发生什么}。零台词。{画幅}，{机位}，无剪切。
镜头与光位
{机位位置、荷兰角、主体占画面比例、前景/背景}。光：{正午的明亮日光——太阳高悬于画框之外，投影短小}。
参考
<<<{ref}>>> — {载具}：{特征}；{以文字为准的部分}。100%匹配参考。
<<<{ref}>>> — {角色1}：{3–4 个辨识特征}。100%匹配参考。
<<<{ref}>>> — {角色2}：{…}。100%匹配参考。
{两名角色}的铁律区分：{角色1}＝{特征A＋B}；{角色2}＝{特征C＋D}——绝不混淆、绝不互换特征。
动作时间轴
0.0至{t1}秒：{…}
{t1}至{t2}秒：{…}
…
动画机制（全片基准）
{节奏规则；一拍二：每张原画保持两帧，输出24帧}。
物理
{接触、落地次数、悬挂、车轮与路面同步}。
光
正午日光：{高位白亮、投影短小；唯一的彩色光源是…；太阳本体不入画}。
风格
{柔和风格化3D动画电影质感——体积优先；手绘水彩只作表层}。绝不是平面2D、绝不是贴纸感、不是实拍。
音频（仅SFX）
{按时间顺序的音效}。无对白、无配乐、无字幕。
锁定
{一句话的空间/机位铁律}。{顺序}铁律：{A 先、B 后，各只发生一次}。{X}铁律：{…}。构图与形体保持三维进深——绝不退化成平面图形。不添加任何文字或水印。
```
精簡版（`铁律 > 机位 > 镜头一`，例 ffc0b14a，約 2.6–3.1k 字）：
```
铁律：{全片最高的 2–4 条，绝不…}
机位：{固定/跟拍，焦段，画幅}
镜头一（0–{t}秒）：{动作}；参考：<<<…>>> 100%匹配参考。
锁定：{顺序、次数、不可出现的东西}；不添加任何文字或水印。
```

#### T-D｜单一光源先行版（Seq2 中文）
適用：車內/封閉空間、光線一致性是最大風險（Seq2 燈光模組 113/143；「单一光源」70 段）。
```
场景背景：{秒数}{镜头类型}：{机位与主体}。{光从哪边来}。
镜头与光位（最重要）：{行进方向=画面哪侧}；太阳本体绝不出现——只有它的光：{方向、投影方向、冷暖}；{视场°，无鱼眼}；人物完全无视摄影机——绝无对视。
有效参考：<<<video_1>>> — 无材质3D预演视频：{镜头路径、构图与节奏}的唯一真理来源，逐帧跟随；所有低模几何替换为下述世界。 <<<{ref}>>> — {…}。100%匹配参考。…
动作时间轴：0.0至{t}秒：…
物理：{车厢密闭无风→头发不飘；手的接触点固定}
布光（全片统一）：全片单一光源：{…}；光位与色温全片恒定，绝不出现其他光源。
风格：手绘逐帧动画质感：{纸纹、水彩晕染、细墨线}。不是3D渲染、不是实拍。
音频（仅SFX）：{…}。无对白、无音乐、无字幕。
绝对禁止（负面锁定）：绝不允许{…}。（每条一行，最多 6 条）
锁定：{正向重述：每一帧都…}
```
另一種開頭（`第一帧 > 全片单一光源 > 空气可见 > 玻璃像玻璃 > 地面反光 > 镜头专属`）：把「材質真實感」拆成獨立小標題，每條 1–2 句。

#### T-E｜FORMAT / REFERENCES / VOICES 多段對白版（Seq1 主流）
適用：有台詞的多段（S1–S4）同場景鏡頭，需要固定聲音設定。
```
FORMAT: Painted animated MULTISHOT, {N} segments, {N-1} HARD CUTS, {T}s total (S1 {t}s / S2 {t}s / …), real-time, {aspect}. {一句場景}.
REFERENCES: <<<{hero}>>> — the {ROLE}, 100% identity and wardrobe: {特徵}. <<<…>>> — …
VOICES: {ROLE} VOICE: {年齡、音色、語速、語言}. {ROLE2} VOICE: {…; phone-filtered 等}.
S1 — {SHOT TYPE}, {TITLE} (0–{t}s): {機位距離高度、FOV°、首幀、動作、台詞 "…"}.
S2 — … 
PHYSICS: {…}   LIGHTING: {…; faces readable in every segment}   STYLE: {one unified treatment …}
LOCKS: exactly {N} segments, {N-1} hard cuts, order fixed. Dialogue exactly the {k} lines above, nothing else spoken; {誰只出現在哪}.
```
中文單鏡變體（`单镜头 > BEAT n > {角色} > {角色} > 每一帧只有一处最亮点 > 每一帧只有一处最深黑 > 严格遵循动画十二原则`）：把「構圖明暗規則」寫成獨立標題。

#### T-F｜精簡 FORMAT…LOCKS 版（Seq5 主流，約 1.3–2k 字）
適用：短鏡、單一台詞、表演反應順序固定；改版最小（Seq5 中位只動 3 句）。
```
FORMAT: {畫風} shot, ONE take, no cuts, {T}s, real-time, {aspect}. {鏡頭類型}. {這一拍的戲劇功能}.
REFERENCES: <<<{ref}>>> — {角色}（{前景/清晰度}）: {特徵}. …
CAMERA: {locked OTS / …}; {構圖}. No cuts, no zoom.
ACTION: {動作}；says in {language}, lip-synced: "{台詞}". Reaction in strict order: {A → B → C}.
AUDIO: {the one spoken line…; ambience}. STRICTLY NO MUSIC; no other dialogue.
LOCKS: {台詞數}; reaction order fixed ({…}); {不可動的身體部位/物件}; characters exactly per their references.
```

#### T-G｜Canonical 13 段完整版（regen / 跨序列通用）
適用：regen、需要最完整控制、或沒有序列專屬模板時。regen 階段 canonical 中位 7、長度中位 6,762。
```
SCENE CONTEXT: {shot_id}；{劇情目的}；{單鏡/多鏡；秒數；畫幅}；{時間、天氣}
ACTIVE REFERENCES: {§3 片語}
LOCATION MAP: {空間配置：背景/中景/前景、左右}
FIRST FRAME AND SPATIAL BLOCKING: {首幀已構圖完成；地平線 y≈%；各元素位置}
FORMAT MODE: {One continuous shot, no cuts, exactly {T}s | SHOT n + HARD CUT}
OPTICS: {FOV° / mm；deep focus；lens locked}
CAMERA: {機位、高度、距離；locked-off / handheld / tracking；不做的動作}
ACTION TIMING: 0–{t}s: {…} / {t}–{t}s: {…}
PHYSICS: {速度、軌跡、接觸、重量}
LIGHTING: {單一光源方向、冷暖}
AUDIO: {diegetic only / SFX；no music}
STYLE: {畫材與動畫語法}
QUALITY: {sharp stable picture; no ghosting, no flicker, no warping}
POSITIVE CONSTRAINTS: {必須成立的數量、位置、次數；no text / watermark}
```
精簡版：`SCENE CONTEXT | ACTIVE REFERENCES | FIRST FRAME | FORMAT MODE | CAMERA+OPTICS | ACTION TIMING | LIGHTING | STYLE | POSITIVE CONSTRAINTS`

#### T-H｜Element 設計圖（AD image，soul_v2 為主）
```
A character turnaround sheet of a single {角色}, laid out as three separate views side by side on one horizontal canvas.
LAYOUT: Left third — full figure, front, {站姿}. Center third — same figure from directly behind, identical stance. Right third — large close-up bust, {角度}. All three views share one eye level and one invisible ground line.
THE CHARACTER: {體型}. {逐件服裝：Top — … / Forearms — … / Waist — …}. {不可誤讀成什麼}.
{白底、無陰影場景、單一主體、無文字}
```
修圖 edit（S1b，<400 字）：「以 <<<image_1>>> 為基礎，{具體修改}，參考 <<<image_2>>> 的 {X}，保持原畫風。」

### 4.3 選模板的判斷
| 情況 | 模板 |
|---|---|
| 多角色動作、2–3 鏡硬切 | T-A（+ T-B 的 HARD LOCK） |
| 道具/數量/方向/表情跨幀一致是最大風險 | T-B |
| 單鏡 3–5 秒、兩個易混角色、日光固定 | T-C |
| 封閉空間、光的一致性最重要 | T-D |
| 有台詞的多段同場景 | T-E |
| 短鏡、單句台詞、反應順序 | T-F |
| regen / 沒有專屬模板 / 需要最完整控制 | T-G |
| 建 Element 前的設計圖 | T-H |
| 動態壓測（新 Element、新物理） | T-B（壓測版：一個 take 只驗 1–2 個風險） |

---

## 5. 改版思考方法論

### 5.1 證據
- 1,190 個非首版文字：**484 改版（40.7%）/ 706 新草稿（59.3%）**（同 folder 最相似前版 Jaccard ≥0.5 才算改版，中位 0.747）。
- 改版大小：動到的句子中位 **11**（p25 5、p75 24）；≤4 句只佔 22.7%；字元變動中位 31.6%；長度中位 **+121**（318 變長 vs 88 變短）；間隔中位 **15.0 分**。
- 各 Seq：Seq4 20 句 / +216 / 18.0 分；Seq2 13 句 / +320 / 16.1 分；Seq3 6 句 / +30 / 18.4 分；Seq1 11 句 / +98 / 13.3 分；AD 5 句 / +52 / 7.2 分；**Seq5 3 句 / 0 / 12.1 分（71% ≤4 句，唯一接近小補丁）**。
- 改什麼（含該類的改版比例）：action/blocking 85%、negation/lock 84%、references 79%、camera 77%、lighting 77%、timing 64%、style 42%、physics 41%、audio 35%。Seq4 lock 94%；Seq5 references 86% 但 blocking 只 33%。
- 抽讀典型改法：
  - 加一句新的「绝不…」鐵律（8a6f6ddc → e07105f2，加「构图与形体必须保持三维进深」）。
  - 換 Element 版本（7d1fa77c → e0cd3c84）。
  - 改 ACTION 時長（181e19e0 → 618a188b，0–5s → 0–20s）。
  - 交換 video slot 編號（11cc434f → 83f53916）。
  - 刪掉片名風格（4bfc2fca → 33da0f75）。
  - `@Image1` 換成 token（83c5d2ee → 55e368c1）。
- 70/484 個改版對至少一邊是截斷文字 → 改版大小可能被**低估**。

### 5.2 思考方式
1. **先判斷失敗是「抽樣」還是「指令」**：4 張壞法分散 → 再送；≥2/4 壞在同一點 → 改 prompt（§1.2）。
2. **再判斷是「補丁」還是「重寫」**：
   - 補丁（patch）：鏡頭目的、機位、blocking 都對，只是某個點會崩 → 加/強化 lock、調時長、改參照 scope/強度、換 Element 版本。
   - 重寫（redraft）：鏡頭目的或機位要換、previs 換了、或 2 輪補丁還在壞同一點 → 用模板重新起稿（作者 59% 是這樣）。
3. **補丁的優先順序**（照作者最常改的類別）：① blocking/動作順序 → ② lock（把會崩的點升級成標題、加 never/绝不）→ ③ 參照（scope、強度、slot 編號、Element 版本）→ ④ 鏡頭/光 → ⑤ 時長。
4. **補丁多半會讓 prompt 變長**（+121 字元中位）：每次改版都要重新檢查 16k 預算（§7）；變長時優先刪形容詞與片名，不刪 lock 和時間結構。
5. **一輪只改一個假設**（**建議**，作者改版中位動 11 句，不是嚴格單變數；但對新專案，一次改 1–2 個面向比較好判斷因果）。
6. **節奏**：約 15 分鐘一輪（看完 4–12 張 → 改 → 送）。AD 設計圖最快（7.2 分），長的序列鏡頭最慢（18 分）。

### 5.3 決策 checklist
```
[ ] 這批的失敗是 same-point（≥2/4）還是 scattered？
    scattered → 同文字再送 1 批（最多 3 批）
    same-point → 往下
[ ] 鏡頭目的 / 機位 / previs 是否要換？ 是 → REDRAFT（選模板重寫）
[ ] 同一點已補丁 ≥2 輪仍失敗？ 是 → REDRAFT
[ ] 失敗類型：
    blocking/順序錯 → 改 ACTION TIMING / BEAT，寫明先後與次數
    會消失/變形/互換 → 新增 {X} LOCK (HARD LOCK) / 铁律，放到最前
    參照被整段照抄 → 加 scope（只取X不取Y）或降到 ≈40%
    身分漂移 → 100% match + 換/升 Element 版本
    光/風格漂移 → 指定唯一來源；单一光源
    尾端規則沒生效 → 檢查是否超過 16k（拆鏡）
[ ] 改完長度仍 ≤ ~12,000 字元？
[ ] 版本號 +1，寫 revision log
```

### 5.4 Revision log 格式
```
REVISION LOG — {shot_id}
| ver | parent | type (patch/redraft/element-promote) | changed sections | why (failure seen in x/4) | len (Δ) | takes | result |
|-----|--------|------|------|------|------|------|------|
| v01 | —   | new draft | all | — | 6,120 | 4×2 | 1/8 usable; sword missing in 5/8 |
| v02 | v01 | patch | +BRIDE SWORD LOCK; ACTION TIMING 2) | prop disappears (same-point) | 6,390 (+270) | 4 | 3/4 sword ok |
| v03 | v02 | element-promote | refs: hero → hero_v2 | wardrobe drift | 6,402 | 4 | … |
```

---

## 6. 三階段重疊進行的方法論

### 6.1 證據
- 階段中位日期：S3 動態壓測 **08-21** → S1 Element 設計圖 **08-27** → S4 正式鏡頭 **09-01** → S5 regen **09-16**。順序和直覺相反：**壓測比設計圖定稿更早開始**。
- 每週 placements（`playbook_supplement.json`）：

  | 週 | S1 設計圖 | S3 壓測 | S4 鏡頭 video | S4i keyframe | S5 regen |
  |---|---|---|---|---|---|
  | W34（08-17~23） | 1,209 | 1,326 | 1,936 | 27 | 0 |
  | W35（08-24~30） | 2,209 | 29 | 918 | 147 | 0 |
  | W36（08-31~09-06） | 264 | 172 | 4,003 | 96 | 85 |
  | W37（09-07~13） | 0 | 0 | 0 | 0 | 0 |
  | W38（09-14~20） | 189 | 13 | 736 | 0 | 359 |
  | W39（09-21~27） | 137 | 0 | 25 | 0 | 0 |
- 23 個有生成的日子裡，**13 天同時有 ≥3 個階段各 ≥10 plc**。
- 回饋迴路的證據：
  - Element v1 建立後 1–24 分鐘就進入 video（girl 0.9、driver 18.5、highway 22.7、taxi 23.8 分）。
  - 正式鏡頭進行中（Seq3，09-03/04）重建第 2 版 Elements，建好 3.6–60 分鐘內進入 Seq3 prompt。
  - AD 設計圖一直做到 09-22（W39 仍有 137 plc 設計圖），也就是**正式鏡頭的需求反過來驅動新設計**。
  - keyframe image（S4i，seedream 239 plc）在 08-22~09-02 做首幀定稿，和鏡頭 video 並行。
  - regen 從 09-04 就開始（W36 85 plc），不是等全部鏡頭做完。
- W37 整週沒有生成（原因不明，可能是審片或其他工作；**未證實**）。

### 6.2 方法
把製作看成**四條並行的軌道**，而不是四個依序完成的階段：

| 軌道 | 產出 | 何時開始 | 何時結束 |
|---|---|---|---|
| A. 動態壓測（motion stress test） | 證明「這個物理/表演/Element 在 video 裡站得住」 | 第 1 天，和第一批 Element 同時 | 新 Element 版本或新物理出現時都要再測 |
| B. Element / 設計 | 定稿卡（turnaround）＋ Element | 第 1 天先做最小組（主角、主道具、主場景） | 直到最後一個鏡頭需要的配角/道具 |
| C. 正式鏡頭 + keyframe | 每鏡 prompt、首幀定稿圖、take | 最小 Element 組通過壓測後（作者約第 2 天） | 序列完成 |
| D. regen / 修正 | 針對已選鏡頭的修正版 | 第一個序列有可用 take 後就開始 | 交片前 |

回饋迴路：
1. **A → B**：壓測暴露設計問題（例如造型在動作中讀不清、道具結構不合理）→ 改設計 → 建新版 Element。
2. **C → B**：某序列需要新造型（無頂車、無墨鏡角色）→ 為該序列建 `_v2/_final` Element，**不回改已完成序列**。
3. **C → A**：正式鏡頭反覆壞在同一種物理 → 拉出來做單獨壓測（一個 take 只驗 1–2 個風險，用 T-B）。
4. **D → C**：regen 學到的 lock 句，回寫到同序列後續鏡頭的模板。

### 6.3 何時升版 Element（promotion gate）
```
[ ] 新設計圖已定稿（turnaround，至少 1 批 4 張中有 1 張可當定稿卡）
[ ] 新版 Element 建好，描述寫了定稿說明
[ ] 動態壓測：新版在 1 個代表動作 take 中身分穩定（≥2/4 可辨識）
[ ] 同一鏡新舊並行 1 批比較，新版勝出
[ ] 只在「目前與之後」的序列換 token；已完成序列不回改
[ ] 必要時在 prompt 加版本鎖：「严格保持此版造型…不使用其他版本」
```

### 6.4 規劃範本（每日）
```
DAY PLAN — {date}
A 壓測：{要驗的 1–2 個風險} → {Element / 物理}；batches: {n×4}
B 設計：{新 Element / 升版候選}；turnaround batches: {n×4}
C 鏡頭：{shot list}；每鏡 {4–8} takes；keyframe: {要先定首幀的鏡頭}
D regen：{已選鏡頭 + 要修的點}；每鏡 ≤4 takes
回饋：{昨天 A/C 發現什麼 → 今天 B/C 怎麼改}
```

---

## 7. 16,384 字元上限

### 7.1 證據
- 1,140 plc / 1,138 sources / **104 段 unique** 剛好 16,384 字元；50 筆重抓全部 `same` → 伺服器端上限。
- 截斷 placements：Seq4 417、Seq2 334、Seq1 244、Seq3 105、AD 40。SEQ video ≥12k 的比例：Seq4 39.6%、Seq2 27.3%、Seq3 23.1%、Seq1 20.0%、Seq5 5.2%。
- 截斷文字的字元組成：preamble 13.5%、`SHOT n` 13.0%、`ACTIVE REFERENCES` 10.2% + `GLOBAL ACTIVE REFERENCES` 9.7%、`HARD CUT` 6.1%。
- 最後看得到的段落：`SHOT n` 14、`HARD CUT` 13、`POSITIVE LOCKS/CONSTRAINTS` 合計 23、`AUDIO` 5 → **尾端的 AUDIO / STYLE / CONSTRAINTS 可能整段遺失**。
- 鏡數：截斷文字的鏡數中位 2（p75 3），**≥3 鏡佔 46.2%**；完整 video 文字 ≥3 鏡只佔 20.4%（`playbook_supplement.json`；鏡數以行首 SHOT/S/SEGMENT/镜头 編號粗估）。
- ≥12k 的 prompt：shot/action/timing 30.6%、references/identity 22.9% → 長度主要來自時間結構和參照宣告，不是形容詞。

### 7.2 預算規則
| 區塊 | 建議上限（字元） | 依據 |
|---|---|---|
| 整份 prompt | **≤12,000**（留 ~4k 安全邊際；絕對上限 16,384） | 12k 以上截斷集中 |
| ACTIVE REFERENCES 區塊 | ≤3,500 | 中位 2,263、p75 3,383 |
| 每鏡（SHOT n 全部欄位） | ≤2,500 | — （建議） |
| 鏡數 | 每 prompt ≤2–3 鏡；需要更多就拆成多個 generation | 截斷文 ≥3 鏡 46.2% |
| Lock | 最關鍵的 1–3 條放**最前面**（RULE FIRST / HARD LOCK），尾端 POSITIVE CONSTRAINTS 只做重述 | 尾端最先被截 |

拆鏡做法：多鏡 prompt → 每 1–2 鏡一個 generation，共用同一份 `GLOBAL ACTIVE REFERENCES` 精簡版與同一組 lock；剪接時再接。

---

## 8. 限制（PARTIAL 的原因）與可能變動的結論

1. **1,138 段截斷全文（BLOCKED）**：尾端 lock / STYLE 區塊的比例只能給上下界（POSITIVE CONSTRAINTS 22.1%–31.5%；canonical ≥10 段 27.6%–35.6%；獨立 negative 段 1.0%–13%）。拿到完整 export 後，§4 的「lock 區塊佔比」和「negative 段很少」可能改變；改版大小（§5）可能被低估（70/484 對涉及截斷）。
2. **16 個未解析 UUID**：只能從 token 後描述推測角色。§2「Seq4/5 不用 Element」與「早期 Element 被刪」是 hypothesis。
3. **成片選片 NOT_RUN**：沒有「哪個 take 進成片」的資料，favourite/liked 全 0。本文的規則是**作者行為模式**，不是經驗證的成效。例如「Seq3 單張多」可能是 prompt 精準，也可能只是預算。
4. **單一作者帳號**（Export Author 只有一個）：無法分辨中/英模板是否不同人寫，也不知道是否有外部溝通影響改版。
5. **鏡數、區塊長度、改動類別是 regex 粗估**：數字方向可靠，精確值可能 ±數個百分點。
6. 補充分析的 timeline 轉移（§1.1）用「3 秒內同文字＝同一批」；同秒群（max 4）與 3 秒批（有 >4 的批）口徑不同，兩者都列出。
7. 這些規則來自一個「風格化 3D + 水彩、Seedance 2.5 為主」的專案；換模型或寫實風格時，數字（張數、長度）要重新校準。

---

## 9. 檔案
- 本檔：`PROMPT_METHODOLOGY_PLAYBOOK_v1.md`
- Skill 草稿：`skill_draft/SKILL_BODY_v1.md`、`skill_draft/SKILL_META_v1.json`
- 補充分析：`scripts_playbook_v1/18_playbook_supplement.py` → `stats_playbook_v1/playbook_supplement.json`、`run_18.log`
- 上游：`H05_PROMPT_METHODOLOGY_full_v2.md`、`stats_v2/`、`scripts_v2/`（皆未修改）
- `snapshot/` 含 prompt 原文：**不打包、不上傳**。
