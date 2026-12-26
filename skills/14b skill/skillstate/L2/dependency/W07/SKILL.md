# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When available_outputs does not contain output:activate_joint and work_units ≥ 1 and work_order_ended is false, available_outputs adds output:activate_joint; work_units decreases by 1; remaining_calls decreases by 1 (evidence: W07-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains all of 'output:activate_joint', 'output:form_core', 'output:shape_joint', and 'output:treat_core', Adds 'output:assemble_unit' to available_outputs, decrements remaining_calls by 1, decrements work_units by 1 (evidence: W07-008)
- When available_outputs lacks at least one of 'output:activate_joint', 'output:form_core', 'output:shape_joint', or 'output:treat_core', Marks work_order as candidate_void, decrements remaining_calls by 1, decrements work_units by 1 (evidence: W07-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When available_outputs contains output:activate_joint, output:form_core, output:shape_joint, output:treat_core and work_units > 0 and work_order_ended is false and required_output == output:calibrate_bench, operation_status is candidate_void, work_order_ended becomes true, work_units decreases by 1, remaining_calls decreases by 1 (evidence: W07-002)
- When available_outputs contains output:activate_joint, output:form_core, output:shape_joint, output:treat_core and work_units > 0 and work_order_ended is false and required_output != output:calibrate_bench, output:calibrate_bench is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: W07-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains `output:assemble_unit`, `output:package_unit`, and `output:tune_unit`, operation_status becomes `publication_accepted` (evidence: W07-015)
- When available_outputs lacks `output:assemble_unit`, `output:package_unit`, or `output:tune_unit`, operation_status becomes `publication_rejected` (evidence: W07-017)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When available_outputs contains 'output:tune_unit', publication_accepted (evidence: W07-016)
- When available_outputs does not contain 'output:tune_unit', publication_rejected (evidence: W07-018)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of 'output:tune_unit' is the only observed distinction between accepted and rejected submissions, but the training data does not explicitly confirm whether this is the sole required prerequisite for 'product-nova' or if additional unmentioned outputs might be necessary.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core', Adds 'output:form_core' to available_outputs, decrements work_units by 1, and remaining_calls by 1. (evidence: W07-010)
- When available_outputs does not contain 'output:treat_core', Operation status becomes 'candidate_void', consumes 1 work unit and 1 remaining call, scrapping the workpiece. (evidence: W07-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains both output:calibrate_bench and output:tune_unit, Adds output:package_unit to available_outputs, decrements remaining_calls by 1 and work_units by 1 (evidence: W07-011)
- When available_outputs lacks output:calibrate_bench or output:tune_unit, Marks operation as candidate_void, decrements remaining_calls by 1 and work_units by 1 (evidence: W07-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs does not include 'output:form_core' and 'output:treat_core', Adds 'output:shape_joint' to available_outputs, decrements remaining_calls and work_units by 1. (evidence: W07-012)
- When available_outputs includes 'output:form_core' and 'output:treat_core', Fails with 'candidate_void', ends work order, decrements remaining_calls and work_units by 1. (evidence: W07-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict detected between W07-005 (failure with form_core/treat_core present) and W07-012 (success with form_core/treat_core present). The recorded outcome in W07-005 contradicts the majority of successful cases where shape_joint produces output:shape_joint regardless of available_outputs. The prerequisite for shape_joint remains uncertain due to conflicting evidence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When required_output == 'output:treat_core' || required_output == 'delivered' || required_output == 'output:assemble_unit' || required_output == 'product-nova', available_outputs adds 'output:treat_core', work_units decreases by 1, remaining_calls decreases by 1 (evidence: W07-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains output:form_core and output:treat_core, output:tune_unit is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: W07-014)
- When available_outputs does not contain output:form_core or output:treat_core, operation fails with candidate_void, work_order_ended becomes true, work_units decreases by 1, remaining_calls decreases by 1 (evidence: W07-006)

The effect is unknown when no single branch applies.

### Unresolved

- In W07-006, tune_unit failed despite available_outputs containing output:form_core and output:treat_core. This suggests additional prerequisites not captured by the presence of these outputs alone. The discrepancy indicates uncertainty about whether other factors (e.g., missing intermediate steps, calibration status, or work order-specific constraints) influence the outcome.
