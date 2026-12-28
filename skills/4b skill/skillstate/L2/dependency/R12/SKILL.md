# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs contains 'base_worksheet' and 'work_units' >= 1 and 'remaining_calls' >= 1, Add 'account_expanded' to available_outputs; decrement 'work_units' by 1; decrement 'remaining_calls' by 1; mark operation as 'processing_completed' (evidence: R12-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs does not contain 'period_expanded', Add 'period_expanded' and 'source_rows' to available_outputs; decrease work_units by 1 and remaining_calls by 1. If 'period_expanded' is already present, the action fails as a candidate_void. (evidence: R12-009)
- When available_outputs contains 'period_expanded', The action fails as a candidate_void. No changes to available_outputs, work_units, or remaining_calls. (evidence: R12-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes between R12-001 and R12-009 for 'expand_period' when 'period_expanded' is not present in available_outputs. The first bucket reports a failure, while the second reports a success. The resolution depends on whether 'period_expanded' is a prerequisite or a produced output.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs does not include 'store_expanded', candidate_void (evidence: R12-002)
- When available_outputs includes 'store_expanded', processing_completed, added 'store_expanded' to available_outputs (evidence: R12-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains 'source_rows', add 'account_index' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: R12-007)
- When available_outputs does not contain 'source_rows', set candidate_voided to true; set work_order_ended to true; decrease work_units by 1 (evidence: R12-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When pre_call.available_outputs contains 'dictionary_attached', operation_status: processing_completed, added: ['dictionary_attached'], removed: [], work_units: -1, remaining_calls: -1 (evidence: R12-008)
- When pre_call.available_outputs does not contain 'dictionary_attached', operation_status: candidate_void, added: [], removed: [], work_units: -1, remaining_calls: -1 (evidence: R12-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in R17: 'dictionary_attached' present but 'candidate_void' due to unrelated required_output 'mapped_rows'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When dictionary_attached not in available_outputs and mapped_rows not in available_outputs, candidate_void (evidence: R12-005)
- When dictionary_attached in available_outputs and source_rows in available_outputs, processing_completed (evidence: R12-011)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'map_lines' in O1 (void) and O3 (success) when 'dictionary_attached' is present but 'mapped_rows' is missing. The void in O1 may depend on 'mapped_rows' absence, while O3's success requires 'mapped_rows' presence. The exact prerequisite dependency between 'dictionary_attached' and 'mapped_rows' remains unresolved.
