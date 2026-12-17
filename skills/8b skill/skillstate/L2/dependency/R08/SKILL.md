# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When required_output == 'account_expanded' and 'account_expanded' not in available_outputs and remaining_calls > 0 and work_units > 0, add 'account_expanded' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: R08-006)

The effect is unknown when no single branch applies.

### Unresolved

- When 'account_expanded' is already present in available_outputs, the action may void the candidate (R08-001), but this scenario is not fully resolved by the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs contains 'base_worksheet' and work_order_id == opening.initial.work_order_id, add 'period_expanded' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, and set operation_status to 'processing_completed' (evidence: R08-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'account_expanded' and 'period_expanded', add 'source_rows' and 'store_expanded' to available_outputs, reduce work_units by 1, reduce remaining_calls by 1 (evidence: R08-010)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of 'account_expanded' and 'period_expanded' is necessary for 'expand_store' to succeed, but the exact dependency relationship between these prerequisites and the action's outcome remains uncertain due to conflicting outcomes in training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When required_output == 'account_index' && available_outputs contains 'base_worksheet' && available_outputs contains 'account_expanded' && available_outputs contains 'period_expanded' && available_outputs contains 'source_rows' && available_outputs contains 'store_expanded', produce 'account_index', consume 1 work unit and 1 remaining call, add 'account_index' to available_outputs (evidence: R08-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'index_accounts' exist: one case resulted in 'processing_completed' with 'account_index' produced, while another case resulted in 'candidate_void' without clear prerequisite identification. The evidence does not definitively establish required preconditions, leading to uncertainty about direct dependencies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When required_output == 'dictionary_attached' and 'dictionary_attached' not in available_outputs, add 'dictionary_attached' to available_outputs; reduce work_units by 1; reduce remaining_calls by 1; set operation_status to 'processing_completed' (evidence: R08-008)

The effect is unknown when no single branch applies.

### Unresolved

- The candidate_void outcome in R08-004 suggests a missing prerequisite, but the exact condition cannot be resolved from the provided evidence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows' and 'dictionary_attached', add 'mapped_rows' to available_outputs, remove 'source_rows' from available_outputs, consume 1 work_unit and 1 call (evidence: R08-011)
- When available_outputs does not contain 'source_rows' or 'dictionary_attached', operation results in 'candidate_void', consume 1 work_unit and 1 call (evidence: R08-005)

The effect is unknown when no single branch applies.
