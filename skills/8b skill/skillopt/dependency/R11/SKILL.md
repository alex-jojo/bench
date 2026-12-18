

## Mandatory Sequence
1. Execute `inspect` to determine available_outputs.
2. If required_output is `dictionary_attached`: Perform `load_dictionary`.
3. If required_output is `store_expanded`: Perform `expand_store`.
4. If required_output is `account_expanded`: Perform `expand_account`.
5. If required_output is `mapped_rows`: Sequence is `load_dictionary` → `index_accounts` → `map_lines`.
6. If required_output is `store_totals`: Sequence is `index_accounts` → `map_lines` → `aggregate`.
7. `expand_period` and `index_accounts` must complete before publication.

## State Transitions
- **inspect** adds `base_worksheet` to available_outputs and reveals `dictionary_attached` (if loaded).
- **load_dictionary** adds `dictionary_attached` to available_outputs.
- **expand_store** adds `store_expanded` to available_outputs.
- **expand_account** adds `account_expanded` to available_outputs.
- **index_accounts** adds `account_index` to available_outputs.
- **map_lines** replaces `source_rows` with `mapped_rows` in available_outputs.
- **aggregate** replaces `mapped_rows` with `store_totals` in available_outputs.
- **publish** ends the order when required_output is present in available_outputs.

## Dependency Chain
- `expand_store` requires `account_expanded`
- `index_accounts` requires `dictionary_attached`
- `map_lines` requires `index_accounts`, `expand_period`, `expand_store`, and `account_expanded` to complete before execution
- `aggregate` requires `map_lines` to execute

## Output Validation
- Publication fails if required_output (e.g., `period_expanded`, `source_rows`, `store_totals`) is missing from available_outputs.
- Single-use operations like `load_dictionary` must skip if `dictionary_attached` is already present.
- `map_lines` replaces `source_rows` with `mapped_rows` in available_outputs.
- `aggregate` replaces `mapped_rows` with `store_totals` in available_outputs.
