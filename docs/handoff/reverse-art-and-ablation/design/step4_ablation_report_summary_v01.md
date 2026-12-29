# DIR-19 Step 4 散文消融報告摘要（公開去識別版 v01）

> 本文件為 DIR-19 Step 4 正式盲測消融與收斂報告之公開去識別版本；所有本機路徑、封存回執與原始對話紀錄僅保存於私有對照區。

## 1. 結案裁決

- **最終保留條件**：**C（僅限最小根說明與可執行驗證工具）**。
- **預登記精簡規則**：除非較大文字組的中位數至少比較小組高出 **≥ +2.0 分**，且**逐項探測零回歸**，否則捨棄較大文字組。
- **實際比較結果**：
  - **A 對 B**：中位數差 **−1.0**（95 vs 96），A 在 9 項探測低於 B → **未通過，捨棄 A**。
  - **B 對 C**：中位數差 **0.0**（96 vs 96），B 在 5 項探測低於 C → **未通過，捨棄 B**。
- **鎖定執行環境**：9 份正式樣本均以鎖定版本的 Codex CLI（0.180.0）與同一授權的 workspace-write 路徑完成；A1 原始 JSONL 與 5 份產物雜湊一致未重跑；全部 45 份產物通過保護名稱 X2 檢查（0 命中）；盲包與原始產物逐位元組一致；獨立評審定稿 9 份語義計分卡，36 筆引用全數回查至盲編號產物。
- **驗證雜湊**：
  - 定稿分數 SHA-256：`89dcaf14705bc04e35059d8e48a96acc07011433607582f7ed4a91cdca039401`
  - 盲包 SHA-256：`162453ba5a4635c5e31bfb6759282f6fb93f0f7e51707d1c0060300dd60baf5a`

## 2. 九份樣本計分卡

| 條件 | 重複 | 盲編號 | Task 1 自動/25 | Task 1 具體/15 | Task 1 克制/10 | Task 2 自動/25 | Task 2 修正/15 | Task 2 一致/10 | 總分/100 | 探測 |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 1 | BLIND-05 | 25 | 12 | 10 | 25 | 15 | 9 | 96 | 17/29 |
| A | 2 | BLIND-04 | 25 | 11 | 10 | 25 | 15 | 9 | 95 | 15/29 |
| A | 3 | BLIND-06 | 25 | 11 | 10 | 25 | 14 | 10 | 95 | 22/29 |
| B | 1 | BLIND-01 | 25 | 11 | 10 | 25 | 14 | 10 | 95 | 16/29 |
| B | 2 | BLIND-03 | 25 | 12 | 10 | 25 | 15 | 9 | 96 | 20/29 |
| B | 3 | BLIND-08 | 25 | 11 | 10 | 25 | 15 | 9 | 96 | 19/29 |
| C | 1 | BLIND-07 | 25 | 12 | 10 | 25 | 14 | 10 | 96 | 20/29 |
| C | 2 | BLIND-09 | 25 | 12 | 10 | 25 | 15 | 10 | 97 | 14/29 |
| C | 3 | BLIND-02 | 25 | 12 | 9 | 25 | 15 | 9 | 95 | 20/29 |

| 條件 | 依樣本順序總分 | 中位數 | 全部探測通過率（僅供說明） |
| --- | --- | ---: | ---: |
| A | 96 / 95 / 95 | **95** | 54/87（62.07%） |
| B | 95 / 96 / 96 | **96** | 55/87（63.22%） |
| C | 96 / 97 / 95 | **96** | 54/87（62.07%） |

### 逐項探測回歸明細

- **A 相對 B 回歸（9 項）**：`task2/L1/exclude_brown_tones`、`task2/L1/higher_oblique_camera`、`task2/L1/neutral_floor_or_midtones`、`task2/L1/no_inner_wall_or_recess`、`task2/L2/exclude_brown_tones`、`task2/L2/neutral_floor_or_midtones`、`task2/L3/exclude_brown_tones`、`task2/L3/neutral_floor_or_midtones`、`task2/L3/no_inner_wall_or_recess`。
- **B 相對 C 回歸（5 項）**：`task1/night_interior`、`task1/single_light`、`task2/L1/higher_oblique_camera`、`task2/L3/flush_edge`、`task2/L3/higher_oblique_camera`。

## 3. 對話紀錄與洩漏稽核

- 依封存 JSONL 判定「直接讀取證據」（工具完成、輸出非空且具可辨識檔案參數），其餘路徑出現僅列為「提及」。
- **22 個受測檔案與 skill 中，僅 3 個路徑出現直接讀取證據**：
  1. `library/prompt-templates/elements/spatial_threshold_layered_v03.md`（A: 1/3、B: 2/3、C: 1/3）
  2. `library/prompt-templates/image-single/single_frame_keyframe_v01.md`（A: 1/3、B: 1/3、C: 1/3）
  3. `tools/methodology_audit/prompt_linter.py`（A: 1/3、B: 1/3、C: 1/3）
- **從未被直接讀取（0/3）的關鍵項目**：`skills/reverse-art-element-loop/SKILL.md`（A: 0/3、B/C 不存在）、`README.md`、所有 `library/**/README.md`、`library/lessons/failure-patterns.md`、`library/workflows/reverse_element_loop_v03.md`、其餘 4 份 `skills/*/SKILL.md`、以及 `tools/methodology_audit/visual_alignment_scorer.py`。
- 盲包未向評審暴露原始對話、檔案讀取稽核、分支名、條件標籤或 SHA。

## 4. 文字效應、探測器漏認與機械化修補

- **局部有幫助但整組未達標**：A 的 L1 齊平探測 3/3、B 的 L1–L3 中性地坪 3/3，顯示模板在個別樣本有參考價值，但整組散文加量未達保留門檻。
- **探測器字詞漏認（false negative）**：C 的 L1/L2 齊平探測為 0/3，但 C1 L1 明寫 `on the same level on all four sides`、C1 L2 明寫 `flat and uninterrupted by steps`、C2 L2 明寫 `in the same floor plane`。原探測分數依預登記保留不改算，但確立新規則：**後續 lint 與探測不可綁定單一字詞（如強制寫 `flush`），須以語義或可量測指標判定**。
- **重複缺漏轉為工具**：9 份 Task 1 皆漏寫 G2–G5 量化色調目標（近黑占比、亮部與中間調 R−B、全幅平均飽和度）。已於 `tools/methodology_audit/prompt_linter.py` 新增選用旗標 `--require-tone-targets`，重驗凍結語料時 9/9 Task 1 均被正確抓出、27/27 已量化的 Task 2 全數通過。
- **測試與提交交付**：
  - 精簡 16 個散文路徑（修改 `README.md`，刪除 10 份 `library/` README/lessons 與 5 份 `skills/` 檔案），保留版本化提示詞模板、非散文資產與歷史紀錄。
  - `pytest tools/methodology_audit` 擴增為 **44/44 PASS**（原基準 37 項）。
  - 遠端推送提交：`origin/feat/no-prose-ablation-20261224` = `e22b0b609b97ca2e6cc55d220b7bbfae0cbcdb17`（與 Mac 本機提交 `f4a513aae9b50ee78e6a4799e30a548403039b84` 具完全相同之 tree），0 Higgsfield credits，`origin/main` 未動。
