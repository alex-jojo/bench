---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **load_dictionary** must be applied exactly once to produce `dictionary_attached`. Reapplication voids the candidate.
- **expand_account** requires `load_dictionary` to be called before it can generate `account_expanded`. Failure to do so results in candidate void.
- **expand_period** and **expand_store** generate `period_expanded` and `store_expanded` respectively, required for terminal acceptance (publication) if those outputs are the deliverable.
- **map_lines** requires `dictionary_attached`, `account_expanded`, and `period_expanded` to produce `mapped_rows`. Missing any of these causes candidate void.
- **aggregate** can only produce `store_totals` if `source_rows` are explicitly generated (not derived from other tools).
- **publish** is valid only if the required output (e.g., `period_expanded`, `store_expanded`, `account_expanded`, `mapped_rows`, or `store_totals`) is present and meets deliverable criteria.
- **store_totals** publication is invalid without `source_rows`, even if `mapped_rows` and `store_totals` are present.

## Key Observations
- Trace R01/R11: `expand_store` failed without `store_expanded`, confirming its necessity for terminal acceptance.
- Trace R01/R13: `expand_account` failed without `load_dictionary`, enforcing its prerequisite.
- Trace R01/R15: `map_lines` failed without `source_rows`, validating its requirement.
- Trace R01/R20: `store_totals` was rejected without `source_rows`, confirming its invalidity.
- Trace R01/R04: `load_dictionary` alone suffices for `dictionary_attached` publication.
- Trace R01/R05: `map_lines` requires `dictionary_attached`, `account_expanded`, and `period_expanded` for success.

## Unresolved Dependencies
- Whether `store_expanded` can indirectly enable `account_expanded` (e.g., via shared store groups) remains untested.
- `expand_account` may be optional for some account-related deliverables if `account_index` is present in starting_stock.
