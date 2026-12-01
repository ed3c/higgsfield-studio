---
name: higgsfield-prompt-methodology
description: |
  為 Higgsfield（Seedance、Soul、Seedream 等）寫、分批重送、改 prompt：Elements、精準參照宣告、
  各序列鐵律模板、16k 長度預算、一次 4 張重抽、改版 vs 重寫、以及設計／測試／正式鏡頭／regen 重疊進行。
  Use when: writing or revising a Higgsfield prompt, Elements, reference declarations,
  sequence locks, Seedance 2.5, batch-of-4, 16k truncation, prompt methodology.
  NOT for: spending Higgsfield credits, fetching private prompt corpora, or publishing media.
---

# Higgsfield Prompt 方法論（video / image）

這份 skill 教你為 Higgsfield（Seedance、Soul、Seedream 等模型）寫、送、改 prompt。方法是從一個完整動畫短片專案的上萬次生成反推出來的：怎麼分批重抽、怎麼用 Elements、怎麼精準宣告參照、每個序列怎麼寫鐵律模板、怎麼改版，以及怎麼讓各階段並行。

> 生成會花 credits。**送出任何生成之前都要先取得使用者同意**（說明模型、張數、預估 credits）。這份 skill 只負責寫 prompt 和規劃批次；寫好 prompt、做 lint 都不花錢。

---

## 1. 什麼時候用

- 使用者要你寫、改、審 Higgsfield 的 video 或 image prompt。
- 要規劃一個多鏡頭/多序列的生成計畫（設計圖 → 動態測試 → 正式鏡頭 → regen）。
- 要建立或升版 Elements（角色、道具、場景）。
- 生成結果不穩（身分漂移、道具消失、動作順序錯、光線亂、尾端規則沒生效），要決定是重抽、補丁還是重寫。
- 不適合：單張隨手圖、純文字問答、與 Higgsfield 無關的模型（可借用 §5 參照寫法，但張數與長度數字要重新校準）。

---

## 2. 工作流程（照順序做）

1. **定位階段**（§8）：這個 prompt 屬於哪條軌道？
   - `DESIGN`：Element 定稿圖、turnaround
   - `MOTION TEST`：動態壓測
   - `SHOT`：正式鏡頭 video，或首幀 keyframe image
   - `REGEN`：已選鏡頭的修正版
2. **選模板**（§6.10 的對照表）：依鏡頭型態挑 T-A…T-H。沒把握就用 T-G（13 段通用骨架）。
3. **宣告參照**（§5）：列出 ACTIVE REFERENCES，每條都寫 ROLE / SCOPE / EXCLUDE / STRENGTH，並照規定順序排好。
4. **掛 Elements**（§4）：反覆出現的角色、道具、場景用 Element token。token 後面只寫 1–2 句辨識特徵，加上本鏡狀態。
5. **寫鎖**（§6）：找出這個鏡頭「最容易崩的 1–3 件事」，寫成放在最前面的 `HARD LOCK` / `RULE FIRST` / `铁律` 標題。結尾的 `POSITIVE CONSTRAINTS` 再重述一次。
6. **算長度**（§9）：整份控制在 12,000 字元以內（硬上限 16,384，超過的尾端會被丟掉），超過就拆鏡。
7. **跑 lint**（§11）：逐項打勾。
8. **送一批 4 張**（§3）：先徵得同意。設計圖和壓測可以連送 2–3 批，正式鏡頭 1–2 批，regen 1 批。每批都填 batch card。
9. **看結果**：判斷失敗是「分散」還是「同一點」（§3.2）。
10. **決定下一步**（§7）：
    - 同文字再送
    - 補丁（patch）
    - 重寫（redraft）
    - 升版 Element
    - 停（已有可用 take）

    寫 revision log，版本號 +1，舊版文字一律保留。

---

## 3. 方法一：重複提交與 batch

### 3.1 原則
- **一批 = 4 張**。這是單次提交的上限，也是主要節奏；做過的專案裡約 8 成的生成是 4 張一批。
- **同一版文字連送，不要隔很久再送**：要多看變異時，直接連排 2–3 批（8–12 張），看完再動手改。改版前通常要等幾分鐘到二十分鐘看結果。
- **越後期抽越少**：

| 軌道 | 每版文字建議張數 | 批數 |
|---|---|---|
| DESIGN（turnaround / 定稿圖） | 8–12（多樣性重要時到 24） | 2–3 |
| MOTION TEST | 8–12 | 2–3 |
| SHOT video | 4–8 | 1–2 |
| SHOT keyframe image | 4 | 1 |
| REGEN | 1–4 | 1 |

- 用單張（1 張）的時機：prompt 已經非常精準、只想確認一個小改動；或預算緊。用 2 張的時機：短鏡、單一台詞，變異本來就小。

### 3.2 再送還是改？
| 觀察到的 4 張 | 判斷 | 動作 |
|---|---|---|
| 每張壞在不同地方 | 抽樣變異 | 同文字再送 1 批（同一版最多 3 批） |
| ≥2/4 壞在同一點 | 指令問題 | 改 prompt（§7） |
| 有 1 張接近、其餘分散 | 有機會 | 再送 1 批找更多候選，同時記下那張的好處 |
| 4 張都對、細節小瑕疵 | 接近完成 | 進 REGEN，寫 1–2 條補丁 |
| 鏡頭目的/機位本身不對 | 設計問題 | 重寫（redraft） |

