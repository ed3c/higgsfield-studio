# Passport Rush MCP 唯讀 inventory 紀錄 — 2026-11-30

本檔為新檔，不覆蓋 `PASSPORT_RUSH_PREREQ_2026-11-30.md` 或 `FILM_ACQUISITION_2026-11-30.md`。不含 prompt 全文、不含 asset URL、不含媒體或畫格。原始回應與正規化 CSV 只存在私有目錄與 owner-only Drive。

## 業主決定（Neon，widget answer to t45s524）

「用 MCP 唯讀列出全部 assets 和 prompts，只存私有區」

未批准 Export CSV 或 PDF 下載，兩者都沒有做。沒有 Higgsfield 生成、沒有消耗 credits、沒有下載媒體位元組、沒有公開發佈、沒有擴大分享、沒有合併、沒有預先登記 acceptance。

## 範圍與方法

- 請求脈絡：Neon 自己的 `workspace_id` `d730667f-e3b3-4cd2-b9c3-1093549de581`。
- `get_project`（`project_id` `cc812686-3e0a-4334-aa24-f50eba31f56d`）成功。專案名稱 PASSPORT_RUSH_ANIM；實際 `workspace_id` `02576f9d-c700-4285-ba50-f7e664417697`；surface `cinematic_studio`。capabilities：`can_update` / `can_archive` / `can_unarchive` / `can_delete` 皆為 false。
- 先以 `GetDynamicTools`（namespace `user-Higgsfield`）查 schema，只呼叫唯讀的 list/get/search。
- 全專案 `list_project_assets`（省略 `folder_id`）回 **504 Gateway Timeout**。其後改為逐資料夾分頁（請求 `size=50`；首頁實際常回約 22 列）。
- 未發明列。UI 數字只作對照，不是 MCP 計數。
- Seq2/sc1 的 `folder_id` 為 `e5cc63ed-f736-4cfe-94ab-3101174639d7`（瀏覽器 readout 曾寫成 projectId；MCP 將其列為 Seq2 子資料夾）。

## 計數（對 UI）

UI「All assets」= 14,361。MCP 實際讀到的不重複 placement = **58**。

| UI 資料夾 | UI 計數 | MCP 已讀列數 | 對照 |
|---|---:|---:|---|
| All | 14,361 | 58 | 未對上（全專案列出 504；多數資料夾未翻） |
| Art_direction/Assets | 5,855 | 0 | 只列出子資料夾名稱 |
| Seq1_Aeroport | 1,250 | 0 | 只列出子資料夾名稱 |
| Seq2_TaxiDriver | 2,127 | 58 | 部分，見下 |
| Seq3_Cop | 899 | 0 | 只列出子資料夾名稱 |
| Seq4_Ninja | 3,700 | 0 | 只列出子資料夾名稱 |
| Seq5_Home/Aeroport | 356 | 0 | 只列出子資料夾名稱 |

Seq2 細節：

- Seq2 父層（不含後代）：**4** 列，`has_more=false`，**COMPLETE**。與 UI 總數 2,127 減子資料夾之和 2,123 的差額 4 一致。
- `Seq2_TaxiDriver/sc6`：UI 32，MCP **32**（22+10 頁，`has_more=false`），與 UI **MATCH**，**COMPLETE**。
- `Seq2_TaxiDriver/sc8`：UI 80，MCP **22**（僅第 1 頁，`has_more=true`），**PARTIAL**。
- 其餘 Seq2 子資料夾（sc1 197、sc2 153、sc3 150、sc5 236、sc7–sc9 354、sc10-11 88、sc14–sc15 112、sc16 124、sc17 319、sc18 278）：資料夾已見於樹，**未**列出 assets。

資料夾樹：已 `list_folders` 專案根（6 個頂層，名稱與 UI 一致）、各頂層的直接子資料夾、以及 Art_direction 下 1_Characters / 2_Locations / 3_Props / 4_Vid_Slop_Check 的子資料夾。已確認 Seq2/sc1、sc2、sc8 沒有更下層子資料夾。其餘 Seq2 sc*、Seq1/3/4/5 第二層、Art 第四層的後代 **UNKNOWN**（未呼叫 `list_folders`，不假設為空）。樹中 80 個已見資料夾（不含專案根）。

## Prompt 覆蓋

- 已取 prompt：**32 / 58** 已讀列（55.2%）。相對於 UI All：**32 / 14,361 = 0.22%**。
- sc6 32 個 placement 全部呼叫了 `get_project_asset_prompt`（該資料夾 100%）。Seq2 父層 4 列與 sc8 22 列未取 prompt（NOT_RUN）。
- `prompt_truncated=true`：12 / 32。截斷長度皆為 16,384 字元；工具無續頁參數。這 12 則全文為 PARTIAL。
- 不重複 prompt 文本：3；出現次數 16、12、4（皆有重複）。全文只存在私有 CSV／JSONL，不進 Git。

## Element 標籤（prompts 內 `@name`）

在已讀的 32 則 prompt 中：

