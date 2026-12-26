# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs does not contain 'account_expanded' and 'base_worksheet' is in available_outputs, Adds 'account_expanded' to available_outputs, decrements remaining_calls by 1, decrements work_units by 1 (evidence: R04-006)
- When available_outputs does not contain 'account_expanded' and 'base_worksheet' is not in available_outputs, Marks work_order as candidate_voided, decrements remaining_calls by 1, decrements work_units by 1 (evidence: R04-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs contains 'account_expanded', operation_status becomes 'processing_completed', adds 'period_expanded' and 'source_rows' to available_outputs, decrements remaining_calls by 1, decrements work_units by 1 (evidence: R04-009)
- When available_outputs does not contain 'account_expanded', operation_status becomes 'candidate_void', sets work_order_ended to true, decrements remaining_calls by 1, decrements work_units by 1 (evidence: R04-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'base_worksheet', Adds 'store_expanded' to available_outputs, decrements remaining_calls by 1 and work_units by 1. Processing completes successfully. (evidence: R04-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs does not contain 'account_index' and 'base_worksheet' is present, Adds 'account_index' to available_outputs, consumes one work unit, and decreases remaining_calls by one. (evidence: R04-007)
- When available_outputs contains 'account_index', The action voids the candidate, marking work_order_ended as true, decreasing work_units and remaining_calls by one. (evidence: R04-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs contains 'base_worksheet' and 'account_index' and 'dictionary_attached' is not in available_outputs, add 'dictionary_attached' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: R04-008)
- When available_outputs does not contain 'account_index' or 'base_worksheet' or 'dictionary_attached' is already present, mark candidate_voided as true, decrement remaining_calls by 1, decrement work_units by 1 (evidence: R04-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs does not include 'source_rows', operation_status becomes 'candidate_void', work_units decreases by 1, remaining_calls decreases by 1, and work_order_ended becomes true (evidence: R04-005)
- When available_outputs includes 'source_rows', operation_status becomes 'processing_completed', 'source_rows' is removed from available_outputs, 'mapped_rows' is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: R04-011)

The effect is unknown when no single branch applies.
