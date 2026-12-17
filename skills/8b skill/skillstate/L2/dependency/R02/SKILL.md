# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs contains 'base_worksheet' and does not contain 'account_expanded' or 'source_rows', add 'account_expanded' and 'source_rows' to available_outputs, consume 1 work unit and 1 call (evidence: R02-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes observed: 'expand_account' sometimes results in 'candidate_void' (bucket R02-001) despite meeting prerequisites, while other cases show successful processing (bucket R02-006). The exact conditions distinguishing these outcomes remain unresolved.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When required_output == 'period_expanded' and 'base_worksheet' in available_outputs, apply expand_period, adding 'period_expanded' to available_outputs, decreasing remaining_calls and work_units by 1 (evidence: R02-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'base_worksheet' and 'dictionary_attached' and required_output is 'store_expanded', add 'store_expanded' to available_outputs, consume 1 work_unit and 1 remaining_call (evidence: R02-010)
- When available_outputs lacks 'dictionary_attached' or 'base_worksheet' and required_output is 'store_expanded', result in candidate_void status, remove 'base_worksheet' and 'dictionary_attached' from available_outputs, consume 1 work_unit and 1 remaining_call (evidence: R02-002)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about whether other prerequisites (e.g., 'period_expanded') might affect success in edge cases not observed in the examples.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains 'dictionary_attached' and 'base_worksheet', operation_status is 'processing_completed' and 'account_index' is added to available_outputs (evidence: R02-007)
- When available_outputs does not contain 'dictionary_attached' or 'base_worksheet', operation_status is 'candidate_void' and work_order_ended is true (evidence: R02-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs does not include 'dictionary_attached', processing_completed, adding 'dictionary_attached' to available_outputs, consuming 1 work unit and 1 call (evidence: R02-008)
- When available_outputs includes 'dictionary_attached', candidate_void, consuming 1 work unit and 1 call (evidence: R02-004)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about the exact pre-call state in the original case (bucket R02-004) and whether other unobserved conditions influence the outcome when 'dictionary_attached' is already present.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows' and required_output == 'mapped_rows', available_outputs removes 'source_rows' and adds 'mapped_rows', remaining_calls decreases by 1, work_units decreases by 1, operation_status is processing_completed (evidence: R02-011)
- When available_outputs contains 'source_rows' and required_output == 'mapped_rows' and operation_status == 'candidate_void', available_outputs removes 'source_rows' and adds 'mapped_rows', remaining_calls decreases by 1, work_units decreases by 1, operation_status is candidate_void (evidence: R02-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for map_lines with 'source_rows' present: processing_completed in R02-011 and candidate_void in R02-005. Uncertainty remains about additional prerequisites or contextual factors affecting success.
