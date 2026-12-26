# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_account"}

- When available_outputs contains base_worksheet, period_expanded, and store_expanded, Adds account_expanded and source_rows to available_outputs, consumes 1 work unit and 1 remaining call (evidence: R10-006)
- When available_outputs contains base_worksheet, dictionary_attached, and store_expanded, Fails (candidate_void), consumes 1 work unit and 1 remaining call (evidence: R10-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_period"}

- When available_outputs does not contain period_expanded and required_output == period_expanded, adds period_expanded to available_outputs, consumes 1 remaining_call and 1 work_unit, and completes processing. Publication is accepted if required_output == period_expanded and period_expanded is present in available_outputs after the action. (evidence: R10-009)
- When available_outputs does not contain period_expanded and required_output != period_expanded, adds period_expanded to available_outputs, consumes 1 remaining_call and 1 work_unit, and completes processing. Publication outcome depends on whether required_output is present in available_outputs after the action, which is unresolved. (evidence: R10-009)

The effect is unknown when no single branch applies.

### Unresolved

- When required_output != period_expanded, the publication outcome after adding period_expanded via expand_period depends on other factors not captured in the training data, such as the presence of the required_output in available_outputs. This requires further analysis of how other operations contribute to the required_output.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"expand_store"}

- When required_output == 'store_expanded' && available_outputs contains 'base_worksheet', available_outputs adds 'store_expanded', remaining_calls decreases by 1, work_units decreases by 1 (evidence: R10-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"index_accounts"}

- When available_outputs contains 'dictionary_attached', add 'account_index' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: R10-007)
- When available_outputs does not contain 'dictionary_attached', mark candidate_voided as true, decrement work_units by 1, decrement remaining_calls by 1 (evidence: R10-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"load_dictionary"}

- When available_outputs contains 'dictionary_attached', operation_status is 'candidate_void', work_order_ended becomes true, remaining_calls decreases by 1, work_units decreases by 1, and no outputs are added or removed (evidence: R10-004)
- When available_outputs does not contain 'dictionary_attached', operation_status is 'processing_completed', 'dictionary_attached' is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1 (evidence: R10-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"map_lines"}

- When available_outputs contains both 'source_rows' and 'account_index' and required_output is 'mapped_rows', replaces 'source_rows' with 'mapped_rows' in available_outputs, consumes 1 work unit and 1 remaining call (evidence: R10-011)
- When available_outputs contains both 'source_rows' and 'account_index' and required_output is 'source_rows', removes 'source_rows' from available_outputs, leading to publication rejection (evidence: R10-011)

The effect is unknown when no single branch applies.
