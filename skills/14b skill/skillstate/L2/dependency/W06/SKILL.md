# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When required_output == 'output:activate_joint' && available_outputs does not contain 'output:activate_joint' && work_units >= 1 && remaining_calls >= 1, available_outputs adds 'output:activate_joint'; work_units decreases by 1; remaining_calls decreases by 1 (evidence: W06-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains 'output:activate_joint', 'output:form_core', 'output:shape_joint', and 'output:treat_core', assemble_unit produces 'output:assemble_unit', consumes 1 work unit and 1 remaining call, and adds 'output:assemble_unit' to available_outputs (evidence: W06-008)
- When available_outputs lacks 'output:form_core' or 'output:calibrate_bench', assemble_unit fails with 'candidate_void' status, consumes 1 work unit and 1 remaining call, and ends the work order (evidence: W06-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When available_outputs contains 'output:shape_joint', output:calibrate_bench is added to available_outputs; work_units decreases by 1; remaining_calls decreases by 1; work_order_ended remains false. (evidence: W06-009)
- When available_outputs does not contain 'output:shape_joint', operation_status is 'candidate_void'; work_units decreases by 1; remaining_calls decreases by 1; work_order_ended is set to true; workpiece is scrapped. (evidence: W06-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'output:package_unit', operation_status becomes 'publication_accepted', work_order_ended is set to true, remaining_calls decreases by 1 (evidence: W06-015)
- When available_outputs does not contain 'output:package_unit', operation_status becomes 'publication_rejected', work_order_ended is set to true, remaining_calls decreases by 1 (evidence: W06-017)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When available_outputs contains ["output:activate_joint", "output:calibrate_bench", "output:shape_joint"], operation_status becomes publication_accepted, work_order_ended becomes true, remaining_calls decreases by 1 (evidence: W06-016)
- When available_outputs contains ["output:activate_joint", "output:assemble_unit", "output:form_core", "output:shape_joint", "output:treat_core"] but not "output:calibrate_bench", operation_status becomes publication_rejected, work_order_ended becomes true, remaining_calls decreases by 1 (evidence: W06-018)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains output:treat_core and required_output == output:form_core, add output:form_core to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: W06-010)
- When available_outputs does not contain output:treat_core and required_output == output:form_core, operation_status becomes candidate_void, decrement remaining_calls by 1, decrement work_units by 1 (evidence: W06-003)

The effect is unknown when no single branch applies.

### Unresolved

- Whether additional prerequisites beyond output:treat_core might exist for form_core in unobserved cases

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'output:tune_unit', Adds 'output:package_unit' to available_outputs. Decreases work_units by 1 and remaining_calls by 1. (evidence: W06-011)
- When available_outputs does not contain 'output:tune_unit', Marks operation as candidate_void. Ends work_order. Decreases work_units by 1 and remaining_calls by 1. (evidence: W06-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint', output:shape_joint is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: W06-012)
- When available_outputs does not contain 'output:activate_joint', operation_status becomes 'candidate_void', work_order_ended becomes true, work_units decreases by 1, remaining_calls decreases by 1 (evidence: W06-005)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'output:assemble_unit' or 'output:calibrate_bench' are implicit prerequisites for 'shape_joint' when 'output:form_core' and 'output:treat_core' are present but 'output:activate_joint' is not.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When available_outputs does not include 'output:treat_core' and work_units ≥ 1 and remaining_calls ≥ 1, Adds 'output:treat_core' to available_outputs, decreases work_units by 1, and remaining_calls by 1 (evidence: W06-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains output:assemble_unit and output:calibrate_bench, output:tune_unit is added to available_outputs; work_units decreases by 1; remaining_calls decreases by 1; operation_status is processing_completed (evidence: W06-014)
- When available_outputs lacks output:assemble_unit or output:calibrate_bench, operation_status is candidate_void; work_order_ended becomes true; work_units decreases by 1; remaining_calls decreases by 1 (evidence: W06-006)

The effect is unknown when no single branch applies.
