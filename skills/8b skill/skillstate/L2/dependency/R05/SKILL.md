# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When required_output == 'account_expanded' and 'account_expanded' not in available_outputs, add 'account_expanded' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; set operation_status to 'processing_completed' (evidence: R05-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs does not include 'period_expanded' and available_outputs includes 'base_worksheet', 'account_index', and 'dictionary_attached', call expand_period with work_order_id from opening.initial.work_order_id, which adds 'period_expanded' to available_outputs, consumes 1 call and 1 work_unit, and sets operation_status to processing_completed (evidence: R05-009)

The effect is unknown when no single branch applies.

### Unresolved

- The failure in bucket R05-001 may be due to unaccounted prerequisites or resource limits, as the same pre-call inventory succeeded in other cases. The exact conditions distinguishing success and failure remain uncertain.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When required_output == 'store_expanded' and 'store_expanded' not in available_outputs and 'source_rows' not in available_outputs and 'account_expanded' in available_outputs and 'base_worksheet' in available_outputs, add 'source_rows' and 'store_expanded' to available_outputs, consume 1 work unit and 1 remaining call, operation status: processing_completed (evidence: R05-010)

The effect is unknown when no single branch applies.

### Unresolved

- The action 'expand_store' resulted in 'candidate_void' in some cases (R05-002) despite meeting the same pre-conditions as successful cases (R05-010). This discrepancy may indicate an unobserved prerequisite or conflicting state change not captured in the available_outputs tracking.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs does not contain 'account_index' and required_output is 'account_index', add 'account_index' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: R05-007)
- When available_outputs contains 'account_index' and required_output is 'account_index', mark candidate_void, reduce remaining_calls by 1, reduce work_units by 1, leave available_outputs unchanged (evidence: R05-003)

The effect is unknown when no single branch applies.

### Unresolved

- Whether other prerequisites (e.g., 'dictionary_attached') affect success when 'account_index' is absent

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs does not contain 'dictionary_attached', produce 'dictionary_attached', consume 1 work unit and 1 remaining call, add 'dictionary_attached' to available_outputs, remove 'dictionary_attached' from missing_outputs (evidence: R05-008)
- When available_outputs contains 'dictionary_attached', operation fails with 'candidate_void' status, no changes to resources or outputs (evidence: R05-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows', 'account_index', and 'dictionary_attached', processing_completed: add 'mapped_rows', remove 'source_rows', decrement remaining_calls by 1, decrement work_units by 1 (evidence: R05-011)
- When available_outputs lacks 'source_rows', 'account_index', or 'dictionary_attached', candidate_void: set candidate_voided to true, decrement remaining_calls by 1, decrement work_units by 1 (evidence: R05-005)

The effect is unknown when no single branch applies.
