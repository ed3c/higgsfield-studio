# Passport Rush 前置條件簡報（prerequisites brief）— 2026-11-30

本檔為新檔，不覆蓋既有紀錄。S1 的 V2 審查已於 2026-11-28 結案；PR #13 已合併至 `main`（`4fb903e`）。依 handoff HF-Q02，Passport Rush 是獨立研究案例與 ground-truth-supported benchmark，不得用 S1 結果代替。

範圍：H03（Full Project 研究）、H04（對齊 film、breakdown、original prompts、Elements 與 assets），以及下游 H05（方法論逆向）、H21（Elements-first 身份一致性）、H28（independent Oracle、Fresh Student、Holdout、Regression）。

本輪為唯讀整理。沒有 Higgsfield 生成、沒有消耗 credits、沒有下載 Passport Rush MP4、沒有公開發佈、沒有擴大 Drive 分享、沒有合併、沒有新的審查輪次。未驗證項目維持 NOT_RUN、UNKNOWN 或 BLOCKED。

Higgsfield MCP：本輪只做 schema 查詢（`GetDynamicTools`，namespace `user-Higgsfield`：目錄搜尋、`list_projects`、`get_project_publication`）。**沒有呼叫任何 MCP 工具**，包括 `list_workspaces` / `list_projects` / `get_project*`。2026-11-26 已記錄的 `list_projects(search="Passport Rush")` 回 0 筆，本輪不重跑。Schema 仍要求 `workspace_id`（`list_projects`）以及 `workspace_id` + `project_id` UUID（`get_project_publication` 等）；沒有讀取他人公開 Cinema publication 的方法。公開的 `publication_id` 不等於 workspace `project_id`，不得拿來猜呼叫。

---

## 1. 已經有的證據

下列為已取得或已記錄的事實；雜湊為獨立重算（本輪）。公開 Git 只收 schema 層計數與雜湊；含可能非公開文字的完整 inventory、CSV、prompt 全文留在 box 私有目錄。

### 1.1 Publication 與成片 metadata

| 欄位 | 值 | 證據 |
|---|---|---|
| 公開 URL（canonical） | https://higgsfield.ai/@higgsfield.studio/projects/passport-rush | handoff §14；§3 另保留歷史 localized URL |
| `publication_id` | `5faf8c98-ab7b-4195-bfb6-073a6e985785` | `runs/2026-11-26-go/passport_rush_inventory_2026-11-26.json` sha256 `5e67c6d3032e43f21160204ce3d7c1d4daba89dc7710714e36dcedc1fcffa279`（與私有 `passport-rush/inventory_full_html.json` 位元組相同） |
| 標題 / 類型 | Passport Rush / film | 同上 |
| `created_at` | 2026-09-25T13:27:41.531937Z | 同上 |
| 公開作者 | `higgsfield.studio` | 同上 |
| `snapshot_folder_id` | `cc812686-3e0a-4334-aa24-f50eba31f56d`（source/root folder = null） | 同上。Full-project 瀏覽 URL 的 `projectId` 亦為此 ID（私有 browser readout） |
| `showPrompts` / `showCanvas` | true / true | 同上 |
| `license` | **null** | 同上；rights = UNKNOWN |
| 成片 asset | id `29e131bd-0ff6-4edd-ac17-d427c8ef3be7`；287.541667 s（約 4:47）；1920×1080；HLS + MP4 locator | 同上 `items[0]`；`bytes_obtained=false` |
| MP4 HEAD（未下載內容） | HTTP 200、`video/mp4`、17,401,468 bytes、Last-Modified 2026-09-28 19:18:44 GMT | `runs/2026-11-26-go/PASSPORT_RUSH_S5_2026-11-26.md` sha256 `1726161006630c1ad695b04208032439b2aad186087bd9f59e1f53bdb1a25e30` |
| `/full-film`（`featuredEpisodeSlug`） | HTTP 404 | 同上 |
| 公開 HTML | `0928a76f.html` sha256 `1137454d3ef2d47ee504a5e845e12794f332acecb3de2470533f0a556cb7f5e4`；`43ce8802.html` sha256 `a957612b06c7aa348e0b8807a5dc8b10781814dabbee250ed4f8103894c05cce`；SSR 片段 sha256 `fe7a3aa8b15da6436f081d79510c7efe30fa661a967ff73f948f7cb03f3c8f2e` | box 私有 `afp-private/passport-rush/http/`；未入 Git |

