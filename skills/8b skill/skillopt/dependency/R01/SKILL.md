

## Mapping Requirements
| Condition | Action |
|----------|--------|
| required_output = 'mapped_rows' and 'account_index' available | Call 'map_lines' after 'account_expanded' |
| 'dictionary_attached' and 'source_rows' available | Call 'map_lines' to produce 'mapped_rows' |
| Missing 'source_rows' | Void candidate when 'map_lines' is applied |
| Missing 'mapped_rows' | Void candidate when 'aggregate' is applied

## Core Processing Flow
1. If 'base_worksheet' available → call 'expand_account' for 'account_expanded'
2. If 'account_expanded' available → call 'index_accounts' for 'account_index'
3. If 'dictionary_attached' available → call 'load_dictionary' for 'dictionary_attached'
4. If 'mapped_rows' available → call 'aggregate' for 'store_totals'
5. If 'period_expanded' available → call 'expand_period' for 'period_expanded'

## Publication Condition
When 'required_output' is in available_outputs and no further processing is needed → call 'publish' to finalize task
- **Failure**: Rejected if any required_output is missing
- **Validation**: 'publish' requires exactly 'required_output' to be in available_outputs

## Dependency Chain
- 'load_dictionary' requires dictionary to be in starting_stock
- 'expand_account' requires 'dictionary_attached' to be present
- 'expand_store' requires 'account_expanded' to be available
- 'index_accounts' requires 'account_index' not to be in available_outputs
