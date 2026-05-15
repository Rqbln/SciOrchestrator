# SciOrchestrator Architecture

Human-readable guide to the system design. For agents and CI, use [architecture.yaml](architecture.yaml).

---

## Design Principle

SciOrchestrator is a **three-layer disclosure model**:

| Layer | What happens |
|-------|----------------|
| **Discovery** | Agent recognizes a manuscript/LaTeX task |
| **Activation** | Skill loads with inviolable rules |
| **Execution** | Modules run in sequence with schema-validated outputs |

The skill is **not monolithic**. A single “write my paper” prompt would cause context loss, hallucinations, and structural drift. Instead, specialized prompts (critic, recommendation, tuning) and JSON schemas keep each step bounded.

---

## Repository Roles

```
Researcher                          SciOrchestrator (base repo)
─────────                          ───────────────────────────
Ideas, proofs, data        →       conference-papers/  (venue examples)
Verified .bib              →       prompts/, schemas/  (orchestration)
One-sentence contribution  →       SKILL.md            (rules + workflow)
                               →   venue-profile.yaml  (generated, local)
                               →   LaTeX manuscript    (output)
```

The repo ships **templates and orchestration**, not venue-specific knowledge. All venue rules are **inferred from papers you add**.

---

## Module Pipeline

```mermaid
sequenceDiagram
    participant R as Researcher
    participant O as Orchestrator
    participant V as VenueAnalyzer
    participant D as DraftGenerator
    participant C as Critic
    participant Rec as Recommendation
    participant T as Tuning
    participant Val as Validator

    R->>O: contribution + bib + conference-papers
    O->>O: contribution_lock
    alt Low confidence
        O->>R: clarification questions
        R->>O: answers
    end
    O->>V: analyze reference papers
    V->>O: venue-profile.yaml
    O->>D: draft sections
    D->>C: manuscript
    C->>Rec: critic JSON
    Rec->>T: recommendations
    T->>Val: LaTeX
    alt compile or page error
        Val->>T: error feedback
    else pass
        Val->>R: submission-ready output
    end
```

### 1. Contribution lock

Before any LaTeX:

- Extract or confirm **one sentence** central contribution.
- Assign confidence: `high` | `medium` | `low`.
- If `low`: ask at most **two** targeted questions; do not draft.

### 2. Venue analysis

Read `conference-papers/` (minimum 3 PDFs, recommend 5). Emit `venue-profile.yaml` with page limits, narrative paradigm, checklist/JEL needs, and anonymization rules.

### 3. Draft generation

Section-by-section prose and LaTeX skeleton. Every experiment must support the central claim. Include **uncertainty tags** on interpretive choices.

### 4. Critic (Reviewer 2)

Structured JSON per `schemas/critic_output.schema.json`. Evaluates novelty, validity, clarity, reproducibility, impact — plus domain extras (ablations vs identification).

### 5. Recommendation

Concrete fixes mapped to sections. Does not invent numbers or citations.

### 6. Tuning

LaTeX packages, table formatting, cross-references, finance/ML typographic norms.

### 7. Validation

Schema check + (Phase 3) LaTeX compile + page limit.

---

## Directory Reference

| Directory | Purpose |
|-----------|---------|
| `conference-papers/` | User drops target-venue PDFs — **required for adaptation** |
| `.cursor/skills/sci-orchestrator/` | Cursor skill (`SKILL.md`, `reference.md`, `examples.md`) |
| `prompts/` | System prompts per module |
| `schemas/` | JSON contracts for module outputs |
| `assets/examples/` | Golden few-shot examples |
| `references/` | Long-form guides (critique, submission, tuning) |
| `validators/` | Python orchestrator and validation stubs |

---

## Narrative Archetypes

The venue analyzer classifies reference papers and sets `narrative.paradigm` in the venue profile:

| Paradigm | Typical structure |
|----------|-------------------|
| `empirical_ml` | Problem → method → large-scale experiments → ablations → mechanism analysis |
| `theoretical` | Result statement → technical overview → theorems → proofs (appendix OK) |
| `benchmark_dataset` | Taxonomy → annotation methodology → scale stats → embedding visualizations |
| `finance_identification` | Identification strategy in intro → econometrics → panels with SE in parentheses |

Draft and critic modules read this field from `venue-profile.yaml`.

---

## AI vs Finance: Structural Divergence

| Dimension | ML (NeurIPS / ICML / ICLR) | Finance (AFA / JoF / WFA) |
|-----------|----------------------------|---------------------------|
| Page limit | ~9 main content | Up to ~60 incl. appendix |
| Proof style | Ablations, benchmarks | Identification, IV/RDD/DiD |
| Transparency | Paper checklist in LaTeX | JEL codes, conflict declarations |
| Critic focus | Missing ablation, weak baselines | Weak identification, confounding |

The skill does not embed this table as defaults — it **learns** which row applies from your `conference-papers/`.

---

## Schema and Prompt Coupling

Each execution module has:

1. `prompts/<module>_system_prompt.txt` — behavior and tone
2. `schemas/<module>_output.schema.json` — required JSON shape
3. `assets/examples/<module>_*.json` — few-shot calibration

This triplet prevents unstructured rambling and keeps outputs machine-checkable.

---

## Extension Points (Roadmap)

- **Phase 2:** Automated PDF → `venue-profile.yaml`
- **Phase 3:** `latexmk` loop, page counter, rebuttal generator
- **Phase 4:** Community venue profiles (YAML only, no PDF redistribution)

See [ROADMAP.md](../ROADMAP.md).

---

## Related Documents

- [philosophy.md](philosophy.md) — five guarantees (ethics-facing)
- [conference-adaptation.md](conference-adaptation.md) — paper ingestion workflow
- [architecture.yaml](architecture.yaml) — full YAML spec
