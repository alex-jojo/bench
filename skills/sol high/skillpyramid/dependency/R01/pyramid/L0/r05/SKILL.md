---
name: dependency-r01-r05
description: |
  Skill: Publish reporting-line detail from supplied worksheet outputs
---

## Skill: Publish reporting-line detail from supplied worksheet outputs

Plan from the requested deliverable and `starting_stock`, not the listed tool order. Reuse supplied outputs: repeating a processing operation or attempting one without its prerequisites can void the only candidate. Open only the outermost remaining group. For original-posting detail, stop at `mapped_rows`; aggregation would replace those rows with totals. Publish once the deliverable is ready.

**Verified path (R05).** With `period_expanded`, `store_expanded`, and `account_index` already supplied, `load_dictionary` attached the dictionary, `expand_account` exposed `source_rows`, and `map_lines` replaced them with `mapped_rows`. All three processing steps completed with reward 1. `publish` was accepted, and the terminal result confirmed `task_success: true` and four calls out of a four-call minimum. This rules out both a shorter route and any need for inspection, aggregation, or rebuilding supplied outputs under those conditions.

**Limits.** R05 shows that dictionary loading can precede account expansion in that state, not that it must. The reverse order was not tested. The supplied index may be a prerequisite or merely present; the run does not distinguish those possibilities or establish the relative order of period and store expansion on a less-prepared worksheet. Use processing receipts to track state and terminal `task_success` to confirm acceptance.
