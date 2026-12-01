# H05 — Passport Rush 提示詞設計方法論逆向（full v2）

- **狀態：PARTIAL**（不是 PASS）。細項：
  - Inventory 覆蓋：**PASS**。14,358/14,358 sources 已存入，Phase B v2 verify `ok=true, n_issues=0`。
  - 完整原文：**BLOCKED**。1,138 sources（1,140 placements，104 段 unique text）被伺服器截在 16,384 字元。50 筆 retry 全部回 `same`，證明是伺服器端上限。
  - `<<<UUID>>>` 解析：**PARTIAL**。33 個 UUID 中解析 17 個。
  - 成片選片（timecode 對位）：**NOT_RUN**。
- 產出時間：2026-11-30 約 22:30–23:30（台北時間，UTC+8）。本檔是新檔，v1（`H05_PROMPT_METHODOLOGY_sample_v1.md`）和所有舊 stats 都沒有被覆蓋。
- 輸入：
  - Phase B v2 store（唯讀）：`inventory_mcp_20261130/v2/`，checkpoint `session_2026-11-30_phase_b_hfpf_v017_merge.md`。
  - 官方 Export：`official_export_20261130/`，包括 `elements_20261130.csv`（17 個 Elements，sha256 9159d6c0…，和 `elements_all_20261127.csv` 的 ID 集合相同）和 `UUID_ELEMENT_MAP_v1.json`。
- 快照：`snapshot/corpus_full_v2.jsonl`，由 `scripts_v2/01_snapshot_v2.py` 產生。內容是 14,361 placements → 14,358 sources，0 缺漏。
  - 14,361 placements 只有 **1,245 段不同的 prompt 文字**（全域 sha）。以 folder × text 計是 1,270 段。
  - 快照含原文，只留在 box，不打包、不上傳。
- 過程中沒有呼叫 Higgsfield、沒有生成、沒有下載媒體、沒有改動 v2 store、沒有擴大分享。
- 時間：`created_at` 是 UTC。日期分段用 UTC 日期，和台北時間最多差 8 小時。
- 計數單位：除非另外註明，風格和結構統計一律以 **unique text** 為單位，避免被重抽次數灌水。SEQ video unique 共 828 段（Seq1–5 的 video）。

---

## 0. v1 的修正項（先讀）

