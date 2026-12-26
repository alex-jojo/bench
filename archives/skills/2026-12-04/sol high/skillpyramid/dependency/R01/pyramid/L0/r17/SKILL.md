---
name: dependency-r01-r17
description: |
  Skill: Plan from the requested worksheet output
---

## Skill: Plan from the requested worksheet output

Start with the requested output and work backward from its producing tool. Reuse outputs in `starting_stock` and successful receipts; don't rerun their producers. Expand only the outermost remaining group, and only if needed. Duplicate processing or missing prerequisites can void the candidate. Inspect only when state is uncertain: it costs a call even though it costs no work units. Publish once the requested output is present, and use `terminal.task_success` to confirm acceptance.

**Reporting-line detail (R17).** The order required `mapped_rows` and already supplied `source_rows`, `account_index`, and all three expansions. The two inspections (steps 1 and 3) changed nothing and earned reward 0. `load_dictionary` (step 2) added `dictionary_attached` and earned reward 1. The inferred three-call plan for that stock is `load_dictionary` → `map_lines` → `publish`, matching the terminal minimum of 3 calls. Mapping and publication were not attempted, so acceptance was not demonstrated.

**What the failure establishes.** At step 4, `aggregate` with no `mapped_rows` and six work units remaining immediately voided the candidate (reward 0; `task_success: false`). This rules out aggregation as a legal next move in that recorded state. The public replacement rule points to missing `mapped_rows` as the likely prerequisite failure, but the receipt does not name the failed check or exclude additional prerequisites. Aggregation after mapping was untested; even if legal, it would replace the detail required by this order with `store_totals`.
