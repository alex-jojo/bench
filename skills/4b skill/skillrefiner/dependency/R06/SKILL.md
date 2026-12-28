---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- If required_output is account_expanded, apply expand_account. If account_index is required, apply index_accounts. If mapped_rows is required, apply map_lines after index_accounts and necessary expansions.
- If dictionary_attached is not in starting_stock, apply load_dictionary. If it is present, skip load_dictionary.
- If store_expanded is required, apply expand_store. If period_expanded is required, apply expand_period. If account_expanded is required, apply expand_account.
- If map_lines is required, ensure account_index and source_rows are present. If aggregate is required, ensure no prior processing has occurred.
- If any operation results in candidate_void, terminal acceptance is failed.
- Publication is accepted only if required_output is present in available_outputs.

## Key Observations
- R06/R11: expand_period failure leads to candidate_void and terminal failure.
- R06/R14: dictionary_attached in starting_stock makes load_dictionary redundant.
- R06/R15: map_lines failure indicates missing account_index or source_rows.
- R06/R17: aggregate failure due to prior processing.
- R06/R19: account_index absence leads to publication rejection.

## Conflicts Resolved
- Cluster 102: dictionary_attached in starting_stock invalidates load_dictionary use.
- Cluster 103: map_lines requires account_index and source_rows; aggregate invalid if prior processing exists.
- Cluster 100: expand_period/expand_store failure leads to irreversible termination.