| # | v1 主張 | v2 判定 | 全量證據 |
|---|---|---|---|
| 1 | 13 段 canonical 骨架是 video prompt 的固定骨架 | **REVISE（變窄）** | ≥10/13 段：250/1,245 unique（20.1%）；13 段全有 72。SEQ video ≥10 段的比例是 27.6%（下限）–35.6%（上限，假設截斷尾巴都有）。這是**主流模板之一**，不是唯一骨架；各 Seq 另有自己的模板（§2）。 |
| 2 | `<<<UUID>>>` 不是本專案 assets，可能是 Elements | **CONFIRM＋擴充** | 33 個不同 UUID 中，17 個 = 官方 Export 的 Element ID。**17/17 個 Elements 全部被引用**，4,179/4,937 個 placement 引用可解析（84.6%）。 |
| 3 | 官方 @handle 幾乎不用 | **CONFIRM，但結論要改** | @girl 只在 7 段 unique、@suburb 1 段。但 Elements 其實大量使用，只是經由 UI 插入成 `<<<UUID>>>` token，不是打 @handle。 |
| 4 | 不寫 negative 段，限制寫成正向句 | **REVISE** | 獨立 negative 段標題：SEQ 10/828（1.2%；截斷上限 13%）→ 沒有 negative 段這點成立。但 221 個 `POSITIVE CONSTRAINTS/LOCKS` 區塊裡，**36.5% 的句子含否定詞**，只有 10 個區塊完全是正向句。中文 prompt 的「绝不」出現在 256 段 unique video。正確說法是「把限制集中成**必須成立的 lock 區塊**」，而不是「只寫正向句」。 |
| 5 | Prompt = 固定模組 + 本鏡內容（模組化重用） | **REVISE（大幅降級）** | 以 unique text 計，跨 folder 重複的句子模組有 542 句（264 句跨 Seq），但每段 prompt 的模組字元佔比中位數是 **0**（p75 1.9%），模組佔 ≥50% 的只有 29/1,245。重用主要發生在**同 folder 內的改版**（revision Jaccard 中位數 0.747），跨鏡頭重用的是**骨架和慣用語**（例：「100%匹配参考」573 段、no text/watermark 858 段），不是整段照貼。 |
| 6 | 4 階段 pipeline（Element 定稿圖 → Vid Slop Check → Sequence → regen） | **REVISE（重疊而不是串行）** | 各階段中位日期：motion test 08-21 → Element 設計圖 08-27 → Sequence video 09-01 → regen 09-16。但 Element v1 在 08-20/21 建立後 1–60 分鐘內就被 video 使用；AD 一直做到 09-22（title）。這是「**先建最小 Element 組 → 動態壓測 → 補齊角色、道具設計 → 正式鏡頭 → regen**」的重疊流程（§4）。 |
| 7 | 改版是 1–4 行的小補丁（quick_ratio 中位數 0.887） | **REFUTE（方法錯誤）** | v1 拿時間相鄰的不同文字配對，又用 `quick_ratio`（字元多重集合重疊，連不相關的英文也會約 0.9）。v2 改成「每段配同 folder 內最相似的前一版，Jaccard ≥0.5」：1,190 個非首版文字中，**484 是改版、706（59%）是新草稿**。改版平均動 **11 句**（p25 5、p75 24），字元變動 31.6%；≤4 句只佔 22.7%。改版多是**變長**（318 變長 vs 88 變短，中位數 +121 字元）。只有 Seq5 接近小補丁（中位數 3 句）。 |
| 8 | 重抽次數多為 4 的倍數（batch=4 假說） | **CONFIRM（升級為強證據）** | 同 folder 同一秒建立的 job 群：大小只會是 1–4，**2,841 群剛好 4 個**，涵蓋 11,364/14,361 jobs（79.1%）。同文字的總重抽次數是 4 的倍數：751/1,270（59.1%）；隨機約 25%。各 Seq 有差：Seq4 498/774 批是 4 張，Seq3 以單張為主（239/403），Seq1、Seq5 以 2 張為主（171/381、102/139）。 |
| 9 | 16k 上限由多鏡頭 + 長 reference 造成 | **CONFIRM** | 截斷的 104 段 unique 中，字元佔比最高的是 `SHOT n` 13.0%、`ACTIVE REFERENCES`＋`GLOBAL ACTIVE REFERENCES` 19.9%、`HARD CUT` 6.1%。截斷 placements：Seq4 417、Seq2 334、Seq1 244、Seq3 105、AD 40。 |
| 10 | 中文模板只集中在 08 月下旬，之後統一回英文 | **REFUTE** | Seq3 在 09-01~10 有 88/161 段 unique video 是中文，placements 層級 Seq3 有 618/899 是中文，Seq2 有 816/2,127。中文的「有效参考 / 12条动画原理」模板確實在 08 月底消失，但**中文自由段落在 9 月又大量回來**（Seq3 的「铁律 / 正午日光」模板）。 |
| 11 | Seq3 的 prompt 最長、最常截斷（中位數 16,294） | **REFUTE（v1 樣本偏差）** | 全量 Seq3 長度中位數 3,170、截斷率 11.7%。最長的是 Seq4（中位數 11,311），截斷數最多的也是 Seq4（417 placements）。 |
| 12 | 首幀一律寫成「已在動作中的定稿靜幀」 | **REVISE** | 提到首幀的 SEQ video：first frame 435/828、首帧/第一帧 134。明寫「已在動作中」的只有 7 段，寫 mid-action/mid-air 的 102 段。「首幀要寫」成立，「一律寫成動作中」不成立。 |

---

## 1. Corpus profile（`stats_v2/profile_*`、`stages_*`）

| Top folder | placements | unique | 長度中位數 | p75 | 截斷 plc（率） | 主要 model | 中文 plc |
|---|---|---|---|---|---|---|---|
| (project root) | 174 | 19 | 4,102 | 6,936 | 0 | seedance_2_5 172 | 35 |
| AD/1_Characters | 966 | 57 | 2,475 | 3,584 | 0 | soul_v2 668、seedream 128、seedance 148 | 0（俄文 109） |
| AD/2_Locations | 840 | 37 | 2,165 | 2,380 | 0 | soul_v2 627、seedream 205 | 0 |
| AD/3_Props | 2,681 | 140 | 2,633 | 2,852 | 0 | soul_v2 2,294、seedream 357 | 0（俄文 181） |
| AD/4_Vid_Slop_Check | 1,368 | 113 | 3,068 | 4,511 | 40（2.9%） | seedance_2_5 1,243 | 807 |
| Seq1_Aeroport | 1,250 | 171 | 5,498 | 14,748 | 244（19.5%） | seedance_2_5 1,098、seedream 141 | 276 |
| Seq2_TaxiDriver | 2,127 | 143 | 8,621 | 13,877 | 334（15.7%） | seedance_2_5 2,099 | 816 |
| Seq3_Cop | 899 | 218 | 3,170 | 11,484 | 105（11.7%） | seedance_2_5 897 | 618 |
| Seq4_Ninja | 3,700 | 281 | 11,311 | 14,120 | 417（11.3%） | seedance_2_5 3,630 | 663 |
| Seq5_Home | 356 | 66 | 4,010 | 8,470 | 0 | seedance_2_5 312 | 0（俄文 32） |

