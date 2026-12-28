# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When dictionary_attached in before_outputs and account_expanded not in before_outputs, add account_expanded and source_rows to available_outputs; decrement work_units by 1, remaining_calls by 1; set operation_status to processing_completed (evidence: R09-006)
- When dictionary_attached not in before_outputs or account_expanded in before_outputs, set operation_status to candidate_void; decrement work_units by 1, remaining_calls by 1; set candidate_voided to true (evidence: R09-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting prerequisites between 'dictionary_attached' and 'account_expanded' in some cases, but evidence resolves this by requiring 'dictionary_attached' for success.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When required_output: period_expanded is missing and available_outputs contains base_worksheet and account_index, add period_expanded to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: R09-009)
- When required_output: period_expanded is missing and available_outputs do not contain base_worksheet or account_index, result in candidate_void, set work_order_ended to true, set candidate_voided to true (evidence: R09-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs does not contain 'store_expanded' and work_units >= 1, Add 'store_expanded' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1; set operation_status to 'processing_completed' (evidence: R09-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains 'account_index', operation_status: candidate_void (evidence: R09-003)
- When available_outputs does not contain 'account_index', operation_status: processing_completed; added: ['account_index'] (evidence: R09-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in R09-003 suggests voiding when 'account_index' is pre-present, but R09-007 shows processing completes when 'account_index' is absent. The rule resolves this by checking 'account_index' presence in available_outputs.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When dictionary_attached in before_outputs, added: dictionary_attached; status: processing_completed; work_units: -1; remaining_calls: -1 (evidence: R09-008)
- When dictionary_attached not in before_outputs, status: candidate_void; work_units: -1; remaining_calls: -1 (evidence: R09-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows', Add 'mapped_rows' to available_outputs, remove 'source_rows'; consume 1 work_unit and 1 remaining_call. If 'source_rows' is missing, void candidate and consume resources. (evidence: R09-011)
- When available_outputs does not contain 'source_rows', Void candidate as 'candidate_void'; consume 1 work_unit and 1 remaining_call. 'source_rows' and 'mapped_rows' missing confirms prerequisites failed. (evidence: R09-005)

The effect is unknown when no single branch applies.
