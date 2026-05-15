# Applying Recommendations

How researchers should apply `recommendation_output.json` safely.

## Priority Order

1. **fatal** — Required before resubmission or rebuttal
2. **major** — Strongly affects score
3. **minor** — Polish

## For Each Recommendation

1. Read `section` and `action`.
2. If `draft_snippet` contains numbers, **verify against your data** before pasting.
3. If action requires new experiments, **you** run them; the agent does not fabricate outcomes.
4. Remove `REVIEW:` tags after approving framing changes.

## Actions Reference

| action | Researcher responsibility |
|--------|---------------------------|
| add_ablation_table | Supply table values |
| clarify_contribution | Approve one-sentence claim |
| add_identification_paragraph | Supply econometric logic |
| fix_table | Confirm numbers |
| restructure_by_concept | Approve related-work grouping |

## Re-run Pipeline

After fatal fixes: critic → recommendation → tuning → validate.