- 全體：
  - model：seedance_2_5 9,595、text2image_soul_v2 3,590、seedream_v5_pro 1,035，其餘 ≤52。
  - kind：video 9,666、image 4,695。
  - favourite 和 liked 都是 0（14,361 筆全部）。
- 每段文字平均被提交 11.5 次（14,361/1,245），78/80 個 folder 的完全重複率 >50%。
- 長度是**下限**：1,140 placements 停在 16,384，實際長度未知。

---

## 2. Prompt anatomy 與模板（`template_*`、`seq_header_fingerprints_*`、`features_*`）

**2.1 Canonical 骨架（全量）**
- 骨架順序與 v1 相同：`SCENE CONTEXT → ACTIVE REFERENCES → LOCATION MAP → FIRST FRAME (AND SPATIAL BLOCKING) → FORMAT (MODE) → OPTICS → CAMERA → ACTION TIMING / SHOT n + HARD CUT → PHYSICS → LIGHTING → AUDIO → STYLE → POSITIVE CONSTRAINTS`。
- canonical 段數分布（unique 1,245 段）：0 段 623、10 段 131、13 段 72。呈雙峰：要嘛完全不用，要嘛幾乎全用。
- 依 folder 看 ≥10 段的 unique 數：Seq4 123、Seq3 41、Seq1 32、Seq2 21、AD 12、Seq5 11、root 10。
  - 13 段全有的：Seq3 29、Seq4 18、Seq1 14、AD 6、Seq5 5。最早 08-29、最晚 09-17。
  - 例：f08f7eb8、080cc2ce @Seq1_Aeroport/1-13/REGEN；50922fcb @AD/Priest。
- 第一個 ≥10 段的文字出現在 08-20 23:21 UTC。同一分鐘，girl/driver/taxi/highway 四個 Element 第一次被使用（§3）。

**2.2 各 Seq 的專屬模板**（unique text 的前 6 個標題指紋，括號內是段數）

| Seq | 最常見的標題序列 |
|---|---|
| Seq4 Ninja | `ANIMATION RULE FIRST > SHOT n`（27）；`SHOT n > ORIENTATION > BRIDE SWORD LOCK (HARD LOCK) > ANGER LOCK (HARD LOCK) > FIRST FRAME > ACTION TIMING`（15）；`SEGMENT n > BEAT n`（14） |
| Seq3 Cop | `BEAT n > LIGHTING (LOCKED …)`（14）；中文 `两名警察的铁律区分 > 正午日光`（11）、`两人的辨识 > 正午日光`（10）、`铁律 > 机位 > 镜头一`（9） |
| Seq2 Taxi | 中文 `全片单一光源 > 手绘逐帧动画质感`（11）；`第一帧 > 全片单一光源 > 空气可见 > 玻璃像玻璃 > 地面反光 > 镜头专属`（8）；`STYLE > FIRST FRAME > BEAT n > CAMERA > PHYSICS AND ACTION > STYLE BUDGET`（7） |
| Seq1 Aeroport | `FORMAT > REFERENCES > VOICES > S1 > S2 > S3`（18）；中文單鏡 `单镜头 > BEAT n > 女孩 > 柜台工作人员 > 每一帧只有一处最亮点…`（4） |
| Seq5 Home | `FORMAT > REFERENCES > CAMERA > ACTION > AUDIO > LOCKS`（11） |
| AD image | 196/352 段沒有標題，屬於自然段落式的外觀規格 |