SSR 裡的平台計數（views「0」、Credits spent「0」、Size「0 B」）與 2026-11-26 桌面瀏覽所見（views 47,771、Credits/Size 顯示「—」）不一致，均未獨立驗證。

### 1.2 17 個 Elements（metadata only）

Owner 於 2026-11-27 從瀏覽器匯出 CSV（未按 Download 媒體）：

| 檔案 | sha256 | 列數 |
|---|---|---|
| `afp-private/passport_rush/elements_all_20261127.csv` | `9159d6c05f18a6369a0dcd05b82f0b7569b7996ea4d1a62b46cb075f19b89174` | 17 |
| `afp-private/passport_rush/elements_props_20261127.csv` | `94a1f256f8abe8ee28902fc58a44c7248162f001779266956b4e5ff727f4aa85` | 6（all 的嚴格子集） |

Schema 層結果（名稱、描述、ID 不寫入本公開檔；見 redacted JSON）：

- 17 個不重複 Elements：character 7、prop 6、environment 2、`auto:character` 2。
- 單一作者；0 筆有 review status；建立日期 2026-08-20 至 2026-09-04。
- 證據類別為 **OWNER_EXPORT**，不是 OFFICIAL：作者使用者名稱與 publication 作者 `higgsfield.studio` 不同，且全部早於 publication（2026-09-25）。**尚未證明**這些就是成片已放置的 Elements。
- Coverage：`elements` PARTIAL（只有清單，沒有 element 媒體，沒有 placement 對應）。Import status PARTIAL；acceptance NOT_RUN。
- 私有完整 inventory sha256 `e44306f959cc996a324c9cb6150645914d0e2c9af0f3c9ed00eeba98c4f41034`。Git 只收 `runs/2026-11-27-passport-elements/passport_rush_inventory_redacted_20261127.json` sha256 `5ae0fa693ac58c65673298a7c9578d32743b2540074743cd187bb69e4ad6ddc8`，以及 ingest 報告 `PASSPORT_RUSH_ELEMENTS_INGEST_2026-11-27.md` sha256 `241af3eb58cad26b2531efa3b3e22ea83f1fb24a4ec6e0a9be1305f6b6d7e7d5`。
- 工具：`studio/importer/full_project_importer.py` 的 `ElementsCSVAdapter`；當時 17 項單元測試通過。

瀏覽器 readout（2026-11-26，私有 `afp-private/passport_rush_browser_readout.md` sha256 `11e4ac5dbc27412cdd1b48e23322e1e53c0e3f73f75cde2793fba243e3c2f0dd`）亦看到 Elements「All」17、Props 6；「Where used」NOT_VISIBLE；「Export CSV」按鈕未點。

### 1.3 Prompt 樣本（抽樣，非完整）

Publication 設 `showPrompts=true`，但 prompt 不在 server HTML，須在桌面瀏覽器開啟 asset modal。2026-11-26 readout 從約 14,608 筆 Generations 中只打開約 9 筆（截斷約 1,800 字；video 生成磁磚未開）。本檔**不抄錄** prompt 全文（可能非公開、且屬於專案原文；全文只在私有 readout）。

已記錄的樣本特徵（schema 層）：