### 3.3 Batch card（每批填一張）
```
BATCH CARD
- shot_id: {sequence/shot}
- track: {DESIGN | MOTION TEST | SHOT | KEYFRAME | REGEN}
- prompt_version: {v03}  parent: {v02 | new draft}
- model / aspect / duration: {model} / {16:9} / {N s}
- takes: {4 | 4×2 | 4×3}   credits approved: {yes, by whom/when}
- this batch tests: {一句話，例：剎車後是否真的停住一拍}
- pass criteria: {2–3 條可觀察的}
- result: {x/4 pass}  failure pattern: {same-point | scattered}
- decision: {resubmit | patch → v04 | redraft | promote take | promote Element | stop}
```

---

## 4. 方法二：Elements

### 4.1 Element 是什麼、怎麼引用
- Element 是平台上存好的角色/道具/場景定稿。在 UI 裡用 Element 選擇器（@ 選單）插入後，送出的文字會變成一個 token（形如 `<<<id>>>`）。**不要手打 @名字**，也不要讓 `@Image1`、`@Video1` 這種字樣殘留在文字裡，送出前要確認已經轉成 token。
- 一般上傳的圖片/影片會以 slot 出現：`<<<image_N>>>`、`<<<video_N>>>`。
- 分工：
  - **Element 管身分**（長相、服裝、造型）。
  - **文字管這一鏡的狀態**（位置、姿勢、手上拿什麼、受什麼光）。

### 4.2 什麼要做成 Element
| 條件 | 用 Element | 用 image slot |
|---|---|---|
| 出現在 ≥3 個鏡頭的主角、主載具、主場景 | ✔ | |
| 一次性道具、群眾、只出現一鏡的角色 | | ✔（加外觀摘要 + 100% match） |
| 角色很多、而且同一鏡要用 blocking video 控構圖 | | ✔（slot 數多時比較好對應色塊） |
| 造型要跨序列改變（無頂、拿掉眼鏡、換裝） | ✔ 建新版 | |

### 4.3 建立流程
1. **最小 Element 組先行**：第一天就做主角、主載具/主道具、主場景，不要等全部角色設計完。
2. **設計圖用 T-H turnaround**：白底、單一主體，三格（正面全身 / 背面全身 / 胸像特寫），三格共用視平線和地面線。每批 4 張，連送 2–3 批，挑 1 張當定稿卡。
3. **建 Element**：名稱帶版本與差異，例如 `hero`、`hero_v2`、`car_noroof`、`car_final`、`char_noglasses`。描述欄寫「定稿說明」：3–5 條辨識特徵加上不可變的部分。
4. **建好 1 小時內丟進 video 跑一次動態壓測**（§8）。壓測結果決定設計要不要改。
5. **進入正式鏡頭**：token 後寫 1–2 句摘要。一個 prompt 用到約 6 個 Element 就算多（上限約 10）。

### 4.4 升版（promotion）
- 造型有重大改變時就建新版 Element，**不要用文字硬改舊 Element**（例如在 prompt 裡寫「但沒有車頂」）。
- 升版是一種 revision：換 token，必要時再加一句版本鎖。
- 升版流程：新版建好 → 同一鏡新舊並行跑 1 批 → 新版勝出 → 只在目前與之後的序列全面換 token → 已完成的序列不回改。新舊並行一小段時間是正常的。
- 版本鎖句型：
  - `Use ONLY this version of {name}; never any earlier version.`
  - `严格保持此版{造型}，不使用其他{name}版本。`

### 4.5 Element 引用句型
```
<<<{element}>>> — {ROLE}: {3–5 個辨識特徵}. 100% matches the reference. {本鏡狀態：在哪、朝哪、手上拿什麼}, lit by this scene's own light.
<<<{element}>>> — {角色}：{辨識特徵}。100%匹配参考。{本镜状态}。
```

---

## 5. 方法三：參照（reference）精準寫法

### 5.1 每條參照都要寫四件事（必要時六件）
1. **ROLE**：它是誰/什麼（大寫角色名或用途）。
2. **SCOPE**：只取什麼（設計 / 姿勢 / 光 / 畫風 / 地理 / 機位 / 節奏）。
3. **EXCLUDE**：不取什麼（鏡頭、構圖、光、動作、背景、低模外觀）。
4. **STRENGTH**：多強（見 §5.2）。
5. **OVERRIDE**（選用）：文字要蓋過參照的地方，例如方向相反、環境替換。
6. **MAPPING**（previs 用）：哪個色塊、哪個低模人偶等於哪個角色。

### 5.2 強度三級
| 級 | 用語 | 用在 |
|---|---|---|
| 鎖定 | `100% matches the reference` / `100%匹配参考` / `the ONLY ground truth for …` / `…的唯一真理来源` | 角色身分、服裝、載具設計、定稿場景 |
| 部分 | `take ONLY {X} — never its {Y}` / `只取{X}，不取{Y}` / `IGNORE its {Y}` | 只借姿勢、光、畫風、地理 |
| 弱 | `use as ~40% reference for {X}` / `只作约40%参考（{X}/{Y}）` | previs 的機位、剪切點、軌跡；動作靈感 |

- 同一個面向（例如光或畫風）**只能有一個「唯一來源」**。兩張圖都寫 ONLY ground truth 會互相打架。
- 身分類參照一律寫「100% + 只取設計」，並明講「不取參照的鏡頭/光/動作」，否則模型會把參照的構圖整個搬過來。

### 5.3 用 previs / blockout 影片當動作骨架
- 先在 3D 軟體做低模預演（無材質、色塊人偶），當 `<<<video_1>>>`。
- 寫清楚它控制什麼（camera path、framing、shot order、pacing、screen positions），以及**不控制什麼**（style、材質、低模外觀）。
- 色塊對應角色：`PINK figure = {角色A}; BLUE cube = {道具B}`。另外寫明：`Blockout figures never appear in the final render.`
- 時長不同時寫：`时长按本时间轴拉伸` / `stretch its timing to this shot's {T}s`。
- 方向或環境要改時，寫成明確的 override 子句，**不要默默期待模型自己改**。

