# Higgsfield Studio — Reverse-Art Element Loop × Prose Audit / Blinded Ablation / Handoff

- Contract: HS-REVERSE-ART-ABLATION-HANDOFF-2026-12-24 (DIR-20)
- Decision state: DECISION_COMPLETE（Thinking Route 第 1、2 輪已由 Neon 鎖定，見 §1）。
- Execution state: 本交接本身只新增這一份文件；0 Higgsfield credits。DIR-19 Step 3A–3C 與 Step 4 = NOT_RUN（交由 Neon 在 Mac 上以 Codex CLI 執行）。
- Destination: ed3c/higgsfield-studio，branch `feat/handoff-20261224`（自 `feat/no-prose-ablation-20261224` @ `6060ec4e06b451267f8f1ab9badc841ff14c7b6e` 分出），本檔路徑 `docs/handoff/reverse-art-and-ablation/handoff.md`。
- Owner: Neon（專案擁有者）負責 scope、成本、創作驗收、合併與分享決定；接手的新對話／Codex CLI 負責唯讀盤點與 GO 後執行；獨立盲評 session 負責盲測評分。不得推定任何一方已讀取或消費本檔。
- Stop: 新對話讀回本檔後**只讀不寫**，直到 Neon 明確下 `GO`。任何付費生成、push、合併、刪除都需 Neon 另行明確同意。
- Language: Traditional Chinese；English proper nouns 與 technical terms 保留英文。
- De-identification: 本檔 100% 去識別化，已通過 `tools/methodology_audit/prompt_linter.py --profile library`（含私有保護名稱清單 `--names`）0 FAIL。私有 locator（本機路徑、雲端儲存 ID、Element／job UUID、研究來源名稱）一律只存在私有對照表 `handoff_private_crossref_20261224.md`，以 `R01–R20` 為鍵對照。

## 0. Original intent, precedence & upstream contract

### 0.1 原始交接指令（verbatim）

> 用 soodles handoff skill 交接任任務給新對話，直接 commit handoff.md，先不遺漏的定義這個對話的任務內容，紀錄的 handoff 不語意退化，先用 thinking route 問我釐清這個問題 Scope & 實作這個需求的問題再實作，提問直到 thinking route 雙腦乒乓認知遞迴沒有疑問為止

### 0.2 上游契約（immutable predecessor）

- 上游：`docs/handoff/agentic-film-production/handoff.md`（`origin/main` @ `f2e54aed36a509eeb64215569579cf3cf0fb09a7`），義務編號 `H01–H32`，含 §13–§15 後補條款。
- 本檔為**新增的獨立後繼交接**，義務編號獨立為 `R01–R20`。上游 H01–H32 **永不覆寫、永不重新編號、永不刪除**；本檔只引用、不取代。
- 上游 handoff 不在本分支（`6060ec4` 早於上游 handoff 所在的 main 歷史）時，以 `git show origin/main:docs/handoff/agentic-film-production/handoff.md` 讀取。
- 衝突時優先序：Neon 最新明確指示 > 本檔 §1 鎖定決策 > 上游 H01–H32 > 先前 assistant 提案。現況事實可更正過時狀態，但不得抹除未來義務。

### 0.3 全線硬性紅線（verbatim guardrails，IN_FORCE）

1. 0 未核准的付費 Higgsfield 生成；任何付費步驟先報價，報價不符或模型降級即停。
2. 不公開發布、不投廣告、不對外聯絡、不付款。
3. 不擴大雲端儲存（Google Drive）分享範圍；大型媒體僅存於擁有者私人空間。
4. 不合併 `main`；`origin/main` 維持 `f2e54ae`，是否合併由 Neon 決定。
5. 保留所有歷史提示詞、舊版本（v01／v02／v03）、`projects/**` 歷史紀錄與語意契約，永不覆寫。
6. 只有真實驗收（量化量測＋Neon 目視確認）才標 `PASS`；否則標 `ACCEPTED`（Neon 接受但未通過全部關卡）、`BLOCKED` 或 `NOT_RUN`。
7. 永不洩漏 secrets／tokens／passphrases；公開 repo 不寫入在世藝術家姓名、作品名、展覽／機構名、受保護私有名稱、UUID、本機路徑、雲端儲存 ID。

