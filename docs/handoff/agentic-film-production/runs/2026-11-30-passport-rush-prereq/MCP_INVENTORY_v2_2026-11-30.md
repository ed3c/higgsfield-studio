# Passport Rush MCP 唯讀 inventory v2 紀錄 — 2026-11-30

本檔為新檔，不覆蓋 `MCP_INVENTORY_2026-11-30.md`（v1）、`PASSPORT_RUSH_PREREQ_2026-11-30.md` 或 `FILM_ACQUISITION_2026-11-30.md`。不含 prompt 全文、不含 asset URL、不含媒體或畫格。原始回應、正規化 CSV 與 checkpoint 只存在私有目錄與 owner-only Drive。

## 業主決定（Neon，widget answer to t45s524）

「用 MCP 唯讀列出全部 assets 和 prompts，只存私有區」

v1 僅 58／14,361，不構成完成。本輪依同一唯讀規則續爬。未批准 Export CSV 或 PDF 下載，兩者都沒有做。沒有 Higgsfield 生成、沒有消耗 credits、沒有下載媒體位元組、沒有公開發佈、沒有擴大分享、沒有合併、沒有預先登記 acceptance。

## 範圍與方法

- 請求脈絡：Neon 自己的 `workspace_id` `d730667f-e3b3-4cd2-b9c3-1093549de581`。
- `project_id` `cc812686-3e0a-4334-aa24-f50eba31f56d`（PASSPORT_RUSH_ANIM）。實際專案 `workspace_id` `02576f9d-c700-4285-ba50-f7e664417697`。capabilities 皆為 `can_*=false`（本輪未重打 `get_project`）。
- 不使用省略 `folder_id` 的全專案 `list_project_assets`（v1 已 504）。一律帶 `folder_id`，以 `list_folders` 遞迴子資料夾，對每個資料夾分頁 `list_project_assets` 直到 `has_more=false`。請求 `size=50`；實際頁長常為約 22。
- 可續跑爬蟲：私有 `crawler_v2.py`（`init` / `next` / `ingest` / `status` / `build`）。MCP 不能從 Shell 直打；由 agent 透過 tool interface 分批呼叫（約 15 次／批），結果寫入 inbox 後 ingest，每頁寫 checkpoint `v2/crawl_state.json`。
- 未發明列。UI 數字只作對照。
- Phase B（`get_project_asset_prompt`，依 source id 去重）本輪未新跑；只沿用 v1 已取的 sc6 32 則 prompt。

## 計數（對 UI）

UI「All assets」= 14,361。MCP v2 實際讀到的不重複 placement = **741**（v1 為 58）。無重複 placement。不重複 source id 亦為 741。另有專案根（`folder_id`=project_id，非省略 folder_id）66 列、has_more=true；此批是否計入 UI All 尚未判定。

| UI 資料夾 | UI 計數 | MCP 已讀列數 | 對照 |
|---|---:|---:|---|
| All | 14,361 | 741 | PARTIAL；未完成 |
| Art_direction/Assets | 5,855 | 559 | IN_PROGRESS；SHORT |
| Seq1_Aeroport | 1,250 | 0 | 資料夾樹已走完；assets 尚未列出（NOT_STARTED） |
| Seq2_TaxiDriver | 2,127 | 116 | IN_PROGRESS；見下 |
| Seq3_Cop | 899 | 0 | 資料夾樹已走完；assets 尚未列出（NOT_STARTED） |
| Seq4_Ninja | 3,700 | 0 | 資料夾樹已走完；assets 尚未列出（NOT_STARTED） |
| Seq5_Home/Aeroport | 356 | 0 | 資料夾樹已走完；assets 尚未列出（NOT_STARTED） |
| 專案根（非 UI 頂層） | （無單獨數字） | 66 | in_progress（3 頁，has_more=true） |

資料夾樹：**COMPLETE**。84 個已見資料夾（含專案根），`children_list` pending = 0。較 v1 多發現 Seq3_Cop/13-26/SH_、ReGEN Alibek、Seq1_Aeroport/1-13/REGEN 等子資料夾。

Phase A asset 完成的資料夾（9；其餘 75 個 pending／in_progress）：

