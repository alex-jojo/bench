# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs does not contain 'account_expanded' and required_output is not 'account_expanded', add 'account_expanded' to available_outputs, reduce work_units by 1, reduce remaining_calls by 1 (evidence: R06-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs does not contain 'period_expanded' and required_output is 'period_expanded', add 'period_expanded' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: R06-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between R06-001 (candidate_void) and R06-009 (processing_completed) when 'period_expanded' is not present. The failure case (R06-001) shows 'expand_period' may void the candidate if already processed, but success cases (R06-009) confirm it adds 'period_expanded' when absent. The rule prioritizes observed success outcomes but notes potential exceptions if the action is repeated.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When available_outputs contains 'period_expanded', add 'source_rows' and 'store_expanded' to available_outputs (evidence: R06-010)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for 'expand_store' success may include additional dependencies beyond 'period_expanded', but the training data confirms 'period_expanded' as a critical condition. Other potential prerequisites (e.g., 'account_expanded') are not consistently absent in successful cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains 'dictionary_attached' and required_output is 'account_index', processing_completed with 'account_index' added to available_outputs, work_units reduced by 1, remaining_calls reduced by 1 (evidence: R06-007)
- When available_outputs does not contain 'dictionary_attached' and required_output is 'account_index', candidate_void with work_order_ended set to true, work_units and remaining_calls reduced by 1 (evidence: R06-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs does not contain 'dictionary_attached', processing_completed, add 'dictionary_attached' to available_outputs, decrement remaining_calls and work_units by 1 (evidence: R06-008)
- When available_outputs contains 'dictionary_attached', candidate_void, set work_order_ended and candidate_voided to true, decrement remaining_calls and work_units by 1, leave available_outputs unchanged (evidence: R06-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains 'source_rows' and required_output == 'mapped_rows', processing_completed with added 'mapped_rows' and removed 'source_rows'; remaining_calls -= 1; work_units -= 1 (evidence: R06-011)
- When available_outputs does not contain 'source_rows' and required_output == 'mapped_rows', candidate_void with work_order_ended = true; remaining_calls -= 1; work_units -= 1 (evidence: R06-005)

The effect is unknown when no single branch applies.
