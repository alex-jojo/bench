---
name: dependency-r01-r20
description: |
  Provisional skill: Stop when the requested rows are available
---

## Provisional skill: Stop when the requested rows are available

Plan from the required output and `starting_stock`, not from the tool list. Reuse supplied outputs, open only the outermost remaining group, and publish once the worksheet contains the requested deliverable. Don’t repeat processing or guess at prerequisites: either mistake can void the candidate.

**R20 — source posting register.** `period_expanded` and `account_index` were supplied. `expand_store` completed at step 2; `expand_account` completed at step 3 and exposed `source_rows` (reward 1 each). The reported three-call minimum supports `expand_store → expand_account → publish` as the provisional plan for this starting stock. That exact path was not run: `load_dictionary` had already completed at step 1 (reward 0), so the trace does not directly test the expansions without it or publication immediately after them.

**What the failure establishes.** `map_lines` replaced `source_rows` with `mapped_rows` at step 4, and `aggregate` replaced those with `store_totals` at step 5. Both operations completed, but neither advanced the requested deliverable (reward 0 each). Publication at step 6 was rejected (`task_success: false`): the resulting totals did not substitute for the original posting rows in R20. The rejection does not establish that attaching the dictionary alone would have prevented acceptance.