- 至少兩種模型：Higgsfield Soul 2.0（靜態、Moodboard「PASSP」、Quality 2k、Size 2048×1152、建立於 2026-08-20）以及 Seedream 5.0 Pro（編輯既有圖、2k、2720×1536、2026-08-28）。
- Modal 顯示 Model、Moodboard、Quality、Size、Created；**未顯示 seed、duration、aspect**（尺寸以寬×高給出）。有 Recreate / Download，本輪與當時都未點。
- 題材類型（僅概述）：單件載具／道具白底、遊行氣球、機場水彩、角色全身白底、公路俯瞰、以及「same as @Image 1」這類參考圖提示。
- 公開頁上的 generation 作者 handle 與 publication 作者 `higgsfield.studio` 不同（細節在私有 readout）。
- Coverage：`prompts` / `model_params` 仍為 BROWSER_REQUIRED（完整集合未取得）。S6 第三方 archive（handoff 稱約 1,193 筆 unique prompts）**不是**官方完整匯出，不得當 ground truth。

### 1.4 計數不一致：14187 / 14361 / 15024 / 14608

同一專案在不同表面上的數字互相對不上（皆為平台或 brief 顯示值，**未獨立清點**；assets grid 為虛擬捲動，未枚舉到最後）：

| 來源（2026-11-26） | 數字 |
|---|---|
| 六個子資料夾 UI 之和（Art_direction/Assets 5855 + Seq1 1250 + Seq2 2127 + Seq3 899 + Seq4 3700 + Seq5 356） | **14,187** |
| Folders 面板「All assets」 | **14,361** |
| Project brief 正文所引：art 6,312 + seqs 1,269 / 2,203 / 913 / 3,776 / 368 = 頂層 14,841；brief 又寫整體 | **15,024** |
| 公開頁與 SSR「Generations」 | **14,608** |

差額未解釋（重複、未歸入子資料夾的項、brief 過期、Generations≠Assets 等皆為假說）。H03 的完整 inventory 在數字對上之前不能標 PASS。

### 1.5 其他已觀察、尚未取得位元組的表面

- Project brief 可見區段：Pre-Production、Assets、Storyboard、Blender、Production、Learnings、Post-Production；有兩份 storyboard PDF（按鈕「Download file」，**未下載**）與 brief 內嵌圖／影片／Canvas 預覽。
- Canvas（Tools > Canvas）有載入：可見 CREDITS、STORYBOARD、BLENDER 等群組；未匯出節點圖。
- Timeline / Editing Room：**NOT_VISIBLE**（readout §7）。
- 獨立音訊檔：**NOT_VISIBLE**；brief 提到原創配樂與手工音效，未列清單。成片音軌要有位元組才能探測（audio = UNKNOWN）。
- H03 當時結論：PARTIAL（只有公開 publication record + 後續的 Elements 清單）。Importer acceptance NOT_RUN。

---

## 2. H03 / H04 仍缺什麼

H03 要的是「完整 Full Project 研究」（實際 export/read）。H04 要的是「對齊 film、breakdown、original prompts、Elements 與 assets」，且需精確 ID／時間碼（handoff §4）。下列每一項目前都不是 PASS。

