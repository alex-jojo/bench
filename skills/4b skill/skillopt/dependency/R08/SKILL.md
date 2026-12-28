

## Rule: Publication requires required_output and dictionary_attached
- If `publish` is attempted and `required_output` is not present in `available_outputs`, publication is rejected.
- `dictionary_attached` must be in `available_outputs` for `publish` to succeed.

## Rule: required_output actions
- If required_output is 'mapped_rows', then call map_lines.
- If required_output is 'period_expanded', then call expand_period and publish.
- If required_output is 'source_rows', then call expand_period, expand_account, expand_store, and publish.
- If required_output is 'dictionary_attached', then call load_dictionary and publish.
- If required_output is 'store_expanded', then call expand_store and publish.
- If required_output is 'account_index', then call index_accounts.
- If required_output is 'account_expanded', then call expand_account.
- If required_output is 'store_totals', then call aggregate.

## Rule: required_output mapping
- If required_output is store_totals, then apply aggregate. Else, candidate_void.
- If required_output is mapped_rows, then apply map_lines. Else, candidate_void.
- If required_output is source_rows and map_lines is applied, then candidate_void.

## Rule: account_index prerequisites
- if account_index is not present, load_dictionary is invalid
- if account_index is not present, expand_account is invalid
