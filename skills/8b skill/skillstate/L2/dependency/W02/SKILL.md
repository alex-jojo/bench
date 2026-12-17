# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When required_output == 'output:activate_joint' and available_outputs == [] and work_units >= 1 and remaining_calls >= 1, available_outputs becomes ['output:activate_joint'], remaining_calls decreases by 1, work_units decreases by 1, operation_status is processing_completed (evidence: W02-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains 'output:form_core' and 'output:treat_core' and 'output:shape_joint', add 'output:assemble_unit' to available_outputs, reduce work_units by 1, reduce remaining_calls by 1 (evidence: W02-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When required_output == 'output:calibrate_bench' and action == 'calibrate_bench', add 'output:calibrate_bench' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: W02-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'output:form_core' and 'output:treat_core' and 'output:calibrate_bench' and 'output:activate_joint' and required_output is 'delivered' and work_units >= 1 and remaining_calls >= 1 and operation_receipts includes 'publication_accepted', deliver action is executed, remaining_calls decreases by 1, work_order_ended becomes true, available_outputs is cleared, and operation_status is publication_accepted (evidence: W02-014)
- When available_outputs contains 'output:form_core' and 'output:treat_core' and 'output:calibrate_bench' and 'output:activate_joint' and required_output is 'delivered' and work_units >= 1 and remaining_calls >= 1 and operation_receipts includes 'publication_rejected', deliver action is executed, remaining_calls decreases by 1, work_order_ended becomes true, available_outputs is cleared, and operation_status is publication_rejected (evidence: W02-016)

The effect is unknown when no single branch applies.

### Unresolved

- The deliver action produces conflicting outcomes (publication_accepted and publication_rejected) under identical pre-action conditions (all required outputs present). The discrepancy may stem from unobserved factors such as processing sequence validity, hidden prerequisites, or tool-specific constraints not captured in the provided training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When required_output == 'product-luma' and 'output:assemble_unit' in available_outputs and 'output:treat_core' in available_outputs, publication_accepted with finish_work_order, work_order_ended = true, remaining_calls = remaining_calls - 1 (evidence: W02-015)
- When required_output == 'product-nova' and 'output:tune_unit' in available_outputs and 'output:treat_core' in available_outputs, publication_accepted with finish_work_order, work_order_ended = true, remaining_calls = remaining_calls - 1 (evidence: W02-015)
- When required_output == 'product-luma' and 'output:assemble_unit' not in available_outputs, publication_rejected with finish_work_order, work_order_ended = true, remaining_calls = remaining_calls - 1 (evidence: W02-017)
- When required_output == 'product-nova' and 'output:treat_core' not in available_outputs, publication_rejected with finish_work_order, work_order_ended = true, remaining_calls = remaining_calls - 1 (evidence: W02-017)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core', add 'output:form_core' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: W02-009)
- When available_outputs does not contain 'output:treat_core', result in 'candidate_void' status, decrease work_units by 1, decrease remaining_calls by 1 (evidence: W02-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'output:tune_unit', add 'output:package_unit' to available_outputs; consume 1 work_unit and 1 remaining_call; work_order remains active; operation_status is processing_completed (evidence: W02-010)
- When available_outputs does not contain 'output:tune_unit', operation_status is candidate_void; consume 1 work_unit and 1 remaining_call; work_order_ended is true; candidate_voided is true; available_outputs unchanged (evidence: W02-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint' and required_output is 'output:shape_joint', add 'output:shape_joint' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: W02-011)
- When available_outputs does not contain 'output:activate_joint' and required_output is 'output:shape_joint', operation_status: candidate_void (terminal_cause: missing_processing_prerequisite), decrease work_units by 3, decrease remaining_calls by 1 (evidence: W02-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When available_outputs does not contain 'output:treat_core' and required_output is 'output:treat_core' and work_units >= 1 and remaining_calls >= 1, add 'output:treat_core' to available_outputs, subtract 1 from work_units, subtract 1 from remaining_calls (evidence: W02-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:form_core' and 'output:treat_core' and 'output:activate_joint' and work_order_ended is false, add 'output:tune_unit' to available_outputs, consume 1 work unit and 1 remaining call (evidence: W02-013)

The effect is unknown when no single branch applies.

### Unresolved

- The candidate_void outcome in W02-005 suggests potential dependency conflicts not observed in other cases. However, the majority of 5 successful executions with identical pre-conditions (form_core, treat_core, activate_joint present) validate the rule's conditions.
