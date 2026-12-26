# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs contains base_worksheet and not contains account_expanded, account_expanded is added to available_outputs; work_units decreases by 1; remaining_calls decreases by 1 (evidence: R08-006)
- When available_outputs contains base_worksheet and contains account_expanded, no change to available_outputs; work_units decreases by 1; remaining_calls decreases by 1 (evidence: R08-006)
- When available_outputs does not contain base_worksheet, candidate_voided becomes true; work_order_ended becomes true; available_outputs is cleared; work_units decreases by 1; remaining_calls decreases by 1 (evidence: R08-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs contains 'base_worksheet' and 'expand_period' has not been previously applied, Adds 'period_expanded' to available_outputs, decreases remaining_calls by 1, and decreases work_units by 1. Operation status is 'processing_completed'. (evidence: R08-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains both 'account_expanded' and 'period_expanded', Adds 'source_rows' and 'store_expanded' to available_outputs. Consumes 1 call and 1 work unit. work_order_ended remains false. (evidence: R08-010)
- When available_outputs lacks 'account_expanded' or 'period_expanded', Marks candidate_voided as true, ends the work order, consumes 1 call and 1 work unit. No outputs are added. (evidence: R08-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains 'base_worksheet' and 'source_rows' is present, operation_status is 'processing_completed' and 'account_index' is added to available_outputs (evidence: R08-007)
- When available_outputs contains 'base_worksheet' and 'source_rows' is absent, operation_status is 'candidate_void' (evidence: R08-003)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of 'base_worksheet' does not guarantee 'index_accounts' success when 'source_rows' is absent, as seen in conflicting outcomes (R08-003 and R08-007). No definitive prerequisite other than 'base_worksheet' is confirmed, and 'source_rows' absence does not universally void the action.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs contains 'account_index' and 'base_worksheet', Adds 'dictionary_attached' to available_outputs, decrements remaining_calls and work_units by 1 (evidence: R08-008)
- When available_outputs does not contain 'account_index' or 'base_worksheet', Results in candidate_void, decrements remaining_calls and work_units by 1 (evidence: R08-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows' and 'account_index', Apply map_lines to produce mapped_rows, remove source_rows, consume 1 call and 1 work unit. (evidence: R08-011)
- When available_outputs does not contain 'source_rows' or 'account_index', Apply map_lines results in candidate_void, ending the work order, reducing remaining calls and work units by 1. (evidence: R08-005)

The effect is unknown when no single branch applies.