### 5.4 宣告區塊的位置與順序
- `ACTIVE REFERENCES`（多鏡時用 `GLOBAL ACTIVE REFERENCES`）緊接在場景說明之後、所有鏡頭描述之前。各 SHOT 只寫和全域不同的地方。
- 順序：
  1. 控制構圖/節奏的 layout 或 previs video
  2. 主角
  3. 配角
  4. 載具/道具
  5. 場景、光、畫風錨點
  6. 比例或特殊用途參照
- 可以寫 `ACTIVE REFERENCES (in this exact order)` 加編號，沒用到的 slot 寫 `— (no further reference)`，避免模型自己腦補。
- 區塊控制在約 3,500 字元以內。

### 5.5 片語模板（直接填）
```
── 角色（鎖定）──
<<<{ref}>>> — THE {ROLE}. 100% matches the reference for identity, design, wardrobe and proportions; take ONLY {her/his} design from it — never the reference's camera, framing, lighting or action. {本鏡狀態}. {He/She} sits inside this scene's own light, not the reference's.

── 道具/載具（鎖定 + 融入）──
<<<{ref}>>> — THE {PROP}. 100% matches the reference for design. {位置}, built into the location plate and lit by the scene's own light — never a cut-out on white, never floating, never a studio product shot.

── 場景 / 光 / 畫風 ──
<<<{ref}>>> — THE LOCATION AND ITS LIGHT: {地理摘要}. The single ground truth for {architecture, materials, palette}. IGNORE its {framing / camera angle}.
<<<{ref}>>>：{光}的唯一来源——光向、色温、空气透视都由它定。
<<<{ref}>>>：绘画与调子的唯一来源——{纸纹、水彩晕染、细墨线}；只取画风，不取内容。

── previs / blocking video ──
<<<video_1>>> — blocking layout video ONLY: controls {camera path, framing, shot order, pacing and the screen positions of its blockout figures}. {COLOR} figure = {角色A}; {COLOR} figure = {角色B}. IGNORE its low-poly placeholder look; it controls layout only, never style. Blockout figures never appear in the final render.
<<<video_1>>>（{N}秒低模预演，含{K}次硬切）只作约40%的参考：{机位、构图与剪切点}一比一对应、时长按本时间轴拉伸；方向覆盖：{预演里X，生成中改为Y}；环境替换：{预演的A在生成中是B}；预演色块是占位——只取位置与节拍。

── 姿勢 / 局部 ──
<<<{ref}>>> — 只提供{角色}{起幅}的姿态参考：{姿态}——只取姿态，不取构图与色调。
<<<{ref}>>> — pose reference ONLY for {角色} at {moment}: {pose}. IGNORE its camera angle, background and lighting.

── 比例 ──
<<<{ref}>>> — SCALE REFERENCE: defines the relative size of {A} vs {B} ONLY; nothing else from it.
```

### 5.6 風格參照要翻成規則
不要寫「像某某電影 / 某某片廠的風格」。改寫成看得見、做得到的規則：
- 動畫節奏：`animated ON TWOS (each key pose held 2 frames)`、`smear frames on fast actions`、`burst rhythm: hold → snap`。
- 速度：`real-time speed, NO slow motion, no speed ramps`。
- 重量：`real weight; every landing compresses and rebounds once`。
- 光：`one key light only: {方向}`。

---

## 6. 方法四：鐵律模板（lock templates）

### 6.1 共同原則
- **每個序列/鏡頭型態一套模板**，模板的前 1–3 個標題就是「這裡最容易崩的事」，寫成獨立的 lock：
  - 道具必須一直在手上：`{PROP} LOCK (HARD LOCK)`
  - 表情必須一直在線：`{EMOTION} LOCK (HARD LOCK)`
  - 兩個角色不能互換特徵：`{两名角色}的铁律区分`
  - 光源只能有一個：`全片单一光源`
  - 慣性方向：`INERTIA LOCK (LAW OF THE SHOT)`
  - 事件只能發生一次：`COUNT LOCK`
- lock 以「必須成立的事」為主（約 2/3 的句子），必要時直接寫 `never` / `绝不`。**不要另外寫一大段 negative prompt**；真的需要時，最多 6 行「绝不允许…」，而且要在後面用正向句重述一次。
- lock 放在**最前面**；結尾的 `POSITIVE CONSTRAINTS` / `LOCKS` / `锁定` 只做重述（尾端可能被截斷，§9）。
- 每條 lock 要能被檢查：寫數量（EXACTLY n）、次數（EXACTLY ONCE）、順序（A → B → C）、位置（screen-left / 画面右侧）、時間（0.0–0.6 s）。
- 標題用字保留原樣：英文用大寫（`HARD LOCK`、`RULE FIRST`），中文模板用簡體（`铁律`、`锁定`）。中英文都可以，但一個 prompt 選一種為主。