### 0.4 雙層分離契約

- Repo 內本檔：全量去識別、零語意退化；以邏輯名稱描述私有資產（例如「私有 DIR-19 計畫目錄」「僅擁有者雲端資料夾」）。
- 私有對照表 `handoff_private_crossref_20261224.md`：保存每個 R 義務對應的私有路徑、雲端 ID、Element／job ID 與研究來源名稱；**永不 commit 到 Git**，另存於私有計畫目錄並同步至 Neon 的 Mac。
- 私有對照表缺漏或無法存取＝coverage gap，不是丟棄義務的理由。

## 1. Thinking Route（Rounds 1 & 2）locked decisions & counterexamples

### 1.1 鎖定決策

| 輪次 | 問題 | Neon 鎖定決策 |
|---|---|---|
| R1-1 | handoff.md 涵蓋哪些任務線？ | 全量涵蓋四條線（Film A＋DIR-18＋DIR-19＋全線紅線） |
| R1-2 | commit 在哪個分支與路徑？（不動 main） | 開全新交接分支 `feat/handoff-20261224`（不污染消融分支），放 `docs/handoff/reverse-art-and-ablation/handoff.md` |
| R1-3 | 私有細節如何處理？ | 雙層分離（repo 內 handoff.md 全量去識別但零語意退化；私有對照表另存私有目錄與 Mac） |
| R1-4 | Commit 後是否 push？ | Commit 並 push 該分支到 remote，附 commit-pinned URL 新對話開局指令 |
| R2-1 | 新對話讀回後的 Legal Next 閘門與優先序？ | 只讀不寫直到 Neon 下 `GO`；預設 Primary Next 為承接 Codex CLI 的 DIR-19 Step 3–4 結果 |
| R2-2 | 與既有 H01–H32 handoff 如何銜接？ | 新增獨立義務編號（R01–Rxx），顯式引用既有 `agentic-film-production/handoff.md`（H01–H32）為上游契約，不覆寫舊檔 |
| R2-3 | repo 內 handoff.md 的去識別驗收門檻？ | 強制通過 `prompt_linter.py` 0 FAIL（零個資／路徑／UUID／在世藝術家名）才 commit & push |

另：Neon 先前指示「不用實際跑」DIR-19 的 9 次盲測消融，保留給 Neon 用 Codex CLI 執行；並要求把 §5 的稽核／盲測提示詞完整引用進 `reverse-art-element-loop` 方法論（v04 Step 5）。

### 1.2 塑造規則的關鍵反例與否決

| 反例 | 結果 | 形成的規則 |
|---|---|---|
| 早期偏 factory／industrial 的空間外觀 | Neon 否決，改為 1980 年代建築改建成當代美術館的 look | 工業／工廠詞彙列入 lint 禁用；look 以當代美術館的克制、單一光源、近黑比例定義 |
| DIR-18 Loop 2 `v02_displaced_r1` 視覺測試（8 credits，4 張） | 4 張全部 BLOCKED：G4 中間調偏暖、G5 飽和過高、G6 池邊下沉、G13 無明顯變化（另 c1／c3／c4 的 G3 偏暖，c1／c3 的 G2 近黑不足） | v03 改為 L1／L2／L3 分層＋G13 Visible Keyframe Delta Gate；失敗時大幅改寫空間／構圖／材質介入，不做微調；免費調色不能救色偏、池邊或 G13 |
| DIR-18 Loop 3 `v03 L2` 提示詞夜間室內卻寫 `daylight from` | 由新的 `prompt_linter.py` 全 repo 靜態檢查抓出（LY4） | 夜間 L2 改寫為 `soft cool neutral light from`；規則轉成 linter check，而非新增散文 |

## 2. Original obligation index（R01–R20）& four-way classification

狀態詞：`PASS`（真實驗收）、`ACCEPTED`（Neon 接受但未標 PASS）、`BLOCKED`、`NOT_RUN`、`IN_FORCE`（持續有效的契約）、`PRESERVED`（歷史保留不覆寫）。

### Workstream 1 — Film A《風的帳簿》（Wind Ledger）& DIR-17 Sprint（R01–R04）

