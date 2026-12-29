# Field-Route 四案製作稽核與續跑設計摘要（公開去識別版 v01）

> 本文件彙整三組 companion public production 稽核套件（`field-route-production-audit-four-cases-v01`、`field-route-east-reach-tokyo-night-trial-v01`、`field-route-project-continuation-v01`）之設計結構與實測狀態；所有本機 CSV 路徑與原生回執雜湊留存於私有對照表。

## 1. 範疇與證據分級原則

- **標記邊界**：四個公開製作參考案（`East Reach`、`Tokyo Night`、`Passport Rush`、`Last Train`）一律標示為 `COMPANION_PUBLIC_PRODUCTION_NOT_NATIVE`，與本專案原生製作產物嚴格區隔。
- **證據狀態分級（不得混用或升格）**：
  - `VERIFIED_ARCHIVE_SCOPE`：已在本機封存並重核頁數與 SHA-256 的原始文件。
  - `VERIFIED_NATIVE_SAMPLE`：已透過原生工具讀回的專案樣本與 Job 定位（不等於成片採用）。
  - `PUBLISHER_REPORTED`：僅見於官方指南／部落格敘述，尚未取得同版原始檔或回執驗證。
  - `PENDING_ORIGINAL_EVIDENCE`：明確點出缺少的原場景、母版或時間線來源。
  - `NOT_VERIFIED` / `NOT_RECORDED` / `NOT_RUN`：尚未驗證、尚未記錄或工具未執行（例如 Blender MCP）。
- **成本**：0 Higgsfield credits；0 bytes 已驗證原始媒體下載；`verified_handoffs = 0`。

## 2. 十八項全鏈路製作稽核矩陣（4 案 × 18 項 = 72 列）

每個專案統一對照 8 個製作階段、18 項交付物要求，確保從開發到交付無縫追蹤原件證據：

| 階段 | 交付物類型 (`artifact_kind`) | 核心驗收焦點 |
| --- | --- | --- |
| 開發 | `brief`、`narrative_beats`、`rights_clearance` | 發布版本、受眾與製作範圍；劇本／策展狀態轉折；素材與肖像／聲音授權 |
| 前製 | `asset_lock`、`look_test`、`blocking_plan` | 核准的人物／場地／道具版本；動態美術主圖與燈光依據（含退件原因）；空間走位、視線、軸線、遮擋與機位 |
| 分鏡與預剪 | `storyboard`、`animatic` | 分鏡頁數與機位調度；時間節奏預剪 |
| 3D 預演 | `object_motion`、`camera_motion`、`previs_comparison` | 固定相機與時基下的物件世界座標與接觸點；正式與固定相機軌跡比較；預演對位 |
| 製作 | `take_ledger` | 原生生成／渲染候選取次與放置紀錄 |
| 剪輯 | `selected_take`、`locked_timeline` | 成片採用之取次 ID 與 source in/out；鎖剪時間線 |
| 後期 | `sound_cues`、`render_manifest` | 聲畫對位點；渲染佇列回執與 EXR／逐格清單 |
| 交付 | `release_master`、`delivery_qc` | 母版對應與最終品管檢查 |

### 四案稽核矩陣統計（72 列）

| 專案 | `EVIDENCE_VERIFIED` | `PENDING_EVIDENCE` | `NOT_RECORDED` | 已驗證交付物 |
| --- | ---: | ---: | ---: | --- |
| `east-reach` | 0 | 2 | 16 | 無 |
| `last-train` | 0 | 1 | 17 | 無 |
| `passport-rush` | 1 | 1 | 16 | `board:22`、`board:5`（兩份原分鏡 PDF） |
| `tokyo-night` | 0 | 4 | 14 | 無 |

## 3. 各案關鍵設計觀察與待補證據

1. **East Reach**（`https://higgsfield.ai/guides/east-reach`）
   - 官方報述流程：Blender 原 Rig → USD/Houdini → 固定機位預覽與動作核可 → 材質燈光 → Karma 正式渲染 → 聲畫交付（初版 579 格作廢、正式 721 格）。
   - 第一個敘事缺層：**鏡頭層**——待證觀眾能否在閃光前看清第 289 格拳頭與獠牙的接觸位置與反應起點。
   - 資源與關係表擴充：resources 18 → 33 列、relations 5 → 17 列；原生 take／Karma 回執與 Blender MCP 皆為 `NOT_VERIFIED` / `NOT_RUN`。
2. **Tokyo Night**（`https://higgsfield.ai/guides/tokyo-night`）
   - 官方報述流程：街道／車輛舊素材 → Blender 空間及機位比較 → Houdini 車輛動態模擬 → 導演鎖 12 鏡 → Unreal 渲染（554 格/25 fps → 532 格/24 fps）→ 僅重算尾段 96 格且前 436 格一致。
   - 第一個敘事缺層：**鏡頭層**——指南指出跟車傾斜會掩蓋後輪越線，水平前進視點才使位移可讀；待以同版世界座標與固定時基驗證觀眾是否先找到空隙並辨認越線。
   - 資源與關係表擴充：resources 13 → 28 列、relations 4 → 15 列；MRQ 佇列回執與 Blender MCP 皆為 `NOT_VERIFIED` / `NOT_RUN`。
3. **Passport Rush**（`https://higgsfield.ai/original-series/passport-rush/full-film`）
   - **已驗證封存**：22 頁與 5 頁原分鏡 PDF 皆已重核頁數與 SHA-256。
   - **已驗證原生樣本與歸屬修正**：追車資料夾（`Seq3_Cop / 1-13` 與 `regen`）讀回 6 筆唯一候選 Job 與 6 筆輸出定位（8 次樣本放置，0 筆額外唯一 Job）；同時修正舊樣本歸屬——原標記為追車的樣本實位於 `Seq1_Aeroport / 14-25`。
   - **待補**：成片最終時間線（`selected_final_timeline = NOT_VERIFIED`）與同版 Blender 計程車變形軌跡（`NOT_RUN`）。
4. **Last Train**（`https://higgsfield.ai/guides/last-train`）
   - 官方報述發布差異（3 項）：替換同輪打鬥取次、裁去約 9 格殘影、加 3 秒開頭。
   - **待補**：官網正式專案可定位，但原生讀回與公開快照識別碼不符（`native_take = NOT_VERIFIED`）。

## 4. 與 Cinematography Contract（CC01–CC12）之銜接

- Field-route 的「固定參考機位 vs 正式採用機位」對照方法、物件世界座標與接觸點驗證（`object_motion` / `camera_motion`），直接支撐 HOF-CC 的 **CC01（Camera geometry）**、**CC05（Physical dynamics）**、**CC06（Camera kinematics）** 與 **CC08（Spatial consistency）**，並為後續取得原場景後的 Blender MCP 實測建立標準欄位契約。