### 6.2 T-A｜RULE FIRST 多鏡動作版
**適用**：多角色動作、2–3 鏡硬切、表演和動畫語法要求高。
```
{GENRE LINE}: STYLIZED 3D ANIMATED-FILM SEQUENCE, {tone}. Controlled {N}-shot sequence, each shot one continuous take, real-time speed, NO slow motion, animation ON TWOS, {aspect}.
ANIMATION RULE FIRST: {on twos; 12 principles; secondary action — governs every shot}.
ACTING RULE: {facial expressions always on; every emotional change has a visible cause on screen}.
COMPOSITION LAW: {off-center thirds; one attention magnet per frame}.
VOICE RULE: {exactly N lines, language, who speaks; no other mouth moves}.
TEXT RULE: NO text, letters, subtitles or UI anywhere in frame.
CAMERA RULE: {documentary-alive; the camera moves only with a dramatic job}.
CUT STRUCTURE — {K} hard cuts, {N} shots ({T}s): SHOT 1 {…}; CUT 1; SHOT 2 {…}.
GLOBAL ACTIVE REFERENCES
<<<video_1>>> — {layout: controls CAMERA and RHYTHM only; color → character mapping}
<<<{hero}>>> — {ROLE}: {features}. 100% matches the reference.
…
SHOT 1 — {TITLE} (~{t}s)
CAMERA: {…}
ORIENTATION: {define forward/back/left/right for this shot}
{X} LOCK (HARD LOCK): {the thing that must hold in every frame}
FIRST FRAME: {who is where, facing where}
ACTION TIMING: 1) {…} 2) {…} 3) {…}
MICRO-ACTING: {per character}
PHYSICS: {weight, landings, rebound}
OPTICS: {°/mm}; lens locked.
AUDIO: {SFX; no music}
HARD CUT
SHOT 2 — …
POSITIVE CONSTRAINTS: {3–6 restated locks}; no text, no watermark.
```
**精簡版**
```
{GENRE LINE}. ANIMATION RULE FIRST: {1 句}. CUT STRUCTURE: {N} shots / {T}s.
GLOBAL ACTIVE REFERENCES: <<<video_1>>> layout (camera + rhythm only); <<<hero>>> 100% match; …
SHOT n — CAMERA | {X} LOCK (HARD LOCK) | FIRST FRAME | ACTION TIMING | AUDIO → HARD CUT
POSITIVE CONSTRAINTS: {3 條}.
```

### 6.3 T-B｜HARD LOCK 疊加版（也是壓測版）
**適用**：道具、數量、方向、表情必須跨幀一致；動態壓測。壓測時一個 take 只驗 1–2 個風險。
```
FORMAT / GENRE: {…}. ONE continuous take, {T}s, real-time, {aspect}.
REFERENCE MAP: <<<{ref}>>> — {ROLE} and the ONLY ground truth for {…}. …
STYLE: {…}
HARD LOCKS
{SPACE} LOCK (NEVER CHANGES): {the character exists ONLY inside …}
{PHYSICS} LOCK (LAW OF THE SHOT): {if A → always B}
COUNT LOCK: EXACTLY {n} {objects}; each {event} happens EXACTLY ONCE; afterwards {state} never reverts.
SPEED LOCK: {always …; never brakes, never slows}
CAMERA LOCK: one camera, {mount}; never cuts, never pans, never re-frames.
EMOTION LOCK: {attention/emotion is on …; never performs at the lens}
{PROP} LOCK (HARD LOCK): {the prop is in hand in every frame}
FIRST FRAME: {…}
BEAT 1 — {…} ({t0–t1}s, ~{%} of the take): {…}
BEAT 2 — …
CAMERA + OPTICS: {FOV°, mount}
PHYSICS & RELATIVE MOTION: {…}
12 PRINCIPLES (applied): {anticipation / follow-through / arcs … tied to this action}
LIGHTING: One key light only: {…}
AUDIO: {…}
POSITIVE LOCKS: {single take, no cuts; what holds from frame 0 to the end}.
```
**精簡版**：`FORMAT | REFERENCE MAP | HARD LOCKS（3–6 條）| FIRST FRAME | BEAT 1–3 | CAMERA | LIGHTING | POSITIVE LOCKS`

### 6.4 T-C｜中文铁律單鏡版
**適用**：3–5 秒單鏡、兩個容易混淆的角色、固定機位、固定時段光。通常約 2–3.5k 字。
```
场景背景
{N}秒单镜头：{一句话讲完镜头里发生什么}。零台词。{画幅}，{机位}，无剪切。
镜头与光位
{机位位置、荷兰角、主体占画面比例、前景/背景}。光：{时段光，如：正午的明亮日光——太阳高悬于画框之外，投影短小}。
参考
<<<{ref}>>> — {载具/道具}：{特征}；{以文字为准的部分}。100%匹配参考。
<<<{ref}>>> — {角色1}：{3–4 个辨识特征}。100%匹配参考。
<<<{ref}>>> — {角色2}：{…}。100%匹配参考。
{两名角色}的铁律区分：{角色1}＝{特征A＋B}；{角色2}＝{特征C＋D}——绝不混淆、绝不互换特征。
动作时间轴
0.0至{t1}秒：{…}
{t1}至{t2}秒：{…}
动画机制（全片基准）
{节奏；一拍二：每张原画保持两帧，输出24帧}。
物理
{接触、落地次数、悬挂、车轮与路面同步}。
光
{时段光}：{高位/低位、投影；唯一的彩色光源；太阳本体不入画}。
风格
{风格化3D动画电影质感——体积优先；手绘只作表层}。绝不是平面2D、绝不是贴纸感、不是实拍。
音频（仅SFX）
{按时间顺序的音效}。无对白、无配乐、无字幕。
锁定
{空间/机位铁律}。{顺序}铁律：{A 先、B 后，各只发生一次}。{X}铁律：{…}。构图与形体保持三维进深——绝不退化成平面图形。不添加任何文字或水印。
```
**精簡版**
```
铁律：{全片最高的 2–4 条，绝不…}
机位：{固定/跟拍，焦段，画幅}
镜头一（0–{t}秒）：{动作}；参考：<<<…>>> 100%匹配参考。
锁定：{顺序、次数、不可出现的东西}；不添加任何文字或水印。
```

