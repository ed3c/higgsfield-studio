# Seedance 2.0 Mini 720p 5 s 固定機位 image-to-video cookbook v01（2026-12-24）

參數：`seedance_2_0_mini`，720p，5 s，16:9，count 1，generate_audio false，use_unlim false，start_image = 已核准的主檔。成本 5 credits／支（送出前重新報價）。對照：Seedance 2.5 同長度約 35 credits／支。

基底模板：`i2v_5s_test_template_v01.txt`（CAMERA LOCK、LIGHT LOCK、DARK LOCK）。

## 1. 鎖定暗背景霧（案例：夜間暗室，第二輪）
- 第一輪問題：後半段背景霧變亮、變淡。
- 第二輪寫法：把背景霧當成「不動的材質」來寫，例如
  - the background mist stays exactly as dark and dense as in the first frame, in every frame
  - no brightening, no thinning, no added haze light; the mist does not glow
  - 只允許一個動作（例如水面微光），背景不動。
- 結果：背景亮度首→末 29.8 → 28.7；近黑全程在目標區間；機位鎖定 → 通過。

## 2. 鎖定陰天漫射天窗光（案例：破曉白色空間，第二輪）
- 第一輪問題：後半出現直射陽光光斑，整體變亮，亮部由冷轉暖（平均亮度 92.89 → 107.60；亮部 R−B −8.97 → +6.08）。
- 第二輪寫法：
  - overcast, diffused skylight only; light is soft and even
  - no direct sunlight, no sunbeams, no light shafts, no sun patches on the floor or walls
  - exposure and colour temperature stay constant; highlights stay cool grey-white
  - 避免使用「warm」一類詞（見 lint 紀錄）。
- 結果：無陽光光斑；平均亮度 94.21 → 98.28；亮部 R−B −8.46 → −8.21；機位鎖定 → 通過。保留：開頭約 0.5 s 有輕微提亮（約 +3.5），審核者看片後接受。

## 3. 機位鎖定量測的 ROI 注意事項
- 用固定靜物區域做梯度比對，估算位移。
- **不要選貼著畫面邊緣的 ROI**（例如 y = 0 的上緣）。空邊 ROI 會得到固定的錯誤值（例如 12 px），連同一幀和自己比也一樣。
- 選離邊緣有內縮的靜物：側牆、右側地坪、後牆、上方橫桿（內縮）。
- 多個 ROI 結果一致、且同一幀自比為 0 時，才採信位移數字。

## 4. 已知限制（觸發兩輪停止關卡）
- 廣角／側面鏡頭的細同心圓漣漪：兩輪都不可辨。
- 牆面微弱波光：兩輪都太淡。
- 前景幻覺：模型在前景底部補出主檔沒有的圓形水池。
- 明亮白色空間的近黑地坪上限：地坪無法壓到近黑目標區間（兩輪都只有 0.1–0.9%）。此時由審核者決定是否放寬目標，不繼續重抽。

連續 2 輪沒改善就暫停該線，改由審核者決定後續做法。

## 紀錄
- v01：整理本輪四支短片的驗證結果。