- `@interior`：12 次。**不是**官方 17 個 Elements 的 handle。
- 官方 17 個 Elements handle（OWNER_EXPORT / 瀏覽器 readout 所用名稱）出現次數：**全部為 0**。

Elements MCP：`elements_search` 的 `operation=projects`、以及 project scope 的 `operation=elements` 與 `operation=folders`，皆回空列表。本輪**沒有**從 MCP 讀到專案 Elements 庫。17 筆仍是 OWNER_EXPORT，不是本輪證實的 placed set。此為 Elements placement 的第一筆 MCP 旁證（prompt `@` 標籤），但樣本僅 sc6 影片，不足以推論全專案。

## 維度／時長

`list_project_assets` 本樣本皆為 `type=job`、`output_kind=video`、`model_id=seedance_2_5`，有 `created_at`，無寬高或 duration。對 sc6 第一筆呼叫一次 `get_project_asset_source`：`details` 沒有 download URL、寬高或 duration。未下載媒體位元組。dimensions／duration = UNKNOWN。

## 使用過的 MCP 工具（唯讀）

1. `GetDynamicTools`（schema，非 Higgsfield 呼叫）
2. `get_project`
3. `list_folders`
4. `list_project_assets`（含一次無 folder_id 的 504）
5. `get_project_asset_prompt`（sc6 共 32 次）
6. `get_project_asset_source`（1 次，只存 metadata）
7. `elements_search`（`projects` / `elements` / `folders`）

刻意未呼叫任何 generate、copy、attach、update、archive、delete、publish、upload，或會消耗 credits 的工具；也未用 `show_generations`、`show_generation_by_ids`、`job_display`（會在使用者聊天開 interactive card）。未 Export CSV、未下載 PDF。

## 私有產物與雜湊

私有目錄：`/workspace/afp-private/passport_rush/inventory_mcp_20261130/`

| 檔案 | sha256 |
|---|---|
| `SUMMARY.md` | `c071f2b1276523a8ffa3b2c92090c5d988e7671e012e5be56250d2316f258009` |
| `folder_tree.json` | `147e108c1b4ba11758548b53b9c8a960a68e2c021b5924d2769a36e36f680d6e` |
| `inventory_normalized.csv`（含 prompt 全文，僅私有） | `7c8c453a99f3d1bd3c348e34cf1ae15a10501115f8a5ab53219dc9217cd4c355` |
| `assets_items.jsonl`（58 列） | `8934e4bf8e258528526619a349bf2361713c6a1be80a293442e92bd1e5224afd` |
| `raw/mcp_calls.jsonl` | `c5707a0f2fbc5543f912068afd080970b155ee5b985ff0b575db2c57a42e0d62` |
| `SHA256SUMS` | `f4d3e1629565f9c59db2c1c54212c0ff7723b2866f146b420ea5c3fdb6d9d53e` |

Tar：`/workspace/afp-private/passport_rush/inventory_mcp_20261130.tar`（1,464,320 bytes）sha256 `7f8ce8baed174025af2512f9bbb576a24cfe620afb7fe9e8134418442780fb2c`。

## Drive（owner-only）

- 資料夾 `passport_rush` id `11zB4GMG8D-KlpontX4loe8kacv4MXk5O`（AFP root `1dk5YtJ0LDUVx4Hn-lvVo9rYu2KRV3WOJ` 下）
- 檔案 `inventory_mcp_20261130.tar` id `1y3-byPVUpFP92INdb9jjNUe9VWzFfCJY`
- 連結：https://drive.google.com/file/d/1y3-byPVUpFP92INdb9jjNUe9VWzFfCJY/view?usp=drivesdk
- Drive `size` 1,464,320（與本機 MATCH）；`shared=false`；`get_file_permissions` 僅一筆 `type=user` `role=owner`。未新增分享。
- 上傳時間：Asia/Taipei 2026-11-30 12:41:49（`createdTime` 2026-11-30T04:41:49.371Z）

## 狀態

- H03：僅就實際讀到的範圍，sc6 asset+prompt 與 Seq2 父層 asset 為 **OBTAINED**；全專案 inventory 為 **PARTIAL**。不得把 58 列當成 14,361 的完整匯出。
- H04：仍為 **NOT_RUN**。官方 Full Project export 仍 BLOCKED（Decision 2 SKIPPED）。未預先登記 PR-A1（Decision 8）。
- Parent Goal：仍 OPEN。`license` 仍為 null。

## 缺口與 blockers

1. 全專案 `list_project_assets`（無 folder_id）→ 504。逐資料夾、頁長約 22，完整 14,361 列外加每則一次 `get_project_asset_prompt`，本輪無法翻完。
2. 多數資料夾的 asset 列表為 NOT_RUN；sc8 僅 PARTIAL。
3. 12／32 則 sc6 prompt 在 16,384 字元被截斷。
4. Elements 庫經 MCP 讀不到。
5. job 類型的維度／時長 UNKNOWN（未下載媒體）。
