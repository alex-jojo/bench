---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules

### Starting Stock
- If `dictionary_attached` is in starting_stock, skip `load_dictionary`.
- `base_worksheet` and `starting_stock` are always available.

### Deliverable Requirements
- **Expanded Outputs**: To produce `account_expanded`, `period_expanded`, or `store_expanded`, apply `expand_account`, `expand_period`, or `expand_store` respectively. These are required for publication.
- **Mapped Rows**: Requires `account_index` (from `index_accounts`) and `source_rows` (from starting_stock or expansion). No group expansion is needed if groups are pre-expanded.
- **Store Totals**: Requires `mapped_rows` (from `map_lines`) and `store_expanded` (from `expand_store`).

### Prerequisite Checks
1. **`index_accounts`**: Requires `dictionary_attached` (from starting_stock or `load_dictionary`).
2. **`map_lines`**: Requires `account_index` and `source_rows` (from starting_stock or expansion).
3. **`aggregate`**: Requires `mapped_rows` and `store_expanded`.
4. **`expand_store`**: Can be applied without prior `index_accounts` or `map_lines` but may fail if prerequisites are missing (e.g., `source_rows`).

### Terminal Acceptance
- **Publication**: Only valid if the deliverable output (`account_expanded`, `period_expanded`, `store_expanded`, `mapped_rows`, or `store_totals`) is present in `available_outputs`.
- **Failure Conditions**: Any voided operation (e.g., `candidate_void`) invalidates the workflow, requiring reordering or missing prerequisites.

### Optimal Path
1. If deliverable is `account_expanded`/`period_expanded`/`store_expanded`: Apply `expand_account`/`expand_period`/`expand_store` directly.
2. If deliverable is `mapped_rows`: Apply `index_accounts` (with `dictionary_attached`), then `map_lines` (with `source_rows`).
3. If deliverable is `store_totals`: Apply `index_accounts`, `expand_store`, `map_lines`, then `aggregate`.

### Exceptions
- `expand_store` may fail if `source_rows` or `account_index` are missing (e.g., R06/R13, R06/R16).
- `map_lines` requires `source_rows` (R06/R15, R06/R20).
- `aggregate` fails without `mapped_rows` (R06/R17).

### Unresolved
- Whether `expand_account`/`expand_period` are mandatory for `mapped_rows` if groups are pre-expanded.
