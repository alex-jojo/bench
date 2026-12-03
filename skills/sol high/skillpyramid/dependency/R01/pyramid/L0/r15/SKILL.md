---
name: dependency-r01-r15
description: |
  Provisional skill: Plan from the worksheet’s current outputs
---

## Provisional skill: Plan from the worksheet’s current outputs

Reuse `starting_stock` and outputs confirmed by processing receipts. Never replay a supplied or completed operation: a duplicate or missing prerequisite can void the only candidate. Expand only the outermost remaining group. Work backward from the deliverable: mapping replaces `source_rows` with `mapped_rows`, and aggregation replaces `mapped_rows` with `store_totals`. Inspect only when the state is unclear; inspection costs a call even though it uses no work units. Publish only when the worksheet meets the deliverable, and use `terminal.task_success` to confirm acceptance.

**R15 — what the evidence establishes.** Period and store were already expanded, and `account_index` was supplied. `load_dictionary` succeeded (step 2, reward 1). The next inspection confirmed `dictionary_attached` and the supplied outputs, but neither `account_expanded` nor `source_rows` was listed. `map_lines` then irreversibly voided the candidate despite six work units being available before the attempt (step 4, reward 0; `terminal.task_success: false`). Thus, for that worksheet state, the index and dictionary were not enough to map; lack of work units does not explain the failure. No publication was attempted.

**For a matching order:** If account is the exposed group, plan to expand it and attach the dictionary before mapping, then aggregate by period, store, and reporting line and publish. This fits R15’s reported five-call minimum, but the route was not executed. R15 does not distinguish whether mapping checks `account_expanded`, `source_rows`, or both, and it does not establish an order between dictionary loading and account expansion.
