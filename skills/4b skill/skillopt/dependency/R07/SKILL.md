

publish requires that required_output (store_expanded or account_index) is present in available_outputs.

index_accounts must be applied to generate account_index when it is not already present.

expand_store can only be applied after expand_account has been executed.

### publish
- If required_output (store_totals or source_rows) is not present, publish voids the candidate.
- If all required outputs are present, publish ends the order.
