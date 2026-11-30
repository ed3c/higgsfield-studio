# Passport Rush MCP 唯讀 inventory v3 紀錄 — 2026-11-30

本檔為新檔，不覆蓋 `MCP_INVENTORY_v2_2026-11-30.md`、`MCP_INVENTORY_2026-11-30.md`、`PASSPORT_RUSH_PREREQ_2026-11-30.md` 或 `FILM_ACQUISITION_2026-11-30.md`。不含 prompt 全文、不含 asset URL、不含媒體。原始回應、正規化 CSV、checkpoint 與業主 JSONL 只存在私有目錄與 owner-only Drive。

## 業主決定

- t45s524：用 MCP 唯讀列出全部 assets 和 prompts，只存私有區。未批准 Export CSV 或 PDF。
- t45s531：Phase B 批准補齊全部 prompt，同一唯讀規則。本輪仍只做 Phase A，未開跑 Phase B。
- t46u：業主上傳 prompt 資料集 JSONL（Drive `1jMnnFVkFPXRYDq84njvQ7BzRxGDNkQDa`）及四份小筆記。Mac 上另有 verifier／manifest，local main 據稱為 `7f62b58`。
- t47u：「補足不全的，我的目的是逆向提示詞的設計方法論」。Phase B 目標是把缺漏與截斷的 prompt 補齊，與 1,455 列合併，服務 H05；完整性與正確的資料夾／序列歸屬優先於速度。一律唯讀、只存私有。

沒有 Higgsfield 生成、沒有消耗 credits、沒有下載媒體位元組、沒有公開發佈、沒有擴大分享、沒有合併、沒有預先登記 acceptance、未觸碰 Mac。

## Phase A（本輪 v3）

從 checkpoint `v2/crawl_state.json` 續跑，優先 Seq1–Seq5 與剩餘 Seq2 sc*，Art 延後。批次 008–010 共 15+15+15 頁（010 曾中斷，14 頁結果仍寫入，缺的 Seq2/sc3 第 1 頁已重打並 ingest）。未開 Phase B。

UI All = 14,361。MCP 不重複 placement = **1,703**（本輪由 741 增至 1,703，+962）。資料夾樹仍 COMPLETE（84，children pending=0）。asset 完成 11 個資料夾，73 個 pending／in_progress。錯誤 0。專案根另 66 列、has_more=true（是否計入 UI All 未判定）。

| UI 資料夾 | UI | MCP | 對照 |
|---|---:|---:|---|
| All | 14,361 | 1,703 | PARTIAL |
| Art_direction/Assets | 5,855 | 559 | IN_PROGRESS（本輪未再翻 Art） |
| Seq1_Aeroport | 1,250 | 503 | IN_PROGRESS |
| Seq2_TaxiDriver | 2,127 | 575 | IN_PROGRESS |
| Seq3_Cop | 899 | 0 | 樹完；assets NOT_STARTED |
| Seq4_Ninja | 3,700 | 0 | 樹完；assets NOT_STARTED |
| Seq5_Home/Aeroport | 356 | 0 | 樹完；assets NOT_STARTED |

與 UI MATCH 且 complete：Seq2 父層 4／4、sc6 32／32、sc8 80／80。Seq2/sc3 22／150 in_progress；sc1 65／197、sc2 44／153、sc10-11 66／88、sc14-15 66／112、sc16 65／124、sc17 65／319、sc18 66／278；sc5 與 sc7-sc9 仍 0。Seq1 父層 complete 2 列；1-13/REGEN complete 39；多數 Seq1 子夾各 66 列、has_more。

本爬蟲已存 prompt 仍僅 v1 sc6 的 **32／1,703**（12 截斷）。官方 17 handle 在這 32 則中仍為 0；`@interior` 12。業主 JSONL 的 1,455 則尚未併入爬蟲 store。

### 速率與 Phase A 剩餘時間

牆鐘：Asia/Taipei 2026-11-30 12:54:59 → 12:58:58，45 頁／239 秒 = **11.30 頁／分鐘**（含中斷重試與 cursor 核對）。單批 MCP+ingest 最快約 15 頁／36 秒 ≈ **25 頁／分鐘**。剩餘約 12,658 列、頁長約 22 則約 575 頁。依本輪牆鐘約 **51 分鐘**；若穩定 25 頁／分鐘約 **23 分鐘**。不含 Phase B。

Checkpoint：`/workspace/afp-private/passport_rush/inventory_mcp_20261130/v2/crawl_state.json`（`updated_at` 2026-11-30T12:59:54.078412+08:00）。續跑：`python3 crawler_v2.py next --limit 15 --phase A`。

## 業主 JSONL（唯讀核對）

