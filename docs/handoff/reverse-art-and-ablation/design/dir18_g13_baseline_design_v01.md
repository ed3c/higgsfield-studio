# DIR-18 G13 基線建立、v04 分層實測與目標續跑契約摘要（公開去識別版 v01）

> 本文件彙整 `dir18_g13_baseline/` 之公開設計與量測紀錄；所有雲端檔案 ID、Job UUID、原始結果 URL 與本機路徑僅存於私有對照表。

## 1. G13 歷史主檔基線取得與 v04 文本核可（0 credits）

- **歷史主檔回讀驗證**：自僅擁有者私人雲端取回 `Hero Master (Wind Ledger r2c2 lgP1 v01, PNG)`（2688×1520 PNG，5,087,227 bytes，80 個 PNG chunk CRC 全數驗證通過，確認為三格並排參考布局），雜湊與 `v02_r1_alignment_scoreboard.json` 完全一致（SHA-256 `ea2b79c1534e457a834e455fd781066dbfba91b1b32328f6e7571ab540f468f1`）。
- **v04 文本審查核可**：修正版 `spatial_threshold_layered_v04.md` 與三層純文字提示詞（`L1_element.txt`、`L2_spatial_shell.txt`、`L3_composite.txt`）獲 Owner 明示核可（`ACCEPTED`）。
- **付費前預檢（Preflight）**：對 `gpt_image_2_6`（`high`、`2k`、`16:9`、`count=1`、`png`）執行報價預檢，L1／L2／L3 各報價 2 credits（合計 6 credits），預檢本身 0 credits；確立「逐層獲准、驗證 prompt SHA 與當次即時報價相符才送件」的單層閘門。

## 2. DIR-18 v04 授權單圖實測紀錄（共 6 輪，合計 12 credits）

所有 6 輪皆為經 Owner 逐輪核准之單張生成（每次 2 credits；帳戶餘額由 **8,911.5 → 8,899.5**）。L3 全程 `NOT_SUBMITTED`，Holdout 全程 `NOT_RUN`。

| 輪次 | 層級與實驗變因 | Credits | 總分/100 | G1 | G2 近黑(60–75%) | G3 高光 R−B(−3..+3) | G4 中間調 R−B(−5..+5) | G5 飽和度 | G13 變化幅度 | 機械判定 / 目視處置 |
| --- | --- | ---: | ---: | :---: | --- | --- | --- | --- | --- | --- |
| 1 | `v04_L1`（單獨元素層） | 2 | **100** | ✓ 0 | ✓ 64.41% | ✓ +0.66 | ✓ +0.67 | ✓ 10.04% | ✓ SSIM 0.649（未過近） | `MEASURED_OK_PENDING_REVIEW` |
| 2 | `v04_L2` r1（基準空間殼） | 2 | 70 | ✓ 0 | ✗ 42.98% | ✗ −12.60 | ✓ −3.70 | ✓ 8.57% | ✓ SSIM 0.602 | `BLOCKED` |
| 3 | `v04_L2` r2（修正曝光與冷偏） | 2 | 40 | ✓ 0 | ✗ 44.25% | ✗ −3.98 | ✓ +2.92 | ✓ 6.60% | ✗ SSIM 0.622 / NCC 0.334 | `BLOCKED` |
| 4 | `v04_L2_alt_camera_light`（高側視角與布光） | 2 | 55 | ✓ 0 | ✓ 70.14% | ✗ −14.01 | ✓ −1.77 | ✓ 7.27% | ✗ SSIM 0.697 / NCC 0.312（對 L1） | `BLOCKED` |
| 5 | `v04_L2_cross_room_neutral`（跨室中性光與左側近牆） | 2 | 40 | ✓ 0 | ✓ 69.39% | ✗ +5.05 | ✗ +7.89 | ✓ 8.61% | ✗ SSIM 0.704（與 L1 重疊） | `BLOCKED` / `REJECTED` |
| 6 | `v04_L2_light_neutral_only`（僅調中性光，維持跨室構圖） | 2 | — | — | ✓ 61.05% | ✗ +4.96 | ✓ +4.46 | — | ✓ 通過歷史主檔與 L1 門檻 | `REJECTED`（僅 G3 超標 +1.96） |

### 關鍵工程發現

1. **L1 達標但 L2 高光中性度（G3）成持續瓶頸**：L1 一次取得機械 100 分（G1–G5 與 G13 全過）；L2 歷經 5 輪調整，至第 6 輪已同時解決 G2（61.05%）、G4（+4.46）與 G13（歷史主檔三格與 L1 皆通過），但 **G3 高光 R−B 在冷偏（−12.60 / −14.01）與微暖灰（+5.05 / +4.96）之間反覆越界**。
2. **單變因歸因紀律**：第 5 輪同時改動光線與機位，目視紀錄明確標註 `observational_limit`（不可將成敗歸因於單一變因）；第 6 輪改採單變因調整後，G4 與 G13 恢復通過，但因與第 5 輪光斑邊界仍有位移，仍標註不可將相似度變化單獨歸於色度。
3. **停止規則落實**：因 L2 尚未取得核可，嚴格遵守分層順序，**L3 維持 `NOT_SUBMITTED`**，待 Owner 決定是否微調 L2 亮部中性控制、改採 0-credit 本機局部校色驗證，或切換模型／策略。

## 3. 目標續跑契約靜態驗證（`goal_continuation_verification.json`）

- **問題定義**：在多輪長週期執行中，如何讓 Agent 依最新回執與 Owner 裁決無縫續跑，且不重開已驗證工作、不遺失獨立任務線、不在無範圍授權下花費 credits。
- **五項靜態對照測試結果（`static instructions only`）**：
  - 歷史版本（`historical`）：0/5 PASS（4 MISSING、1 PARTIAL）。
  - 現行版本（`current`）：2/5 PASS（2 PARTIAL、1 MISSING）。
  - 候選精煉版（`candidate`，SHA-256 `047601eb62d7f1193532417919c72477c7ca85775ae7258ec09e7c0b8fb8a28d`）：**5/5 PASS**（`current-checkpoint`、`scoped-paid-route`、`original-job-unknown`、`separate-branch`、`idle-resume`）。
- **驗收邊界**：`runtime_holdout = NOT_RUN`；此結果僅證實靜態指示規格覆蓋五項斷點情境，尚未進行執行期 Holdout 驗證，不得升格為全線 PASS。