### 6.5 T-D｜单一光源先行版
**適用**：車內、室內這類封閉空間，光線一致性是最大風險。
```
场景背景：{秒数}{镜头类型}：{机位与主体}。{光从哪边来}。
镜头与光位（最重要）：{行进方向=画面哪侧}；{光源本体}绝不出现——只有它的光：{方向、投影方向、冷暖}；{视场°，无鱼眼}；人物完全无视摄影机——绝无对视。
有效参考：<<<video_1>>> — 无材质3D预演视频：{镜头路径、构图与节奏}的唯一真理来源，逐帧跟随；所有低模几何替换为下述世界。<<<{ref}>>> — {…}。100%匹配参考。…
动作时间轴：0.0至{t}秒：…
物理：{密闭无风→头发不飘；手的接触点固定不换}
布光（全片统一）：全片单一光源：{…}；光位与色温全片恒定，绝不出现其他光源。
风格：{画材}。不是{排除的画风}。
音频（仅SFX）：{…}。无对白、无音乐、无字幕。
绝对禁止（负面锁定）：绝不允许{…}。（每条一行，最多 6 条）
锁定：{用正向句重述：每一帧都…}
```
**變體**：把材質真實感拆成小標題，每條 1–2 句：`第一帧 > 全片单一光源 > 空气可见 > 玻璃像玻璃 > 地面反光 > 镜头专属`。

### 6.6 T-E｜FORMAT / REFERENCES / VOICES 多段對白版
**適用**：同一場景、有台詞的 3–5 段，需要固定的聲音設定。
```
FORMAT: Painted animated MULTISHOT, {N} segments, {N-1} HARD CUTS, {T}s total (S1 {t}s / S2 {t}s / …), real-time, {aspect}. {one-line scene}.
REFERENCES: <<<{hero}>>> — the {ROLE}, 100% identity and wardrobe: {features}. <<<…>>> — …
VOICES: {ROLE} VOICE: {age, timbre, pace, language}. {ROLE2} VOICE: {…; e.g. phone-filtered}.
S1 — {SHOT TYPE}, {TITLE} (0–{t}s): {camera distance/height, FOV°, first frame, action, line "…"}.
S2 — …
PHYSICS: {…}
LIGHTING: {…; faces readable in every segment}
STYLE: {one unified treatment …}
LOCKS: exactly {N} segments, {N-1} hard cuts, order fixed. Dialogue exactly the {k} lines above, nothing else spoken; {who appears only where}.
```
**中文單鏡變體**：`单镜头 > BEAT n > {角色A} > {角色B} > 每一帧只有一处最亮点 > 每一帧只有一处最深黑 > 严格遵循动画十二原则`，把構圖明暗規則寫成獨立標題。

### 6.7 T-F｜精簡 FORMAT…LOCKS 版（約 1.3–2k 字）
**適用**：短鏡、單句台詞、反應順序固定。這類鏡頭改版通常只動 1–5 句。
```
FORMAT: {medium} shot, ONE take, no cuts, {T}s, real-time, {aspect}. {shot type}. {dramatic function of this beat}.
REFERENCES: <<<{ref}>>> — {character} ({foreground/soft | sharp}): {features}. …
CAMERA: {locked OTS / …}; {composition}. No cuts, no zoom.
ACTION: {action}; says in {language}, lip-synced: "{line}". Reaction in strict order: {A → B → C}.
AUDIO: {the one spoken line; ambience}. STRICTLY NO MUSIC; no other dialogue.
LOCKS: {line count}; reaction order fixed ({…}); {body parts / objects that never move}; characters exactly per their references.
```

### 6.8 T-G｜13 段通用骨架（regen 首選）
**適用**：regen、沒有專屬模板、需要最完整的控制。到了 regen 階段，prompt 應該更長、段落更完整，抽的張數更少。
```
SCENE CONTEXT: {shot_id}; {story purpose}; {single take | N shots}; {T}s; {aspect}; {time of day, weather}
ACTIVE REFERENCES: {§5 phrasing}
LOCATION MAP: {background / midground / foreground; left / right}
FIRST FRAME AND SPATIAL BLOCKING: {first frame already composed; horizon at y≈%; positions}
FORMAT MODE: {One continuous shot, no cuts, exactly {T}s | SHOT n + HARD CUT}
OPTICS: {FOV° / mm; deep focus; lens locked}
CAMERA: {position, height, distance; locked-off / handheld / tracking; what it never does}
ACTION TIMING: 0–{t}s: {…} / {t}–{t}s: {…}
PHYSICS: {speed, path, contact, weight}
LIGHTING: {single source, direction, warm/cool}
AUDIO: {diegetic / SFX only; no music}
STYLE: {medium + animation grammar}
QUALITY: sharp stable picture; no ghosting, no flicker, no warping.
POSITIVE CONSTRAINTS: {counts, positions, once-only events}; no text, no watermark.
```
**精簡版**：`SCENE CONTEXT | ACTIVE REFERENCES | FIRST FRAME | FORMAT MODE | CAMERA+OPTICS | ACTION TIMING | LIGHTING | STYLE | POSITIVE CONSTRAINTS`

### 6.9 T-H｜Element 設計圖（image）與修圖指令
```
A character turnaround sheet of a single {character}, laid out as three separate views side by side on one horizontal canvas.
LAYOUT: Left third — the full figure from the front, {stance}. Center third — the same figure from directly behind, identical stance. Right third — a large close-up bust, {angle}. All three views share one eye level and one invisible ground line.
THE CHARACTER: {build}. {garment by garment: Top — … / Forearms — … / Waist — … / Footwear — …}. {what it must NOT read as}.
Plain white background, single subject, no scenery, no text.
```
道具/場景版：把 LAYOUT 換成 `front / side / three-quarter`（道具）或 `wide establishing / key detail`（場景），一樣白底或中性底。
修圖（短指令，<400 字）：`以 <<<image_1>>> 为基础，{具体修改}；参考 <<<image_2>>> 的 {X}；保持原画风。`