- 名稱 `passport-rush-prompt-readback.jsonl`；Drive id `1jMnnFVkFPXRYDq84njvQ7BzRxGDNkQDa`；bytes **11,209,962** 與 Drive MATCH。
- sha256 `2e607ae592e024588463f8fd2baa85e6486dda64751e2000afedd8a1db81278f`，與業主 method-evidence 所載一致。
- 1,455 列；1,289 complete、166 truncated（長度皆 16,384）。schema：`project_id`, `folder`, `folder_id`, `placement_id`, `job_id`, `model`, `asset_kind`, `status`, `prompt`, `prompt_truncated`。`job_id` 在已重疊列上等於 MCP `item_id`。
- 僅 9 個資料夾（全部能對上 MCP 樹）：Seq4_Ninja/26-33 457（截斷 0）、Art 4_Vid_Slop_Check/1 350（32）、Seq5_Home/Aeroport/3-8 189（0）、Seq2_TaxiDriver/sc3 150（38；與 UI 150 相符）、2_Locations/airport 116（0）、Seq1_Aeroport/14-25 92（60）、Seq3_Cop/18-23 40（36）、3_Props/Flowers 36（0）、1_Characters/Taxi Driver 25（0；與 MCP complete 25 相符）。
- 與本輪 MCP 1,703 列重疊 113。sc6 的 32 則 v1 prompt 不在此集。這不是全專案 14,361。
- 四份小筆記已下載到同一私有目錄，未進 Git。

## Phase B 計畫（未開跑）

完整性與正確 folder_id／序列路徑優先於速度。

1. 先完成 Phase A。
2. 1,289 則完整 prompt 不重抓。
3. 166 則截斷重抓；僅當 MCP 回傳更長或非截斷文本時才替換。
4. 對 MCP 清冊中不在 1,455 列（且非 sc6 已有 32 則）的 placement，依 source id 去重後補抓。
5. 歸屬用 MCP `folder_id` 與全路徑；同名夾不合併。
6. 順序：截斷 166，再 Seq1–Seq5 缺漏，再 Art。合併產物只留私有區。

H05 在合併完成與獨立 Reference 之前仍為 NOT_RUN／候選。H04 仍 NOT_RUN。官方 export 仍 BLOCKED。

## origin 上的 `7f62b58`

`git ls-remote origin` 沒有任何以 `7f62b58` 開頭的物件。`origin/main` 仍為 `4fb903e52d3cb493d3e1336ec5ecf28c80ee5329`。僅查報，未合併，未觸碰 Mac。

## 私有產物雜湊（v3；v1／v2 未覆蓋）

| 檔案 | sha256 |
|---|---|
| `SUMMARY_v3.md` | `c789e41f4731b803642a8112fa68e51750e40e01f26563490cf4c5b2eff47d7c` |
| `folder_tree_v3.json` | `392e345db87965aad60f6bdc0e4eee473af53608c90b25e294b6afc70bf9fe45` |
| `inventory_normalized_v3.csv`（含既有 32 則 prompt，僅私有） | `e147c45bf70deea374d76c3f88b4acd93c3e4eff842f7728a67722853382b92b` |
| `assets_items_v3.jsonl`（1,703 列） | `ae1d1a1384bf2865da7f2912dce9bbac84a31c162702e1b6828c7427fd29bc01` |
| `crawler_v2.py` | `e6508cb9d2e1d21c01a76a933f4a78536ae3467cf61b4cde0b59fbffe2aa311a` |
| `v2/crawl_state.json` | `49c37481f235f20a3303ecb20c3ee0285a9d71572edcafac6144a6735de6cea5` |
| `SHA256SUMS_v3` | `54670ed5630d3d02ca8b2adbf5ad2bd8c25888bb231bf466aa7317ac2e025b3c` |
| 業主 JSONL（私有，不在 v3 tar） | `2e607ae592e024588463f8fd2baa85e6486dda64751e2000afedd8a1db81278f` |

Tar：`/workspace/afp-private/passport_rush/inventory_mcp_20261130_v3.tar`（6,389,760 bytes）sha256 `496ccb7ce8f10d154d2e6f6c97a7cc46e7a3deb4ba66c48a389f6b29eb48d352`。含 v1／v2／v3 清冊檔與 checkpoint；不含 inbox、不含 MP4、不含業主 JSONL。只上傳一次。

## Drive（owner-only）

- 資料夾 `11zB4GMG8D-KlpontX4loe8kacv4MXk5O`
- 檔案 `inventory_mcp_20261130_v3.tar` id `1V21XrnR9RcKyJ0JqLOHEYzxamVBpbF0j`
- 連結：https://drive.google.com/file/d/1V21XrnR9RcKyJ0JqLOHEYzxamVBpbF0j/view?usp=drivesdk
- Drive `size` 6,389,760 MATCH；`shared=false`；`parents` 正確；`get_file_permissions` 僅 owner。未新增分享。上傳時間 Asia/Taipei 2026-11-30 13:02:27（`createdTime` 2026-11-30T05:02:27.847Z）。
- v1／v2 tar 仍在同一資料夾，未覆蓋。

## 狀態

- H03：sc6／sc8／Seq2 父層仍為 OBTAINED；全專案 inventory **PARTIAL**（1,703／14,361）。
- H04：NOT_RUN。官方 export BLOCKED。未預先登記 PR-A1。
- H05：方法候選僅存在業主私人筆記；全量 prompt 合併未開始，**NOT_RUN**。
- Parent Goal：OPEN。`license` 仍為 null。
