

If account_index is not present, then map_lines cannot be applied.

Condition: account_index not in available_outputs
Decision: map_lines is invalid

If mapped_rows is not present, then aggregate cannot be applied.

Condition: mapped_rows not in available_outputs
Decision: aggregate is invalid

If required_output is not present, then publish cannot be applied.

Condition: required_output not in available_outputs
Decision: publish is invalid

if dictionary_attached in available_outputs then publish

if store_expanded in available_outputs then publish

if mapped_rows in available_outputs then publish
