# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs contains 'base_worksheet' and 'account_index' and required_output is 'account_expanded', produces 'account_expanded' and marks operation as 'processing_completed' (evidence: R04-006)
- When available_outputs contains 'base_worksheet' and 'account_index' but 'account_expanded' is missing and required_output is 'account_expanded', results in 'candidate_void' due to missing prerequisite 'account_expanded' (evidence: R04-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between R04-001 and R04-006 for 'expand_account' with same prerequisites but different outcomes.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs does not contain 'period_expanded', Add 'period_expanded' and 'source_rows' to available_outputs. Decrease remaining_calls and work_units by 1. Set candidate_voided to false. Set work_order_ended to false. (evidence: R04-009)
- When available_outputs contains 'period_expanded', Set candidate_voided to true. Set work_order_ended to true. Do not modify available_outputs. Decrease remaining_calls and work_units by 1. (evidence: R04-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in R19 and R20 where 'expand_period' succeeded but subsequent publication failed, indicating indirect dependencies on other outputs like 'dictionary_attached' or 'store_totals'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'base_worksheet' and 'store_expanded' not in initial_missing_outputs, add 'store_expanded' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1, set operation_status to 'processing_completed' (evidence: R04-010)
- When available_outputs contains 'base_worksheet' and 'store_expanded' in initial_missing_outputs, add 'store_expanded' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1, set operation_status to 'processing_completed' (evidence: R04-010)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes between 'store_expanded' addition and required_output mismatch (e.g., O18) require further analysis of target deliverables vs. action prerequisites.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs does not contain 'source_rows' and arguments.work_order_id == opening.initial.work_order_id, candidate_void, work_units decreases by 1, remaining_calls decreases by 1, 'source_rows' remains missing in available_outputs (evidence: R04-003)
- When available_outputs contains 'source_rows' and arguments.work_order_id == opening.initial.work_order_id, processing_completed, 'account_index' is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: R04-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'index_accounts' when 'source_rows' is present in some cases but not others (e.g., O2 vs O3).
- Uncertainty about whether 'source_rows' availability alone determines success/failure, given mixed outcomes in different orders.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When pre_action_states.facts.available_outputs contains 'dictionary_attached', state changes: added 'dictionary_attached' to available_outputs; consumed 1 work unit and 1 call; operation_status: processing_completed (evidence: R04-008)
- When pre_action_states.facts.available_outputs does not contain 'dictionary_attached', state changes: candidate_voided set to true; operation_status: candidate_void; consumed 1 call and 1 work unit (evidence: R04-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between R04-004 (candidate_void due to missing 'dictionary_attached') and R04-008 (successful 'load_dictionary' with 'dictionary_attached' added post-operation). The skill's rule about missing prerequisites voiding the candidate conflicts with counterexamples where 'dictionary_attached' was added post-operation, leading to uncertainty about direct dependency requirements.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows' and 'account_index', processing_completed (evidence: R04-011)
- When available_outputs does not contain 'source_rows' or 'account_index', candidate_void (evidence: R04-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'map_lines' in R04-005 and R04-011 when 'source_rows' is present (R04-005: candidate_void, R04-011: processing_completed).
