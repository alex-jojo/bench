# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When available_outputs does not contain output:activate_joint and work_units ≥ 1 and remaining_calls ≥ 1, Adds output:activate_joint to available_outputs, decreases work_units by 1, decreases remaining_calls by 1 (evidence: W09-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains output:form_core and output:treat_core, output:assemble_unit is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1, operation_status is processing_completed (evidence: W09-008)
- When available_outputs does not contain output:form_core or output:treat_core, operation_status is candidate_void, work_order_ended becomes true, remaining_calls decreases by 1, work_units decreases by 1 (evidence: W09-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When available_outputs does not contain output:calibrate_bench and work_units > 0, available_outputs adds output:calibrate_bench, work_units decreases by 1, remaining_calls decreases by 1 (evidence: W09-009)
- When work_units == 0, operation_status is candidate_void (evidence: W09-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains output:assemble_unit, output:package_unit, and output:tune_unit, operation_status becomes publication_accepted and work_order_ended becomes true (evidence: W09-015)
- When available_outputs lacks output:assemble_unit, output:package_unit, or output:tune_unit, operation_status becomes publication_rejected and work_order_ended becomes true (evidence: W09-017)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When required_output is present in available_outputs, publication_accepted (evidence: W09-016)
- When required_output is not present in available_outputs, publication_rejected (evidence: W09-018)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core', Add 'output:form_core' to available_outputs. Decrease work_units by 1 and remaining_calls by 1. Mark operation as processing_completed. (evidence: W09-010)
- When available_outputs does not contain 'output:treat_core', Mark operation as candidate_void. End work_order. Decrease work_units by 1 and remaining_calls by 1. (evidence: W09-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains output:assemble_unit, output:form_core, and output:treat_core, output:package_unit is added to available_outputs; remaining_calls decreases by 1; work_units decreases by 1 (evidence: W09-011)

The effect is unknown when no single branch applies.

### Unresolved

- The failure in bucket W09-004 occurred despite the presence of output:assemble_unit, output:form_core, and output:treat_core, suggesting other factors (e.g., resource limits, work_order binding, or repeated processing) may be involved. These are not fully resolved by the provided data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains output:activate_joint, processing_completed, adds output:shape_joint, decrements remaining_calls by 1, decrements work_units by 1 (evidence: W09-012)
- When available_outputs does not contain output:activate_joint, candidate_void, marks work_order_ended, decrements remaining_calls by 1, decrements work_units by 1 (evidence: W09-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When work_units >= 1 && remaining_calls >= 1, available_outputs += ["output:treat_core"], work_units -= 1, remaining_calls -= 1 (evidence: W09-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains output:activate_joint, output:assemble_unit, output:calibrate_bench, output:form_core, output:shape_joint, output:treat_core, operation_status becomes processing_completed, output:tune_unit is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: W09-014)
- When available_outputs lacks at least one of output:calibrate_bench, output:form_core, output:shape_joint, output:treat_core, operation_status becomes candidate_void, work_order_ended becomes true, candidate_voided becomes true, work_units decreases by 1, remaining_calls decreases by 1 (evidence: W09-006)

The effect is unknown when no single branch applies.