### 6.10 選模板
| 情況 | 模板 |
|---|---|
| 多角色動作、2–3 鏡硬切 | T-A（加 T-B 的 HARD LOCK） |
| 道具/數量/方向/表情跨幀一致是最大風險；動態壓測 | T-B |
| 單鏡 3–5 秒、兩個易混角色、固定時段光 | T-C |
| 封閉空間、光的一致性最重要 | T-D |
| 有台詞的多段同場景 | T-E |
| 短鏡、單句台詞、反應順序固定 | T-F |
| regen / 沒有專屬模板 / 要最完整控制 | T-G |
| 建 Element 前的設計圖、修圖 | T-H |

**每個新序列開工時**：先從上表挑一個基底模板，寫 1–3 個序列專屬 lock 標題，存成「本序列模板」。這個序列的後續鏡頭都從它複製，不要每鏡從零寫。

---

## 7. 方法五：改版思考

### 7.1 兩個判斷
1. **抽樣還是指令？** 4 張壞法分散 → 再送；≥2/4 壞在同一點 → 改 prompt。
2. **補丁還是重寫？**
   - **補丁（patch）**：鏡頭目的、機位、blocking 都對，只有某一點會崩。
   - **重寫（redraft）**：鏡頭目的或機位要換、previs 換了，或同一點補丁 2 輪仍失敗。重寫很常見（真實專案中過半的新版本都是重寫），不要害怕丟掉舊稿；但舊稿要保留。

### 7.2 補丁的優先順序（照最常見的有效改法）
1. **blocking / 動作順序**：寫明先後、次數、時間碼（`1) … 2) … 3) …`、`0.0–0.6 s`）。
2. **lock**：把會崩的點升級成前置標題，加 `never` / `绝不`。
3. **參照**：
   - 補 scope（只取X不取Y）
   - 降強度（100% → ≈40%）
   - 修正 slot 編號
   - 換或升 Element 版本
   - 把殘留的 `@Image1` 換成 token
4. **鏡頭與光**：FOV、機位高度、單一光源方向。
5. **時長**：拉長或縮短 ACTION 區間。
6. **刪片名風格**：換成可執行規則（§5.6）。

### 7.3 改版的量
- 一輪補丁通常動 5–20 句，平均讓 prompt 變長約 100–300 字元。短鏡可能只動 1–5 句。
- **每次變長都要重算長度**（§9）。要刪的時候，先刪形容詞、重複描述、片名；**不要刪 lock 和時間結構**。
- 節奏約 15 分鐘一輪：看完 → 改 → 送。設計圖可以更快（約 7 分鐘），長的多鏡頭可以慢一點（約 18 分鐘）。
- 建議一輪只改 1–2 個面向，比較容易判斷是哪個改動有效。

### 7.4 決策 checklist
```
[ ] 失敗模式：same-point（≥2/4）還是 scattered？
    scattered → 同文字再送 1 批（同版最多 3 批）
[ ] 鏡頭目的 / 機位 / previs 要換？ → REDRAFT
[ ] 同一點已補丁 ≥2 輪仍失敗？ → REDRAFT
[ ] 對症下藥：
    順序/次數錯         → ACTION TIMING / BEAT 寫先後、EXACTLY ONCE
    東西消失/變形/互換   → 新增 {X} LOCK (HARD LOCK) / 铁律，放最前
    參照被整段照抄       → 加 scope（只取X不取Y）或降到 ≈40%
    身分漂移             → 100% match；換/升 Element
    光/風格漂移          → 指定唯一來源；单一光源
    尾端規則沒生效       → 檢查長度，拆鏡；lock 前置
    鏡頭自己亂動         → CAMERA LOCK：never pans / never re-frames
[ ] 改完長度 ≤ 12,000？
[ ] 版本號 +1，寫 revision log；舊版保留
```

### 7.5 Revision log
```
REVISION LOG — {shot_id}
| ver | parent | type | changed sections | why (failure, x/4) | len (Δ) | takes | result |
|-----|--------|------|------------------|--------------------|---------|-------|--------|
| v01 | —   | new draft       | all                          | —                        | 6,120        | 4×2 | 1/8 usable; prop missing 5/8 |
| v02 | v01 | patch           | +{PROP} LOCK; ACTION TIMING 2) | prop disappears (same-point) | 6,390 (+270) | 4   | 3/4 ok |
| v03 | v02 | element-promote | refs: hero → hero_v2          | wardrobe drift           | 6,402 (+12)  | 4   | … |
```
type 只用：`new draft | patch | redraft | element-promote | resubmit`。

---

## 8. 方法六：階段重疊進行

### 8.1 四條並行軌道
| 軌道 | 產出 | 開始 | 結束 |
|---|---|---|---|
| A. MOTION TEST | 證明物理、表演、Element 在 video 裡站得住 | 第 1 天，和第一批 Element 同時 | 有新 Element 版本或新物理就再測 |
| B. DESIGN / Elements | turnaround 定稿卡 + Element | 第 1 天先做最小組 | 直到最後一鏡需要的配角/道具做完 |
| C. SHOT（+ keyframe） | 每鏡 prompt、首幀定稿圖、take | 最小 Element 組通過壓測後（約第 2 天） | 序列完成 |
| D. REGEN | 已選鏡頭的修正版 | 第一個序列有可用 take 後 | 交片前 |

- 真實專案的時間分布：壓測的中位時間**早於**設計圖定稿；正式鏡頭進行中仍在建新版 Element；設計圖一直做到最後一週；regen 在正式鏡頭的第一週就開始了。大約一半以上的工作日，同時有 3 條軌道在跑。
- keyframe image（首幀定稿）和鏡頭 video 並行：先用 image 模型把首幀構圖定下來，再拿它當 video 的首幀參照。

