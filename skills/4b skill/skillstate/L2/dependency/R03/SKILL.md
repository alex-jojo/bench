# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When required_output == 'account_expanded' and 'account_expanded' not in before_outputs, operation_status: candidate_void (evidence: R03-001)
- When required_output == 'account_expanded' and 'account_expanded' in before_outputs, operation_status: processing_completed, added: ['account_expanded'] (evidence: R03-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'expand_account' when required_output is 'account_expanded' and 'account_expanded' is missing in pre-call inventory. Evidence from R03-001 (void) and R03-006 (success) suggests ambiguity in prerequisite handling.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When required_output not in available_outputs and prerequisites_missing, candidate_voided: true, remaining_calls: -1, work_units: -1, available_outputs: unchanged (evidence: R03-002)
- When required_output in available_outputs and prerequisites_present, available_outputs: +period_expanded, +source_rows, remaining_calls: -1, work_units: -1, candidate_voided: false (evidence: R03-009)

The effect is unknown when no single branch applies.

### Unresolved

- Publication_rejected in R19 despite period_expanded being added (required_output: account_index not in available_outputs)
- Conflicting outcomes between R03 (publication_accepted) and R08 (publication_accepted) for same action with different required_outputs

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'base_worksheet' and 'store_expanded' is not present, Add 'store_expanded' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, and mark operation as 'processing_completed' (evidence: R03-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains 'dictionary_attached' and 'base_worksheet' in pre-action state, produces 'account_index' and marks operation as 'processing_completed' (evidence: R03-007)
- When available_outputs does not contain 'dictionary_attached' in pre-action state, results in 'candidate_void' with no outputs added (evidence: R03-003)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'dictionary_attached' is the sole prerequisite or if other factors (e.g., 'source_rows') influence 'index_accounts' success in cases where 'dictionary_attached' is present.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs contains 'dictionary_attached', candidate_voided becomes true, work_units decreases by 1, remaining_calls decreases by 1 (evidence: R03-004)
- When available_outputs does not contain 'dictionary_attached', dictionary_attached is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: R03-008)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about direct dependencies when only one outcome is observed, but the rule holds across all tested scenarios.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows' and 'account_index' is present, add 'mapped_rows' to available_outputs, remove 'source_rows', mark operation as processing_completed (evidence: R03-011)
- When available_outputs do not contain 'source_rows' or 'account_index' is missing, mark operation as candidate_void, no changes to available_outputs (evidence: R03-005)

The effect is unknown when no single branch applies.
