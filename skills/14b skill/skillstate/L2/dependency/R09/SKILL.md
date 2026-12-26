# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs contains 'period_expanded', adds 'account_expanded' and 'source_rows' to available_outputs, decrements remaining_calls by 1, decrements work_units by 1, operation_status is 'processing_completed' (evidence: R09-006)
- When available_outputs does not contain 'period_expanded', marks work_order as ended, sets candidate_voided to true, decrements remaining_calls by 1, decrements work_units by 1, operation_status is 'candidate_void' (evidence: R09-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs contains store_expanded and account_index and base_worksheet, add period_expanded to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: R09-009)
- When available_outputs lacks store_expanded, void candidate, end work_order, decrement remaining_calls by 1, decrement work_units by 1 (evidence: R09-002)

The effect is unknown when no single branch applies.

### Unresolved

- Whether other prerequisites beyond store_expanded influence expand_period success
- Whether account_index or base_worksheet presence affects expand_period outcome

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs does not contain store_expanded and starting_stock contains base_worksheet, add store_expanded to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: R09-010)

The effect is unknown when no single branch applies.

### Unresolved

- publication acceptance depends on subsequent steps like expand_account or map_lines even if expand_store completes successfully

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains base_worksheet, Adds account_index to available_outputs, consumes 1 work unit and 1 remaining call, status: processing_completed (evidence: R09-007)
- When available_outputs does not contain source_rows, Status: candidate_void, consumes 1 remaining call and 1 work unit, but uncertainty remains due to conflicting evidence (evidence: R09-003)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for index_accounts are uncertain. While it succeeded in most cases with base_worksheet present, failure in S1 (missing source_rows) contradicts strict necessity claims for source_rows. Some examples show success without dictionary_attached or mapped_rows, but others suggest missing dictionary_attached caused failure, creating ambiguity.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs contains 'account_index', adds 'dictionary_attached' to available_outputs, consumes 1 work unit and 1 remaining call (evidence: R09-008)
- When available_outputs does not contain 'account_index', marks operation as candidate_void, ends work order, reduces work_units by 1 and remaining_calls by 1 (evidence: R09-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows' and work_units > 0, remove 'source_rows' from available_outputs, add 'mapped_rows' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: R09-005, R09-011)
- When available_outputs does not contain 'source_rows' or work_units == 0, operation voided, work_order_ended becomes true, candidate_voided becomes true (evidence: R09-005)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about whether other unobserved factors (e.g., resource limits) could also void 'map_lines', but the evidence strongly supports 'source_rows' as the sole required input.
