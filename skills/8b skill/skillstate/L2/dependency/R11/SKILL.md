# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs contains 'base_worksheet' and 'account_expanded' is absent, add 'account_expanded' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1, and set operation_status to 'processing_completed' (evidence: R11-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs contains 'account_expanded' and 'base_worksheet' and 'dictionary_attached' and 'store_expanded' and 'account_index' and 'mapped_rows' and 'period_expanded' and 'source_rows' is not present, add 'period_expanded' and 'source_rows' to available_outputs, consume 1 work unit and 1 remaining call (evidence: R11-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'account_expanded', add 'store_expanded' to available_outputs, consume 1 call and 1 work unit (evidence: R11-010)
- When available_outputs does not contain 'account_expanded', operation voided, consume 1 call and 1 work unit (evidence: R11-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When required_output == 'account_index' and 'base_worksheet' in available_outputs and 'dictionary_attached' in available_outputs, produce 'account_index' and consume 1 work unit and 1 call (evidence: R11-007)

The effect is unknown when no single branch applies.

### Unresolved

- The failure case (R11-003) shows index_accounts can void the candidate despite prerequisites, but recorded results prioritize success cases. Uncertainty remains about exact failure triggers beyond prerequisite presence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs contains 'dictionary_attached' and required_output is not 'dictionary_attached', operation_status is candidate_void, remaining_calls decreases by 1, work_units decreases by 1, candidate_voided is set to true, and 'dictionary_attached' remains in available_outputs (evidence: R11-004)
- When available_outputs does not contain 'dictionary_attached' and required_output is 'dictionary_attached', operation_status is processing_completed, 'dictionary_attached' is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1, and no outputs are removed (evidence: R11-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows' and 'account_index', add 'mapped_rows' and remove 'source_rows' (evidence: R11-011)

The effect is unknown when no single branch applies.
