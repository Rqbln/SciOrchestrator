# SciOrchestrator Development Roadmap

This roadmap tracks implementation of the skill and repository scaffold described in the architecture specification. Status reflects the documentation-first bootstrap; executable validators evolve by phase.

---

## Phase 1 — Foundation (Current)

**Goal:** Usable skill in Cursor with clear rules, prompts, schemas, and documentation.

| Item | Status | Notes |
|------|--------|-------|
| `README.md`, `CLAUDE.md`, `ROADMAP.md` | Done | English public docs |
| `docs/*` (architecture, philosophy, FAQ, getting started) | Done | Human + YAML spec |
| `.cursor/skills/sci-orchestrator/SKILL.md` | Done | <500 lines, progressive disclosure |
| `prompts/*.txt` | Scaffold | Critic, recommendation, tuning |
| `schemas/*.json` | Scaffold | Structured module outputs |
| `assets/examples/*.json` | Scaffold | Few-shot calibration |
| `references/*.md` | Scaffold | Deep-dive guides |
| `validators/orchestrator.py` | Stub | Sequential workflow skeleton |
| `validators/validate_outputs.py` | Stub | Schema + LaTeX hooks |

**Exit criteria:** A researcher can clone the repo, add conference papers, invoke the skill, and receive a draft workflow with enforced rules (contribution lock, no fake citations, uncertainty tags).

---

## Phase 2 — Conference Adaptation Engine

**Goal:** Reliable venue profiling from user-supplied papers.

| Item | Target | Notes |
|------|--------|-------|
| PDF/LaTeX ingestion | Q2 | Parse `conference-papers/` (pdfplumber + optional source) |
| Style extractor | Q2 | Page limit, margins, section headers, checklist mentions |
| Narrative classifier | Q2 | Empirical / theoretical / benchmark / finance-identification |
| `venue-profile.yaml` generator | Q2 | Validated against schema in `docs/architecture.yaml` |
| Venue profile cache | Q2 | Optional commit of anonymized profiles (no copyrighted PDF text) |

**Exit criteria:** Given 3–5 reference papers, the system produces a venue profile that downstream prompts consume without manual YAML editing.

---

## Phase 3 — Validation and Quality

**Goal:** Submission-ready technical output.

| Item | Target | Notes |
|------|--------|-------|
| LaTeX compile loop | Q3 | `validate_outputs.py` runs `latexmk`, captures log errors |
| Page-limit enforcer | Q3 | Warn/block from `venue-profile.yaml` |
| Anonymous submission mode | Q3 | Strip identifying metadata per profile |
| Rebuttal module | Q3 | Structured rebuttal from reviewer JSON/text |
| Checklist injector | Q3 | NeurIPS-style checklist blocks (user-attested) |

**Exit criteria:** Compiled PDF within page limit, zero critical LaTeX errors, critic JSON validates.

---

## Phase 4 — Community and Ecosystem

**Goal:** Broader disciplines and shared venue intelligence (without shipping copyrighted content).

| Item | Target | Notes |
|------|--------|-------|
| Discipline packs | Q4+ | Law, medicine, physics templates (user-paper-driven) |
| Community venue profiles | Q4+ | PR-reviewed YAML only (no PDF redistribution) |
| Marketplace / plugin hooks | Q4+ | Export skill bundle for other Agent runtimes |
| CI template | Q4+ | GitHub Action: schema validate + optional LaTeX build |

**Exit criteria:** Third-party contributors can add a discipline pack via documentation + schema extension only.

---

## Principles (Non-Negotiable Across Phases)

1. Researcher monopoly on ideation and claims.
2. Zero hallucinated citations.
3. No hardcoded venue rules without user reference papers.
4. Approval gates and uncertainty tags in all generated prose.
5. Critic as sparring partner, not ghost author.

---

## How to Contribute

1. Open an issue describing the phase and module (critic, tuning, venue extractor, etc.).
2. Keep `SKILL.md` under 500 lines; put depth in `reference.md` or `docs/`.
3. Any new automated behavior must reinforce the five guarantees in [docs/philosophy.md](docs/philosophy.md).

See [docs/architecture.md](docs/architecture.md) for module boundaries.
