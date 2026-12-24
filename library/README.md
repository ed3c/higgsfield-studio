# library/ — 可重複使用的方法庫（DIR-17，2026-12-16）

這裡只放去識別化的規則、模板、量測方法和成本紀錄，讓之後的影片專案可以重用。

## 規則
- 不放在世藝術家名、作品名、展覽名、機構名，也不放私有禁用名單上的任何名稱。研究原文和參考畫面留在私有工作區，這裡只寫可操作的規則。
- 不放任何金鑰、token、帳號資訊。
- 不放原始私人媒體（參考影片、影格、逐字稿）。teardown 只放量測數字和結構。
- 檔名與版本：不覆蓋，新增 `_vNN`；修改紀錄寫在檔尾或 CHANGELOG。
- 文件用繁體中文；模型名、參數、欄位名保持英文。

## 目錄
| 路徑 | 內容 |
| --- | --- |
| `look-bibles/` | 每支片的視覺規則：色票、材質、單一光源、near-black 目標 |
| `prompt-templates/` | image sheet、局部修改（mask）、5 s image-to-video 模板 |
| `lint/` | prompt lint 規則說明與通用腳本 |
| `reference-teardowns/` | 參考片量測（剪接節奏、鏡頭語言、look 指標、未知項） |
| `elements/` | Element 登記表 |
| `masks-and-grades/` | 局部修改 mask 規格與免費調色腳本 |
| `cost-log/` | 報價與實際扣點 |
| `lessons/` | 失敗模式與對策 |

## 工作順序（概念驗證 → 短影片）
1. 圖片概念驗證：一批 4 張，每批後量測並出看板。
2. 只有通過驗收的格才進 5 s image-to-video 測試。
3. 每次付費前重新報價；價格不符或模型降級就停。
4. 同一問題連續 2 輪沒改善：改用局部修改或免費調色，不再整批重抽。

## 2026-12-24 新增（v01，衝刺驗證後）
| 路徑 | 內容 |
| --- | --- |
| `prompt-templates/image-single/single_frame_keyframe_v01.md` | 單張關鍵影格：SINGLE FRAME LOCK、移除多格參照、gpt_image_2_6 參數（不給 batch_size） |
| `prompt-templates/video/sdmini_720p_locked_off_cookbook_v01.md` | Seedance 2.0 Mini 720p 5 s 固定機位：鎖暗背景霧、鎖陰天漫射光、ROI 量測注意、已知限制 |
| `masks-and-grades/shadow_only_grade_recipe_v01.md` | 免費局部陰影調色（knee + gamma）參數與使用時機 |
| `lint/prompt_hygiene_v01.md` | 非預期工業詞命中、短 i2v prompt 判讀、破曉白色空間 DW1–DW7 |
| `cost-log/spend_v02.csv` | 衝刺完整支出（240/300）；`spend.csv` 保留不動 |
| `lessons/sprint_lessons_v01.md` | 成本效率與經驗 |

## 2026-12-24 新增（逆向 → Element 循環 v01）
| 路徑 | 內容 |
| --- | --- |
| `workflows/reverse_element_loop_v01.md` | 逆向 → Element 四步循環：匯入與釐清、去識別化五軸拆解、Element 合成與 0 credits 關卡、實測回饋 → 版本化 diff；含新參考匯入槽位與多視角插入槽位 |
| `prompt-templates/elements/spatial_threshold_element_v01.md` | 空間光閾與礦物平面 Element：規格、量化關卡、決策規則與已 lint 驗證的純文字單幅 prompt（DRAFT，待審核） |

## 2026-12-24 新增（逆向 → Element 循環 v02）
| 路徑 | 內容 |
| --- | --- |
| `workflows/reverse_element_loop_v02.md` | v02 循環方法：v01 → v02 diff、工業化紀律 × 反規模輸出、介入式而非圖解式、9 視角介入式參照表；v01 保留 |
| `prompt-templates/elements/spatial_threshold_element_v02_matrix_and_slice.md` | 9 視角介入式矩陣，以及視角 2 的 v02 Element 規格、G1–G12 關卡與已 lint 驗證的純文字單幅 prompt（DRAFT，待審核）；v01 保留 |

## 2026-12-24 新增（逆向 → Element 循環 v03）
| 路徑 | 內容 |
| --- | --- |
| `workflows/reverse_element_loop_v03.md` | v03 循環方法：v02 → v03 diff、三層全棧審查（L1 Element／L2 Background／L3 Composite）、G13 關鍵影格明顯變化關卡、前一版實測教訓；v01、v02 保留 |
| `prompt-templates/elements/spatial_threshold_layered_v03.md` | 視角 2 的 v03 分層規格與 L1／L2／L3 三份已 lint 驗證的純文字單幅 prompt（DRAFT，待審核） |
