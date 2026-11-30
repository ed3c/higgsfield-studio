# Passport Rush MCP 唯讀 inventory v4 紀錄 — 2026-11-30

本檔為新檔，不覆蓋 `MCP_INVENTORY_v3_2026-11-30.md`、`MCP_INVENTORY_v2_2026-11-30.md`、`MCP_INVENTORY_2026-11-30.md`、`PASSPORT_RUSH_PREREQ_2026-11-30.md` 或 `FILM_ACQUISITION_2026-11-30.md`。不含 prompt 全文、不含 asset URL、不含媒體。原始回應、正規化 CSV、checkpoint 與業主 JSONL 只存在私有目錄與 owner-only Drive。

## 業主決定

- t45s524：用 MCP 唯讀列出全部 assets 和 prompts，只存私有區。未批准 Export CSV 或 PDF。
- t45s531：Phase B 批准補齊全部 prompt，同一唯讀規則。
- t46u：業主上傳 prompt 資料集 JSONL（Drive `1jMnnFVkFPXRYDq84njvQ7BzRxGDNkQDa`）及四份小筆記。Mac 上另有 verifier／manifest，local main 據稱為 `7f62b58`。
- t47u：「補足不全的，我的目的是逆向提示詞的設計方法論」。Phase B 目標是把缺漏與截斷的 prompt 補齊，與 1,455 列合併，服務 H05；完整性與正確的資料夾／序列歸屬優先於速度。一律唯讀、只存私有。

沒有 Higgsfield 生成、沒有消耗 credits、沒有下載媒體位元組、沒有公開發佈、沒有擴大分享、沒有合併、沒有預先登記 acceptance、未觸碰 Mac。

## Phase A（本輪完成）

從 checkpoint `v2/crawl_state.json` 續跑（本輪起始 13,886／14,361，batch 064 已規劃）。本輪 ingest batches 064–076，全部核對 cursor 與 folder_id 後才寫入，0 overlap、0 error。未呼叫 `01M8NE7DND81MZBJZ9J2SAN6T5`。本輪完成的最後四個資料夾：`Art_direction/Assets/4_Vid_Slop_Check/4`（598）、`Art_direction/Assets/3_Props/giant_balloon`（774）、`Art_direction/Assets/3_Props/generation`（860）、`Seq4_Ninja/19-25`（1,301）。

UI All = 14,361。MCP 不重複 placement = **14,361**（本輪由 13,886 增至 14,361，+475）。資料夾樹 COMPLETE（84，children pending=0，asset pending=0）。錯誤 0。專案根 174 列為 All 減去六個具名頂層資料夾後的餘數（14,361 − 14,187 = 174），與根目錄 listing 相符。

| UI 資料夾 | UI | MCP | 對照 |
|---|---:|---:|---|
| All | 14,361 | 14,361 | COMPLETE；MATCH |
| Art_direction/Assets | 5,855 | 5,855 | COMPLETE；MATCH |
| Seq1_Aeroport | 1,250 | 1,250 | COMPLETE；MATCH |
| Seq2_TaxiDriver | 2,127 | 2,127 | COMPLETE；MATCH |
| Seq3_Cop | 899 | 899 | COMPLETE；MATCH |
| Seq4_Ninja | 3,700 | 3,700 | COMPLETE；MATCH |
| Seq5_Home/Aeroport | 356 | 356 | COMPLETE；MATCH |
| （project root remainder） | （14,361 − 14,187 = 174） | 174 | COMPLETE；MATCH |

六個具名頂層與 UI 完全相符，沒有需要解釋的落差。不重複 source／item_id = **14,358**（3 個 source 各出現於 2 個 placement）。

本爬蟲已存 prompt 仍僅 v1 sc6 的 **32／14,361**（12 截斷）。官方 17 handle 在這 32 則中仍為 0；`@interior` 12。業主 JSONL 的 1,455 則尚未併入爬蟲 store（見下方 Phase B）。

私有 `SUMMARY_v4.md` 由 `crawler_v2.py build --suffix v4` 產生，標題列仍寫「inventory v2」（樣板字串），內容與雜湊以產生檔為準，未事後改寫。

Checkpoint：`/workspace/afp-private/passport_rush/inventory_mcp_20261130/v2/crawl_state.json`（`updated_at` 2026-11-30T14:02 左右，Asia/Taipei）。stats：`list_folders_calls` 70、`list_assets_calls` 689、`prompt_calls` 0、`errors` 0。

## 業主 JSONL（仍唯讀；本輪未改）

