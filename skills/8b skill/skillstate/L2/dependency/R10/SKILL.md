# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs contains 'period_expanded' and 'store_expanded', action produces 'account_expanded' and 'source_rows', consumes 1 work unit, decreases remaining_calls by 1, and adds these outputs to available_outputs (evidence: R10-006)
- When available_outputs does not contain 'period_expanded' or 'store_expanded', action results in 'candidate_void' status, consumes 1 work unit, decreases remaining_calls by 1, and marks work_order_ended as true (evidence: R10-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs contains 'base_worksheet' and 'dictionary_attached' and 'period_expanded' is not in available_outputs, add 'period_expanded' to available_outputs, reduce work_units by 1, reduce remaining_calls by 1 (evidence: R10-009)

The effect is unknown when no single branch applies.

### Unresolved

- The action 'expand_period' on work_order_id 'ledger-r10-training-11' resulted in 'candidate_void' despite 'base_worksheet' and 'dictionary_attached' being present. This contradicts the successful outcomes in other cases, indicating an unexplained conflict in prerequisites or state transitions.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'base_worksheet' and remaining_calls > 0 and work_units > 0, add 'store_expanded' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, and record 'processing_completed' (evidence: R10-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains 'account_index', operation_status: candidate_void, work_units: -1, remaining_calls: -1, candidate_voided: true, work_order_ended: true, available_outputs: remove 'account_index' (evidence: R10-003)
- When available_outputs contains 'base_worksheet' and 'dictionary_attached', operation_status: processing_completed, work_units: -1, remaining_calls: -1, available_outputs: add 'account_index' (evidence: R10-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs does not contain 'dictionary_attached' and arguments.work_order_id == opening.initial.work_order_id, processing_completed, add 'dictionary_attached' to available_outputs, consume 1 work_unit and 1 remaining_call (evidence: R10-008)
- When available_outputs contains 'dictionary_attached' and arguments.work_order_id == opening.initial.work_order_id, candidate_void, set candidate_voided to true, consume 1 work_unit and 1 remaining_call (evidence: R10-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When required_output == 'mapped_rows' and 'source_rows' in available_outputs, available_outputs.remove('source_rows') and available_outputs.add('mapped_rows'), remaining_calls -= 1, work_units -= 1 (evidence: R10-011)
- When required_output != 'mapped_rows' or 'source_rows' not in available_outputs, candidate_voided = true, work_order_ended = true, remaining_calls -= 1, work_units -= 1 (evidence: R10-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'map_lines' when required_output is 'store_totals' despite 'source_rows' presence (O1/O2).
- Uncertainty about prerequisite dependencies beyond 'source_rows' for 'map_lines' success.
