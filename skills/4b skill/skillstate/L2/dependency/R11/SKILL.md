# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs contains 'base_worksheet' and 'period_expanded' is not missing, Add 'account_expanded' to available_outputs; decrease work_units by 1 and remaining_calls by 1. If 'period_expanded' is missing, publication will be rejected despite successful processing. (evidence: R11-006)
- When available_outputs contains 'base_worksheet' and 'period_expanded' is missing, Add 'account_expanded' to available_outputs; decrease work_units by 1 and remaining_calls by 1. Publication will be rejected due to missing 'period_expanded'. (evidence: R11-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in R18: 'expand_account' added 'account_expanded' but publication failed due to missing 'period_expanded'. The rule must distinguish between successful processing and publication rejection, which is resolved by separating the action's effect from the publication's acceptance criteria.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When required_output not in available_outputs, candidate_void (evidence: R11-001)
- When required_output in available_outputs, processing_completed (evidence: R11-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When required_output == 'store_expanded' and 'store_expanded' not in available_outputs, operation_status: candidate_void; work_units: -1; remaining_calls: -1; candidate_voided: true; available_outputs: unchanged (evidence: R11-002)
- When required_output != 'store_expanded' or 'store_expanded' in available_outputs, operation_status: processing_completed; work_units: -1; remaining_calls: -1; available_outputs: add 'store_expanded'; candidate_voided: false (evidence: R11-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains 'account_index', produce 'account_index' and add to available_outputs (evidence: R11-007)
- When available_outputs does not contain 'account_index', void the candidate due to missing prerequisite 'account_index' (evidence: R11-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'index_accounts' when 'account_index' is missing: R11-003 shows failure, but R11-007 cases show success despite missing 'account_index'. This suggests the action's success depends on additional factors beyond 'account_index' presence, which are not fully resolved by the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When required_output in available_outputs, added: dictionary_attached; delta: remaining_calls -1, work_units -1; operation_status: processing_completed (evidence: R11-008)
- When required_output not in available_outputs, set: candidate_voided true; delta: remaining_calls -1, work_units -1; operation_status: candidate_void (evidence: R11-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for load_dictionary when required_output status is ambiguous (e.g., partially met or dependent on downstream operations).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When before_outputs contains 'account_index' and 'dictionary_attached', remove 'source_rows' from available_outputs, add 'mapped_rows' to available_outputs; decrease work_units by 1, decrease remaining_calls by 1 (evidence: R11-011)
- When before_outputs does not contain 'account_index' or 'dictionary_attached', mark candidate as void, end work_order, decrease work_units by 1, decrease remaining_calls by 1 (evidence: R11-005)

The effect is unknown when no single branch applies.
