

## Publication Requirements
When using `publish`, the worksheet must contain `period_expanded` and `account_index`.

```
if not (period_expanded in available_outputs and account_index in available_outputs):
    reject publication
```

## Dependency Rules
| Output | Requirements |
|--------|-------------|
| mapped_rows | expand_store → expand_account → expand_period → map_lines |
| store_totals | map_lines → aggregate |
| account_index | load_dictionary → index_accounts |
| period_expanded | expand_period |
| store_expanded | expand_store |

```
map_lines requires source_rows and account_index
aggregate requires mapped_rows
store_totals requires mapped_rows
```

## State Transitions
- `expand_account` can only be applied if `source_rows` exists in available_outputs
- `index_accounts` can only be applied if `dictionary_attached` exists in available_outputs
- `map_lines` can only be applied if `source_rows` and `account_index` exist
- `aggregate` can only be applied if `mapped_rows` exists

## Index Accounts Requirement
`index_accounts` must be used before `publish` to generate `account_index`.

```
if account_index not in available_outputs:
    require index_accounts
```
