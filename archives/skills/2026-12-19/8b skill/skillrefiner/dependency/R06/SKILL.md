name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

## Processing Rules
1. **Starting Stock Check**: If `dictionary_attached` exists in starting_stock, skip `load_dictionary` and apply `index_accounts` directly.
2. **Expand Groups**: Apply `expand_account`, `expand_period`, or `expand_store` to produce their respective expanded outputs (`account_expanded`, `period_expanded`, `store_expanded`) only if required by the deliverable. Store expansion (`store_expanded`) must precede `aggregate` for `store_totals`.
3. **Index Accounts**: Requires `dictionary_attached` (from starting_stock or `load_dictionary`). If `dictionary_attached` exists, skip `load_dictionary`.
4. **Map Lines**: Requires `account_index` (from `index_accounts`) and `source_rows` (from starting_stock or expanded groups). If `source_rows` are missing, expand a group (e.g., `expand_store`) to generate them.
5. **Aggregate**: Requires `mapped_rows` (from `map_lines`) and `store_expanded` (from `expand_store`).
6. **Publication**: Only valid if the deliverable output (`account_expanded`, `period_expanded`, `store_expanded`, `mapped_rows`, or `store_totals`) is present in `available_outputs`.

## Exceptions
- `expand_store` requires prior `index_accounts` or `map_lines` to satisfy prerequisites.
- `load_dictionary` is redundant if `dictionary_attached` is already in starting_stock.
- `map_lines` fails if `source_rows` are missing, even if `account_index` exists.
- `aggregate` cannot operate on `source_rows` directly; it requires `mapped_rows`.

## Terminal Acceptance
Publication succeeds only if the deliverable output is present in `available_outputs` and no prerequisites are missing.