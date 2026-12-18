

## Dependency: load_dictionary
Operation: load_dictionary
Required inputs: account_index
Produced outputs: dictionary_attached
Acceptance condition: account_index must be present before this operation

Ordered decisions:
1. If dictionary_attached is missing, call load_dictionary (produces: dictionary_attached, cost: 1 call, work_units: -1).
2. If period_expanded is missing, call expand_period (produces: period_expanded, cost: 1 call, work_units: -1).
3. If store_expanded is missing, call expand_store (produces: store_expanded, cost: 1 call, work_units: -1).
4. If mapped_rows is missing, call map_lines (requires: dictionary_attached and source_rows, produces: mapped_rows, cost: 1 call, work_units: -1).
5. If required_output is present, call publish (terminates order, cost: 0 calls).

## Dictionary Attachment
`load_dictionary` must be called to produce `dictionary_attached`.

**Conditions**: `dictionary_attached` ∉ `available_outputs`
**Effect**: Mandate `load_dictionary` execution

## Period Expansion Dependency
`expand_period` requires `base_worksheet` and absence of `period_expanded`.

**Conditions**: `base_worksheet` ∈ `available_outputs` ∧ `period_expanded` ∉ `available_outputs`
**Effect**: Enable `expand_period` operation
