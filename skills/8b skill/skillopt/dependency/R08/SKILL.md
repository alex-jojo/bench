

## Mandatory Inspection
The first action must be `inspect` to verify available_outputs and remaining resources.

```
condition: `inspect` not in episode_completed_operations
decision: require inspection before any processing
```

## Tool Prerequisites
- `map_lines` requires `dictionary_attached` and `source_rows`
- `aggregate` requires `mapped_rows` and `store_expanded`
- `index_accounts` requires `dictionary_attached`
- `publish` requires `required_output` in `available_outputs`

```
condition: `dictionary_attached` in available_outputs and `source_rows` in available_outputs
decision: allow `map_lines`
```

## State Transition Constraints
- `dictionary_attached` must be present before `index_accounts`
- `source_rows` must be present before `map_lines`
- `store_expanded` must be present before `aggregate`

```
condition: `account_expanded` in available_outputs
decision: allow `expand_store`
```

## Output-Specific Processing
- For `mapped_rows`: Perform `load_dictionary`, then `expand_store` (after `expand_account` and `expand_period`), then `map_lines`.
- For `store_expanded`: Expand `store` only after `expand_account` and `expand_period`.
- For `store_totals`: Use `load_dictionary`, `map_lines`, then `aggregate`.
- For `period_expanded`: Use `expand_period` followed by `inspect` before `publish`.

```
condition: `account_index` in available_outputs
decision: reject `index_accounts`
```
