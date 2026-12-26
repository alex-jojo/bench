# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs does not contain account_expanded, Adds account_expanded and source_rows to available_outputs. Consumes 1 work unit and 1 remaining call. Does not end the work order unless candidate_voided is triggered by other prerequisites. (evidence: R02-006)
- When available_outputs contains account_expanded, No effect. The operation is redundant or already completed. (evidence: R02-001)
- When candidate_voided is true, The operation is voided. Work order ends. No changes to available_outputs. (evidence: R02-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs contains 'base_worksheet' and required_output is 'period_expanded', Adds 'period_expanded' to available_outputs, decreases remaining_calls by 1, and consumes 1 work unit. (evidence: R02-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'period_expanded', Adds 'store_expanded' to available_outputs, decrements remaining_calls by 1, decrements work_units by 1 (evidence: R02-010)
- When available_outputs does not contain 'period_expanded', Marks candidate_void, ends work_order, decrements remaining_calls by 1, decrements work_units by 1 (evidence: R02-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs does not include 'account_index' and work_units >= 1, adds 'account_index' to available_outputs, decrements work_units by 1, decrements remaining_calls by 1 (evidence: R02-007)
- When available_outputs includes 'account_index' or work_units < 1, no change to available_outputs, work_units, or remaining_calls (evidence: R02-003)

The effect is unknown when no single branch applies.

### Unresolved

- Whether other prerequisites (e.g., 'source_rows', 'dictionary_attached') are required for 'index_accounts' beyond the absence of 'account_index' and sufficient work_units. The training data does not explicitly confirm or deny this, as some cases with missing prerequisites (e.g., R02-003) still had 'source_rows' and 'dictionary_attached' available but failed due to repeated operation or voiding.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs does not contain 'dictionary_attached', adds 'dictionary_attached' to available_outputs, consumes 1 call and 1 work unit, and succeeds (evidence: R02-008)
- When available_outputs contains 'dictionary_attached', results in candidate_void, consumes 1 call and 1 work unit, no outputs added (evidence: R02-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains source_rows and account_index, mapped_rows is added to available_outputs, source_rows is removed from available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: R02-011)
- When available_outputs does not contain source_rows or does not contain account_index, candidate_voided is set to true, work_order_ended is set to true, work_units decreases by 1, remaining_calls decreases by 1 (evidence: R02-005)

The effect is unknown when no single branch applies.
