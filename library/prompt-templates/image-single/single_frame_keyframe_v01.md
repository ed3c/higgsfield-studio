# 單張關鍵影格 prompt 模式 v01（2026-12-24）

用於「一鏡一張」的關鍵影格，不是三格 sheet。

## 1. SINGLE FRAME LOCK
在 LAYOUT LOCK 的位置放一段正面宣告，寫明輸出是一張完整畫面：

```
SINGLE FRAME LOCK: ONE single full-frame image of one camera view. No panels, no grid, no split screen, no borders, no labels, no captions.
```

## 2. 移除多格參照 token
- 三格 sheet 模板裡的 panel 位置詞（left panel / centre panel / right panel）、panel 之間的分隔、三等分 LAYOUT LOCK 都拿掉。
- Element token 只保留這一鏡看得到的 Element；宣告行同步刪除，否則 lint 的 token／宣告對照會不一致。
- 參考圖只用 `<<<image_1>>>`（已核准的 hero 格）加必要 Element；不要把其他鏡的關鍵影格一起當參考，模型會把別鏡的構圖混進來。

## 3. 參數（gpt_image_2_6）
| 參數 | 值 |
| --- | --- |
| quality | high |
| resolution | 2k |
| aspect_ratio | 16:9 |
| count | 4 |
| use_unlim | false |
| batch_size | **不要給** |

- 只給 `count`；`count` 與 `batch_size` 同時給時報價會相乘。
- 一批 4 張 = 8 credits（以送出前報價為準）。

## 4. 送出前
1. lint：名稱、工業詞、舊設定詞、版本專屬檢查。
2. 重新報價；價格不符或模型降級就停。
3. 產出後量 near-black、燈色 R−B、構圖與 Element 一致性，出看板給審核者。
4. 同一問題連續 2 輪沒改善：改局部修改或免費調色，不再整批重抽。

## 紀錄
- v01：由三格 sheet 模板改寫單張模式的經驗整理。
