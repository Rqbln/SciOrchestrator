# Getting Started with SciOrchestrator

This guide walks you from zero to your first venue-adapted manuscript draft with any AI agent.

**Time:** ~15 minutes setup + your writing/review time.

---

## Prerequisites

- An **AI coding agent** or IDE that can load project instructions (skills, rules, or `SKILL.md`)
- A **target venue** in mind (e.g. NeurIPS 2026, Journal of Finance)
- **3–5 published papers** from that venue (PDF strongly recommended)
- Your research inputs: contribution, results, figures, **verified** `references.bib`
- Optional: LaTeX distribution (`latexmk`) for local compile (Phase 3 validator)

---

## Step 1: Get the Repository

```bash
git clone <your-sciorchestrator-url> SciOrchestrator
cd SciOrchestrator
```

Or add as a submodule inside your paper project:

```bash
git submodule add <url> SciOrchestrator
```

The skill lives at `skills/sci-orchestrator/` and is available when this folder is in your workspace (point your agent at `SKILL.md`).

---

## Step 2: Add Target Conference Papers

Copy **3–5 representative accepted papers** into:

```
conference-papers/
├── paper1.pdf
├── paper2.pdf
└── ...
```

**Tips:**

- Prefer recent best-paper or oral papers for narrative quality.
- Mix empirical/theoretical only if your submission matches that mix.
- If you have LaTeX source from arXiv, you may add `.tex` + `.sty` alongside PDFs.
- Do **not** commit copyrighted PDFs to a public repo if license forbids it — use `.gitignore` or keep papers local.

See [conference-adaptation.md](conference-adaptation.md).

---

## Step 3: Prepare Researcher Inputs

Create a short brief the agent will use (markdown or plain text in your project):

```markdown
## Central contribution (one sentence)
We prove that [X] under [conditions], improving [Y] by [Z] over [baseline].

## Confidence
high | medium | low

## Data / results available
- Table 1: accuracy on ...
- Figure 2: training curves ...
- Proof sketch: ...

## Bibliography
Path: references.bib (verified; all keys I may cite are in this file)

## Target venue
Inferred from conference-papers/ (do not hardcode unless overriding)
```

**Rules:**

- If you cannot state the contribution in one sentence, fix that before invoking the skill.
- Never ask the agent to “find related work” without a `.bib` you trust.

---

## Step 4: Invoke the Skill

Open the workspace containing SciOrchestrator and ask your agent explicitly, for example:

> Use the **sci-orchestrator** skill. Read `skills/sci-orchestrator/SKILL.md`, then `conference-papers/`, generate `venue-profile.yaml`, and draft an abstract and introduction from my brief. Apply contribution lock first. No citations except keys in `references.bib`.

Recommended first commands:

1. **Venue analysis only** — “Analyze `conference-papers/` and write `venue-profile.yaml`.”
2. **Contribution lock** — “Confirm my one-sentence contribution; ask if ambiguous.”
3. **Section draft** — “Draft abstract + introduction with uncertainty tags.”
4. **Critic pass** — “Run Reviewer 2 critique as JSON per `schemas/critic_output.schema.json`.”

---

## Step 5: Review Approval Gates

Search your draft for review tags, e.g.:

```
REVIEW: Framed contribution as ...
REVIEW: Assumed baseline is ...
```

Edit or approve each tag. **You** are the author; the agent proposed framing.

---

## Step 6: LaTeX and Validation (Phase 3+)

When `validators/validate_outputs.py` is fully implemented:

```bash
python validators/validate_outputs.py --tex manuscript/main.tex
```

Until then, compile manually with `latexmk` and check page count against `venue-profile.yaml`.

---

## Minimal `venue-profile.yaml` Example

After analysis, you should have a file like:

```yaml
venue:
  name: NeurIPS
  type: conference
  year: 2026
formatting:
  page_limit_main: 9
  columns: two
  anonymization: double_blind
  checklist_required: true
narrative:
  paradigm: empirical_ml
  introduction_max_pages: 1.5
argumentation:
  ml_ablation_required: true
extracted_from:
  reference_papers:
    - paper1.pdf
    - paper2.pdf
```

---

## Using the Skill in Another Project

1. Copy or submodule SciOrchestrator into the project root.
2. Add your `conference-papers/` and `references.bib` there (or symlink).
3. Tell your agent to load `skills/sci-orchestrator/SKILL.md` (or copy that folder into your tool’s global skills directory if it uses one).

**Portable install:** copy `skills/sci-orchestrator/` into any agent runtime that supports skill-style instruction files.

---

## Checklist Before First Draft

- [ ] 3+ PDFs in `conference-papers/`
- [ ] One-sentence contribution written
- [ ] `references.bib` verified (no fake keys)
- [ ] Results/figures paths specified
- [ ] Invoked `sci-orchestrator` by name
- [ ] Read [philosophy.md](philosophy.md) if co-authors or IRB ask questions

---

## Next Steps

- [conference-adaptation.md](conference-adaptation.md) — how adaptation works
- [faq.md](faq.md) — common objections
- [skills/sci-orchestrator/examples.md](../skills/sci-orchestrator/examples.md) — prompt examples
