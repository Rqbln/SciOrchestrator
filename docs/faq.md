# Frequently Asked Questions

Answers for researchers skeptical about AI-assisted scientific writing.

---

## General

### Is SciOrchestrator a paper-writing bot?

**No.** It is a **syntactic and structural executor**: LaTeX, section structure, tables, cross-references, venue formatting, and a structured “Reviewer 2” critique. You supply the science, numbers, and bibliography.

### Who is the author?

**You.** Editorial policies (e.g. *Journal of Finance*) hold authors responsible for all text. The tool proposes structure and wording you must verify. AI is never a co-author.

### Does it work for my conference?

**Yes, if you provide reference papers.** The skill has no built-in venue list. Add 3–5 PDFs from your target venue to `conference-papers/` and run venue analysis.

---

## Integrity

### Can it invent citations?

**No — by design.** Citation keys must exist in your verified `.bib`. The agent may format citations and suggest *where* to cite, but not fabricate entries.

### Can it invent experimental results?

**No.** Numbers and claims must come from your inputs. The critic may flag missing experiments; it does not fabricate outcomes.

### What if my contribution is unclear?

The pipeline **stops** (contribution lock). You get at most two clarification questions. It will not draft on ambiguous foundations.

---

## Workflow

### Why do I need conference papers in the repo?

So the skill learns **your** venue’s page limits, narrative style, and argument norms — without outdated hardcoded templates.

### What are “uncertainty tags”?

Explicit notes like `REVIEW: Framed contribution as X — adjust if needed` so you approve interpretive choices before they become invisible prose.

### What does the Critic module do?

It simulates a harsh reviewer (Reviewer 2): structured JSON on novelty, validity, clarity, reproducibility, impact — plus ML ablations or finance identification. It **critiques**; it does not replace your rewrite.

---

## LaTeX

### Which packages does it use?

Typically `booktabs`, `microtype`, `cleveref`, `siunitx` — unless your venue’s style file forbids them.

### Will it use vertical lines in tables?

**No.** That is explicitly forbidden (unprofessional in peer-reviewed CS/econ typography).

---

## Venues

### NeurIPS vs Journal of Finance?

The skill adapts from your PDFs:

- **ML:** short page limit, checklists, ablation narrative
- **Finance:** identification in intro, long tables, JEL codes, SE in parentheses

You can keep one clone of SciOrchestrator and swap `conference-papers/` per submission.

### Can I commit venue-profile.yaml?

Optional. Default `.gitignore` excludes it. Commit only if it contains no sensitive strategy notes.

---

## Ethics and disclosure

### Do I need to disclose SciOrchestrator?

Follow **your venue’s LLM policy**. NeurIPS distinguishes method-level AI use from grammar/formatting assistance. Finance journals require documentation when AI analyzes data. When in doubt, disclose in acknowledgments or methods.

### Can I use it for the rebuttal?

**Yes.** The architecture supports structured rebuttals: address fatal issues first, cite specific text to be inserted, avoid vague promises. See `references/critique-remediation.md`.

---

## Technical

### Where is the skill file?

`skills/sci-orchestrator/SKILL.md`

### Does validation compile LaTeX today?

**Phase 3 (roadmap).** Stubs exist in `validators/`; manual `latexmk` is recommended until Phase 3 ships.

### Can I use this with a different agent stack?

Yes. Copy `skills/sci-orchestrator/` and the repo prompts/schemas to any agent runtime that reads `SKILL.md`-style instructions (CLI agents, IDE plugins, API orchestrators). JSON schemas remain portable.

---

## Objections

### “This will make papers homogeneous.”

Homogeneity comes from **same references and same contribution**, not from the tool. Venue adaptation is learned from **your** chosen exemplars, not a global template.

### “Students will stop learning LaTeX.”

The tool teaches **professional** LaTeX (booktabs, cleveref) by example. Understanding still helps you debug; the goal is to remove busywork, not understanding.

### “Reviewers will detect AI text.”

Your job is to verify every sentence and inject your voice. The critic module helps you find weak arguments **before** reviewers do.

---

## Still concerned?

Read [philosophy.md](philosophy.md) and share it with your PI or ethics contact. Open an issue if a guarantee is not enforced in practice — that is a bug, not a feature.
