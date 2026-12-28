# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When pre_action_states.state.available_outputs contains 'base_worksheet' and required_output is 'account_expanded', add 'account_expanded' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, set operation_status to 'processing_completed' (evidence: R06-006)

The effect is unknown when no single branch applies.

### Unresolved

- Two instances in R06-006 show null prediction for 'account_expanded' despite processing success, and one case has unknown status after expansion

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs contains 'period_expanded', Set candidate_voided to true, work_order_ended to true, work_units -= 1, remaining_calls -= 1. No new outputs added. (evidence: R06-001)
- When available_outputs does not contain 'period_expanded', Add 'period_expanded' to available_outputs. Set work_units -= 1, remaining_calls -= 1. No new outputs removed. (evidence: R06-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When required_output == 'store_expanded' and 'store_expanded' not in available_outputs, if 'store_expanded' is missing, add 'source_rows' and 'store_expanded' to available_outputs; decrease remaining_calls by 1, work_units by 1; mark operation as processing_completed. else, set candidate_voided and work_order_ended to true, decrease work_units by 1, remaining_calls by 1 (evidence: R06-010)
- When required_output == 'store_expanded' and 'store_expanded' in available_outputs, set candidate_voided and work_order_ended to true, decrease work_units by 1, remaining_calls by 1. operation_status: candidate_void (evidence: R06-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains 'account_index' and 'dictionary_attached' is present, processing_completed, added 'account_index' to available_outputs (evidence: R06-007)
- When available_outputs do not contain 'account_index' and 'dictionary_attached' is missing, candidate_void, no changes to available_outputs (evidence: R06-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting hypotheses about 'dictionary_attached' as a prerequisite for 'index_accounts' when 'account_index' is missing. Evidence shows 'dictionary_attached' presence does not override the requirement for 'account_index' in starting_stock.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When before_outputs contains 'dictionary_attached', candidate_void, work_units -1, remaining_calls -1, available_outputs unchanged (evidence: R06-004)
- When before_outputs does not contain 'dictionary_attached', added 'dictionary_attached' to available_outputs, work_units -1, remaining_calls -1 (evidence: R06-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'account_index', processing_completed; add 'mapped_rows' to available_outputs; remove 'source_rows' from available_outputs; decrease remaining_calls by 1; decrease work_units by 1 (evidence: R06-011)
- When available_outputs does not contain 'account_index', candidate_void; set candidate_voided to true; decrease remaining_calls by 1; decrease work_units by 1 (evidence: R06-005)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'account_index' is a direct prerequisite for 'map_lines' or an indirect dependency requiring additional steps.
- If 'source_rows' can be re-introduced after 'mapped_rows' is added without violating processing rules.
