# lint

每版 prompt 送出前跑 lint，任何 FAIL 就先修。規則演進（Wind Ledger v1 → v17）：

| 類別 | 檢查 |
| --- | --- |
| 長度 | ≤ 12,000 字元（硬上限 16,384） |
| 名稱 | 不得出現在世藝術家名、作品名、展覽名；名單放私有工作區，不進 repo |
| 參照 | 每個 token 都有宣告行，含 ROLE 與強度詞；Element 只能是核准的 id |
| 鎖 | IMAGE REGISTER / PALETTE LOCK / INSTALLATION LOCK 出現在前 3,000–4,500 字元 |
| 調性 | 「顏色來自光」、no neon、grade 句、black-and-silver |
| 工業詞 | 禁用工廠、倉庫等詞彙（steel 只允許 steel reed） |
| 機械補丁殘留 | 重複字、舊設定詞 |
| 版本專屬 | 每一版的新要求各一條（例：p6 的燈色、前緣齊平） |

`lint_generic.py` 是不含名稱清單的通用版；名稱清單用 `--names <私有檔路徑>` 載入。
