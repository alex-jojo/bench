# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When account_expanded not in available_outputs, candidate_void (evidence: R02-001)
- When account_expanded in available_outputs, processing_completed (evidence: R02-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in R02-006 where 'expand_account' was applied but 'publication_rejected' occurred for O19 and O20, possibly due to missing prerequisites not captured in this rule.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When required_output == 'period_expanded' and 'base_worksheet' in available_outputs, add 'period_expanded' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; set operation_status to 'processing_completed' (evidence: R02-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'base_worksheet' and 'dictionary_attached' and 'store_expanded' is not present, processing_completed, added 'store_expanded' to available_outputs, reduced remaining_calls by 1, reduced work_units by 1 (evidence: R02-010)
- When available_outputs contains 'base_worksheet' and 'dictionary_attached' but 'store_expanded' is already present, candidate_void, work_order_ended set to true, work_units reduced by 1, remaining_calls reduced by 1 (evidence: R02-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'expand_store' when 'base_worksheet' and 'dictionary_attached' are present but 'store_expanded' is absent. The rule must distinguish between cases where the operation succeeds (R02-010) and fails (R02-002).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs does not contain 'account_index', operation_status: candidate_void, work_units: -1, remaining_calls: -1 (evidence: R02-003)
- When available_outputs contains 'account_index', operation_status: processing_completed, available_outputs: added 'account_index', work_units: -1, remaining_calls: -1 (evidence: R02-007)

The effect is unknown when no single branch applies.

### Unresolved

- If 'account_index' is added post-action, the void status depends on pre-action availability, not post-action additions.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs contains 'dictionary_attached', candidate_void, work_units -1, remaining_calls -1, added 'period_expanded' (evidence: R02-004)
- When available_outputs does not contain 'dictionary_attached', processing_completed, added 'dictionary_attached', work_units -1, remaining_calls -1 (evidence: R02-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When required_output == 'mapped_rows' and 'source_rows' in available_outputs, add 'mapped_rows' to available_outputs, remove 'source_rows' from available_outputs, operation_status: processing_completed (evidence: R02-011)
- When required_output != 'mapped_rows' or 'source_rows' not in available_outputs or 'account_index' not in available_outputs, operation_status: candidate_void (evidence: R02-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in R02-005 suggests 'source_rows' remained post-action despite voiding, but this is tied to unmet 'store_totals' requirements which are not explicitly checked in the rule.
- The required_output mismatch in R20 (source_rows vs. mapped_rows) is not fully resolved by the rule, as the required_output is a pre-call fact but its validation against the action's output is not explicitly modeled.
