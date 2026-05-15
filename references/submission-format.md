# Submission Format Reference

Venue-specific formatting is **learned from `conference-papers/`**, not hardcoded here. This file lists cross-venue patterns the tuning module applies when supported by `venue-profile.yaml`.

## Machine Learning (typical inference)

- Main content page cap (~9 pages) — figures/tables count
- Two-column layout; `figure*` for wide architecture figures
- Anonymous submission: omit `final` option, author blocks removed
- NeurIPS-style checklist in LaTeX when `checklist_required: true`
- LLM disclosure policy when AI is part of the method

## Finance (typical inference)

- Longer manuscripts; separate title page
- JEL classification when required
- Identification strategy in introduction
- Regression tables: SE in parentheses; Panel A/B splits
- Conflict-of-interest statements on title page

## LaTeX Packages (default tuning)

| Package | Purpose |
|---------|---------|
| booktabs | Professional tables |
| microtype | Margin and line breaking |
| cleveref | Smart cross-references |
| siunitx | Numeric column alignment |

## Always Forbidden

- Vertical rules in tables
- `\textbf` for body emphasis (use `\emph`)
- Hard-coded figure/equation numbers

See [docs/conference-adaptation.md](../docs/conference-adaptation.md).
