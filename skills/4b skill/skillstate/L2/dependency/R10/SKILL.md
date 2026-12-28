# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs contains 'period_expanded', Add 'account_expanded' and 'source_rows' to available_outputs; decrease work_units by 1, remaining_calls by 1; mark processing as completed. No candidate_voided. (evidence: R10-006)
- When available_outputs does not contain 'period_expanded', Set 'candidate_voided' to true; decrease work_units by 1, remaining_calls by 1; mark work_order_ended as true. No new outputs added. (evidence: R10-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When operation_status == 'candidate_void' and required_output == 'period_expanded' and available_outputs does not contain 'period_expanded', state changes: candidate_voided = true, work_order_ended = true, work_units = work_units - 1, remaining_calls = remaining_calls - 1; available_outputs removes 'period_expanded' (evidence: R10-002)
- When operation_status == 'processing_completed' and required_output == 'period_expanded' and available_outputs does not contain 'period_expanded', state changes: available_outputs adds 'period_expanded', work_units = work_units - 1, remaining_calls = remaining_calls - 1; candidate_voided = false, work_order_ended = false (evidence: R10-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'base_worksheet', add 'store_expanded' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: R10-010)

The effect is unknown when no single branch applies.

### Unresolved

- Publication failure in R18 (R10-010) despite successful processing, indicating a missing prerequisite not captured in the rule.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs does not contain 'account_index' and starting_stock does not include 'account_index', candidate_voided becomes true, work_units decreases by 1, remaining_calls decreases by 1, 'account_index' is missing from available_outputs (evidence: R10-003)
- When available_outputs contains 'account_index' or starting_stock includes 'account_index', account_index is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1, 'account_index' is present in available_outputs (evidence: R10-007)

The effect is unknown when no single branch applies.

### Unresolved

- The exact impact of index_accounts on work_units is ambiguous due to conflicting evidence (1-unit reduction vs. 2-unit reduction in one case).
- Whether 'account_index' is a prerequisite for other tools remains uncertain due to conflicting outcomes in different orders.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs contains 'base_worksheet' and 'dictionary_attached' is missing, Add 'dictionary_attached' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, and mark operation_status as 'processing_completed' (evidence: R10-008)
- When available_outputs contains 'base_worksheet' and 'dictionary_attached' is present, Mark operation_status as 'candidate_void' (evidence: R10-004)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'dictionary_attached' being present or missing determines voiding in R10-004, but R10-008 shows processing can succeed with 'source_rows' missing.
- Conflicting evidence between R10-004 (candidate_void) and R10-008 (processing_completed) for the same action.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When required_output == 'mapped_rows' and account_index in available_outputs and dictionary_attached in available_outputs, added: ['mapped_rows'], removed: ['source_rows'], operation_status: 'processing_completed' (evidence: R10-011)
- When required_output != 'mapped_rows' or account_index not in available_outputs or dictionary_attached not in available_outputs, operation_status: 'candidate_void', candidate_voided: true, work_order_ended: true (evidence: R10-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in O7 (ledger-r10-training-20) where required_output was 'source_rows' but 'mapped_rows' was produced, leading to publication_rejected despite prerequisites being present.