- Seq4 的 `… LOCK (HARD LOCK)` 標題：28 段 unique，全部在 Seq4（例：9ae9df5c）。
- `ANIMATION/LANDING/PERFORMANCE RULE FIRST`：40 段（Seq4 33；例：7558265a）。
- **讀法**：作者的做法是每個 sequence 一套「本序列鐵律模板」，把該序列最容易崩的點（劍的握法、怒氣表情、兩名警察的辨識、單一光源）升級成獨立標題。

**2.3 格式特徵（placements）**
- JSON 開頭：44；markdown 標題：35。
- bullets：834。
- 時間碼：4,890。
- `SHOT n` 編號：2,946（Seq4 2,054）。
- `POSITIVE CONSTRAINTS/LOCKS` 區塊：1,783。

---

## 3. Reference 與 Element 系統（`uuid_resolution_*`、`element_usage_*`、`ref_tokens_by_top_unique_*`）

**3.1 Token 種類**（API 文字中的 slot，unique text 計）
- `<<<image_N>>>` 789 段、`<<<video_N>>>` 544 段、`<<<UUID>>>` 179 段。有任何 token 的 953/1,245。
- placements 層級的 token 出現次數：image_N 43,378、video_N 8,378、UUID 4,937。
- slot 深度：image_1 770、image_5 409、image_8 97，最大到 image_12。用到 ≥5 個 image slot 的有 432 段。
- `@Image1 / @Video1` 這種 UI 寫法直接留在文字裡的有 74 段（Seq3 64）。改版時會被換成 `<<<image_1>>>`（例：83c5d2ee → 55e368c1），推測是 UI 是否成功轉成 token 的差異（**hypothesis**）。

**3.2 UUID 解析（嚴格：只認官方 Export 的 Element ID 或本專案的 item/placement/folder ID）**
- 33 個不同 UUID：**17 個解析**（全部是 Elements，resolution rate 51.5%）、**16 個未解析**。
- 以引用量算：placement 引用 4,179/4,937（84.6%），unique-text 引用 778/871（89.3%）。
- 比 `UUID_ELEMENT_MAP_v1`（26 個，解析 12 個）多出 7 個 UUID，其中 5 個可解析：cop1、cop2、taxi_noroof、taxi_noroof_v2、driver2。

| Element | 類別 | 建立（UTC） | 首次被引用 | placements / unique | 使用的 Seq |
|---|---|---|---|---|---|
| girl | character | 08-20 23:20 | 08-20 23:21 | 495 / 55 | Seq2 326、Seq1 88、root 79 |
| cabin_back | prop | 08-21 18:32 | 08-21 18:43 | 494 / 53 | Seq2 317、Seq3 132 |
| taxi | prop | 08-20 22:58 | 08-20 23:21 | 465 / 52 | Seq2 321、root 119 |
| driver | character | 08-20 23:03 | 08-20 23:21 | 413 / 45 | Seq2 324、root 79 |
| cabin_front | prop | 08-21 18:32 | 08-21 18:43 | 377 / 36 | Seq2 311 |
| highway | environment | 08-20 22:59 | 08-20 23:21 | 352 / 39 | Seq2 230、root 119 |
| driver_v2 / suburb / cop1_v2 / girl_v2 | — | 09-03 15:47–16:36 | 09-03 16:13–17:36 | 265 / 261 / 252 / 204 | **只用在 Seq3** |
| taxi_final / cop2_v2_noglasses | prop / character | 09-04 18:00 / 17:40 | 5 分鐘內 | 235 / 225 | 只用在 Seq3 |
| cop1、cop2、taxi_noroof(_v2)、driver2 | — | 08-26 至 09-04 | — | 57、30、28/24、2 | Seq3 |

- **Element 的生命週期很清楚**：
  - 第 1 版 Elements（08-20/21）服務 Seq2 和 root 測試。
  - 9 月初為 Seq3 重建第 2 版（`_v2`、`_final`、`_noglasses`）。Export 描述是俄文的「КАНОН（定稿）」說明，例如 taxi_final 是無頂、車號 667 的版本。
  - 15/17 個 Elements 在建立後 **1–60 分鐘內**就被 prompt 引用（例外是兩個 `auto:character`：cop1 約 2 天後、driver2 約 21 天後）。
  - 改版時直接換 UUID，是一種「Element 升版」的 revision（例：7d1fa77c → e0cd3c84，taxi_noroof_v2 → taxi_final，並加一句「严格保持此版车身造型…不使用其他出租车版本」；cop1 → cop1_v2：83c5d2ee → 55e368c1）。