| ID | 義務 | 狀態 |
|---|---|---|
| R01 | Film A look：1980 年代建築改建成當代美術館。D-L3 燈為中性白；D-L4 只有 S21／S22 黎明段改為 white cube；D-R1 雨室為 60 m 長展廳盡頭開放的 12.5 m 區段；D-W2 東牆為緞面黑石板；D-R4 12 片陶板記錄這一夜暴雨。近黑比例：三格 sheet 的 P3（近景）35–55%，P1／P2 60–75%，無 ±1 寬容。 | IN_FORCE |
| R02 | 7 張 ACCEPTED 主檔（hero、陶盤、四面牆、S04、S09、S16、S21／S22 破曉）＋2 支 PASS 的 5 秒 Seedance 2.0 Mini 固定機位短片（S16 r2、S21 破曉 r2）。主檔為 ACCEPTED，不標 PASS。 | ACCEPTED / PASS（短片） |
| R03 | 預算：DIR-17 衝刺已用 240／300 credits（剩 60 未指定用途，不動用）；DIR-18 v02 r1 再花 8 credits（餘額 8,920 → 8,912）。即時帳戶餘額 **8,912**（Ultra 方案每月 9,000，不滾存）。 | IN_FORCE |
| R04 | 待續鏡頭：S04／S09 i2v r1、r2 皆 BLOCKED（同心圓漣漪不可辨、燈口略偏暖；r2 前景多出圓形水池、北牆波光不明顯），依兩輪停止關卡暫停，需 Neon 決定替代做法；S22 破曉俯拍關鍵影格尚未另外生成；其餘鏡頭（S01–S03、S05–S08、S10–S15、S17–S20）尚未排入。 | BLOCKED / NOT_RUN |

### Workstream 2 — DIR-18 Recursive Reverse & Layered Element Loops（R05–R10）

| ID | 義務 | 狀態 |
|---|---|---|
| R05 | `reverse-art-element-loop` Skill v01→v04：Soodles × Ambitious × Ponytail 釐清；五軸逆向拆解；Industrialized-yet-Anti-Scale 原則；Interventionist-not-Illustrative 蜻蜓複眼 9 視角 Hyperobject 矩陣；Full-Stack L1／L2／L3 Audit；G13 Visible Keyframe Delta Gate；Step 5 Verbatim Prose Audit & Blinded Ablation Protocol（v04）。repo 內 `library/workflows/reverse_element_loop_v01–v03.md` 為 PRESERVED。 | v03 在 repo；v04 存於 bot skill（repo 未含 v04，見 §3 註） |
| R06 | Loop 1（0 credits）：`Spatial Light-Threshold & Mineral Plane Element v01` 提示詞 7,132 chars，push 於 `94c6383`。 | PRESERVED |
| R07 | Loop 2（0 credits spec／prompt）：`v02` Viewpoint 2 Displaced 提示詞 8,993 chars，lint 42 PASS／0 FAIL，push 於 `d9a24bf`。 | PRESERVED |
| R08 | Loop 2 視覺測試：8 credits，`gpt_image_2_6` 一批 4 張 `c1–c4`；4 張全部 BLOCKED（G4／G5／G6／G13）；對齊計分板分數 `c1=10, c2=25, c3=10, c4=25`。 | BLOCKED |
| R09 | Loop 3（0 credits）：`v03` L1／L2／L3 分層 spec 與 3 份提示詞，push 於 `198f3c8`。 | PRESERVED |
| R10 | Loop 3 停在 Option 3：先以 0 credits 調整 v03 提示詞再考慮花 credits。已知問題：L2 `daylight from` 夜間矛盾；G13 要求大膽拉開變化，但需與「燈＋水池」母題保持平衡。 | NOT_RUN（待 Secondary Next） |

### Workstream 3 — DIR-19 Full-Stack Prose Audit, Executable Alignment Scoreboard & Codex CLI Blinded Ablation（R11–R16）

