# Tuning Sensitivity

LaTeX tuning parameters and tradeoffs for the tuning module.

## microtype

- Reduces `Overfull \hbox` on tight page limits (e.g. NeurIPS 9 pages)
- Enable after main content is stable: `\usepackage{microtype}`
- Protrusion may interact with some fonts; check final PDF

## booktabs

- Never mix `\hline` with `\toprule` aesthetics on same table
- Add `\addlinespace` between panel blocks when needed

## cleveref

- Load after `hyperref` (venue style files often handle order)
- Use `\cref{fig:label}` — capitalize with `\Cref` at sentence start

## siunitx

- `S[table-format=2.3]` for aligned decimals
- Separate text columns with `l` or `c`

## Float Placement

- `[t]` top of column preferred for ML short papers
- `figure*` for two-column width architecture diagrams
- If page limit exceeded: move proofs or large tables to appendix per venue rules

## Page Limit

Read `page_limit_main` from `venue-profile.yaml`. Tuning reports `page_limit_status`: ok | at_risk | exceeded.
