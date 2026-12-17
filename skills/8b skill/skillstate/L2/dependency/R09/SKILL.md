# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When required_output == 'account_expanded' and 'dictionary_attached' not in available_outputs and 'source_rows' not in available_outputs and 'account_expanded' not in available_outputs, candidate_voided = true, remaining_calls -= 1, work_units -= 1, available_outputs.remove('account_expanded') (evidence: R09-001)
- When required_output != 'account_expanded' and 'account_expanded' not in available_outputs and 'dictionary_attached' in available_outputs or 'source_rows' in available_outputs, available_outputs.add('account_expanded'), available_outputs.add('source_rows'), remaining_calls -= 1, work_units -= 1 (evidence: R09-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence: expand_account succeeded in cases where 'dictionary_attached' was missing (e.g., O2, S2) but failed when 'dictionary_attached' was also missing (e.g., O1, S1). Prerequisite conditions for 'expand_account' are ambiguous and require further clarification.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When required_output == 'period_expanded' and 'period_expanded' not in available_outputs and 'base_worksheet' in available_outputs and 'account_index' in available_outputs, add 'period_expanded' to available_outputs, consume 1 work unit, reduce remaining_calls by 1 (evidence: R09-009)
- When required_output == 'period_expanded' and 'period_expanded' not in available_outputs and 'base_worksheet' in available_outputs and 'account_index' not in available_outputs, consume 1 work unit, reduce remaining_calls by 1, leave 'period_expanded' missing (evidence: R09-002)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for 'expand_period' are not fully specified in the training data, leading to ambiguity in determining success or failure conditions.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'base_worksheet' and work_units >= 1, add 'store_expanded' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: R09-010)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about the 'candidate_void' prediction for expand_store when 'store_expanded' is already present in available_outputs. No observed failures or resource limits exceeded confirm this scenario.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains 'account_index', candidate_voided is set, work_order_ended is set, remaining_calls and work_units are reduced by 1, and 'account_index' remains available (evidence: R09-003)
- When available_outputs does not contain 'account_index', processing_completed is recorded, 'account_index' is added to available_outputs, remaining_calls and work_units are reduced by 1 (evidence: R09-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'index_accounts' when 'account_index' is already present (candidate_void) vs absent (processing_completed). The presence of 'account_index' in available_outputs before the action determines the outcome.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When required_output != 'dictionary_attached' and 'dictionary_attached' not in available_outputs, add 'dictionary_attached' to available_outputs, consume 1 work unit and 1 remaining call (evidence: R09-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows' and 'dictionary_attached' and 'account_index' are present and 'map_lines' is in the listed_tool_order, consume 1 work unit and 1 call, remove 'source_rows' from available_outputs, add 'mapped_rows' to available_outputs, and set operation_status to 'processing_completed' (evidence: R09-011)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about dependencies requiring 'store_totals' for final submission. The 'candidate_void' status in R09-005 suggests missing prerequisites, but successful executions in R09-011 show 'mapped_rows' was produced without explicit 'store_totals' presence.
