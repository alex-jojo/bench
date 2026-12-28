# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When required_output not in available_outputs and operation_status == 'candidate_void', candidate_voided: true, work_units: -1, remaining_calls: -1, available_outputs: unchanged (evidence: R01-001)
- When required_output in available_outputs and operation_status == 'processing_completed', candidate_voided: false, work_units: -1, remaining_calls: -1, available_outputs: added [required_output] (evidence: R01-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between R01-001 and R01-006: 'expand_account' voided candidate when required_output was missing (R01-001) but also voided candidate when required_output was present (R19). This suggests multiple factors influence candidate_void status beyond just required_output presence/absence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs does not contain 'period_expanded' and work_units >= 1, Add 'period_expanded' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: R01-009)
- When available_outputs contains 'period_expanded' and work_units >= 1, Void candidate due to prerequisite met, no changes to available_outputs or resources (evidence: R01-009)

The effect is unknown when no single branch applies.

### Unresolved

- Publication rejection in R18 may stem from missing prerequisites unrelated to 'expand_period' itself, not the operation's direct effect.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When before_outputs does not contain 'store_expanded', candidate_void (evidence: R01-002)
- When before_outputs contains 'store_expanded', added: ['store_expanded'] (evidence: R01-010)

The effect is unknown when no single branch applies.

### Unresolved

- The skill's claim that 'missing prerequisites void the candidate' is validated by R01-002, but R01-010 shows that 'store_expanded' presence allows successful execution. However, the counterexample in R01-002 indicates that even with sufficient resources, missing prerequisites void the candidate. The skill's stated rule ('missing prerequisites void candidate') is validated by observed outcomes, leaving no uncertainty about this condition. No alternative explanations or hidden constraints are supported by evidence. The failure is directly attributable to the missing prerequisite, not resource limits or other factors.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When operation_status == 'candidate_void', void candidate, reduce work_units by 1, remaining_calls by 1, set work_order_ended to true. available_outputs remains ['account_index', 'base_worksheet', 'period_expanded']. (evidence: R01-003)
- When operation_status == 'processing_completed', add 'account_index' to available_outputs, reduce work_units by 1, remaining_calls by 1. no candidate voiding or order termination. (evidence: R01-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs contains 'dictionary_attached', Add 'dictionary_attached' to available_outputs, consume 1 work_unit and 1 remaining_call. Proceed to next required operation if 'dictionary_attached' is in required_outputs. (evidence: R01-008)
- When available_outputs does not contain 'dictionary_attached', Void the candidate immediately. 'dictionary_attached' must be present in available_outputs for this action to succeed. No resources are consumed. (evidence: R01-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows', remove 'source_rows' from available_outputs, add 'mapped_rows', consume 1 work unit, decrease remaining_calls by 1, operation_status: processing_completed (evidence: R01-011)
- When available_outputs does not contain 'source_rows', operation_status: candidate_void, consume 1 work unit, decrease remaining_calls by 1, no changes to available_outputs (evidence: R01-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in R01-005 and R01-011: 'source_rows' absence is cited as a failure cause in R01-005, but R01-011 shows 'source_rows' is present and operation succeeds. However, R01-005's skill description notes uncertainty due to counterexamples where 'source_rows' is missing but operation status is 'processing_completed'. This suggests 'source_rows' presence is a necessary but not sufficient condition for success, with other factors (e.g., resource limits, work order binding) potentially influencing outcomes.
