

### Prerequisite Rule: load_dictionary
- If `index_accounts` is applied, `dictionary_attached` must be present in available_outputs.
- If `expand_period` is applied, `dictionary_attached` must be present in available_outputs.
- If `publish` is applied, `required_output` must be in available_outputs.
- If `map_lines` is applied, `dictionary_attached` must be present in available_outputs.
- `load_dictionary` requires `dictionary_available` to be true.

### Operation Order Rule: sequence_dependency
- `load_dictionary` must be performed before `index_accounts`.
- `load_dictionary` must be performed before `map_lines`.
- `expand_period` must be performed after `load_dictionary`.
- `expand_store` can be performed at any time before `publish`.
- `aggregate` must be performed after `expand_period` and `index_accounts`.
- `map_lines` must be performed after `load_dictionary`.

### Output Availability Rule: required_output
- `publish` can only be applied if `required_output` is in available_outputs.
- `period_expanded` must be achieved through `expand_period` after `load_dictionary`.
- `dictionary_attached` must be achieved through `load_dictionary` before `index_accounts`.
- `source_rows` must be produced through `load_dictionary`, `expand_account`, and `expand_period`.

### Single Use Rule: operation_reuse
- Applying an operation already performed by supplier or during this order voids the candidate.
- `index_accounts` cannot be applied if `dictionary_attached` is not present.
- `expand_period` cannot be applied if `dictionary_attached` is not present.
- `expand_account` cannot be applied if `account_group_exposed` is not true.