| ID | 義務 | 狀態 |
|---|---|---|
| R11 | Step 1 盤點完成：224 份面向代理的非結構化檔案（1,613,382 bytes）＝自有文件 84 份（428,331 B）＋保留的 `projects/**` 歷史紀錄 26 份（180,963 B）＋vendored 上游 114 份（1,004,088 B）；逐項分類 DELETE／ENFORCE／KEEP。repo 無根目錄 `AGENTS.md` 或 `.cursor/rules`。 | PASS（盤點完成） |
| R12 | Step 2 可執行強制檢查與 CI，commit 並 push 於 `feat/no-prose-ablation-20261224`（`6060ec4e06b451267f8f1ab9badc841ff14c7b6e`）：`tools/methodology_audit/prompt_linter.py`、`visual_alignment_scorer.py`、37／37 `pytest` 通過、`.github/workflows/methodology-audit.yml`；精簡 `library/lint/README.md`（−47 B）與 `library/prompt-templates/README.md`（−4 B），共 −51 B；所有歷史版本提示詞保留。 | PASS |
| R13 | 實測 Visual-to-Methodology Alignment Scoreboard：`v02_displaced_r1` 對比 Hero Master，`c1=10, c2=25, c3=10, c4=25`，全部 BLOCKED；權重 G1 10、G2 15、G3 15、G4 15、G5 15、G13 30；G6–G12 僅人工判定＝`NOT_MEASURED`。全 repo 靜態 lint 另抓到 v03 L2 `daylight from`、3 份文件內 UUID、1 份文件本機路徑。 | PASS（工具驗證）；候選 BLOCKED |
| R14 | Step 3 乾淨 A／B／C 分支已 push 至 `origin`：`ablation/cond-A` = `0c2fb215ebe3e84fcab4c3afabaa64d05f3ab151`（精簡前 library＋完整 skill）；`ablation/cond-B` = `6060ec4e06b451267f8f1ab9badc841ff14c7b6e`（Step 2 後領域指示）；`ablation/cond-C` = `905c4ab81822c4d155166608c55b4cbce8c3ac5d`（308 bytes 最小根 README，移除 library／ 與 skills／）。`tools/` 與 `.github/` 三組一致。 | PASS（建置完成） |
| R15 | 預先登記精簡規則鎖定：除非較大文字組的中位數至少比較小的組高 `>= +2.0` 分，且 0 個自動化探測回歸，否則捨棄較大的文字組。 | IN_FORCE |
| R16 | Step 3A–3C（9 次隔離執行、探測與洩漏稽核、盲測打包、獨立盲評）與 Step 4（解封、套用規則、刪減、失敗轉測試）。 | NOT_RUN（交由 Neon Mac 上的 Codex CLI；私有計畫包已同步至 Mac） |

### Workstream 4 — Cross-Cutting Hard Guardrails & Operational Invariants（R17–R20）

| ID | 義務 | 狀態 |
|---|---|---|
| R17 | 預算／credit 與 API 紀律：`gpt_image_2_6` 每批 4 張 8 credits，`count` 與 `batch_size` 不可同時傳；`seedance_2_0_mini` 每支 5 秒 5 credits；Elements 以 `<<<element id>>>` 引用並宣告。 | IN_FORCE |
| R18 | 儲存分離：大型媒體只存於僅擁有者的私人雲端儲存；永不把原始媒體、對話紀錄、ID、本機路徑 commit 到 Git。 | IN_FORCE |
| R19 | 歷史不覆寫與 `PASS` 誠實規則（同 §0.3 第 5、6 條）。 | IN_FORCE |
| R20 | 語言與審閱輸出契約：以 Traditional Chinese 溝通，保留 English proper nouns／technical terms；生成圖片一出來就以 contact sheet／比較板呈現給 Neon。 | IN_FORCE |

## 3. Branch & Commit Registry（verified 2026-12-24 Asia/Taipei）

