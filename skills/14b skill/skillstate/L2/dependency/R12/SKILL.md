# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs does not contain 'account_expanded' and required_output is not 'account_expanded', Adds 'account_expanded' to available_outputs, decreases work_units by 1, and decreases remaining_calls by 1. (evidence: R12-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs contains 'store_expanded', operation_status is 'processing_completed', adds 'period_expanded' and 'source_rows' to available_outputs, decreases work_units by 1 and remaining_calls by 1 (evidence: R12-009)
- When available_outputs does not contain 'store_expanded', operation_status is 'candidate_void', sets work_order_ended to true, decreases work_units by 1 and remaining_calls by 1 (evidence: R12-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'account_expanded', add 'store_expanded' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: R12-010)
- When available_outputs does not contain 'account_expanded', void candidate, set work_order_ended to true, decrement work_units by 1, decrement remaining_calls by 1 (evidence: R12-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains 'account_index', operation_status is candidate_void (evidence: R12-003)
- When available_outputs does not contain 'account_index', operation_status is processing_completed and 'account_index' is added to available_outputs (evidence: R12-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs contains 'base_worksheet' and 'account_index', adds 'dictionary_attached' to available_outputs, decrements remaining_calls by 1, decrements work_units by 1 (evidence: R12-008)
- When available_outputs does not contain 'base_worksheet' or 'account_index', marks candidate_voided as true, decrements remaining_calls by 1, decrements work_units by 1, ends work_order (evidence: R12-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows' and does not contain 'mapped_rows', remove 'source_rows' from available_outputs and add 'mapped_rows' to available_outputs, decrement remaining_calls by 1 and work_units by 1 (evidence: R12-011)
- When available_outputs does not contain 'source_rows', mark candidate_voided as true, decrement remaining_calls by 1 and work_units by 1 (evidence: R12-005)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about whether other prerequisites like 'account_expanded' or 'store_expanded' are implicitly required but untested. The void occurs only when 'source_rows' are missing, not when 'mapped_rows' are absent, as 'mapped_rows' are outputs, not prerequisites.
