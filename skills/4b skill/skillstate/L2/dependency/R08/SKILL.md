# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When account_expanded not in available_outputs, add 'account_expanded' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: R08-006)
- When account_expanded in available_outputs, candidate_voided becomes true; work_units and remaining_calls unchanged (evidence: R08-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs contains 'base_worksheet' and required_output is 'period_expanded', Add 'period_expanded' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: R08-009)
- When required_output is not 'period_expanded' or 'base_worksheet' is missing, Publication rejected due to unmet prerequisites (evidence: R08-009)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about exact prerequisites causing failure in R18 (ledger-r08-training-18).
- Potential hidden dependencies or resource constraints affecting 'expand_period' outcomes beyond tool order and required_output alignment.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'base_worksheet' and 'period_expanded' and work_units >= 1, add 'source_rows' and 'store_expanded' to available_outputs; decrement remaining_calls and work_units by 1; mark operation as processing_completed (evidence: R08-010)
- When required_output 'store_expanded' is missing from available_outputs or work_units < 1, mark operation as candidate_void; end order; void only candidate; 'store_expanded' remains unachieved (evidence: R08-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict in R08-002: Uncertainty whether 'candidate_void' stems from missing prerequisites or pre-existing candidates, as evidenced by conflicting observations in cross_feedback.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs does not contain 'source_rows' and required_output is 'source_rows', candidate_voided set to true, work_units reduced by 1, remaining_calls decreased by 1, work_order_ended marked as true (evidence: R08-003)
- When available_outputs contains 'source_rows' and required_output is not 'source_rows', account_index added to available_outputs, work_units reduced by 1, remaining_calls decreased by 1 (evidence: R08-007)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'source_rows' absence in O1 directly causes voiding versus prerequisite incompleteness
- Conflict between R08-003's 'source_rows' dependency and R08-007's general prerequisite checks
- Uncertainty about 'account_index' addition in R08-007 when required_output is 'store_totals'

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When dictionary_attached in available_outputs, candidate_voided = true; remaining_calls -= 1; work_units -= 1; operation_status = 'candidate_void' (evidence: R08-004)
- When dictionary_attached not in available_outputs, available_outputs += ['dictionary_attached']; remaining_calls -= 1; work_units -= 1; operation_status = 'processing_completed' (evidence: R08-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting resource consumption patterns between R08-004 and R08-008 when dictionary_attached is pre-existing vs. newly attached

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When dictionary_attached in available_outputs and mapped_rows not in available_outputs, Add 'mapped_rows' to available_outputs, remove 'source_rows' from available_outputs. Decrement work_units by 1. Set operation_status to 'processing_completed'. (evidence: R08-011)
- When dictionary_attached not in available_outputs or mapped_rows in available_outputs, Set operation_status to 'candidate_void'. Decrement work_units by 1. Set candidate_voided to true. Required_output 'store_totals' remains unmet. (evidence: R08-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'map_lines' depend on the presence of 'dictionary_attached' and 'mapped_rows' in available_outputs. The rule distinguishes between successful processing (when prerequisites are met) and voided candidates (when prerequisites are missing).
