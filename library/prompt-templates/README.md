# prompt-templates

- `image-sheet/`：三格 16:9 sheet。順序：標題 → Element 宣告（ROLE / SCOPE / EXCLUDE / STRENGTH）→ IMAGE REGISTER → LAYOUT LOCK → PALETTE LOCK → INSTALLATION LOCK → SPACE → LIGHT LOCK → … → NEVER → POSITIVE CONSTRAINTS。見 prompt_linter.py。
- `edit/`：局部修改。只描述 mask 內要改的事，再用 PRESERVE 列出不能動的東西。
- `video/`：5 s image-to-video，從已核准的格出發，只允許一個緩慢變化。

Element 只用 `<<<element id>>>` token 寫在 prompt 裡；用 medias 帶 Element 對 GPT Image 2.6 無效。
