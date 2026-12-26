# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs contains base_worksheet, add account_expanded to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: R11-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs contains 'account_expanded', 'base_worksheet', and 'store_expanded', operation_status is 'processing_completed' with 'period_expanded' and 'source_rows' added to available_outputs (evidence: R11-009)
- When available_outputs lacks 'account_expanded', 'base_worksheet', or 'store_expanded', operation_status is 'candidate_void' with work_order_ended set to true (evidence: R11-001)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance depends on required_output presence even after expand_period succeeds (e.g., R19 rejected despite period_expanded being available)

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'account_expanded', Adds 'store_expanded' to available_outputs, decrements remaining_calls by 1, decrements work_units by 1 (evidence: R11-010)
- When available_outputs does not contain 'account_expanded', Fails with 'candidate_void', decrements remaining_calls by 1, decrements work_units by 1 (evidence: R11-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains base_worksheet and dictionary_attached, produce account_index, decrement work_units by 1, decrement remaining_calls by 1 (evidence: R11-007)
- When available_outputs lacks dictionary_attached or base_worksheet, void candidate, decrement work_units by 1, decrement remaining_calls by 1, set work_order_ended to true (evidence: R11-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs contains 'dictionary_attached' or starting_stock contains 'dictionary_attached', operation_status becomes 'candidate_void', candidate_voided is set to true, remaining_calls decreases by 1, work_units decreases by 1, and work_order_ended is set to true (evidence: R11-004)
- When available_outputs does not contain 'dictionary_attached' and starting_stock does not contain 'dictionary_attached', 'dictionary_attached' is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1, and operation_status is 'processing_completed' (evidence: R11-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows' and 'account_index', operation_status is 'processing_completed', 'source_rows' is removed from available_outputs, 'mapped_rows' is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: R11-011)
- When available_outputs does not contain 'source_rows' or 'account_index', operation_status is 'candidate_void', work_order_ended is set to true, work_units decreases by 1, remaining_calls decreases by 1 (evidence: R11-005)

The effect is unknown when no single branch applies.