| 缺口 | 現況 | 可能取得途徑 | 需要 Neon 什麼 |
|---|---|---|---|
| **Timeline / Editing Room** | NOT_VISIBLE；沒有 revision、鏡頭 in/out | 桌面瀏覽器再找 UI；若有官方 export 則走 `LocalExportAdapter`；MCP 只在**自己可存取的** workspace 且已有真實 `project_id` 時才可試 read-only 方法。不可猜 UUID，也不可打內部 API 繞過。 | 授權一次已登入或公開的 desktop session（只讀、不按 Generate/Recreate）；或提供官方／Owner 匯出。若平台根本沒有公開 timeline，記為覆蓋缺口，不得發明 ground truth。 |
| **Breakdown（S3）** | handoff §3 候選：https://www.youtube.com/watch?v=reFzEtCG_m8 。本輪**未**重新核對身份或下載。H04 的資訊條件 B = film + official breakdown。 | 先做公開 metadata 核對（身份／時長）；下載屬另一次 Neon 決定（與成片 MP4 分開）。 | 是否核對 S3 身份；若要分析畫面，是否允許私人研究下載。未核對前 S3 維持 CHECK / NOT_RUN。 |
| **完整 prompts** | 約 9／14,608 筆抽樣；無完整位元組、無 video-generation 參數、多數無 seed | 桌面瀏覽器逐則或官方「Export」；MCP `get_project_asset_prompt` 需要可存取的 `workspace_id` + placement。向 Higgsfield 要求官方匯出。S6 只能當 supplemental。 | 授權匯出或系統化瀏覽（範圍：全量或預先登記的 N 筆樣本）；確認可把原文存於私有 box、不進公開 Git。 |
| **Assets（完整清單與媒體）** | SSR 只列 1 件（成片）；UI 宣稱逾 14,000，未枚舉完；計數打架 | 桌面瀏覽器捲動／分頁到底並保存清單（ID、類型、標題、時長、尺寸）；Owner 官方 zip；MCP `list_project_assets` 同樣需要 workspace 成員身分。成片 MP4 ≠ full project export（§14）。 | 授權完整 inventory 匯出；媒體位元組是否下載（預設：清單可先做，媒體另批）。 |
| **Licence** | 欄位 null；頁上未見條款正文 | 桌面再找頁面／footer／More actions；詢問 Higgsfield 或官方條款；Owner 提供書面授權 | 見 §3 與決策 4。未釐清前不得假設可重用。 |
| **Audio track** | 無獨立音訊項；成片音軌未探測 | 若 Neon 允許私人下載成片 MP4，用本機 ffprobe／分軌；或官方音訊匯出 | 決策 1（成片下載）或獨立音訊匯出。在此之前 audio = UNKNOWN。 |

Storyboard PDF 與 Blender previs：頁上可見、PDF 有下載鈕但未按；Blender 多為 canvas 縮圖與 brief 內嵌影片，未見獨立場景檔下載。同屬 H03 覆蓋，需 Neon 明確允許才下載。

下游依賴（現況）：

- **H05** 方法論逆向需要 H03/H04 的因果證據（時間順序、失敗 takes、實際與宣稱方法的差異）。現在做會變成猜測。狀態：KEEP，執行 NOT_RUN。
- **H21** Elements-first 需要「已放置 Elements」的身份與一致性證據。17 筆清單尚未證明是 placed set。狀態：KEEP，執行 NOT_RUN。
- **H28** independent Oracle 需要官方 inventory／revision 與已匯出檔案的雜湊與連結紀錄（§14）。目前沒有可凍結的完整 Oracle。狀態：KEEP，執行 NOT_RUN。

H04 的 A/B/C 資訊隔離（A = 只看成片盲逆向；B = 成片 + official breakdown；C = 成片 + Full Project）在成片位元組與官方專案資料都還缺的情況下，三組都尚未可跑。

---

## 3. 權利與授權閘門（licence gate）