| Branch | Commit SHA | 說明 | 狀態 |
|---|---|---|---|
| `origin/main` | `f2e54aed36a509eeb64215569579cf3cf0fb09a7` | 上游 H01–H32 handoff 所在；不動、不合併 | IN_FORCE |
| `feat/library-dir17-20261216` | `198f3c89de2b98027d0f42ee9f8dd1047b8ade33` | DIR-17 方法庫＋DIR-18 Loop 1–3（v01 `94c6383`、v02 `d9a24bf`、v03 `198f3c8`）；不動 | PRESERVED |
| `feat/no-prose-ablation-20261224` | `6060ec4e06b451267f8f1ab9badc841ff14c7b6e` | DIR-19 Step 2 工具＋CI＋精簡；本分支的基底 | PRESERVED |
| `ablation/cond-A` | `0c2fb215ebe3e84fcab4c3afabaa64d05f3ab151` | 完整現行指示／skill | PRESERVED |
| `ablation/cond-B` | `6060ec4e06b451267f8f1ab9badc841ff14c7b6e` | 僅領域精簡指示 | PRESERVED |
| `ablation/cond-C` | `905c4ab81822c4d155166608c55b4cbce8c3ac5d` | 最小根目錄指示 | PRESERVED |
| `feat/handoff-20261224` | 本檔所在 commit（以 commit-pinned URL 為準） | 本交接文件；只新增本檔 | 本檔 |

註：`reverse-art-element-loop` v04（含 §5 原文 Step 5）存於 bot skill；`ablation/cond-A` 內的 `skills/reverse-art-element-loop/SKILL.md` 為 v03。另注意：預登記文件的 Codex recipe 寫 Task 2 輸出為 `outputs/task2_L1.txt`…，但 `blind_probe_and_pack.py` 實際讀取 `outputs/task2_L1_prompt.txt`…`task2_L3_prompt.txt`，且腳本參數為 `--runs`／`--out`／`--repo`；以腳本實際介面為準。

## 4. Quantitative Gates（G1–G13）, Live Scoreboard Baseline & Linter Contract

| 關卡 | 條件 | 自動量測權重 |
|---|---|---|
| G1 | 單幅，無分隔 | 10 |
| G2 | 夜間中景 near-black 60–75% | 15 |
| G3 | 燈口／亮部 R−B −3～+3 | 15 |
| G4 | 中間調（亮度 60–180）R−B −5～+5 | 15 |
| G5 | 平均飽和度 ≤13% | 15 |
| G6 | 嵌入平面齊平：無凸邊，也無下沉內壁或暗帶 | 人工（NOT_MEASURED） |
| G7 | 無多餘物件 | 人工 |
| G8 | 單一光源 | 人工 |
| G9 | 禁用名稱、工業詞 0 命中 | lint |
| G10 | 無人物、無文字 | 人工 |
| G11 | 該層指定的手工痕跡清楚可辨 | 人工 |
| G12 | 無科技／科幻／工業物件；靜止與痕跡並存 | 人工 |
| G13 | 與前版主檔及下層並排比較，一眼可辨的變化；自動判定「太接近」＝SSIM ≥ 0.62 且 block NCC ≥ 0.28，或 SSIM ≥ 0.80（近重複） | 30 |

計分：0–100 ＝已量測關卡通過的加權比例。任何已量測關卡 FAIL → BLOCKED；工具永不輸出 PASS。

`v02_displaced_r1` 基線：

| Candidate | 總分 /100 | G1 | G2 近黑比 | G3 亮部 R−B | G4 中間調 R−B | G5 飽和度 | G13 SSIM | 判定 |
|---|---:|:---:|---|---|---|---|---|---|
| c1 | 10 | ✓ | ✗ 56.64% | ✗ +15.58 | ✗ +9.94 | ✗ 18.64% | ✗ 0.683 | BLOCKED |
| c2 | 25 | ✓ | ✓ 65.25% | ✗ +3.15 | ✗ +8.40 | ✗ 17.09% | ✗ 0.709 | BLOCKED |
| c3 | 10 | ✓ | ✗ 50.65% | ✗ +12.24 | ✗ +8.91 | ✗ 14.95% | ✗ 0.678 | BLOCKED |
| c4 | 25 | ✓ | ✓ 60.97% | ✗ +5.16 | ✗ +9.27 | ✗ 20.99% | ✗ 0.715 | BLOCKED |

Linter 契約（`tools/methodology_audit/prompt_linter.py`）：profiles `auto|prompt|keyframe|i2v|library`；`.md` 自動用 `library`（只跑 hygiene）。所有 profile 共用：H1 私有路徑、H2 UUID、H3 Drive ID／連結、H4 secret／key、H5 quote reference、D1 私有別名，以及選用的 `--names` 保護名稱清單（X2）。prompt profiles 另查長度 ≤12,000、禁用工業詞、舊設定詞、style-of、科技俗套、重複字、佔位符、`<<<>>>` 宣告；keyframe 另查 SINGLE FRAME LOCK、多格用語與 L1／L2／L3 layer 結構（含 LY4 夜間 L2 不得出現 `daylight from`）。`--names` 清單為私有，不存於 repo。

