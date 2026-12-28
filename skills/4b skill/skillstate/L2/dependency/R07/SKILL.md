# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs contains 'account_expanded', Add 'account_expanded' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1, and mark operation as 'processing_completed' (evidence: R07-006)
- When available_outputs does not contain 'account_expanded', Mark operation as 'candidate_void', set candidate_voided to true, decrease work_units by 1, decrease remaining_calls by 1 (evidence: R07-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When required_output == 'period_expanded' and 'period_expanded' not in available_outputs, add 'period_expanded' to available_outputs; delta(-1, 'work_units'); delta(-1, 'remaining_calls') (evidence: R07-009)

The effect is unknown when no single branch applies.

### Unresolved

- Publication success after 'period_expanded' depends on unobserved downstream dependencies (e.g., R18's 'publication_rejected' despite 'period_expanded' being added).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'account_index' and 'dictionary_attached', processing_completed, added 'source_rows' and 'store_expanded' (evidence: R07-010)
- When available_outputs do not contain 'account_index' or 'dictionary_attached', candidate_void, work_units reduced by 1, remaining_calls reduced by 1 (evidence: R07-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'expand_store' when 'account_index' and 'dictionary_attached' are present in some cases but not others. The rule must explicitly require both prerequisites for success, as evidenced by R07-002's failure and R07-010's success in cases where they are present.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs does not contain 'account_index' and 'base_worksheet' and 'dictionary_attached' are present, add 'account_index' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1, set candidate_voided to false (evidence: R07-007)
- When available_outputs contains 'account_index' and 'base_worksheet' and 'dictionary_attached' are present, set candidate_voided to true, decrement work_units by 1, decrement remaining_calls by 1 (evidence: R07-003, R07-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes when 'account_index' is present: some cases result in 'processing_completed' (R04, R05, R06, R07, R10) while others result in 'candidate_void' (R17). Observed results prioritize 'candidate_void' in R17, but this may be due to unobserved factors like resource limits or work order binding.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When dictionary_attached in available_outputs, operation_status: candidate_void; state: {candidate_voided: true, remaining_calls: -1, work_units: -1, work_order_ended: true} (evidence: R07-004)
- When dictionary_attached not in available_outputs, operation_status: processing_completed; state: {available_outputs: added: [dictionary_attached], remaining_calls: -1, work_units: -1} (evidence: R07-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When source_rows in available_outputs, Replace 'source_rows' with 'mapped_rows', consume 1 work unit, reduce remaining_calls by 1. 'source_rows' is removed from available_outputs, 'mapped_rows' is added. No irreversible failure. (evidence: R07-011)
- When source_rows not in available_outputs, Operation fails with 'candidate_void'. 'mapped_rows' not produced. 'source_rows' remains absent. Work_units decreases by 1, remaining_calls reduces by 1. 'dictionary_attached' and 'account_index' are missing from available_outputs. Prerequisite 'source_rows' is unresolved. (evidence: R07-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting prerequisites for 'map_lines': 'source_rows' is required for success, but 'dictionary_attached' and 'account_index' are critical for other operations. However, 'map_lines' only depends on 'source_rows' for its execution. The presence of 'dictionary_attached' does not directly affect 'map_lines' but may be required for other actions.
