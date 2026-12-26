# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs does not include 'account_expanded' and required_output is 'account_expanded', Adds 'account_expanded' to available_outputs, decrements work_units by 1, decrements remaining_calls by 1, marks operation as processing_completed. (evidence: R03-006)
- When available_outputs includes 'account_expanded', Marks candidate_voided as true, ends work_order, decrements work_units by 1, decrements remaining_calls by 1. (evidence: R03-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict in R03-001: expand_account was applied when 'account_expanded' was not present but resulted in candidate_void. This contradicts the general pattern observed in R03-006 where expand_account added 'account_expanded' when it was not present. The conditions under which reapplying expand_account voids the candidate remain unclear and require further data to resolve.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs contains account_expanded and period_expanded is not in available_outputs and source_rows is not in available_outputs, operation_status is processing_completed; period_expanded and source_rows are added to available_outputs; work_units decreases by 1; remaining_calls decreases by 1 (evidence: R03-009)
- When available_outputs does not contain account_expanded, operation_status is candidate_void; work_order_ended is true; work_units decreases by 1; remaining_calls decreases by 1 (evidence: R03-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'base_worksheet' and 'store_expanded' is not in available_outputs, Adds 'store_expanded' to available_outputs, decrements remaining_calls by 1, decrements work_units by 1, and achieves processing_completed status. (evidence: R03-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains 'dictionary_attached', produces 'account_index', consumes 1 work unit, and decrements remaining_calls by 1. (evidence: R03-007)
- When available_outputs does not contain 'dictionary_attached', fails with candidate_void, decrements remaining_calls by 1, and sets candidate_voided to true. (evidence: R03-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs contains 'dictionary_attached', operation_status becomes 'candidate_void', work_order_ended becomes true, work_units decreases by 1, remaining_calls decreases by 1 (evidence: R03-004)
- When available_outputs does not contain 'dictionary_attached' and base_worksheet is present, operation_status becomes 'processing_completed', 'dictionary_attached' is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: R03-008)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains if other prerequisites (e.g., unindexed accounts) could also cause voiding, but the evidence strongly ties voiding to redundant 'dictionary_attached' presence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows' and does not contain 'mapped_rows', replaces 'source_rows' with 'mapped_rows' in available_outputs, consumes 1 work unit and 1 remaining call (evidence: R03-011)
- When available_outputs contains 'source_rows' and 'account_index', may void if additional unobserved conditions are not met (evidence: R03-005)

The effect is unknown when no single branch applies.