- Seq4 和 Seq5 **完全不用 UUID**（0 段），只用 image/video slot。Element 系統只在 Seq2、Seq3（和少量 Seq1、root）使用。
- 未解析的 16 個（**全部首次出現在 08-20~28，位於 Seq1 和 Seq2/root**）。依 token 後面的描述推測角色（**inferred，不是解析**）：
  - Seq1（11 個）：女孩的弟弟、黑色長毛貓、貓籠、銀色硬殼行李箱、「MINI MACHO」玩偶禮盒、智慧手機、值機員、航站樓外景、值機大廳、值機櫃台區、行李寄存處。
  - Seq2/root（5 個）：vintage semi、白色 cab-over 箱型車、長鼻卡車、林間公路環境、綠丘公路環境。
  - 對應的 AD folder 都存在（Brother、Cat、Сheck_in_agents、Registration、airport）。
  - **Hypothesis**：這些是後來被刪除或改用一般上傳圖的 Elements，所以不在 17 個的 Export 裡。要證實需要 Elements 的刪除紀錄或上傳資產清單。
- 角色＋權限宣告（unique text 計）：
  - `<<<ref>>> — ROLE:` 寫法 96 段。
  - scope 子句（appearance only / 只取…不取…）245 段。
  - sole source of truth / 唯一来源 93 段。
  - 「100%匹配参考 / 100% match」573 段，是全量最常見的參照語。
- **新發現：參照強度百分比**。「只作约40%参考」這類寫法有 115 段（Seq3 107；例：50922fcb），並且把低模預演（previs / 低模预演 / animatic）當 video reference：295 段（Seq3 117、Seq4 112、Seq2 46）。用法是**指定參照該取多少、取哪一面**（構圖、相位點、時長），不是整段照抄。

---

## 4. Pipeline stages（`stages_*`）

| 階段（規則見 script 11） | placements | unique | 每段重抽 | 長度中位數 | canonical 中位數 | 中位日期 | 說明 |
|---|---|---|---|---|---|---|---|
| S0 root 測試 | 174 | 18 | 9.7 | 4,077 | 11 | 08-22 | 第一個全骨架 + Element 測試 |
| S1 Element 設計圖 | 4,008 | 193 | 20.8 | 2,423 | 0 | 08-27 | soul_v2 3,573，白底、單一主體、無標題 |
| S1b 短 edit 指令（<400 字） | 307 | 35 | 8.8 | 75 | 0 | 08-27 | 32/35 段俄文，seedream 289 |
| S3 動態壓測（Vid_Slop_Check 和 AD video） | 1,540 | 124 | 12.4 | 3,708 | 0 | 08-21 | 中文 34 段，最早開始 |
| S4i 鏡頭 keyframe image | 270 | 45 | 6.0 | 2,878 | 2 | 08-29 | seedream 239 |
| S4 Sequence 鏡頭 video | 7,618 | 733 | 10.4 | 6,387 | 4 | 09-01 | 截斷 1,065 plc |
| S5 regen / SH_ 修正 | 444 | 97 | 4.6 | 6,762 | 7 | 09-16 | 09-04 → 09-17；重抽次數最少 |

- AD image 的特徵（241 段 unique）：
  - white background 76、on its own 60、turnaround 59。
  - 俄文 edit 指令 36 段。
- **讀法**：
  - 動態壓測從第一天就開始，和 Element 建立並行。
  - Sequence 階段的 keyframe image（seedream）是**首幀定稿**用的。
  - regen 階段 prompt 更長、canonical 更完整，每段重抽次數也降到 4.6，代表到後期是「寫得更細、抽得更少」。

---

## 5. 鏡頭與動畫語法（`vocab_by_top_unique_*`、`phrase_counts_*`、`extra_patterns_*`）

| 類別（unique） | Seq1 (171) | Seq2 (143) | Seq3 (218) | Seq4 (281) | Seq5 (66) |
|---|---|---|---|---|---|
| lens mm / 角度° | 90 | 40 | 79 | **179** | 13 |
| handheld / documentary | 37 | 34 | 72 | **120** | 15 |
| locked-off / static | 56 | 2 | 60 | **138** | 18 |
| on twos / 一拍二 | 98 | 38 | **192** | 229 | 13 |
| key / rim / bounce 燈光 | 39 | **113** | 128 | 122 | 4 |
| aspect ratio | 140 | 38 | **204** | 193 | 49 |
| slop 詞 | 46 | 47 | 58 | 95 | 13 |

