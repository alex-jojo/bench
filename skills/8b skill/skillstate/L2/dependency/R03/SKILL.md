# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs contains 'base_worksheet' and does not contain 'account_expanded', add 'account_expanded' to available_outputs, reduce work_units by 1, reduce remaining_calls by 1 (evidence: R03-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs contains 'account_expanded' and 'store_expanded', add 'period_expanded' and 'source_rows' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1 (evidence: R03-009)

The effect is unknown when no single branch applies.

### Unresolved

- The failure in bucket R03-002 may indicate additional prerequisites not observed in other cases, but no evidence confirms alternative conditions. The rule assumes 'account_expanded' and 'store_expanded' are sufficient based on consistent success in R03-009.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs does not contain 'store_expanded' and work_units >= 1 and remaining_calls >= 1, add 'store_expanded' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, and mark operation as processing_completed (evidence: R03-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains 'dictionary_attached' and 'base_worksheet', produces 'account_index', consumes 1 work unit, reduces remaining_calls by 1, and adds 'account_index' to available_outputs (evidence: R03-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs does not contain 'dictionary_attached' and no other conflicting inventory changes, processing_completed with 'dictionary_attached' added to available_outputs, remaining_calls reduced by 1, work_units reduced by 1 (evidence: R03-008)
- When available_outputs contains 'dictionary_attached' or other prerequisites unmet, candidate_void with work_order_ended=true, remaining_calls reduced by 1, work_units reduced by 1 (evidence: R03-004)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about other unobserved dependencies affecting load_dictionary outcomes. The revised rule requires 'dictionary_attached' to be absent before the action and no conflicting inventory changes to ensure processing_completed. Exact status names are 'processing_completed' and 'candidate_void'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'account_index' and 'dictionary_attached', produce 'mapped_rows', remove 'source_rows', consume 1 call and 1 work unit, status: processing_completed (evidence: R03-011)
- When available_outputs does not contain 'account_index' or 'dictionary_attached', void candidate, remove 'mapped_rows' and 'source_rows', consume 1 call and 1 work unit, status: candidate_void (evidence: R03-005)

The effect is unknown when no single branch applies.
