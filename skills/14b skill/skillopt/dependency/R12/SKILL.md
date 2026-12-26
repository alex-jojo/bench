

## Publication Requirements
- `publish` requires the worksheet to contain the task's `required_output` (e.g., `period_expanded`, `dictionary_attached`).
- If `required_output` is `source_rows`, avoid operations that replace it (e.g., `map_lines`, `aggregate`).
- `publish` ends the order when `required_output` is in available_outputs.

## Dependencies
- `index_accounts` ➝ requires `account_expanded` and `source_rows` inputs to produce `account_index`.
- `map_lines` ➝ requires `source_rows` (produced by `expand_period`) and `dictionary_attached` (produced by `load_dictionary`)
- `aggregate` ➝ requires `mapped_rows` input to produce `store_totals`.
- `expand_period` ➝ produces `period_expanded` and `source_rows`.
- `expand_account` ➝ directly produces `account_expanded`.
- `load_dictionary` ➝ requires `account_index` (from failure group).

## State Transitions
- `expand_period` → adds `source_rows` and `period_expanded` to available_outputs
- `load_dictionary` → adds `dictionary_attached` to available_outputs
- `map_lines` → replaces `source_rows` with `mapped_rows`
- `aggregate` → replaces `mapped_rows` with `store_totals`

## Ordering Rules
- `load_dictionary` must precede `map_lines`
- `expand_period` must precede `map_lines`
- For `mapped_rows`: execute `expand_store` → `load_dictionary` → `expand_period` → `map_lines`
- For `source_rows`/`period_expanded`: execute `expand_account` → `expand_store` → `expand_period`
- `expand_account` can be executed directly if `account_expanded` is the required output
