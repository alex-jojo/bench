

## Ordered Decisions
1. **index_accounts** must be performed before `expand_period`, `load_dictionary`, or `expand_account`.
2. **expand_account** must precede `expand_period` and `expand_store`.
3. **expand_period** must precede `expand_store`.
4. **expand_store** must be performed before `source_rows` becomes available.
5. **load_dictionary** must be performed after `account_index` is available.
6. **map_lines** must be performed after `dictionary_attached` and `account_index` are available.

## Dependencies
- **expand_period**: Requires `account_index` and `account_expanded` to be available. Cannot execute if either is missing.
- **load_dictionary**: Requires `account_index` to be available. Cannot execute if `account_index` is missing.
- **map_lines**: Requires `source_rows` and `dictionary_attached` to be available. Cannot execute if either is missing.
- **aggregate**: Requires `mapped_rows` to be available. Cannot execute if `mapped_rows` is missing.
- **publish**: Requires `required_output` to be present in `available_outputs`. Missing outputs cause `publication_rejected`.

## Load Dictionary
- **Condition**: If `dictionary_attached` is missing from `available_outputs`.
- **Action**: Perform `load_dictionary`.
- **Effect**: Adds `dictionary_attached` to `available_outputs`.

### Rule: Produce `mapped_rows`
- **Condition**: Required output is `mapped_rows`.
- **Decision**: Perform `map_lines` after `dictionary_attached` and `account_index` are available.
