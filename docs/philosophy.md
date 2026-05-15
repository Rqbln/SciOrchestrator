# Philosophy: AI That Enhances the Researcher

This document is for **principal investigators**, **ethics committees**, **co-authors**, and **reviewers** who ask whether SciOrchestrator threatens research integrity.

**Short answer:** The tool is designed as a **syntactic and structural executor**, not a scientific generator. The researcher keeps the monopoly on ideas, claims, data, and citations; the agent handles LaTeX labor, structure, and review preparation.

---

## Why This Matters

Scientists rightly fear tools that:

- Invent citations or results
- Draft papers without a clear contribution
- Replace judgment with fluent prose
- Obscure authorship responsibility

SciOrchestrator’s architecture encodes **five guarantees** with explicit halt/refuse behaviors when they would be violated.

---

## Guarantee 1: Absolute Monopoly on Ideation

### The principle

Science comes from the researcher. The agent does not choose the problem, the causal story, or the main theorem.

### How the architecture enforces it

1. **Contribution lock** — No LaTeX until a single-sentence central contribution is stated and accepted.
2. **Confidence gate** — Ambiguous or contradictory inputs → confidence `low` → pipeline **stops**.
3. **Clarification cap** — At most two targeted questions before any drafting resumes.

### If violated

The orchestrator must **halt** and request clarification. It must not “pick a framing” silently.

### What you should tell your lab

> “The AI never starts writing until we’ve locked what we’re claiming in one sentence.”

---

## Guarantee 2: Liberation from Typographic Labor

### The principle

LaTeX micro-management is not science. Delegating typography returns time to proofs, identification, and experiments.

### How the architecture enforces it

The **Tuning** module applies professional packages by default:

| Package | Role |
|---------|------|
| `booktabs` | Clean tables without vertical rules |
| `microtype` | Margin/line optimization (critical for tight page limits) |
| `cleveref` | Consistent `\cref{}` cross-references |
| `siunitx` | Aligned decimal columns in result tables |

Forbidden: amateur table lines, hard-coded “Figure 1”, `\textbf` emphasis in body text.

### If violated

Validation flags non-compliant LaTeX; tuning loop fixes **syntax only**, not claims.

### What you should tell your lab

> “It formats like a production manuscript; we still own every number and sentence.”

---

## Guarantee 3: Zero-Hallucination Citation Policy

### The principle

Invented references are unacceptable. Formatting is allowed; fabrication is not.

### How the architecture enforces it

- `SKILL.md` and `CLAUDE.md` state an **absolute ban** on hallucinated citations.
- Only keys from the user’s **verified `.bib`** may appear in `\cite{}`.
- Placeholders are allowed only for keys that **exist** in that file.

### If violated

The agent must **refuse** and ask for an updated bibliography — never invent a DOI or author list.

### What you should tell your ethics board

> “Citations are 100% from our verified bibliography file; the tool cannot add literature we didn’t supply.”

---

## Guarantee 4: Co-Piloting with Approval Gates

### The principle

Authors remain solely responsible for the manuscript (per norms such as *Journal of Finance* editorial policies).

### How the architecture enforces it

1. **Uncertainty tags** on interpretive framing, e.g.  
   `REVIEW: Framed contribution as X — adjust if needed`
2. **Section-by-section** drafting so the researcher can intervene early.
3. No “silent rewrite” of the contribution sentence without explicit approval.

### If violated

Outputs are flagged for human review; the researcher must delete or approve tagged passages.

### What you should tell co-authors

> “Every non-obvious framing choice is tagged for us to confirm or edit.”

---

## Guarantee 5: Reviewer 2 as Sparring Partner

### The principle

The Critic module prepares you for real peer review — it does not replace it or ghost-write science.

### How the architecture enforces it

- `critic_system_prompt.txt` adopts a rigorous reviewer persona.
- Output is **structured critique JSON**, not a replacement manuscript.
- ML: attacks missing ablations, weak baselines, unclear contribution.
- Finance: attacks identification, endogeneity, confounding.

### If violated

Critic must not auto-apply “fixes” that change scientific content without user data.

### What you should tell your students

> “Run Reviewer 2 on the draft before submission — it’s practice, not authorship.”

---

## Disclosure and Venue Policies

| Venue type | Typical requirement | SciOrchestrator role |
|------------|---------------------|----------------------|
| NeurIPS / ICML | Paper checklist, LLM policy if AI in method | Insert checklist blocks **you** complete; disclose formatting AI if required |
| Finance journals | Author responsibility; AI in data analysis documented | You verify all text; document model/prompt if AI analyzed data |

**AI is never listed as co-author.**

---

## Summary Table

| Fear | SciOrchestrator response |
|------|--------------------------|
| “It will invent my literature” | Citations only from your `.bib` |
| “It will choose my contribution” | Contribution lock + halt on ambiguity |
| “It will write my science” | Syntax/structure only; you supply all claims and numbers |
| “I won’t know what it assumed” | Uncertainty tags on framing |
| “It replaces peer review” | Critic is sparring partner, not publisher |

---

## Further Reading

- [README.md](../README.md) — overview and quick start
- [conference-adaptation.md](conference-adaptation.md) — why the skill has no built-in venue rules
- [faq.md](faq.md) — objections and answers