- 各 Seq 的語言風格：
  - Seq4：鏡頭規格最密，lens lock 147 段 unique，`HARD LOCK` 標題也都在 Seq4。
  - Seq3：on twos 192/218、aspect 204/218，最常寫「動畫影格 + 畫幅」。
  - Seq2：燈光模組比例最高（113/143），「单一光源」有 70 段。
- 其他慣用語：
  - real speed / 沒有慢動作：329 段。
  - smear frames / 涂抹帧：231 段。
  - Dutch angle / 荷兰角：132 段。
  - 「零台词 / no dialogue」：223 段（Seq3 108）。
  - 俄文台詞：49 段（例：值機員的「Ваш паспорт!」）。
- 直接點名片廠或片名風格（The Bad Guys、Spider-Verse、Arcane、Pixar…）有 68 段。有改版把片名刪掉、只保留可描述的動作規則（例：4bfc2fca → 33da0f75）。這是一種「把參照風格翻成可執行規則」的手法。
- 註：`dialogue_voice` 類別已移除 `line / vo / voice` 誤判；但「零台词 / no dialogue」也會命中，所以它代表「有提到台詞」，不代表「有台詞」。

---

## 6. 迭代行為（`batches_*`、`revision_pairs_*`、`revision_linediff_*`、`iteration_*`）

1. **批次重抽**：一次提交最多 4 個 output。
   - 同 folder 同一秒建立的 job 群大小分布：1 → 1,384、2 → 595、3 → 141、**4 → 2,841**，沒有大於 4 的群。
   - 以 3 秒為界的同文字批次：3,300 批中有 1,420 批是 4 張（43.0%）。
   - 同文字總重抽次數：1 次 142、4 次 167、8 次 157、12 次 200、16 次 80；最多一段 310 次。
2. **改版 vs 新草稿**：1,190 個「非該 folder 首版」的文字中，484 是改版（和前版 Jaccard ≥0.5，中位數 0.747），706 是新草稿（另一個鏡頭或重寫）。
3. **改版大小（484 對）**：

   | Seq | 對數 | 動到的句子 中位數（p25–p75） | ≤4 句 | 字元變動 中位數 | 長度變化 中位數 | 間隔中位數 |
   |---|---|---|---|---|---|---|
   | AD | 88 | 5（3–9） | 44% | 32.9% | +52 | 7.2 分 |
   | Seq1 | 56 | 11（6–27） | 18% | 33.0% | +98 | 13.3 分 |
   | Seq2 | 83 | 13（8–31） | 8% | 34.9% | +320 | 16.1 分 |
   | Seq3 | 90 | 6（5–19） | 24% | 32.7% | +30 | 18.4 分 |
   | Seq4 | 142 | 20（11–27） | 11% | 29.2% | +216 | 18.0 分 |
   | Seq5 | 21 | 3（1–5） | 71% | 15.7% | 0 | 12.1 分 |
   | 全部 | 484 | 11（5–24） | 22.7% | 31.6% | +121 | 15.0 分 |

4. **改什麼**（按改動句的關鍵字粗分，比例是含該類的改版對）：action/blocking 85%、negation/lock 84%、references 79%、camera 77%、lighting 77%、timing 64%。
   - 抽讀 6 對看到的典型改法：
     - 加一句新的「绝不…」鐵律（例：8a6f6ddc → e07105f2，加入「构图与形体必须保持三维进深」）。
     - 換 Element 版本。
     - 改 ACTION 時長（例：181e19e0 → 618a188b，0–5s → 0–20s）。
     - 交換 video slot 編號（11cc434f → 83f53916）。
     - 刪掉片名風格。
5. 選片訊號：favourite/liked 全為 0；folder 名稱有 `regen`、`REGEN`、`ReGEN Alibek`、`regen 2`、`SH_`（S5 共 444 plc）。**NOT_RUN**：成片 timecode 對位。

---

## 7. 16k 上限（`long_prompt_*`、`truncation_sensitivity_*`）

- 截斷：1,140 placements / 1,138 sources / **104 段 unique**，全部剛好 16,384 字元。
  - 依 placements：Seq4 417、Seq2 334、Seq1 244、Seq3 105、AD 40。
  - 依 unique：Seq4 46、Seq3 20、Seq1 17、Seq2 16。
