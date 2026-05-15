# LaTeX Log Interpretation

Quick reference for `validators/validate_outputs.py` (Phase 3) and manual debugging.

## Common Errors

| Log message | Typical fix |
|-------------|-------------|
| `Undefined control sequence` | Missing package or typo in command |
| `Missing $ inserted` | Math mode in text |
| `Extra alignment tab` | Column count mismatch in `tabular` |
| `Lonely \item` | List environment broken |
| `Citation undefined` | Missing `.bib` key — **do not invent key**; add to user `.bib` |

## Warnings to Address

| Warning | Tuning action |
|---------|---------------|
| `Overfull \hbox` | microtype; rephrase; shorten floats |
| `Underfull \hbox` | Usually acceptable |
| `Float too large` | Resize figure or move to appendix |
| Page limit exceeded | Shorten intro/related work per venue profile |

## Compilation Command

```bash
latexmk -pdf -interaction=nonstopmode manuscript/main.tex
```

Log file: `manuscript/main.log`
