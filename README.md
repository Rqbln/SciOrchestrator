# SciOrchestrator

**A modular Cursor skill that turns your research into submission-ready LaTeX — without inventing your science.**

SciOrchestrator is a **syntactic and structural executor**, not a scientific generator. You own the ideas, the proofs, the identification strategy, and the bibliography. The agent owns the LaTeX: structure, typography, cross-references, tables, and venue-specific formatting — learned from **papers you provide** for your target conference or journal.

---

## What This Is (And What It Is Not)

| SciOrchestrator **is** | SciOrchestrator **is not** |
|------------------------|----------------------------|
| A LaTeX and structure assistant | A co-author that invents results |
| A template that adapts to **your** venue via reference PDFs | A fixed NeurIPS/ICML-only boilerplate |
| A Reviewer 2 sparring partner | A replacement for peer review |
| A citation **formatter** for your verified `.bib` | A literature search or citation generator |

The repository is a **base**: you drop target conference papers into `conference-papers/`, supply your contribution and data, and the skill configures itself to write *for that venue*.

---

## Five Guarantees to the Scientific Community

### 1. Absolute Monopoly on Ideation

The agent cannot invent science. Before any LaTeX is generated, the orchestrator requires a **single-sentence central contribution**, validated by you. If inputs are ambiguous or contradictory, the system **stops** and asks one or two targeted clarification questions — it refuses to draft on unstable foundations.

### 2. Liberation from Typographic Labor (LaTeX)

Researchers spend hours on packages and layout instead of on proofs and identification. SciOrchestrator automates professional typography, including:

- **`booktabs`** — publication-quality tables without vertical rules
- **`microtype`** — margin and line-break tuning (critical for strict page limits, e.g. NeurIPS 9 pages)
- **`cleveref`** — consistent automatic cross-references (`\cref{}`)
- **`siunitx`** — decimal-aligned numeric columns in results tables

You delegate syntax; you keep time for causal identification, ablations, and mathematical argument.

### 3. Zero-Hallucination Citation Policy

The core skill (`SKILL.md`) enforces an **absolute ban on inventing citations**. The agent may reserve `\cite{}` placeholders and format bibliography entries, but every key must come from **your verified `.bib` file**. No fabricated DOIs, no invented authors.

### 4. Co-Piloting Workflow with Approval Gates

Drafts deliberately include **uncertainty tags**, e.g.:

> *Framed contribution as X — adjust if needed*

You must validate framing before the pipeline advances. This aligns with editorial norms such as those of the *Journal of Finance*: authors remain solely responsible for the text and must manually verify every output.

### 5. Reviewer 2 Sparring Partner

The **Critic** module (`prompts/critic_system_prompt.txt`) stress-tests your draft for fatal review flaws: unclear contribution, missing ablations, weak causal identification, scope mismatch. It does not write science for you — it prepares you to defend the paper and draft surgical rebuttals.

---

## How It Works

### Three phases (Discovery → Activation → Execution)

1. **Discovery** — The agent detects a manuscript-writing task and whether `conference-papers/` and inputs are present.
2. **Activation** — The skill loads (`sci-orchestrator`) with its rules and references.
3. **Execution** — Sequential modules run: analyze venue → draft → criticize → recommend → tune LaTeX → validate.

### Iterative pipeline

```mermaid
flowchart TD
    subgraph userInput [Researcher Input]
        A[Central Contribution] --> B[Experimental Results]
        B --> C[Verified .bib File]
        C --> D[Target Conference Papers]
    end

    subgraph skillEngine [SciOrchestrator Skill]
        E[Conference Analyzer] --> F[Venue Profile YAML]
        F --> G[Draft Generator]
        G --> H[Critic Module]
        H --> I[Recommendation Module]
        I --> J[LaTeX Tuning Module]
        J --> K[Validation]
        K -->|Errors| J
        K -->|Pass| L[Submission-Ready PDF]
        H -->|Fatal Flaw| M[Clarification Request]
        M --> G
    end

    D --> E
    A --> G
    B --> G
    C --> G
```

