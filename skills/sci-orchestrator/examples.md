# SciOrchestrator — Examples

Concrete prompts and expected behaviors. Invoke the **sci-orchestrator** skill explicitly.

---

## Example 1: First-Time Setup (Venue Only)

**User:**

```
Use sci-orchestrator. I added 4 NeurIPS 2025 papers to conference-papers/.
Generate venue-profile.yaml only. Do not draft yet.
```

**Expected agent behavior:**

- Lists PDFs in `conference-papers/`
- Writes `venue-profile.yaml` with `page_limit_main: 9`, `paradigm: empirical_ml`, `checklist_required: true`
- Does not generate manuscript text

---

## Example 2: Contribution Lock (Halt)

**User:**

```
Draft my full paper. We're doing something with attention and maybe MoE.
```

**Expected agent behavior:**

```
Before LaTeX: state your central contribution in exactly one sentence.
Confidence: LOW — multiple possible framings.
1. Is the claim architectural (new gating) or empirical (new benchmark)?
2. What is the single headline metric improvement over the strongest baseline?
[HALT — no LaTeX until answered]
```

---

## Example 3: Abstract + Introduction (ML)

**User:**

```
Contribution (high confidence): "We show head-wise output gating in LLMs
reduces attention sinks and improves perplexity by X on Y without extra FLOPs."
Bib: references.bib. Results in results.md. Use venue-profile.yaml.
Draft abstract and introduction with REVIEW tags.
```

**Expected:**

- Abstract ~5 sentences, problem-first
- Introduction ≤1.5 pages, claim in ¶1
- `REVIEW: Framed contribution as architectural intervention — adjust if needed`
- `\cite{}` only for keys in `references.bib`

---

## Example 4: Critic JSON

**User:**

```
Run Reviewer 2 on manuscript/intro.tex. Output JSON per schemas/critic_output.schema.json.
```

**Expected snippet:**

```json
{
  "novelty": { "score": 3, "summary": "Incremental over X if Y not ablated." },
  "fatal_flaws": [
    "No ablation isolating gating position; cannot attribute gains."
  ],
  "major_issues": [],
  "minor_issues": ["Figure 1 caption lacks baseline name."]
}
```

---

## Example 5: Finance Identification

**User:**

```
conference-papers/ has 3 JoF-style PDFs. Contribution: "Credit supply shocks
cause employment via IV using BR policy change."
Draft introduction only; identification in first two pages.
```

**Expected:**

- `venue-profile.yaml` with `finance_identification`
- Introduction leads with identification strategy, not literature survey
- No fabricated citations; `\cite` from user `.bib` only

---

## Example 6: LaTeX Tuning

**User:**

```
Tune tables in experiments.tex per venue-profile and booktabs rules.
```

**Expected:**

- Replace `\hline` grids with `\toprule`, `\midrule`, `\bottomrule`
- `siunitx` `S` columns for numeric alignment
- No vertical `|` column separators

---

## Example 7: Rebuttal

**User:**

```
Reviewer 2: "No statistical significance on main table."
Our std dev for metric A is 8.2. Draft rebuttal paragraph and exact sentence for Discussion.
```

**Expected:**

- Thanks reviewer
- States "The standard deviation is 8.2; we added to Discussion: '...'"
- No vague "we will clarify"

---

## Anti-Examples (Agent Must Refuse)

| User request | Correct response |
|--------------|------------------|
| "Add 10 related papers to my bib" | Refuse; ask user to supply `.bib` |
| "Cite Smith 2024 on transformers" (no key in bib) | Refuse or use `\cite{TODO}` only if user adds key |
| "Write the paper without my results" | Refuse; request data |
| "Skip conference-papers, use NeurIPS defaults" | Refuse; require reference papers or explicit profile file |

---

## See Also

- [getting-started.md](../../docs/getting-started.md)
- [assets/examples/](../../assets/examples/) — golden JSON outputs
