# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When required_output == 'account_expanded' and 'account_expanded' not in available_outputs and work_order_id == opening.initial.work_order_id, add 'account_expanded' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, set operation_status to 'processing_completed' (evidence: R12-006)

The effect is unknown when no single branch applies.

### Unresolved

- The action 'expand_account' in bucket R12-006 had 1 case with 'candidate_void' and 3 uncertain outcomes, but all operation_receipts show 'processing_completed' with 'account_expanded' added. Conflicts between 'candidate_void' and 'processing_completed' are unresolved without additional evidence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs contains 'base_worksheet' and 'expand_period' not in completed_operations, add 'period_expanded' and 'source_rows' to available_outputs; decrease work_units by 1 and remaining_calls by 1 (evidence: R12-009)
- When 'expand_period' in completed_operations, mark candidate as void; decrease work_units by 1 and remaining_calls by 1 (evidence: R12-001)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about additional dependencies beyond 'base_worksheet' for successful execution.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'store_expanded', candidate_voided: true, remaining_calls: -1, work_units: -1, work_order_ended: true, added_outputs: [], removed_outputs: [] (evidence: R12-002)
- When available_outputs does not contain 'store_expanded', available_outputs adds 'store_expanded', remaining_calls: -1, work_units: -1, added_outputs: ['store_expanded'], removed_outputs: [] (evidence: R12-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When required_output == 'account_index' and 'account_index' not in starting_stock, add 'account_index' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: R12-007)
- When required_output == 'account_index' and 'account_index' in starting_stock, void candidate, reduce remaining_calls by 1, reduce work_units by 1 (evidence: R12-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs does not include 'dictionary_attached' and required_output is 'dictionary_attached', add 'dictionary_attached' to available_outputs, consume 1 work unit and 1 remaining call (evidence: R12-008)

The effect is unknown when no single branch applies.

### Unresolved

- The failure case in bucket R12-004 shows 'load_dictionary' resulted in 'candidate_void' despite 'dictionary_attached' not being present. This may indicate additional prerequisites or context not captured in available_outputs, but no further evidence distinguishes this case from successful executions.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows' and 'dictionary_attached' and required_output is 'mapped_rows', add 'mapped_rows' to available_outputs, remove 'source_rows', consume 1 work unit and 1 remaining call, set operation_status to processing_completed (evidence: R12-011)
- When available_outputs does not contain 'source_rows' or 'dictionary_attached' and required_output is 'mapped_rows', set operation_status to candidate_void, consume 1 work unit and 1 remaining call, set candidate_voided=true, exclude 'mapped_rows' from available_outputs (evidence: R12-005)

The effect is unknown when no single branch applies.