---

## Quick Start

1. **Clone** this repository into your project (or add it as a submodule).
2. **Drop 3–5 accepted papers** from your target venue into [`conference-papers/`](conference-papers/) (PDF or LaTeX source if available).
3. **Prepare inputs**: one-sentence contribution, results/figures, verified `references.bib`.
4. **Invoke the skill** in Cursor: ask to use `sci-orchestrator` to draft or format your manuscript for that venue.

See [docs/getting-started.md](docs/getting-started.md) for the full walkthrough.

---

## Conference Adaptation (Core Design)

SciOrchestrator ships **no hardcoded venue profiles**. It is a blank orchestration template. Venue knowledge comes entirely from **your** reference papers:

| You provide | The skill learns |
|-------------|------------------|
| NeurIPS / ICML / ICLR PDFs | Page limits, checklist, ablation narrative, two-column figures |
| AFA / JoF / WFA-style PDFs | Identification-first structure, JEL codes, long-form tables, standard errors in parentheses |

The analyzer produces a local `venue-profile.yaml` that configures drafting, criticism, and LaTeX tuning. Details: [docs/conference-adaptation.md](docs/conference-adaptation.md).

---

## Repository Structure

```
SciOrchestrator/
├── README.md                 # You are here
├── CLAUDE.md                 # Instructions for AI agents in this repo
├── ROADMAP.md                # Development roadmap
├── docs/                     # Human + machine documentation
│   ├── architecture.yaml     # Machine-readable spec
│   ├── architecture.md
│   ├── philosophy.md
│   ├── getting-started.md
│   ├── conference-adaptation.md
│   └── faq.md
├── .cursor/skills/sci-orchestrator/
│   ├── SKILL.md              # Core skill (<500 lines)
│   ├── reference.md
│   └── examples.md
├── conference-papers/          # YOUR target venue papers (required)
├── prompts/                  # Critic, recommendation, tuning prompts
├── schemas/                  # JSON output schemas
├── assets/examples/          # Few-shot golden examples
├── references/               # Deep-dive guides per module
└── validators/               # Orchestrator + LaTeX validation (Phase 3)
```

---

## Ethical Commitment

- **NeurIPS / ICML / ICLR**: Paper Checklist, reproducibility statements, LLM-use policy when AI is part of the method — the skill can **insert checklist blocks** you attest to; it does not attest for you.
- **Finance journals (e.g. JoF, AFA)**: Authors remain responsible for all text; AI used for data classification or analysis must be documented (model version, prompts). **AI is never a co-author.**
- **This tool**: Document SciOrchestrator in your methods or acknowledgments if your venue requires disclosure of writing assistance.

Full rationale: [docs/philosophy.md](docs/philosophy.md).

---

## Documentation Index

| Document | Audience |
|----------|----------|
| [docs/getting-started.md](docs/getting-started.md) | New users |
| [docs/philosophy.md](docs/philosophy.md) | PIs, ethics committees, co-authors |
| [docs/architecture.md](docs/architecture.md) | Engineers, contributors |
| [docs/architecture.yaml](docs/architecture.yaml) | Agents, CI |
| [docs/conference-adaptation.md](docs/conference-adaptation.md) | Anyone targeting a specific venue |
| [docs/faq.md](docs/faq.md) | Skeptical reviewers |
| [ROADMAP.md](ROADMAP.md) | Contributors |

---

## License & Citation

SciOrchestrator is released under the **[MIT License](LICENSE)** — permissive open source, suitable for academic and commercial use, with no copyleft obligations. You may fork, embed the skill in lab workflows, and redistribute with attribution.

If you use SciOrchestrator in a paper, cite the repository URL and disclose AI-assisted formatting per your venue’s policy.

**SciOrchestrator does not replace scientific judgment. It returns time to science.**
