# Conference Adaptation

SciOrchestrator’s core innovation is **venue adaptation without hardcoded profiles**. The repository is a **base template**; you supply the intelligence by adding papers from your target conference or journal.

---

## The Problem with Fixed Templates

Most “write my NeurIPS paper” tools embed:

- Fixed page limits
- Fixed section orders
- Fixed argument styles (always ablation-heavy)

That fails for:

- **Finance** (identification-first, 60-page manuscripts, JEL codes)
- **New years** (checklist changes, style file updates)
- **Workshops and journals** not in the template author’s list

SciOrchestrator **never ships venue rules in the skill**. It learns them from **your** `conference-papers/`.

---

## What You Provide

| Input | Location | Minimum |
|-------|----------|---------|
| Reference papers | `conference-papers/*.pdf` | 3 |
| Recommended | Same | 5 |
| Optional LaTeX source | `conference-papers/*.tex` | Helps style extraction |
| Your override | `venue-profile.yaml` | Manual edits after auto-generation |

---

## What the Analyzer Extracts

From each reference paper, the agent infers:

### Formatting

- Main text page limit (e.g. 9 vs 60)
- Column layout (one/two)
- Style file hints (`neurips_2025.sty`, `elsarticle`, etc.)
- Anonymization (double-blind, single-blind, none)
- Line numbering for review

### Structure

- Standard section titles and order
- Abstract length and density
- Whether a **Technical Overview** appears early (theory)
- Whether **Identification Strategy** appears in introduction (finance)
- Checklist or JEL requirements

### Narrative paradigm

| Paradigm | Signals in reference papers |
|----------|----------------------------|
| `empirical_ml` | Large benchmarks, ablation tables, architecture figures on page 1 |
| `theoretical` | Theorem/proof environments, technical overview section |
| `benchmark_dataset` | Taxonomy, annotation counts, embedding PCA figures |
| `finance_identification` | IV/RDD/DiD language, panels with SE in parentheses |

### Argumentation norms

- ML: ablation completeness, baseline strength, reproducibility checklist
- Finance: causal claims, confounding discussion, robustness tables

---

## Workflow

```mermaid
flowchart LR
    A[conference-papers/] --> B[Read PDFs and optional TeX]
    B --> C[Extract features]
    C --> D[Merge into venue-profile.yaml]
    D --> E[Draft module]
    D --> F[Critic module]
    D --> G[Tuning module]
```

1. **Ingest** — List and read files in `conference-papers/`.
2. **Extract** — Populate fields defined in [architecture.yaml](architecture.yaml) under `venue_profiles.schema`.
3. **Merge** — Resolve conflicts across papers (e.g. median page count, most common section order).
4. **Write** — Save `venue-profile.yaml` at repository root (gitignored by default).
5. **Consume** — All modules read the profile; no module assumes NeurIPS or JoF by default.

---

## Example Prompt (Venue Analysis Only)

```
Read all PDFs in conference-papers/. Produce venue-profile.yaml matching
the schema in docs/architecture.yaml. Include:
- page_limit_main, columns, anonymization
- narrative.paradigm
- argumentation flags (ml_ablation_required, finance_causal_claim_required)
- extracted_from.reference_papers (filenames only)
Do not copy copyrighted text into the YAML.
```

---

## Manual Overrides

Researchers may edit `venue-profile.yaml` after auto-generation:

```yaml
venue:
  name: ICML
  year: 2026
formatting:
  page_limit_main: 8   # override if call for papers differs
narrative:
  paradigm: empirical_ml
```

Commit overrides only if no copyrighted content is included.

---

## Discipline Comparison (Learned, Not Built-In)

The skill **discovers** which column applies:

| Dimension | Typical ML inference | Typical finance inference |
|-----------|---------------------|---------------------------|
| Page limit | ~9 | Much higher |
| Core evidence | Ablations, SOTA tables | Identification, IV/RDD |
| Extra LaTeX | Paper checklist | JEL codes, conflict statement |
| Critic emphasis | Missing ablation | Weak identification |

---

## Privacy and Licensing

- **Do not** redistribute PDFs in public GitHub repos without permission.
- **Do** store filenames in `extracted_from` for reproducibility.
- **Do** gitignore `venue-profile.yaml` if it contains notes tied to unpublished targets.

---

## Phase 2 Automation (Roadmap)

Planned: scripted PDF feature extraction, style file detection, automated merge into YAML. Until then, the Agent performs analysis via the skill instructions in [SKILL.md](../.cursor/skills/sci-orchestrator/SKILL.md).

---

## Related

- [getting-started.md](getting-started.md)
- [architecture.md](architecture.md)
- [faq.md](faq.md) — “Why not ship NeurIPS defaults?”
