# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When required_output == 'account_expanded' and 'base_worksheet' in available_outputs and 'dictionary_attached' in available_outputs and 'account_expanded' not in available_outputs, available_outputs += ['account_expanded'], work_units -= 1, remaining_calls -= 1, operation_status == 'processing_completed' (evidence: R07-006)
- When required_output == 'account_expanded' and 'account_index' in available_outputs, candidate_voided = true, work_order_ended = true, work_units -= 1, remaining_calls -= 1, operation_status == 'candidate_void' (evidence: R07-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When required_output == 'period_expanded' and 'base_worksheet' in available_outputs and 'dictionary_attached' not in available_outputs and 'account_index' not in available_outputs and 'account_expanded' not in available_outputs and 'source_rows' not in available_outputs and 'store_expanded' not in available_outputs and 'store_totals' not in available_outputs and 'period_expanded' not in available_outputs, add 'period_expanded' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: R07-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'account_expanded' and 'period_expanded', add 'source_rows' and 'store_expanded' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: R07-010)
- When available_outputs does not contain 'account_expanded' or 'period_expanded', operation fails with candidate_void, sets candidate_voided to true, decrements work_units and remaining_calls by 1 (evidence: R07-002)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains when only one of 'account_expanded' or 'period_expanded' is present in available_outputs, as no training evidence resolves this scenario.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs does not contain 'account_index' and required_output is 'account_index', add 'account_index' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, set operation_status to 'processing_completed' (evidence: R07-007)
- When available_outputs contains 'account_index' and required_output is 'account_index', set operation_status to 'candidate_void', decrease remaining_calls by 1, decrease work_units by 1, mark work_order_ended as true (evidence: R07-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When required_output == 'dictionary_attached' and 'dictionary_attached' not in before_outputs, add 'dictionary_attached' to available_outputs, consume 1 work_unit and 1 remaining_call, operation_status: processing_completed (evidence: R07-008)
- When required_output != 'dictionary_attached' and 'dictionary_attached' not in before_outputs, add 'dictionary_attached' to available_outputs, consume 1 work_unit and 1 remaining_call, operation_status: processing_completed (evidence: R07-008)
- When 'dictionary_attached' in before_outputs, operation_status: candidate_void, consume 1 work_unit and 1 remaining_call, mark work_order_ended: true, remove 'dictionary_attached' from available_outputs (evidence: R07-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows' and required_output == 'mapped_rows', produce 'mapped_rows', consume 1 work unit and 1 call, remove 'source_rows' from available_outputs (evidence: R07-011)
- When available_outputs does not contain 'source_rows' or required_output != 'mapped_rows', result in 'candidate_void' status, consume 1 work unit and 1 call, no changes to available_outputs (evidence: R07-005)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of 'source_rows' is necessary but not sufficient for successful execution of 'map_lines', as some cases with 'source_rows' still resulted in 'candidate_void'. Additional prerequisites or contextual factors may influence success.
