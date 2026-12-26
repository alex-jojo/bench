# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs does not include 'account_expanded' and required_output is 'account_expanded', operation_status becomes 'candidate_void', work_order_ended becomes true, remaining_calls decreases by 1, work_units decreases by 1 (evidence: R07-001)
- When available_outputs does not include 'account_expanded' and required_output is not 'account_expanded', 'account_expanded' is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1 (evidence: R07-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs does not include period_expanded and work_units >= 1 and remaining_calls >= 1, Adds period_expanded to available_outputs, decrements work_units by 1, decrements remaining_calls by 1 (evidence: R07-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'account_expanded', 'base_worksheet', and 'period_expanded', Adds 'source_rows' and 'store_expanded' to available_outputs. Decreases remaining_calls by 1 and work_units by 1. (evidence: R07-010)
- When available_outputs does not include 'account_expanded', Marks operation as candidate_void. Decreases remaining_calls by 1 and work_units by 1. (evidence: R07-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains base_worksheet and dictionary_attached, add account_index to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: R07-007)
- When available_outputs does not contain base_worksheet or dictionary_attached, set candidate_voided to true, decrement remaining_calls by 1, decrement work_units by 1, end work_order (evidence: R07-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs contains 'dictionary_attached', operation_status is 'candidate_void', work_order_ended becomes true, remaining_calls and work_units each decrease by 1 (evidence: R07-004)
- When available_outputs does not contain 'dictionary_attached' and base_worksheet is present, operation_status is 'processing_completed', 'dictionary_attached' is added to available_outputs, remaining_calls and work_units each decrease by 1 (evidence: R07-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows' and available_outputs contains 'account_index' and required_output is 'mapped_rows' or 'store_totals', remove 'source_rows' from available_outputs, add 'mapped_rows' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: R07-011)
- When available_outputs does not contain 'source_rows' or available_outputs does not contain 'account_index', mark candidate_voided as true, decrement work_units by 1, decrement remaining_calls by 1 (evidence: R07-005)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'account_index' is a strict prerequisite for 'map_lines' in all cases
- Whether other prerequisites like 'dictionary_attached' or 'period_expanded' could influence 'map_lines' execution
