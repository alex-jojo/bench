

## Ordered Execution
1. `expand_store` → `expand_period` → `expand_account` → `load_dictionary` → `map_lines` → `aggregate`
2. `inspect` before operations to confirm `available_outputs`
3. `inspect` after operations to verify new `available_outputs`

## Output Production
- `store_expanded` → `expand_store`
- `mapped_rows` → `map_lines` (after `load_dictionary` and `expand_account`)
- `account_index` → `index_accounts`
- `period_expanded` → `expand_period`
- `store_totals` → `aggregate`

## Prerequisites
- `map_lines` requires `source_rows`, `dictionary_attached`, and `account_expanded`
- `aggregate` requires `mapped_rows`, `period_expanded`, and `store_expanded`
- `index_accounts` requires `account_expanded`
- `expand_period` requires `store_expanded`
- `load_dictionary` requires `account_expanded`

## Output Dependency Check
- Verify outputs are not already in `available_outputs` before applying operations to avoid candidate voids
