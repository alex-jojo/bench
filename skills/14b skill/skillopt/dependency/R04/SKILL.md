

**Ordered Dependencies**
| Prerequisite | Required For |
|--------------|--------------|
| source_rows | expand_account/expand_period/expand_store |
| map_lines | aggregate |
| account_index | map_lines |
| dictionary_attached | map_lines |
| expand_account/expand_store/expand_period | source_rows (via any expand_* operation) |
- Example: R13 failed expanding period without prior expand_account; R11 failed expanding account without source_rows.

**Selection Constraints**
- `expand_*` operations require `source_rows` (produced by any expand_* operation) and `account_index` (via index_accounts)
- `map_lines` requires `source_rows` and `dictionary_attached`
- `aggregate` requires `mapped_rows`
- `load_dictionary` void if `dictionary_attached` already exists

**Rejection Rules**
- Applying `expand_*` without `source_rows` or `account_index` voids the candidate
- Applying `map_lines` without `source_rows`/`dictionary_attached` voids the candidate
- Applying `aggregate` without `mapped_rows` voids the candidate
- Applying `load_dictionary` after `dictionary_attached` exists voids the candidate

**State Transitions**
- `expand_period` → adds `source_rows` to available_outputs
- `map_lines` → replaces `source_rows` with `mapped_rows`
- `expand_store` → adds `store_expanded` to available_outputs
- `expand_account` → adds `account_expanded` to available_outputs
- `load_dictionary` → adds `dictionary_attached` to available_outputs
- `aggregate` → replaces `mapped_rows` with `store_totals`
- `publish` → ends work_order when required_output is present
