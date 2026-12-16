# masks-and-grades

- mask 慣例：Nano Banana 與 FLUX 用「白＝修改、黑＝保留」；Ideogram 相反，且要給 input_width / input_height。mask 必須與原圖同尺寸。
- 三格 sheet 的 panel 邊界用暗欄掃描（gutter scan）找出，再用 panel 座標畫 mask。
- `grade-scripts/grade_shadows.py`：免費、確定性的局部調色。只在指定區域把 knee 以下的亮度用 gamma 壓暗，亮部不變；不能改幾何（例如去不掉凸起的前緣）。
- `masks/` 只放 mask 規格（座標、羽化），不放私人畫面。