- 最後看得到的段落：`SHOT n` 14、`HARD CUT` 13、`POSITIVE LOCKS/CONSTRAINTS` 合計 23、`AUDIO` 5。也就是說，多數截在鏡頭段中間，尾端的 AUDIO/STYLE/CONSTRAINTS 可能整段遺失。
- 長度組成（unique 的字元佔比）：
  - ≥12k 的 prompt：shot/action/timing 30.6%、references/identity 22.9%。
  - <4k 的 prompt：分別是 11.1%、21.5%。
  - 長度主要來自時間結構和參照宣告，不是形容詞。

---

## 8. 截斷尾巴若可得，哪些結論可能改變（SEQ video unique 828 段：726 complete、99 truncated）

| 指標 | complete 中的比例 | 全體下限（截斷視為沒有） | 全體上限（截斷視為有） | 風險 |
|---|---|---|---|---|
| AUDIO 段 | 83.6% | 81.9% | 85.6% | 低 |
| STYLE 段 | 66.1% | 62.9% | 70.2% | 中 |
| POSITIVE CONSTRAINTS/LOCKS | 22.2% | 22.1% | 31.5% | **中高** |
| LIGHTING 段 | 74.4% | 72.4% | 77.5% | 低 |
| canonical ≥10/13 | 26.9% | 27.6% | 35.6% | **中高** |
| 獨立 negative 段 | 1.1% | 1.0% | 13% | 理論上中，實際很低（complete 中只有 8 段） |

- 其他會受影響的結論：
  - 長 prompt 的真實長度和段落佔比（§7）。
  - 70/484 個改版對至少有一邊是截斷文字，改版大小可能被低估。
  - 尾端 constraint 區塊的否定句比例（§0 #4）。
- 不會受影響的結論：Reference 宣告位在開頭，所以 UUID/slot 統計基本上不受影響。batch=4、Element 生命週期、各 Seq 的開頭模板也都和尾巴無關。

---

## 9. 可重用的 prompt 設計 playbook（從證據蒸餾；每條附數字或例 ID；已抽象成 slot）

**P1. 先建最小 Element 組，再邊壓測邊補齊。**
- 做法：主角、主道具、主場景先做白底 turnaround 定稿圖，建成 Element，馬上拿去跑動態測試。其他角色等鏡頭需要時再補。
- 證據：girl、driver、taxi、highway 在 08-20 22:58–23:20 建立，23:21 就被第一個 ≥10 段的 prompt 使用；S3 中位日期 08-21 早於 S1 的 08-27。

**P2. 用 Element token 鎖身分，並為每個序列升版。**
- 做法：身分交給 Element（`<<<element>>>`），token 後面再寫 1–2 句外觀摘要。重大造型改變就建新版 Element（`_v2`、`_final`），並在 prompt 裡寫明「只用此版」。
- 證據：17/17 個 Elements 都被引用（4,179 plc）；v2 版只用在 Seq3；升版改版例：7d1fa77c → e0cd3c84。

**P3. 每個 reference 都宣告 role、scope、強度。**
- 寫法：`<<<ref>>> — {ROLE}: {摘要}. 只取 {構圖|姿態|相位點|外觀}，不取 {色調|構圖}. 參照強度 {≈40%|100%}.`
- 證據：scope 子句 245 段、100%匹配 573 段、百分比強度 115 段、sole source 93 段。

**P4. 用低模預演 video 當動作骨架。**
- 做法：把 previs 放進 `<<<video_1>>>`，寫明「相位點一一對應、時長按本時間軸拉伸、只作約40%參考」。
- 證據：previs 相關 295 段（Seq3 117、Seq4 112）；例：a469fc7b、83c5d2ee。

**P5. 骨架用 canonical 13 段，再加本序列的鐵律標題。**
- 做法：通用骨架是 SCENE CONTEXT → … → POSITIVE CONSTRAINTS。在前面加 1–3 個「本序列最容易崩」的 HARD LOCK 或 RULE FIRST 標題。
- 證據：≥10 段的 250 段；HARD LOCK 28 段（Seq4）；RULE FIRST 40 段；Seq3 中文「铁律」模板 9–11 段。

**P6. 限制集中寫在 lock 區塊，不寫獨立 negative prompt。**
- 做法：lock 區塊以正向的「必須成立」為主（約 2/3 句），必要時直接寫「绝不 / never」。
- 證據：negative 段標題 10/828；constraint 區塊中否定句佔 36.5%；no text/watermark 858 段。

