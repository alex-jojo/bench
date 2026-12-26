# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs does not include 'account_expanded', Adds 'account_expanded' to available_outputs, decrements remaining_calls by 1, decrements work_units by 1, and sets operation_status to processing_completed (evidence: R06-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs contains base_worksheet and period_expanded is not in available_outputs, add period_expanded to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, status: processing_completed (evidence: R06-009)

The effect is unknown when no single branch applies.

### Unresolved

- The same condition (base_worksheet present, period_expanded missing) led to conflicting outcomes: processing_completed in R06-009 and candidate_void in R06-001. The failure in R06-001 may be due to other missing required outputs (e.g., source_rows or store_expanded) not directly related to the expand_period action itself. This distinction cannot be resolved without explicit evidence of which output was unmet in the original case.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs does not contain 'period_expanded', operation_status is 'candidate_void', work_units decreases by 1, remaining_calls decreases by 1, work_order_ended becomes true, and no outputs are added or removed. This occurs when the required_output is 'store_expanded' and the worksheet lacks the 'period_expanded' group, which is a prerequisite for expanding the store group. (evidence: R06-002)
- When available_outputs contains 'period_expanded', operation_status is 'processing_completed', 'source_rows' and 'store_expanded' are added to available_outputs, work_units decreases by 1, and remaining_calls decreases by 1. This occurs when the worksheet has the 'period_expanded' group, allowing the 'expand_store' operation to generate the necessary outputs for deliverables like 'store_expanded' or 'source_rows'. (evidence: R06-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains base_worksheet and dictionary_attached, operation_status is processing_completed, adds account_index to available_outputs, decrements work_units by 1 and remaining_calls by 1 (evidence: R06-007)
- When available_outputs contains base_worksheet but not dictionary_attached, operation_status is candidate_void, sets work_order_ended to true, decrements work_units by 1 and remaining_calls by 1 (evidence: R06-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs contains 'dictionary_attached', operation_status is 'candidate_void', work_units decreases by 1, remaining_calls decreases by 1, and work_order_ended is set to true (evidence: R06-004)
- When available_outputs does not contain 'dictionary_attached' and 'base_worksheet' is present in starting_stock, operation_status is 'processing_completed', 'dictionary_attached' is added to available_outputs, work_units decreases by 1, and remaining_calls decreases by 1 (evidence: R06-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows', processing completes, 'source_rows' is removed from available_outputs, 'mapped_rows' is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: R06-011)
- When available_outputs does not contain 'source_rows', operation is voided, 'candidate_voided' becomes true, work_units decreases by 1, remaining_calls decreases by 1 (evidence: R06-005)

The effect is unknown when no single branch applies.
