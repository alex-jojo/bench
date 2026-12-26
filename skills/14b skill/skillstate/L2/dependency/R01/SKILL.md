# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs contains store_expanded, base_worksheet, and period_expanded, produces account_expanded and source_rows, consumes 1 work unit and 1 call (evidence: R01-006)
- When available_outputs contains base_worksheet and period_expanded but not store_expanded, operation_status becomes candidate_void, consumes 1 work unit and 1 call (evidence: R01-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs contains 'base_worksheet' and 'period_expanded' is not in available_outputs and remaining_calls >= 1 and work_units >= 1, available_outputs adds 'period_expanded', remaining_calls decreases by 1, work_units decreases by 1 (evidence: R01-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs includes 'base_worksheet' and ('account_index' or 'period_expanded'), Adds 'store_expanded' to available_outputs. Consumes 1 work unit and 1 remaining call. Does not end the work order. (evidence: R01-010)
- When available_outputs lacks 'base_worksheet' or both 'account_index' and 'period_expanded', Marks operation as 'candidate_void'. Consumes 1 work unit and 1 remaining call. Ends the work order immediately. (evidence: R01-002)

The effect is unknown when no single branch applies.

### Unresolved

- In cases where 'base_worksheet' and 'account_index' are present but 'period_expanded' is absent, 'expand_store' may succeed or fail inconsistently (e.g., R01-002 vs. other cases). This discrepancy suggests missing prerequisites or environmental factors not captured in available_outputs.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains 'base_worksheet' and does not contain 'account_index', Adds 'account_index' to available_outputs, reduces remaining_calls by 1, and reduces work_units by 1 (evidence: R01-007)
- When available_outputs contains 'account_index', Candidate voided, reduces remaining_calls by 1, and reduces work_units by 1 (evidence: R01-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs does not contain 'dictionary_attached' and 'work_units' >= 1 and 'remaining_calls' >= 1, Adds 'dictionary_attached' to available_outputs, decrements 'work_units' by 1 and 'remaining_calls' by 1. The operation is marked as 'processing_completed'. (evidence: R01-008)
- When available_outputs contains 'dictionary_attached' or 'work_units' < 1 or 'remaining_calls' < 1, The operation is marked as 'candidate_void', decrements 'remaining_calls' by 1, and sets 'candidate_voided' to true. No changes to available_outputs. (evidence: R01-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows', available_outputs is modified by removing 'source_rows' and adding 'mapped_rows'; remaining_calls decreases by 1; work_units decreases by 1; operation_status is 'processing_completed' (evidence: R01-011)
- When available_outputs does not contain 'source_rows', operation_status is 'candidate_void'; remaining_calls decreases by 1; work_units decreases by 1; work_order_ended becomes true (evidence: R01-005)

The effect is unknown when no single branch applies.

### Unresolved

- The failure of map_lines in R01-005 (bucket R01-005) when 'source_rows' was present in S2 suggests additional prerequisites beyond 'source_rows' may be required for successful execution. However, no explicit evidence of missing prerequisites (e.g., 'account_index', 'dictionary_attached') is recorded in the state diffs for this case. The contradiction between R01-005's skill claim (source_rows required) and the observed success in R01-011 (where source_rows was present) indicates uncertainty about whether other inputs are implicitly required for map_lines to succeed beyond the presence of source_rows. This remains unresolved due to incomplete state tracking of prerequisites.
