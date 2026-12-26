

**Core Dependency Rules**
- `expand_period` requires `source_rows` (from `expand_store` or `expand_account`)
- `index_accounts` requires `dictionary_attached` (from `load_dictionary`)
- `expand_store` produces `source_rows` and `store_expanded`
- `map_lines` requires `[source_rows (from expand_store), account_index (from index_accounts), dictionary_attached (from load_dictionary)]`

**Ordered Sequences**
1. **For mapped_rows**: `load_dictionary` → `expand_store` → `index_accounts` → `map_lines` → `publish`
2. **For account_expanded**: `expand_account` → `publish` (if missing in starting_stock)
3. **For period_expanded**: `expand_account` → `expand_period` → `publish` (if missing in starting_stock)
4. **For store_expanded**: `expand_store` → `publish` (if missing in starting_stock)
5. **For store_totals**: `load_dictionary` → `expand_store` → `index_accounts` → `map_lines` → `aggregate` → `publish`

**Prerequisite Enforcement**
- Any operation with unmet prerequisites voids the candidate and ends the order.
- `load_dictionary` fails if `dictionary_attached` already exists in available_outputs.
- `aggregate` must only target `store_totals` (invalid for `mapped_rows`)
- `publish` fails if required_output exists but unnecessary steps (`map_lines`/`aggregate`) were performed after it became available

**Publish Condition**
- `publish` can only be executed when required_output is present in available_outputs and all prerequisites are met (e.g., `dictionary_attached` for `index_accounts`, `source_rows` for `map_lines`)
