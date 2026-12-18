

## Required Output Processing

- **If** `required_output` is `period_expanded`:
  - Perform `expand_period` immediately after `inspect`
  - No prerequisites needed beyond `base_worksheet`

- **If** `required_output` is `mapped_rows`:
  1. Ensure `dictionary_attached` exists (from starting_stock)
  2. Expand store (`expand_store`) to produce `store_expanded`
  3. Index accounts (`index_accounts`) to produce `account_index`
  4. Expand account (`expand_account`) to produce `account_expanded`
  5. Map lines (`map_lines`) to produce `mapped_rows`
  6. Publish when `mapped_rows` is available

- **If** `required_output` is `source_rows`:
  1. Expand period (`expand_period`) to produce `period_expanded`
  2. Expand store (`expand_store`) to produce `store_expanded`
  3. Expand account (`expand_account`) to produce `account_expanded`
  4. Publish when `source_rows` is available

- **If** `required_output` is `account_index`:
  1. Inspect initial state (`inspect`) to confirm `base_worksheet` and `dictionary_attached`
  2. Index accounts (`index_accounts`) to produce `account_index`
  3. Inspect again (`inspect`) to verify `account_index` completion
  4. Publish when `account_index` is available

- **If** `required_output` is `dictionary_attached`:
  - Use `load_dictionary` to produce it before publish

- **If** `required_output` is `store_expanded`:
  - Use `expand_store` to produce it before publish

- **If** `required_output` is `store_totals`:
  - Use `aggregate` to produce it before publish

- **Always**:
  - Call `publish` when `required_output` exists in `available_outputs` and no prerequisites are missing
  - Inspect available_outputs first if starting_stock lacks critical prerequisites

## Operation Prerequisites
- `map_lines`: Requires `source_rows` to be available
- `aggregate`: Requires `mapped_rows` to be available
- `publish`: Requires `required_output` to be present
- `expand_store`: Requires `source_rows` to be available
- `index_accounts`: Requires `source_rows` to be available

## Redundancy Checks
- Applying a tool already used during the order voids the candidate
- Before executing `expand_store`, verify `store_expanded` is not already in available_outputs
- Before executing `index_accounts`, verify `account_index` is not already in available_outputs

## Publication Rule
If `required_output` not in `available_outputs`, publication is rejected.
