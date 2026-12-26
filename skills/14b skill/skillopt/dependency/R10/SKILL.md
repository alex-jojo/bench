

## Operation Constraints
- Single-use operations: `expand_account`, `expand_period`, `expand_store` cannot be reapplied after failure.
- `aggregate` is invalid for tasks requiring `mapped_rows` (use `map_lines` instead).
- `expand_store`/`expand_period` do not satisfy `account_expanded` requirements.
- `index_accounts` must precede `expand_account` if `dictionary_attached` is present.

## Resource Management
- Processing operations (`index_accounts`, `expand_...`, `map_lines`, `aggregate`) consume 1 work unit each. `inspect` and `publish` consume 0 work units.
- Reusing existing outputs in available_outputs avoids work_unit consumption.
- If `required_output` is already in starting_stock, call `publish` immediately.
- `inspect` reveals which operations are already in episode_completed_operations.

## Dependency Rules
- `map_lines` requires `account_index` (from `index_accounts`), `source_rows` (from `expand_account`), and `dictionary_attached`.
- `index_accounts` requires `dictionary_attached` (from `load_dictionary`).
- `load_dictionary` requires `account_expanded` (from `expand_account`) and is invalid when `dictionary_attached` is in starting_stock.
- `expand_account` requires `account_index` or `dictionary_attached` in available_outputs, and `store_expanded`/`period_expanded` if not in starting_stock.
- `publish` requires all entries in `required_output` to be present in available_outputs.

## State Transitions
- **expand_account**: Produces `account_expanded` and `source_rows` (requires `store_expanded`/`period_expanded` if not in starting_stock).
- **index_accounts**: Produces `account_index` (requires `dictionary_attached`).
- **map_lines**: Replaces `source_rows` with `mapped_rows` (requires `account_index`, `source_rows`, and `dictionary_attached`).
- **aggregate**: Replaces `mapped_rows` with `store_totals` (requires `mapped_rows`).
- **load_dictionary**: Produces `dictionary_attached` (requires `account_expanded`).
