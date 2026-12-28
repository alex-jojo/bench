# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs contains 'base_worksheet' and 'account_expanded' is missing, Add 'account_expanded' to available_outputs, consume 1 work unit and 1 remaining call. Operation status: processing_completed. (evidence: R05-006)
- When available_outputs contains 'base_worksheet' and 'account_expanded' is missing, but 'store_expanded' is required_output, Publication may be rejected if 'store_expanded' is not materialized post-processing. Operation status: processing_completed. (evidence: R05-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes between 'expand_account' processing and subsequent publication decisions when 'store_expanded' is required_output.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs does not contain 'period_expanded', operation_status: candidate_void, work_order_ended: true, candidate_voided: true, work_units: -1, remaining_calls: -1 (evidence: R05-001)
- When available_outputs contains 'period_expanded', operation_status: processing_completed, available_outputs: added 'period_expanded', work_units: -1, remaining_calls: -1 (evidence: R05-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'store_expanded', candidate_void (evidence: R05-002)
- When available_outputs does not contain 'store_expanded', processing_completed (evidence: R05-010)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes between R05-002 (candidate_void) and R05-010 (processing_completed) when 'store_expanded' is not in available_outputs. The rule must distinguish between supplier-processed vs. unprocessed states, but evidence does not consistently link 'store_expanded' presence to supplier processing.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains 'base_worksheet' and 'source_rows', produces 'account_index', reduces remaining_calls by 1, reduces work_units by 1, adds 'account_index' to available_outputs (evidence: R05-007)
- When available_outputs does not contain 'source_rows' or 'dictionary_attached', results in 'candidate_void' status (evidence: R05-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence between R05-003 and R05-007: 'index_accounts' may void the candidate when prerequisites are missing (R05-003) but also succeeds with missing prerequisites (R05-007). The counterexample in R05-003 suggests missing prerequisites do not void the candidate, but R05-007 shows success with 'source_rows' present. The correct rule depends on the presence of 'base_worksheet' and 'source_rows', which are required for 'index_accounts' to proceed without voiding.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs does not contain 'dictionary_attached', candidate_void, work_units -= 1, remaining_calls -= 1, 'dictionary_attached' not present in available_outputs (evidence: R05-004)
- When available_outputs contains 'dictionary_attached', added 'dictionary_attached' to available_outputs, work_units -= 1, remaining_calls -= 1 (evidence: R05-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When dictionary_attached in available_outputs and account_index in available_outputs, Replace 'source_rows' with 'mapped_rows' in available_outputs; consume 1 work unit; reduce remaining_calls by 1; set 'mapped_rows' as added output, 'source_rows' as removed output. (evidence: R05-011)
- When dictionary_attached not in available_outputs or account_index not in available_outputs, Void the candidate; set work_order_ended=True, candidate_voided=True; reduce work_units by 1; 'store_totals' remains unmet. (evidence: R05-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in R05-005 and R05-011: R05-005 claims 'dictionary_attached' absence voids 'map_lines', but R05-011 shows 'dictionary_attached' was present post-action (R15) yet voided. The rule resolves this by requiring prerequisite presence before the call, not post-call status.
