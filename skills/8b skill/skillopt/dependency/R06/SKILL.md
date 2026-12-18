

## Dependencies
- **expand_period**: Requires `source_rows` to be available. If missing, operation voids candidate.
- **index_accounts**: Requires `dictionary_attached` to be available. If missing, operation voids candidate.
- **map_lines**: Requires `source_rows` and `account_index` to be available.
- **aggregate**: Requires `mapped_rows` to be available.
- **load_dictionary**: Invalid if `dictionary_attached` already exists.
- **expand_store**: Requires `period_expanded` as a prerequisite.

## Publication Requirements
- `publish` can only be executed if `store_expanded` is present
- `publish` requires `account_index` to be available
- `publish` requires the required_output to be present in the worksheet

## Operation Constraints
- `load_dictionary` is invalid if `dictionary_attached` already exists
- `expand_store` requires `period_expanded` as a prerequisite

## Required Output Rules
| Output | Dependencies | Tool Sequence |
|--------|-------------|--------------|
| dictionary_attached | inspect | inspect → load_dictionary → publish |
| period_expanded | inspect | inspect → expand_period → publish |
| account_expanded | inspect | inspect → expand_account → publish |
| store_expanded | account_expanded, period_expanded | expand_account → expand_period → expand_store → publish |
| account_index | dictionary_attached | dictionary_attached → index_accounts → publish |
| mapped_rows | load_dictionary, index_accounts, store_expanded, source_rows | inspect → load_dictionary → expand_period → expand_account → expand_store → index_accounts → map_lines → publish |
| store_totals | mapped_rows, index_accounts | map_lines → index_accounts → aggregate → publish |
| source_rows | None | expand_account → expand_period → expand_store → publish |

## Publication Rule
- **publish**: Execute immediately when the required_output is confirmed in `available_outputs` and all prerequisites (`store_expanded`, `account_index`) are met.
