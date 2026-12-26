# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs does not include 'account_expanded', Adds 'account_expanded' to available_outputs, decrements remaining_calls by 1, and decrements work_units by 1 (evidence: R05-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs does not include 'period_expanded' and work_units >= 1, Adds 'period_expanded' to available_outputs, decrements work_units and remaining_calls by 1 (evidence: R05-009)
- When available_outputs includes 'period_expanded' or candidate_voided is true or work_units < 1, Fails (candidate_voided becomes true), decrements remaining_calls by 1 if work_units >= 1 (evidence: R05-001)

The effect is unknown when no single branch applies.

### Unresolved

- The failure in R05-001 occurs despite meeting the success conditions (available_outputs lacks 'period_expanded' and work_units=5), suggesting potential tool ordering or hidden prerequisites not consistently observed across cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains account_expanded, base_worksheet, and period_expanded, source_rows and store_expanded are added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: R05-010)
- When available_outputs lacks account_expanded, base_worksheet, or period_expanded, candidate_voided becomes true, work_order_ended becomes true, work_units decreases by 1, remaining_calls decreases by 1 (evidence: R05-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains 'base_worksheet', Adds 'account_index' to available_outputs, decrements remaining_calls by 1, decrements work_units by 1 (evidence: R05-007)
- When available_outputs does not contain 'base_worksheet', Marks candidate_voided as true, decrements remaining_calls by 1, decrements work_units by 1 (evidence: R05-003)

The effect is unknown when no single branch applies.

### Unresolved

- The success of 'index_accounts' depends on more than just 'base_worksheet' availability. In R05-003, 'base_worksheet' was present but the operation failed with candidate_void. In R05-007, 'base_worksheet' was present and succeeded in multiple contexts (including when 'account_expanded' was missing in S4). No definitive prerequisite beyond 'base_worksheet' is confirmed. The role of required_output and other available_outputs like 'source_rows' or 'account_expanded' remains unresolved.
- The resource cost (work_units) and status changes (candidate_voided) are inconsistently reported. In R05-003, work_units decreased by 1 despite failure, while in R05-007, work_units also decreased by 1 on success. This suggests work unit consumption is tied to the action attempt, not its success or failure.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs contains 'account_index' and 'dictionary_attached' is missing, dictionary_attached is added to available_outputs, work_units and remaining_calls are decremented by 1, and operation_status is 'processing_completed' (evidence: R05-008)
- When available_outputs does not contain 'account_index', operation_status is 'candidate_void', work_order_ended is set to true, work_units and remaining_calls are decremented by 1 (evidence: R05-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When required_output == 'store_totals' && (available_outputs does not include 'source_rows' || available_outputs does not include 'account_index'), candidate_voided is set to true, work_units and remaining_calls are decremented by 1, and work_order_ended is triggered. No outputs are added; existing outputs like account_expanded and period_expanded persist but do not satisfy the required store_totals deliverable. (evidence: R05-005)
- When required_output == 'mapped_rows' && available_outputs includes 'source_rows', source_rows is removed from available_outputs, mapped_rows is added, remaining_calls and work_units are decremented by 1. The operation completes without voiding the candidate. (evidence: R05-011)

The effect is unknown when no single branch applies.