### 8.2 回饋迴路
1. **A → B**：壓測暴露設計問題（動作中讀不清、結構不合理）→ 改設計 → 建新版 Element。
2. **C → B**：某序列需要新造型 → 為該序列建 `_v2` / `_final` / `_{差異}`，**不回改已完成的序列**。
3. **C → A**：正式鏡頭反覆壞在同一種物理 → 拉出來單獨壓測（T-B，一個 take 驗 1–2 個風險）。
4. **D → C**：regen 學到的 lock 句，回寫進同序列模板，讓後續鏡頭一開始就帶著。

### 8.3 Element 升版關卡
```
[ ] 新設計圖定稿（至少 1 張可當定稿卡）
[ ] 新版 Element 建好，描述寫了定稿說明
[ ] 動態壓測：代表動作中身分穩定（≥2/4 可辨識）
[ ] 同一鏡新舊並行 1 批，新版勝出
[ ] 只在目前與之後的序列換 token
[ ] 需要時加版本鎖句
```

### 8.4 每日計畫範本
```
DAY PLAN — {date}
A 壓測：{要驗的 1–2 個風險} / {Element 或物理}；{n×4} takes
B 設計：{新 Element / 升版候選}；turnaround {n×4}
C 鏡頭：{shot list}；每鏡 4–8 takes；keyframe 先定：{shots}
D regen：{已選鏡頭 + 修正點}；每鏡 ≤4 takes
回饋：{昨天 A/C 學到什麼 → 今天 B/C 怎麼改}
credits：{預估總張數 × 單價} → 送出前取得同意
```

---

## 9. 16,384 字元上限與長度預算

- 送出的 prompt 只保留前 **16,384 字元**，超過的部分直接丟掉，不會報錯。最容易被丟掉的是**尾端**：AUDIO、STYLE、POSITIVE CONSTRAINTS。
- 長 prompt 的長度主要來自兩處：**多鏡的時間結構（SHOT n / HARD CUT）**和**參照宣告**，形容詞反而不是主因。

| 區塊 | 預算 |
|---|---|
| 整份 prompt | **≤ 12,000 字元**（留約 4k 邊際） |
| ACTIVE REFERENCES | ≤ 3,500 |
| 每鏡（含 CAMERA / FIRST FRAME / ACTION / AUDIO） | ≤ 2,500 |
| 鏡數 | 每個 generation ≤ 2–3 鏡 |
| 最關鍵的 lock | 放最前面（RULE FIRST / HARD LOCK），尾端只重述 |

**拆鏡**：多鏡 prompt → 每 1–2 鏡一個 generation，共用一份精簡的 GLOBAL ACTIVE REFERENCES 和同一組 lock，剪接時再接。

**計算方式**：用字元數，不是 token 數。中英混寫時，以實際字串長度為準：
```
python3 -c "import sys; print(len(open(sys.argv[1], encoding='utf-8').read()))" prompt.txt
```

---

## 10. 通用 checklist（寫完、送出前）

**結構**
```
[ ] 已標記 track（DESIGN / MOTION TEST / SHOT / KEYFRAME / REGEN）
[ ] 已選模板（T-A…T-H），沒有混用兩種主語言的標題
[ ] 首段一句講完：類型、單鏡/多鏡、秒數、畫幅、real-time / NO slow motion
[ ] 有 FIRST FRAME（首幀定稿：誰在哪、朝哪）
[ ] 時間結構明確：BEAT n（單鏡）或 SHOT n + HARD CUT（多鏡），帶秒數或百分比
```
**參照與 Elements**
```
[ ] 每條參照有 ROLE / SCOPE / EXCLUDE / STRENGTH
[ ] 排序：layout/previs → 主角 → 配角 → 道具 → 場景/光/畫風 → 比例
[ ] 光、畫風各只有一個「唯一來源」
[ ] Element 是 token，不是手打 @名字；沒有殘留 @Image1/@Video1
[ ] slot 編號與上傳順序一致，全文同步
[ ] previs 的色塊對應寫了，也寫了 IGNORE low-poly look
```
**鎖**
```
[ ] 前置 1–3 條本鏡/本序列最易崩的 lock
[ ] lock 可檢查：EXACTLY n、EXACTLY ONCE、A → B → C、screen-left/right、時間碼
[ ] 沒有大段 negative prompt；必要的「绝不允许」≤6 行，並有正向重述
[ ] 有 no text / no watermark / no subtitles（除非需要）
[ ] 動畫語法寫成規則（on twos、smear、real weight、single key light），不寫片名風格
```
**長度與批次**
```
[ ] 字元數 ≤ 12,000（硬上限 16,384）
[ ] ACTIVE REFERENCES ≤ 3,500；鏡數 ≤ 2–3
[ ] batch card 已填；張數符合 track 建議
[ ] credits 已取得使用者同意
```

---

## 11. Pre-submit lint（逐項跑，任何一項 FAIL 就先修）

