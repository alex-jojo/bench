# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When required_output == 'account_expanded' and available_outputs contains 'account_index' and 'base_worksheet' and 'period_expanded' and 'store_expanded' and 'dictionary_attached', available_outputs adds 'account_expanded' and 'source_rows'; work_units decreases by 1; remaining_calls decreases by 1; candidate_voided is false; work_order_ended is false (evidence: R01-006)
- When required_output == 'account_expanded' and available_outputs contains 'base_worksheet' and 'period_expanded' and 'store_expanded' and 'dictionary_attached', available_outputs adds 'account_expanded' and 'source_rows'; work_units decreases by 1; remaining_calls decreases by 1; candidate_voided is false; work_order_ended is false (evidence: R01-006)
- When required_output == 'account_expanded' and available_outputs contains 'account_index' and 'base_worksheet' and 'period_expanded' and 'store_expanded', available_outputs adds 'account_expanded' and 'source_rows'; work_units decreases by 1; remaining_calls decreases by 1; candidate_voided is false; work_order_ended is false (evidence: R01-006)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for 'expand_account' success are not fully resolved due to varying before_outputs across training cases. The rule assumes the presence of 'account_index', 'base_worksheet', 'period_expanded', 'store_expanded', and 'dictionary_attached' as necessary conditions, but this may not cover all scenarios.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When required_output == 'period_expanded' and 'base_worksheet' in available_outputs and remaining_calls > 0 and work_units > 0, add 'period_expanded' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, set operation_status to 'processing_completed' (evidence: R01-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'base_worksheet' and 'store_expanded' is not in available_outputs, add 'store_expanded' to available_outputs, consume 1 call and 1 work unit (evidence: R01-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains 'source_rows' and 'account_index' not in available_outputs, add 'account_index' to available_outputs, consume 1 work unit, decrement remaining_calls by 1 (evidence: R01-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in R01-003 suggests 'index_accounts' may void the candidate when 'source_rows' exists, but R01-007 shows processing_completed with 'account_index' added. The true condition requires 'source_rows' presence for successful completion, but voiding scenarios remain unresolved due to limited observations.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When required_output == 'dictionary_attached' and 'dictionary_attached' not in available_outputs, apply load_dictionary (evidence: R01-008, R01-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows' and required_output is 'mapped_rows', produce 'mapped_rows', remove 'source_rows', decrement remaining_calls by 1, reduce work_units by 1, status: processing_completed (evidence: R01-011)
- When available_outputs does not contain 'source_rows' or required_output is not 'mapped_rows', status: candidate_void, decrement remaining_calls by 1, reduce work_units by 1, no output changes (evidence: R01-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence: 'source_rows' present in available_outputs but 'map_lines' failed in R01-005 (S2) and succeeded in R01-011. Cannot determine if 'source_rows' alone guarantees success.
