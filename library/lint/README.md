# lint

每版 prompt 送出前跑 `tools/methodology_audit/prompt_linter.py`，任何 FAIL 就先修；CI（`.github/workflows/methodology-audit.yml`）會重跑同一套檢查。

規則本身以程式為準，不再用散文重述：

```bash
python3 tools/methodology_audit/prompt_linter.py <prompt 檔> [--profile auto|prompt|keyframe|i2v|library] [--layer auto|L1|L2|L3] [--names <私有名稱清單>]
python3 tools/methodology_audit/visual_alignment_scorer.py <候選圖> --prior <前版主檔> [--band mid|close]
```

- 名稱清單放私有工作區，不進 repo；用 `--names` 載入。
- `lint_generic.py` 是舊的通用版，保留作歷史紀錄。
- 程式尚未涵蓋、仍需人工判斷的項目：調性句（「顏色來自光」、grade 句）、版本專屬要求、破曉白色空間 DW1–DW7（見 `prompt_hygiene_v01.md`）。
