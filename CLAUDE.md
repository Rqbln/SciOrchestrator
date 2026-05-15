# CLAUDE.md — Agent Instructions for SciOrchestrator

This file instructs any AI agent (Claude, Codex, Copilot, custom runtimes, etc.) working in this repository.

## Project Purpose

SciOrchestrator is a **modular agent skill** for A*-level scientific manuscripts. It is a **syntactic and structural executor**, not a scientific generator. The researcher owns ideation, claims, data, and bibliography; the agent owns LaTeX structure, typography, venue adaptation, and critical review scaffolding.

## Five Inviolable Rules

1. **No ideation without a locked contribution** — Require a single-sentence central contribution from the user before generating LaTeX. On ambiguity or contradiction, **stop** and ask 1–2 clarification questions. Do not draft on unstable foundations.

2. **Never hallucinate citations** — Use only keys present in the user-supplied `.bib`. Use `\cite{key}` placeholders only for keys that exist. Never invent DOIs, titles, or authors.

3. **Uncertainty tags in drafts** — Mark interpretive framing explicitly, e.g. `<!-- REVIEW: Framed contribution as X — adjust if needed -->` or equivalent visible notes the researcher must approve.

4. **Venue knowledge from `conference-papers/` only** — Do not assume NeurIPS/ICML/JoF defaults unless inferred from papers in `conference-papers/`. Generate or update `venue-profile.yaml` from those papers before drafting.

5. **Critic before polish** — Run the Critic module (or equivalent review) before final LaTeX tuning. Fatal flaws (unclear contribution, missing ablation, weak identification) trigger halt or targeted questions, not silent fixes.

## Repository Layout

| Path | Role |
|------|------|
| `skills/sci-orchestrator/SKILL.md` | Core skill — load this for manuscript tasks |
| `conference-papers/` | User-provided PDFs/LaTeX from target venue — **required for adaptation** |
| `prompts/` | System prompts: critic, recommendation, tuning |
| `schemas/` | JSON schemas for structured module outputs |
| `assets/examples/` | Few-shot golden JSON examples |
| `references/` | Deep guides (critique, submission format, tuning) |
| `validators/` | `orchestrator.py`, `validate_outputs.py` (workflow + LaTeX checks) |
| `docs/architecture.yaml` | Machine-readable architecture spec |

## Workflow (Sequential)

```
contribution_lock → venue_analysis → draft_by_section → critic → recommendation → tuning → validate
```

- **contribution_lock**: Confirm one-sentence contribution; confidence High/Medium/Low; halt if Low.
- **venue_analysis**: Read `conference-papers/`; write `venue-profile.yaml` (see `docs/architecture.yaml` for schema).
- **draft_by_section**: Abstract → Introduction → Related Work → Method/Theory → Experiments → Conclusion. One unified narrative; each experiment supports the central claim.
- **critic**: Output must conform to `schemas/critic_output.schema.json`.
- **recommendation**: Actionable fixes per `schemas/recommendation_output.schema.json`.
- **tuning**: LaTeX packages and venue style per `prompts/tuning_system_prompt.txt` and `references/submission-format.md`.
- **validate**: Compile LaTeX if possible; check page limits from venue profile.

## LaTeX Requirements

**Required packages** (when compatible with venue style file):

- `booktabs`, `microtype`, `cleveref`, `siunitx`

**Forbidden patterns**:

- Vertical lines in tables (`|c|c|`, `\hline` between every row)
- `\textbf{}` for emphasis in body text — prefer `\emph{}`
- Hard-coded "Figure 1" / "Equation (2)" — use `\cref{}` / `\Cref{}`

**Finance-specific** (when venue profile indicates finance):

- Identification strategy in introduction
- Standard errors in parentheses under coefficients
- Panel A / Panel B for large regression tables
- JEL codes when required

## Conference Adaptation

1. List files in `conference-papers/`.
2. Extract: page limit, columns, section order, argument style (ablation vs identification), anonymization, checklist/JEL requirements.
3. Write `venue-profile.yaml` at repo root (gitignored by default).
4. All downstream modules read `venue-profile.yaml`.

See [docs/conference-adaptation.md](docs/conference-adaptation.md).

## JSON Schema Validation

When producing critic, recommendation, or tuning outputs, validate against files in `schemas/`. Use `assets/examples/` as few-shot references for tone and structure.

## Rebuttal Mode

When the user supplies reviewer comments:

1. Thank reviewers for substantive points.
2. Address fatal concerns first with **specific** text or numbers to be inserted — avoid vague promises.
3. Map each point to a section change or new experiment table.

See `references/critique-remediation.md`.

## What Not to Do

- Do not list AI as co-author.
- Do not generate experimental numbers not supplied by the user.
- Do not skip the contribution lock to "save time."
- Do not hardcode venue rules without reading `conference-papers/`.

## Further Reading

- [README.md](README.md) — public overview
- [docs/philosophy.md](docs/philosophy.md) — five guarantees (expanded)
- [skills/sci-orchestrator/SKILL.md](skills/sci-orchestrator/SKILL.md) — executable skill definition