- `Art_direction/Assets` 節點本身：0 列（1 頁）COMPLETE
- `Art_direction/Assets/1_Characters` 節點本身：0 列（1 頁）COMPLETE
- `…/1_Characters/Brother`：37（2 頁）COMPLETE；無單獨 UI
- `…/1_Characters/Girl_test`：21（1 頁）COMPLETE；無單獨 UI
- `…/1_Characters/Taxi Driver`：25（2 頁）COMPLETE；無單獨 UI
- `…/1_Characters/Сheck_in_agents`：36（2 頁）COMPLETE；無單獨 UI
- Seq2 父層（不含後代）：**4** 列（1 頁）COMPLETE，與 UI 2,127−2,123 **MATCH**
- `Seq2_TaxiDriver/sc6`：UI 32，MCP **32**（2 頁）**MATCH** COMPLETE
- `Seq2_TaxiDriver/sc8`：UI 80，MCP **80**（4 頁）**MATCH** COMPLETE（v1 僅 22）

Seq2 其餘子資料夾（sc1 197、sc2 153、sc3 150、sc5 236、sc7–sc9 354、sc10-11 88、sc14–sc15 112、sc16 124、sc17 319、sc18 278）資料夾已見於樹，**尚未**列出 assets。

已讀 741 列的 `output_kind`：image 555、video 186。`type`：job 740、media_input 1。`model_id` 前幾名：text2image_soul_v2 464、seedance_2_5 186、seedream_v5_pro 89、nano_banana_pro 1、空 1。

## Prompt 覆蓋

- 已取 prompt：**32 / 741** 已讀列（4.3%）。相對於 UI All：**32 / 14,361 = 0.22%**。
- 本輪 Phase B **未開始**。32 則全部為 v1 已取的 sc6 prompts（該資料夾 100%）。其餘 709 列 NOT_RUN。
- 依 source id 去重：本批 741 個 placement 對應 741 個不重複 source，無需合併列。
- `prompt_truncated=true`：12 / 32。截斷長度皆為 16,384 字元；工具無續頁參數。
- 不重複 prompt 文本：3；出現次數 16、12、4。全文只存在私有 CSV／JSONL，不進 Git。

## Element 標籤（prompts 內 `@name`）

樣本仍僅 sc6 的 32 則 prompt（與 v1 相同），不足以推論全專案：

- `@interior`：12 次。**不是**官方 17 個 Elements 的 handle。
- 官方 17 個 Elements handle（OWNER_EXPORT / 瀏覽器 readout：`@taxi_final`, `@cop2_v2_noglasses`, `@taxi_noroof_v2`, `@cop1_v2`, `@driver_v2`, `@girl_v2`, `@taxi_noroof`, `@suburb`, `@cop2`, `@cop1`, `@driver2`／`@dricer2`, `@cabin_back`, `@cabin_front`, `@girl`, `@driver`, `@highway`, `@taxi`）出現次數：**全部為 0**。

Elements MCP：v1 的 `elements_search`（projects／elements／folders）皆空，本輪未重打。17 筆仍是 OWNER_EXPORT，不是 MCP 證實的 placed set。

## 維度／時長

`list_project_assets` 仍無寬高或 duration。本輪未再呼叫 `get_project_asset_source`，未下載媒體。dimensions／duration = UNKNOWN。

## 使用過的 MCP 工具（唯讀）

本輪 v2 新增：`list_folders`（累計 70）、`list_project_assets`（累計 35，皆帶 folder_id）。無新的 prompt／source／elements 呼叫。v1 已用過的唯讀工具仍計入方法，未重跑。錯誤 0；timeouts_504 0。未呼叫 generate／write／upload／Export CSV／PDF；未用會開 interactive card 的工具。

## 停在哪裡、如何續跑

- 時間：Asia/Taipei 2026-11-30 12:50（checkpoint `updated_at` 2026-11-30T12:50:14.997028+08:00）。
- Phase A 資料夾樹 COMPLETE；asset 分頁 IN_PROGRESS（741／14,361；9 個資料夾 complete，75 個 pending／in_progress）。
- Phase B 除 v1 的 32 則 sc6 prompt 外 NOT_STARTED。
- 停止原因：MCP 只能透過 agent tool interface 分批呼叫；剩餘 asset 頁加上約 14k 次 prompt 超出本輪可執行量。不是 API 失敗（錯誤 0）。
- 續跑：`python3 /workspace/afp-private/passport_rush/inventory_mcp_20261130/crawler_v2.py next --limit 15 --phase A`，依 `v2/next_batch.json` 或 checkpoint cursors 呼叫 MCP，將結果放入 `v2/inbox/` 後 `ingest`。在 Phase A 完成前不要新開 Phase B。

