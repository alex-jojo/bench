# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When required_output == 'output:activate_joint' and work_units >= 1 and remaining_calls >= 1, available_outputs adds 'output:activate_joint', work_units -= 1, remaining_calls -= 1, operation_status = 'processing_completed', irreversible_failure = false (evidence: W01-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains 'output:form_core' or 'output:shape_joint', consume 3 work_units and 3 remaining_calls, add 'output:assemble_unit' to available_outputs (evidence: W01-001, W01-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When work_units >= 1 and remaining_calls >= 1, add 'output:calibrate_bench' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: W01-008)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains in 2 cases where predictions were null, possibly due to unobserved inventory changes or missing prerequisites not captured in examples.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains all required outputs and remaining_calls > 0, publication_accepted with work_order_ended = true and remaining_calls -= 1 (evidence: W01-014)
- When available_outputs contains all required outputs but remaining_calls > 0, publication_rejected due to unresolved external factors (evidence: W01-016)

The effect is unknown when no single branch applies.

### Unresolved

- The exact conditions causing publication_rejected in W01-016 cannot be determined from available evidence. The same available_outputs led to publication_accepted in W01-014, indicating an unknown external factor affecting the outcome.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When required_output == 'product-luma' and available_outputs contains_all ['output:activate_joint', 'output:assemble_unit', 'output:form_core', 'output:shape_joint', 'output:treat_core'], operation_status == 'publication_accepted' (evidence: W01-015)
- When required_output == 'product-nova' and available_outputs contains_all ['output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core', 'output:tune_unit'], operation_status == 'publication_accepted' (evidence: W01-015)
- When required_output == 'product-luma' and available_outputs missing ['output:assemble_unit'], operation_status == 'publication_rejected' (evidence: W01-017)
- When required_output == 'product-nova' and available_outputs missing ['output:tune_unit'], operation_status == 'publication_rejected' (evidence: W01-017)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core' and required_output == 'output:form_core', add 'output:form_core' to available_outputs, subtract 1 from work_units (evidence: W01-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'output:assemble_unit' and 'output:calibrate_bench' and 'output:form_core' and 'output:treat_core' and 'output:activate_joint' and 'output:shape_joint' and 'output:tune_unit', execute package_unit, adding 'output:package_unit' to available_outputs, consuming 1 work_unit and 1 remaining_call (evidence: W01-010)
- When available_outputs contains 'output:form_core' and 'output:treat_core' but lacks 'output:assemble_unit' or 'output:calibrate_bench', package_unit fails with candidate_void status, consuming 1 work_unit and 1 remaining_call (evidence: W01-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint' and work_units >= 1 and remaining_calls >= 1, produce 'output:shape_joint', consume 1 work_unit, decrement remaining_calls by 1 (evidence: W01-011)

The effect is unknown when no single branch applies.

### Unresolved

- The necessity of 'output:activate_joint' as a prerequisite is supported by 14 successful executions and 3 failures, but no direct counterexamples refute alternative prerequisites. Resource limits (work_units/remaining_calls) may influence success but are not explicitly quantified in the rule.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When available_outputs does not contain 'output:treat_core' and required_output is 'output:treat_core' and work_units >= 1 and remaining_calls >= 1, Add 'output:treat_core' to available_outputs, consume 1 work unit and 1 call (evidence: W01-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains all of ['output:activate_joint', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core'] and work_units >= 5, produce output:tune_unit, consume 5 work units, mark as processing_completed (evidence: W01-013)
- When available_outputs contains any of ['output:assemble_unit', 'output:package_unit'] or work_units < 1, mark as candidate_void, consume 1 work unit, leave work_order_ended as false (evidence: W01-005)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty in work unit consumption patterns: Some cases show 5-unit consumption (valid baseline) while others show 3-unit reduction (conflict).
- Ambiguity in prerequisites: Failed cases had required outputs but failed, suggesting missing steps like 'assemble_unit' or 'package_unit' not in starting_stock.
