# SciOrchestrator — Reference

Detailed module documentation. Core rules live in [SKILL.md](SKILL.md).

---

## Module: Contribution Lock

**Purpose:** Ensure the manuscript is one unified claim, not a bag of experiments.

**Procedure:**

1. Request or extract exactly one sentence: *"We [verb] [result] for [problem] by [method], unlike [prior work] because [reason]."*
2. Rate confidence:
   - **High** — unambiguous inputs, single thread
   - **Medium** — minor gaps; proceed with tags
   - **Low** — contradictory goals or missing result; **halt**
3. Maximum two clarification questions on low confidence.

**Outputs:** `contribution_sentence`, `confidence`, optional `clarification_log`.

---

## Module: Venue Analyzer

**Purpose:** Build `venue-profile.yaml` from `conference-papers/`.

**Reads:** PDF text/layout; optional `.tex` + `.sty`.

**Writes:** See `docs/architecture.yaml` → `venue_profiles.schema`.

**Paradigm detection heuristics:**

| Signal | Paradigm |
|--------|----------|
| Ablation tables, SOTA comparisons, arch figure p.1 | `empirical_ml` |
| Theorem environments, Technical Overview | `theoretical` |
| Taxonomy, annotation N, PCA of embeddings | `benchmark_dataset` |
| Identification strategy in §1, IV/RDD/DiD | `finance_identification` |

---

## Module: Draft Generator

**Abstract (ML heuristic):** Problem → gap → method → key result → implication (≈5 dense sentences).

**Introduction (ML):** Claim in paragraph 1; minimal history; contribution bullets; figure* overview when appropriate.

**Introduction (finance):** Identification strategy before results; economic mechanism; preview tables.

**Related work:** Group by **idea** (e.g. "gating mechanisms", "transductive online learning"), not chronological author lists.

**Experiments:** Comparisons → ablations → mechanism analysis (ML). Robustness, alternative specs (finance).

---

## Module: Critic

**Persona:** Reviewer 2 — rigorous, specific, fair.

**JSON dimensions** (see schema): `novelty`, `technical_validity`, `clarity`, `reproducibility`, `impact`, `fatal_flaws[]`, `major_issues[]`, `minor_issues[]`.

**ML-specific checks:**

- Is contribution one clear sentence?
- Ablations isolate components?
- Baselines competitive?
- Reproducibility / compute stated?

**Finance-specific checks:**

- Identification strategy credible?
- OVB / reverse causality discussed?
- Standard errors and clustering appropriate?

**Must not:** Auto-rewrite paper or add citations.

---

## Module: Recommendation

Maps each critic issue to:

- `section` — target heading
- `action` — add paragraph, new table, rewrite paragraph
- `draft_snippet` — optional LaTeX/text **using only user-supplied numbers**
- `priority` — fatal | major | minor

---

## Module: Tuning

**Packages:**

```latex
\usepackage{booktabs}
\usepackage{microtype}
\usepackage{cleveref}
\usepackage{siunitx}
```

**Table template:**

```latex
\begin{table}[t]
  \centering
  \caption{...}
  \label{tab:main}
  \begin{tabular}{lS[table-format=2.3]S[table-format=2.3]}
    \toprule
    Method & {Metric A} & {Metric B} \\
    \midrule
    Ours   & 1.23 & 4.56 \\
    \bottomrule
  end{tabular}
\end{table}
```

**Cross-refs:** `Figure~\cref{fig:arch}` not `Figure 1`.

---

## Module: Validation

**Phase 1:** JSON schema validation only.

**Phase 3:** `latexmk`, page count, anonymization scan.

**Script:** `validators/validate_outputs.py`

---

## File Map

| Path | Content |
|------|---------|
| `references/critique-remediation.md` | Rebuttal tactics |
| `references/submission-format.md` | Venue formatting deep dive |
| `references/recommendation-action.md` | How to apply recommendations |
| `references/tuning-sensitivity.md` | microtype, float placement |
| `references/format-logs.md` | LaTeX log interpretation |

---

## Orchestrator (Python)

`validators/orchestrator.py` — intended sequential runner:

```
contribution_lock → venue_analysis → draft → critic → recommendation → tuning → validate
```

Extend in Phase 2–3; stubs acceptable in Phase 1.
