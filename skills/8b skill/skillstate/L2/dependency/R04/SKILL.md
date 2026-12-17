# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When required_output == 'account_expanded' and 'account_index' in available_outputs, add 'account_expanded' to available_outputs, consume 1 work_unit and 1 remaining_call (evidence: R04-006)
- When required_output == 'account_expanded' and 'account_index' not in available_outputs, operation fails with candidate_void, consume 1 work_unit and 1 remaining_call (evidence: R04-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs contains 'account_expanded' and 'store_expanded', added: ['period_expanded', 'source_rows'], remaining_calls: -1, work_units: -1 (evidence: R04-009)
- When available_outputs does not contain 'account_expanded' or 'store_expanded', candidate_voided: true, remaining_calls: -1, work_units: -1 (evidence: R04-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When required_output == 'store_expanded' and 'store_expanded' not in available_outputs and 'base_worksheet' in available_outputs, add 'store_expanded' to available_outputs, consume 1 call and 1 work unit, set operation_status to processing_completed (evidence: R04-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains 'account_index', candidate_void with remaining_calls -= 1, work_units -= 1, work_order_ended = true, candidate_voided = true (evidence: R04-003)
- When available_outputs does not contain 'account_index', processing_completed with available_outputs += 'account_index', remaining_calls -= 1, work_units -= 1 (evidence: R04-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When required_output == 'dictionary_attached' and 'dictionary_attached' not in available_outputs, call load_dictionary (evidence: R04-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows' and required_output is 'mapped_rows', available_outputs replaces 'source_rows' with 'mapped_rows', remaining_calls decreases by 1, work_units decreases by 1, operation_status is processing_completed (evidence: R04-011)

The effect is unknown when no single branch applies.

### Unresolved

- The necessity of 'mapped_rows' as a prerequisite is uncertain due to conflicting examples where 'mapped_rows' was absent but the action succeeded, or present but the action failed. The rule assumes 'source_rows' presence determines success based on majority evidence.
