

## tool selection by required_output
- If `required_output` is `mapped_rows`, use `map_lines`.
- If `required_output` is `store_totals`, use `aggregate`.

## map_lines prerequisites
- If `map_lines` is called, then `dictionary_attached`, `source_rows`, and `account_index` must be present in available_outputs.

Dependencies: `load_dictionary` → `dictionary_attached`; `expand_period` → `period_expanded`; `map_lines` → `mapped_rows`; `expand_store` → `store_expanded`; `index_accounts` → `account_index`. `map_lines` requires `dictionary_attached` and `period_expanded`. `expand_period` needs `store_expanded` and `account_expanded`.

Conditional flows: If `mapped_rows` is required, ensure `account_expanded` and `period_expanded` are generated before `map_lines`. If `source_rows` is required, sequence `expand_store` → `expand_account` → `expand_period` before publishing. Directly apply `aggregate` for `store_totals` after `map_lines`.