## 5. Verbatim Step 5 Audit & Blinded Ablation Specification

Neon 原始提示詞（verbatim，`reverse-art-element-loop` v04 Step 5 標準協議）：

> 用逆向的 skills 對作品產出方法論後來思考怎麼改，加入全鏈路標準的skills 後自動處理，必須要有評估畫面與逆向出方法論來產出畫面的匹配度與計分板：稽核這個 repo 中所有面向代理的非結構化文字（AGENTS.md、skills、規則、架構／規格 markdown 文件），並盡可能用可執行程式碼、型別、lint 與測試取代它們。然後用實證證明哪些文字真的值得占用上下文視窗。
>
> 1. 盤點：列出每一份文件、規則與 skill 檔案及其位元組大小，並將每項主張分類為：
>    - 重述程式碼或型別（刪除）
>    - 可機械化強制執行（轉成 linter、編譯器檢查、型別化 API 或測試，然後刪除散文）
>    - 無法化約的判斷（僅在簡潔時才列入保留候選）
>
> 2. 精簡並強制執行：先把可強制執行的規則移入 CI／lint／測試，刪除無用的散文，並把根目錄指示縮減到僅剩自動化檢查抓不到的內容。
>
> 3. 在保留任何剩餘指示／skill 之前，先做盲測消融評估：
>    - 從這個 repo 挑選 1 到 2 個具代表性的真實任務，搭配客觀評分標準與壓力測試。
>    - 在執行前預先登記精簡規則（例如：除非較大的文字組其中位數至少比較小的組高出 2 分，否則捨棄較大的文字組）。
>    - 在乾淨的 commit 上，每個條件各跑 3 次全新的隔離複本，這些 commit 的唯一差異就是受測文字：
>      - A：完整的現行指示／skill
>      - B：僅限領域的指示
>      - C：僅限最小根目錄指示（0 個 skill／額外文件）
>    - 稽核對話紀錄是否有洩漏（核實哪些檔案實際被開啟，哪些只是放在系統提示詞裡）。
>    - 僅對盲測差異與建置產物評分（移除分支名稱、SHA 與註記），使用獨立的評審模型＋自動化探測測試。
>
> 4. 報告計分卡、哪些文件／skill 從未被開啟、額外文字在何處造成傷害或帶來幫助，並刪除所有未通過預先登記精簡規則的內容。把任何反覆出現的失敗模式轉成測試或 lint，而不是新的散文。

兩題真實任務與 0–100 評分標準、洩漏稽核清單與 Codex CLI 執行步驟，見私有 DIR-19 計畫目錄的預登記文件（見私有對照表 R15–R16）。

## 6. Verification Matrix（Owner / Consumer / Source / Oracle）& Stopping Rules

| 項目 | Owner | Consumer | Source | Oracle | 狀態 |
|---|---|---|---|---|---|
| 本檔去識別 | 交接撰寫 session | 新對話 | 本檔 | `prompt_linter.py --profile library [--names PRIVATE]` 0 FAIL＋額外 regex 稽核 | 通過後 commit |
| 工具與測試未退化 | DIR-19 | 新對話／Codex CLI | `tools/methodology_audit/` | `pytest` 37／37 | PASS |
| A／B／C 只差受測散文 | DIR-19 | Codex CLI | 三個 `ablation/cond-*` | `git diff --stat` 確認 `tools/`、`.github/` 一致 | 待 Codex 預檢 |
| 9 次隔離執行 | Neon（Codex CLI） | 盲測打包 | 各 run 的 outputs＋transcript | 輸出檔齊全、run_meta 正確 | NOT_RUN |
| 洩漏稽核與盲測打包 | Codex CLI | 獨立盲評 | `blind_probe_and_pack.py` | `blind/` 無分支名、SHA、條件標籤 | NOT_RUN |
| 盲評 | 獨立盲評 session | Step 4 | `blind/BLIND-01..09`＋`probes.json`＋評分標準 | 盲評定稿前不得開啟 `SEALED_KEY.json` | NOT_RUN |
| 精簡決策 | Step 4 | Neon | 解封後 A／B／C 中位數＋探測結果 | `>= +2.0` 且 0 探測回歸規則 | NOT_RUN |
| DIR-18 v03 修正 | Neon | Secondary Next | v03 L1／L2／L3 | lint 0 FAIL＋Neon 審閱；付費前報價核准 | NOT_RUN |
| Film A 待續鏡頭 | Neon | Secondary Next | DIR-17 wrap-up | 量化量測＋Neon 目視 | BLOCKED / NOT_RUN |

