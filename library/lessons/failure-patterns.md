# 失敗模式與對策（Wind Ledger，2026-12）

| 症狀 | 原因 | 對策 |
| --- | --- | --- |
| Element 把參考圖的台階、柱子一起帶進來 | Element 來源圖含整個構圖 | 裁切到只剩主體再建 Element；宣告 Take ONLY 外形/材質/光 |
| 用 medias 帶 Element 被拒 | 模型不支援該 role | 只在 prompt 中用 `<<<element id>>>` token |
| 近景 panel 太亮 | 白色經線、亮背景、寬光錐 | 經線寫 dim unbleached grey；縮光錐；或改用 mask 局部修改 |
| 燈色偏暖 | 參考材質的暖中間調 | 寫明 daylight-white 5000–5500K、highlights grey-white；量 R−B |
| P1 前景凸起前緣反覆出現 | 模型預設水池有邊 | 寫明 flush with the floor 仍可能失敗 → mask 局部修改 |
| 整面雨線把 near-black 拉低 | 雨線太亮太密 | hair-fine、low-contrast、只在光錐內帶銀 |
| count 與 batch_size 同時給 | 報價相乘 | 只給 count |
