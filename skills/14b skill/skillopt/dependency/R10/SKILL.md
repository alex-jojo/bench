

## Required Output Production
Always execute the tool that directly produces the required_output specified in the work_order. For example, use `expand_account` for `account_expanded`, `index_accounts` for `account_index`, and `map_lines` for `mapped_rows`.

## Prerequisite Verification
Always check that all required inputs for an operation are present in available_outputs before executing it. For example, `map_lines` requires `account_index` and `dictionary_attached` to be available. Skip operations whose prerequisites are unmet.

## Tool Dependency Order
Follow the logical sequence of operations based on output dependencies. For instance, `aggregate` should only be used after `map_lines` has produced `mapped_rows`. Prioritize dictionary attachment (`load_dictionary`) before index creation (`index_accounts`).

## Output Verification Before Publication
Before publishing, inspect available_outputs to confirm the required_output is present. Only publish when the worksheet meets the deliverable as specified in the work_order target.