**P7. 時間結構明確化，長度預算留給鏡頭和參照。**
- 做法：單鏡用 `BEAT n (t s)`；多鏡用 `SHOT n (t0–t1 s)` + `HARD CUT`。每個 prompt 控制在 ≤2–3 鏡，避免撞到 16k 截掉尾端 lock。
- 證據：≥12k prompt 中 shot/timing 佔 30.6%；104 段截斷多截在 SHOT/HARD CUT 中間。這是推論，建議**拆鏡**。

**P8. 一次 4 張，看結果再改。**
- 做法：每版提交 4 張（平台上限），看完再改一版。改版平均約 15 分鐘一次，每次動約 11 句，並以「加鐵律、改 blocking、改參照」為主。
- 證據：2,841 個 4-job 同秒群（79.1% jobs）；改版 484 對，中位數 11 句，+121 字元。後期 regen 每段只抽 4.6 次。

**P9. 把參照風格翻成可執行的規則。**
- 做法：不直接寫片名風格，改成描述動作節奏（例如 burst rhythm、smear frames、on twos）。
- 證據：片名風格 68 段，並有刪除片名的改版（4bfc2fca → 33da0f75）；on twos 282 段；smear 231 段。

**P10. 動畫語法寫進 prompt。**
- 做法：寫 animated on twos、real speed（沒有慢動作）、real weight、單一光源。
- 證據：on twos 588 段（vocab）、real speed 329、real weight 130、single light 192。

### 抽象模板 T-V2（Sequence video；slot 化，不是原文）
```
{SEQ RULE FIRST / XXX LOCK (HARD LOCK)}: {本序列最易崩的 1–3 條鐵律}
SCENE CONTEXT: {shot_id} {劇情目的} {情緒}
ACTIVE REFERENCES:
  <<<{element|image_k|video_k}>>> — {ROLE}: {外觀摘要}. Scope: {只取X，不取Y}. Weight: {≈40%|100% match}.
  <<<video_1>>> — previs: {相位點對應；時長拉伸到本時間軸}
LOCATION MAP / FIRST FRAME AND SPATIAL BLOCKING: {左右前後；首幀定稿}
FORMAT MODE: {single take | SHOT n with HARD CUT}; {aspect}; {duration}; real speed
OPTICS / CAMERA: lens lock {°|mm}; {locked-off | handheld | tracking | Dutch}
ACTION TIMING: BEAT n ({t}s) … | SHOT n ({t0–t1}s) … HARD CUT …
PHYSICS: real weight …   LIGHTING (LOCKED): single source …   AUDIO: SFX only / 零台词 | {一句台詞}
STYLE: stylized 3D + watercolor surface, animated on twos, smear frames
POSITIVE CONSTRAINTS: {必須成立的 lock；必要時寫 never}; no text / watermark
```

---

## 10. 待辦（PARTIAL 的原因）

1. 1,138 個截斷 sources 的尾端：MCP 上限是 16,384，只能從官方完整 export 補（若平台提供）。在那之前保持 **BLOCKED**。
2. 16 個未解析的 UUID：需要被刪除 Elements 的紀錄或上傳資產清單。
3. 成片選片：storyboard PDF 已在 `official_export_20261130/`，但 timecode 對位 **NOT_RUN**。
4. 作者歸屬：Export 的 Author 欄位只有 `frankmuqit`，無法判斷中文和英文模板是否出自不同作者。

## 11. 檔案與重跑

- 腳本（依序執行，預設讀 `snapshot/corpus_full_v2.jsonl`，輸出到 `stats_v2/`）：
  `scripts_v2/01_snapshot_v2.py` → `02_profile` … `09_misc_checks`（v1 腳本的 v2 副本，已修正）→ `10_refs_elements` → `11_stages_batches_evolution` → `12_patch_linediff` → `13_revision_pairs` → `14_extra_patterns` → `15_module_reuse_unique` → `16_lang_constraint_periods` → `17_constraint_block_polarity`
- v2 的修正：
  - 以 folder_id 分組：80 folder = 80 leaf；重名 path 會加 `[fid8]`。
  - dialogue 和 negation 的 regex 修正。
  - `04` 的 Jaccard 改用 unique text 計算。
  - 新增正確的改版配對（`13`）。
- `stats_v2/H05_full_v2_findings.json`：機器可讀的結論和判定。
- v1 的 `scripts/`、`stats/`、`snapshot/` 都保持原樣。`snapshot/` 含 prompt 原文，**不打包、不上傳**。
