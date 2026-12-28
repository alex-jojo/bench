---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- If 'dictionary_attached' is missing, call `load_dictionary` first.
- Call `index_accounts` to generate 'account_index' when 'dictionary_attached' is present.
- Expand 'period', 'store', or 'account' groups directly if their outputs (period_expanded, store_expanded, account_expanded) are missing.
- Call `map_lines` only if 'source_rows' are present (from starting_stock) and 'account_expanded' is available.
- Use `aggregate` to generate 'store_totals' if 'store_expanded' is present in starting_stock.
- Publish when all required outputs (period_expanded, store_expanded, account_expanded, mapped_rows, store_totals) are available.

## Key Observations
- R02/R14: `load_dictionary` cannot be reapplied after 'dictionary_attached' is present.
- R02/R15: `map_lines` requires 'source_rows' (from starting_stock) to avoid failure.
- R02/R19: 'account_index' must be generated via `index_accounts` even if 'account_expanded' is present.
- R02/R20: 'source_rows' must be present in starting_stock for `map_lines` to succeed.
- R02/R07: 'store_expanded' in starting_stock allows `aggregate` to generate 'store_totals' directly.

## Conflicts Resolved
- Cluster 0: Direct expansion of groups produces required outputs (period_expanded, store_expanded, account_expanded) for publication.
- Cluster 1: 'load_dictionary' is mandatory when 'dictionary_attached' is missing; 'map_lines' requires 'source_rows' and 'account_expanded' for success.
- Cluster 100: 'map_lines' is single-use and requires 'source_rows' for valid execution.
