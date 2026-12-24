# Prompt lint 與衛生紀錄 v01（2026-12-24）

## 非預期的工業詞命中
禁用詞是用字串比對，寫否定句或運鏡術語也會命中：

| 原寫法 | 命中 | 改寫 |
| --- | --- | --- |
| rack focus | `\bracks?\b`（rack） | focus shift |
| warm shift | `(?<![Nn]o )warm(?! brown)` | shift toward yellow |
| amber light | amber | yellow light |
| no rain | 舊設定詞 `\bno rain\b` | 改寫成正向描述，例如 the air stays clear |

- 否定句（no warm …）仍可能命中，改寫成不含該詞的描述最安全。
- 每版 prompt 改動後重跑 lint，另存新版本號。

## 短 image-to-video prompt 的 lint 判讀
短的 i2v prompt 不會有靜態圖的 layout 段落，所以靜態圖專用的版面／調性／鎖檢查會 FAIL。名稱、工業詞、舊設定詞檢查仍然適用且必須通過；靜態圖專用檢查對 i2v 視為不適用，並在紀錄中註明。

## 破曉白色空間檢查（DW1–DW7）
依 lint 腳本中的實際檢查：
1. DW1：寫明 white-cube，且牆面 never the brightest（不比天窗亮）。
2. DW2：沒有 black-box、black ceiling、matt black walls 或展廳類措辭。
3. DW3：one square ceiling opening 是唯一光源，且 lamps off。
4. DW4：寫明 silver-and-white grade。
5. DW5：白色空間的 Element 參照存在（鏡頭／關鍵影格）。
6. DW6：破曉室內不套用暗室的 55–75% near-black 區間。
7. DW7：不寫 cold dawn，也不寫 pillar（白色空間沒有柱子）。

DW5 的 Element 名稱屬專案內部，這裡不列。

## 紀錄
- v01。