- 名稱 `passport-rush-prompt-readback.jsonl`；Drive id `1jMnnFVkFPXRYDq84njvQ7BzRxGDNkQDa`；bytes **11,209,962**。
- sha256 `2e607ae592e024588463f8fd2baa85e6486dda64751e2000afedd8a1db81278f`。
- 1,455 列；1,289 complete、166 truncated（長度皆 16,384）。`job_id` 與 MCP `item_id` 重疊 **1,455／1,455**。

## Phase B 計畫（本輪尚未開跑 ingest）

完整性與正確 folder_id／序列路徑優先於速度。

1. Phase A 已完成（14,361／14,361 MATCH）。
2. 1,289 則完整 prompt 不重抓。
3. 166 則截斷重抓；僅當 MCP 回傳更長或非截斷文本時才替換。
4. 對 MCP 清冊中不在業主完整 1,289 則的 source id 補抓；同一 source 的多個 placement 去重後只抓一次，歸屬用 MCP `folder_id` 與全路徑。
5. 已有的 sc6 32 則可沿用；其中 12 則截斷一併重試。
6. 合併產物只留私有區。可續跑的 Phase B checkpoint 寫在同一 `v2/` 目錄。

H05 在合併完成與獨立 Reference 之前仍為 NOT_RUN／候選。H04 仍 NOT_RUN。官方 export 仍 BLOCKED。

## 私有產物雜湊（v4；v1／v2／v3 未覆蓋）

| 檔案 | sha256 |
|---|---|
| `SUMMARY_v4.md` | `d80526f0b63b86ac79a8d8d2a7f4c2be0cfa29f3d263181ae31f3bcfbbdd2642` |
| `folder_tree_v4.json` | `dd9f87b61899a55d963c7baa5bd630bb440b40aa12ec5fd2000e7a3fa628344f` |
| `inventory_normalized_v4.csv`（含既有 32 則 prompt，僅私有） | `c4c752b35ce2ef4b287204b1f6369e8af98c53bb0d03aaa46652e6e625b5222a` |
| `assets_items_v4.jsonl`（14,361 列） | `d591a56179f62eb504ee25ea18173b51cc6c3be533d0a8dd3c4a85c02e3d5e1f` |
| `crawler_v2.py` | `e6508cb9d2e1d21c01a76a933f4a78536ae3467cf61b4cde0b59fbffe2aa311a` |
| `v2/crawl_state.json` | `0fe1ac34a429c9da384228753192003e8cd302a523652756fd1b6647f2d59109` |
| `SHA256SUMS_v4` | `97da910207cd747abd083ca5d31b2425a2bc45de54937103b204aa04e644aa03` |
| 業主 JSONL（私有，不在 v4 tar） | `2e607ae592e024588463f8fd2baa85e6486dda64751e2000afedd8a1db81278f` |

Tar：`/workspace/afp-private/passport_rush/inventory_mcp_20261130_v4.tar`（29,317,120 bytes）sha256 `f2ca76ba2fe3ea9de8019a1f1fb2a7d443415990a7326880499341ddeda24b73`。含 v1／v2／v3／v4 清冊檔與 checkpoint；不含 inbox、不含 MP4、不含業主 JSONL。只上傳一次。v1／v2／v3 既有 tar 雜湊不變（v3 仍為 `496ccb7ce8f10d154d2e6f6c97a7cc46e7a3deb4ba66c48a389f6b29eb48d352`）。

## Drive（owner-only）

- 資料夾 `11zB4GMG8D-KlpontX4loe8kacv4MXk5O`
- 檔案 `inventory_mcp_20261130_v4.tar` id `1FvXz8Vwb44V1H7hc1f2DPmzvEFr0BErT`
- 連結：https://drive.google.com/file/d/1FvXz8Vwb44V1H7hc1f2DPmzvEFr0BErT/view?usp=drivesdk
- Drive `size` 29,317,120 MATCH；`shared=false`；`parents` 正確；`get_file_permissions` 僅 owner。未新增分享。上傳時間 Asia/Taipei 2026-11-30 14:03:19（`createdTime` 2026-11-30T06:03:19.648Z）。
- v1／v2／v3 tar 仍在同一資料夾，未覆蓋。

## 狀態

- H03：Phase A 資產清冊 **OBTAINED**（14,361／14,361 MATCH）。prompts 尚未補齊，就「assets 與 prompts 全量」而言仍 **PARTIAL**。
- H04：NOT_RUN。官方 export BLOCKED。未預先登記 PR-A1。
- H05：方法候選僅存在業主私人筆記；全量 prompt 合併未開始，**NOT_RUN**。
- Parent Goal：OPEN。`license` 仍為 null。
