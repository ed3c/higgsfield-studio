# higgsfield-studio

Minimal root instructions. Prompt and image checks are executable:

```bash
python3 tools/methodology_audit/prompt_linter.py <prompt files>
python3 tools/methodology_audit/visual_alignment_scorer.py <images> --prior <prior master images>
python3 -m pytest -q tools/methodology_audit
```