- Publication 的 `license` 為 **null**。公開可見 ≠ 可重用（handoff §3；inventory `rights`: UNKNOWN）。
- 2026-11-26 對成片 `originalSrc` 只做 HTTP HEAD，**沒有下載內容**，理由即授權未定。之後 Neon 的決定是 metadata only、不下載 MP4。本輪遵守，把「是否允許私人分析下載」列為決策 1。
- handoff §14–§15（2026-11-27 澄清「下載只做私人研究」）適用 S5：若日後取得原文／媒體，只得做**本地私人研究**；不得公開散布，不得直接商業再利用下載的媒體、字幕、**精確專案 prompts**、畫格或 assets；預設不得外傳。下游製作只學習抽象、可遷移的方法，並使用**獨立創作**的資產。私人研究目的**不能**凌駕來源／平台或管理限制。須走正常支援的取得途徑，或來源提供的原件。
- 作為 H28 / HF-Q02 的 **Oracle／benchmark**：官方 Full Project（placements、prompts、Elements、timeline revisions、hashes）才是參考真相；盲逆向組（A）不得拿到 Full Project 答案（§4）。在 licence=null 且無完整官方匯出之前，Oracle 不得假裝已就緒，也不得把 S6 或 OWNER_EXPORT 的 Elements 升格為官方 ground truth。
- `private_analysis` 範圍（若 Neon 批准下載）仍禁止：公開發佈、擴大分享、把原文寫進公開 Git、用專案資產去「作弊」評分或重製本片（§4：benchmark，不是範本，也不是要複製的內容）。

V0（Source & license）在授權未明、成片位元組未取得時，不能對 S5 標 PASS。

---

## 4. 建議的最小第一個 PASS 候選

目標：在**不付費生成**的前提下，預先登記一項最小、可驗收的閘門，作為 H04 的第一刀，而不是完整 H03 匯出。

**建議名稱：PR-A1 — 官方資料對照下的 prompt / Element 對齊（樣本 N）。**

做法：從官方 Full Project（或 Neon 提供、經 `LocalExportAdapter` 核對的官方／Owner 匯出，且能證明與 S5 publication／snapshot 的關係）抽出預先登記的 N 筆 prompts 或 Elements（建議 N = 20，含資料夾／序列分層；另加預先登記的誘餌）。將每一筆對齊到參考真相中的定位：若有官方時間碼或 Neon 允許私人使用成片位元組，則對到成片時間碼（建議容差 ±0.5 s，與 S1 V2 相同量級）；若仍禁止下載成片，則退而對到官方 folder／sequence／shot 標籤（Seq1–Seq5 等），並在登記中寫明這是較弱的 H04，不是畫格級對齊。

**參考真相**只能是官方專案資料（或經證明的官方匯出）。不得使用 S6、不得使用未經 placement 證明的 Elements CSV、不得由作者事後編造時間碼。

**通過標準（預先登記，審查後不得改門檻）：**

1. 樣本與誘餌在開審前凍結（清單、抽樣種子承諾、誘餌真相密封）。
2. R1：全部誘餌被拒（否則 INVALID_REVIEW）。
3. 對齊正確率：至少 80% 的真實樣本，其定位與官方參考在預先登記的容差／標籤規則內一致（不足 N 的層級標 INCONCLUSIVE，不得改標 PASS）。
4. 每一筆對齊必須引用官方 ID 與證據檔（placement／asset／時間碼或 folder 標籤）。
5. 若官方參考缺少該項的定位，該項記 CANNOT_DETERMINE／缺口，不得發明 ground truth；若缺口使有效樣本低於預先登記下限，整閘 INCONCLUSIVE。
6. 不付費生成、不把原文寫進公開 Git。
7. **審查者身份（F-12）**：若第一輪仍由 Grok Bot 審查 Grok Bot 作者（業主既有規則：每輪先用 Grok Bot），則報告裁決**封頂 INCONCLUSIVE（agent review）**，即使機械結果為 PASS。要得到不封頂的 PASS，需要人類或不同模型／身份的審查者。此約束必須寫進該輪 rubric。

**目前狀態：BLOCKED。** 缺官方完整（或已核對的樣本）prompts／placement 對應；Elements 尚未證明是 placed set；沒有 timeline；成片位元組依現行決定未下載。在決策 1 與 2 之前不得開審，也不得把本簡報當成已通過的驗收。

若 Neon 希望更小、且完全不碰媒體：可先登記 **PR-V0**（只做 inventory 身份）：對上 14187／14361／15024／14608，並證明或否定 17 筆 Elements 為 placed set。那是 H03 的一部分，還不是 H04 的時間碼對齊。