| # | 檢查 | 怎麼判斷 | FAIL 時 |
|---|---|---|---|
| L1 | 長度 | `len(prompt) ≤ 12000`；>16384 一定 FAIL | 拆鏡；刪形容詞與重複描述 |
| L2 | 尾端風險 | 最關鍵的 lock 是否出現在前 3,000 字元內 | 把 lock 搬到前面 |
| L3 | 參照完整 | 每個 `<<<…>>>` 都有一行以它開頭的宣告，且該行有 ROLE 和強度詞（100% / ONLY / 只取 / ~40%） | 補 §5.5 句型 |
| L4 | slot 一致 | 文中用到的 `image_N` / `video_N` 是否都在宣告區塊內，且編號連續、無重複 | 對齊編號 |
| L5 | 殘留 UI 字樣 | 是否出現 `@Image`、`@Video`、`@{name}` | 用 UI 重新插入成 token |
| L6 | 唯一來源衝突 | ONLY ground truth / 唯一来源 對同一面向是否出現 ≥2 次 | 只留一個 |
| L7 | 首幀 | 有 FIRST FRAME / 第一帧 / 首帧 段 | 補首幀定稿描述 |
| L8 | 時間結構 | 有 BEAT n 或 SHOT n + 秒數/百分比；多鏡有 HARD CUT | 補時間碼 |
| L9 | 可檢查的 lock | 至少 1 條含數量/次數/順序/方位/時間 | 改寫成可檢查 |
| L10 | 片名風格 | 是否點名電影/片廠/工作室風格 | 改寫成動作與畫面規則 |
| L11 | 文字/浮水印 | 需要時有 no text / no watermark / no subtitles | 補一句 |
| L12 | 速度 | 有 real-time / NO slow motion（除非刻意要慢動作） | 補一句 |
| L13 | 鏡數 | SHOT/段數 ≤ 3 | 拆成多個 generation |
| L14 | 語言一致 | 標題主語言一致（全英或全中） | 統一 |
| L15 | 版本紀錄 | revision log 已寫，parent 版本已保存 | 補紀錄 |

Lint 輔助腳本（存成 `lint_prompt.py`，只讀本地文字檔，不呼叫任何 API）：
```python
import re, sys
t = open(sys.argv[1], encoding="utf-8").read()
out = []
def chk(name, ok, hint=""): out.append(("PASS" if ok else "FAIL", name, hint))
chk("L1 length<=12000", len(t) <= 12000, f"len={len(t)}")
head = t[:3000]
chk("L2 lock in first 3000", bool(re.search(r"\bLOCKS?\b|RULE FIRST|铁律|锁定", head)))
toks = re.findall(r"<<<([^>]+)>>>", t)
decl = {}  # declaration line = a line that STARTS with the token (optionally numbered)
for ln in t.splitlines():
    m = re.match(r"\s*(?:\d+\.\s*)?<<<([^>]+)>>>", ln)
    if m: decl.setdefault(m.group(1), ln)
undeclared = sorted(set(toks) - set(decl))
weak = [k for k, ln in decl.items() if not re.search(r"100%|ONLY|only|只取|只作|唯一|~?\d{2}\s?%|约\d{2}%", ln)]
chk("L3 refs declared with strength/scope", not weak and not undeclared, f"weak={weak[:5]} undeclared={undeclared[:5]}")
slots = sorted(set(k for k in toks if re.match(r"(image|video)_\d+$", k)))
chk("L4 slots listed", True, f"slots={slots}")
chk("L5 no raw @Image/@Video", not re.search(r"@\s?(Image|Video)\s?\d", t))
chk("L6 single 'only source'", len(re.findall(r"ONLY ground truth|single ground truth|唯一真理来源|唯一来源", t)) <= 3, "check per facet manually")
chk("L7 first frame", bool(re.search(r"FIRST FRAME|第一帧|首帧", t)))
chk("L8 timing", bool(re.search(r"BEAT \d|SHOT \d|\d+(\.\d+)?\s?s\b|秒", t)))
chk("L9 checkable lock", bool(re.search(r"EXACTLY|ONCE|只.{0,4}一次|各只|→|screen-(left|right)|画面(左|右)", t)))
chk("L11 no text/watermark", bool(re.search(r"no text|NO text|watermark|字幕|水印", t)))
chk("L12 real-time", bool(re.search(r"real-?time|NO slow motion|无慢动作|实速", t, re.I)))
n_shots = len(set(re.findall(r"(?m)^\s*(?:SHOT|S|SEGMENT)\s?(\d+)\b|镜头([一二三四五六])", t)))
chk("L13 shots<=3", n_shots <= 3, f"shots~{n_shots}")
for s, n, h in out: print(f"{s:4} {n} {h}")
```
這支腳本只做粗檢；L6、L10、L14、L15 要人工看。

---

## 12. 常見錯誤與對策

| 症狀 | 常見原因 | 對策 |
|---|---|---|
| 角色長相/服裝漂移 | 參照沒寫 100%，或身分寫在文字裡、沒用 Element | Element token + 100% match + 只取設計 |
| 參照圖的構圖被整個照搬 | 沒寫 EXCLUDE | `take ONLY design — never its camera, framing, lighting` |
| previs 的低模外觀出現在成品 | 沒寫 IGNORE / never style | `IGNORE its low-poly placeholder look; layout only, never style` |
| 道具一下有一下沒有 | 沒有前置 lock | `{PROP} LOCK (HARD LOCK): in hand in every frame` |
| 動作發生兩次、順序顛倒 | 時間軸模糊 | 時間碼 + `EXACTLY ONCE` + `A → B → C` |
| 兩個角色特徵互換 | 沒有區分鐵律 | `{两名角色}的铁律区分：A＝…；B＝…——绝不互换` |
| 多重光源、光向亂跳 | 沒指定唯一光源 | `全片单一光源` / `One key light only` |
| 尾端規則完全沒效 | 超過 16,384，被截掉 | 拆鏡、lock 前置 |
| 鏡頭自己亂推亂搖 | 沒有 CAMERA LOCK | `never pans, never re-frames, lens locked` |
| 慢動作 | 沒寫速度 | `real-time speed, NO slow motion` |
| 畫面出現字 | 沒寫 no text | `NO text, letters, subtitles or UI` |
| 同一版送了很多批還是壞在同一點 | 把指令問題當運氣 | ≥2/4 同點就改 prompt |
