

**Critical Processing Workflow**
1. expand_store → source_rows, store_expanded
2. load_dictionary (requires source_rows) → dictionary_attached
3. index_accounts (requires dictionary_attached) → account_index
4. map_lines (requires source_rows + account_index) → mapped_rows
5. aggregate (requires mapped_rows) → store_totals
- Skipping any step voids the candidate.

**Processing Sequence Rules**
1. `expand_store` must precede `load_dictionary` if source_rows is missing
2. `load_dictionary` and `index_accounts` can be ordered freely before `map_lines`
3. `map_lines` must precede `aggregate`
4. `map_lines` requires: source_rows (from expand_store) AND account_index (from index_accounts)

**State Transition Table**
| Tool | Prior Values | Output Added | Output Replaced |
|------|--------------|--------------|----------------|
| expand_store | none | source_rows, store_expanded | - |
| load_dictionary | source_rows | dictionary_attached | - |
| index_accounts | dictionary_attached | account_index | - |
| map_lines | source_rows, account_index | mapped_rows | source_rows |
| aggregate | mapped_rows | store_totals | mapped_rows |

**Publish Validation Rule**
- `publish` requires: `required_output` ∈ available_outputs AND work_units = 0