## 私有產物與雜湊

私有目錄：`/workspace/afp-private/passport_rush/inventory_mcp_20261130/`（v1 檔未覆蓋，雜湊與 v1 紀錄一致）。

| 檔案 | sha256 |
|---|---|
| `SUMMARY_v2.md` | `a013643111f6d5fe99ea9abf8c7fe0ab8f3d29903cd26d92c7aae38da535dce6` |
| `folder_tree_v2.json` | `91f48ca2ad3050cf275a5d5a0fc2d08b000de83eeec26cab4e19d8d52137f52e` |
| `inventory_normalized_v2.csv`（含 prompt 全文，僅私有） | `b1649e937c489dc3cc751793f5b87ca997c7cd8aeb592802e7420a3b415baed0` |
| `assets_items_v2.jsonl`（741 列） | `db0620f295995e0fd3ac61909597d4f4250b48213e794243868adadd63eb08b6` |
| `crawler_v2.py` | `767aad447e39f7a14767ca3c452fbb316c904b6e671e2d7c4c8e3a57695ef87d` |
| `v2/crawl_state.json` | `bdafab5322975fe06c83637e3ad36b095377daca440fd4bd6eac1cd042c8db07` |
| `SHA256SUMS_v2` | `ea0d043962f8bfd982c3c4ebb68bf8354c376f690a558b17ad65920b1e2433f3` |

Tar：`/workspace/afp-private/passport_rush/inventory_mcp_20261130_v2.tar`（3,768,320 bytes）sha256 `ae12eab5b98d47f996605e9713d24a753755e0f8c3374c85ec405f41beed8c10`。內含 v1 與 v2 檔；不含 inbox、不含 MP4。

## Drive（owner-only）

- 資料夾 `passport_rush` id `11zB4GMG8D-KlpontX4loe8kacv4MXk5O`（AFP root `1dk5YtJ0LDUVx4Hn-lvVo9rYu2KRV3WOJ` 下）
- 檔案 `inventory_mcp_20261130_v2.tar` id `1N3ZRrbJE5r0n9upxI4v15d6nXGpdjSKU`
- 連結：https://drive.google.com/file/d/1N3ZRrbJE5r0n9upxI4v15d6nXGpdjSKU/view?usp=drivesdk
- Drive `size` 3,768,320（與本機 MATCH）；`mimeType` application/x-tar；`shared=false`；`parents` 含 `11zB4GMG8D-KlpontX4loe8kacv4MXk5O`；`get_file_permissions` 僅一筆 `type=user` `role=owner`。未新增分享。
- 上傳時間：Asia/Taipei 2026-11-30 12:52:10（`createdTime` 2026-11-30T04:52:10.566Z）
- v1 tar `1y3-byPVUpFP92INdb9jjNUe9VWzFfCJY` 仍在同一資料夾，未覆蓋。
- 因平行上傳，同一檔名另有一筆較早修訂 `19X7FaYjwMenyFTsGjIseqX8ZZuj-su0L`（SUMMARY 頁數欄位尚未改完）；以 `1N3ZRrbJE5r0n9upxI4v15d6nXGpdjSKU` 為準。未新增分享、未刪除。

## 狀態

- H03：僅就實際讀到且對上 UI 的範圍（sc6、sc8、Seq2 父層）為 **OBTAINED**；全專案 inventory 為 **PARTIAL**。不得把 741 列當成 14,361 的完整匯出。
- H04：仍為 **NOT_RUN**。官方 Full Project export 仍 BLOCKED（Decision 2 SKIPPED）。未預先登記 PR-A1（Decision 8）。
- Parent Goal：仍 OPEN。`license` 仍為 null。

## 缺口與 blockers

1. 全專案 `list_project_assets`（無 folder_id）→ 504（不重試）。逐資料夾、頁長約 22，完整 14,361 列外加每則一次 prompt，本輪無法翻完。
2. Seq1／Seq3／Seq4／Seq5 的 asset 列表為 NOT_STARTED；Art 與多數 Seq2 子資料夾仍 IN_PROGRESS 或 pending。
3. Phase B 幾乎未跑；12／32 則 sc6 prompt 在 16,384 字元被截斷。
4. Elements 庫經 MCP 讀不到（v1 結論，未變）。
5. job 類型的維度／時長 UNKNOWN（未下載媒體）。