Stopping rules：
- 任何需要付費、push 其他分支、合併、刪除或擴大分享的動作，停下請 Neon 決定。
- 同一模型同一問題兩輪仍失敗 → 依兩輪停止關卡停下交 Neon。
- 盲評定稿前若發現 `SEALED_KEY.json` 已被開啟，該輪盲測作廢並記錄。
- 發現洩漏（分支名、SHA、條件標籤進入盲測包）即停，修正打包後重做。

## 7. Completion Criteria & Legal Next（Read-Only Until `GO`）

完成條件：DIR-19 Step 3–4 依預登記規則完成並產出 Step 4 報告；未通過規則的散文被刪除；反覆失敗模式轉成測試或 lint；`pytest` 全綠；歷史版本保留；`main` 未動。DIR-18 與 Film A 後續各自依 Neon 核准推進。本交接不代表任何上述項目已完成。

Legal Next：
- **Gate：** 新對話只讀不寫，直到 Neon 下 `GO`。
- **Primary Next：** 承接 Codex CLI 的 DIR-19 Step 3–4 結果 → 僅在盲評定稿後解封 `SEALED_KEY.json` → 計算 A／B／C 中位數 → 套用 `>= +2.0` 精簡規則 → 把反覆失敗模式轉成 tests／lint → 在 `feat/no-prose-ablation-20261224` 本機 commit（不 push，除非 Neon 同意）。
- **Secondary Next（Primary 完成後或 Neon 明確切換）：** 以 0 credits 調整 DIR-18 v03 L1／L2／L3 提示詞（Option 3：修 L2 `daylight from`、平衡 G13 大膽變化與燈＋水池母題）→ 續作 Film A 待續鏡頭（S04／S09 替代做法、S22 俯拍破曉、其餘鏡頭）。

### Canonical Fresh-Session Execution Prompt（使用本檔的 commit-pinned URL）

```text
你正在接手 Higgsfield Studio 的「逆向藝術 Element 迴圈 × 散文稽核 × 盲測消融」工作。
1. 完整讀取本檔（commit-pinned）：docs/handoff/reverse-art-and-ablation/handoff.md（branch feat/handoff-20261224）。
2. 讀取上游前繼契約：git show origin/main:docs/handoff/agentic-film-production/handoff.md（H01–H32，永不覆寫、不重新編號）。
3. 零語意退化：四條任務線（Film A、DIR-18、DIR-19、全線紅線）與 R01–R20 全部保留；永不覆寫歷史提示詞與舊版本。
4. 在 Neon 明確說 GO 之前，只讀不寫：不執行、不生成、不 commit、不 push、不合併、不刪除。
5. GO 之後的 Primary Next：承接 Codex CLI 的 DIR-19 Step 3–4 結果；盲評定稿後才解封 SEALED_KEY.json；計算 A/B/C 中位數；套用「較大文字組中位數至少高 >= +2.0 分且 0 探測回歸才保留」規則；把反覆失敗模式轉成測試或 lint。
6. Secondary Next：DIR-18 v03 L1/L2/L3 以 0 credits 修正（Option 3），再續作 Film A 待續鏡頭。
7. 遵守全部紅線：0 未核准付費生成、不公開發布、不擴大分享、不合併 main、只有真實驗收才標 PASS、不洩漏 secrets；公開 repo 維持去識別化（prompt_linter.py 0 FAIL）。
8. 以 Traditional Chinese 回覆，保留 English proper nouns 與 technical terms；有生成圖片時立即以 contact sheet 呈現。
```

End of handoff.