---

## 5. 請 Neon 決定的事項

1. **是否允許為私人研究下載官方成片 MP4**（約 17.4 MB；先前決定是 metadata only、不下載）？選項：允許，僅 `private_analysis`、不進 Git、不公開再利用／不允許／授權釐清前暫緩。建議：允許私人分析下載，否則畫格級 H04 與音軌探測維持 BLOCKED。

2. **如何取得 Full Project 的官方 inventory／prompts／Canvas／storyboard**？選項：Neon 在桌面瀏覽器自行匯出（可另開 agent 協助的已登入 session；只讀，不按 Generate/Recreate）／向 Higgsfield 要求官方匯出／暫緩。建議：走支援的桌面或官方匯出，再交 `LocalExportAdapter` 核對雜湊與缺漏。Storyboard PDF 的 Download 需另行明示同意。

3. **17 筆 Elements 如何定性**？選項：從官方專案匯出「Where used」以證明或否定為 placed set／維持 OWNER_EXPORT、不當作 Oracle／詢問 Higgsfield。建議：在有 placement 對應前，不要當官方 ground truth。

4. **`license=null` 如何處理**？選項：向 Higgsfield 或頁面條款查詢／僅私人研究、禁止重用原文與資產／S5 全部暫緩。建議：在書面條款出現前，採 §14–§15 的私人研究限制，並在下次桌面閱讀時記錄條款正文；不把 prompts／assets 用於新的生成。

5. **S2／S3 YouTube（候選成片與 breakdown）**？選項：先只核對公開身份／允許私人下載／暫不處理。建議：先做身份與時長核對（不下載）；S3 breakdown 對 H04 條件 B 有用，但與 S5 是不同來源，下載需另批。

6. **第三方 archive S6**？選項：不用／僅 supplemental／當作參考真相。建議：依 §14，只能 supplemental，**不得**代替 S5 ground truth。

7. **是否在 Neon 的 Higgsfield workspace 再做一次唯讀 `list_projects`**？選項：做一次／不做。建議：可選；11-26 為 0 筆，且 `publication_id` ≠ `project_id`。若做，必須使用真實 workspace 情境，禁止猜 UUID。本輪未呼叫。

8. **第一個驗收範圍**？選項：只做 PR-V0 inventory／身份／本簡報建議的 PR-A1（N 筆對齊）／等到完整 H03 匯出再說。建議：一旦決策 2（以及若需要時間碼時的決策 1）通過，就預先登記 PR-A1；若仍禁止成片下載，則先做 folder／sequence 級對齊，並在 rubric 寫明較弱。

9. **第一輪 Passport Rush 審查者身份**？選項：維持既有規則（先 Grok Bot，F-12 封頂 INCONCLUSIVE）／一開始就用人類或不同模型。建議：除非 Neon 明示放寬，否則仍先 Grok Bot 並封頂；不封頂的 PASS 需要不同身份。

10. **是否現在啟動 H05／H21／H28**？選項：現在開始方法論逆向／等 H03／H04 有真實 inventory 再開始。建議：等；§4 禁止在材料不足時發明 ground truth。

---

## 6. 未決與 blockers（本輪）

- PR-A1 與完整 H03／H04：**BLOCKED**（官方匯出未得、licence=null、成片未下載、timeline 不可見、Elements 未證明為 placed set、計數未對上）。
- S2／S3 身份核對與下載：**NOT_RUN**（本輪未重查）。
- Higgsfield MCP 讀取公開 publication：依既有證據與本輪 schema，**不是**可用路徑（需 workspace 成員與真實 UUID）；2026-11-26 搜尋 0 筆。
- 任何付費生成、公開發佈、擴大分享、合併 `main`、新的審查輪次：本輪未做，亦未授權。

Parent Goal 仍 OPEN。H03 維持 CHECK／PARTIAL；H04 維持 UNWIRED／NOT_RUN。
