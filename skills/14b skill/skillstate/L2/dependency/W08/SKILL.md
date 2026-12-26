# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When available_outputs contains no required outputs and work_units ≥ 1 and remaining_calls ≥ 1, Adds output:activate_joint to available_outputs, decreases work_units by 1, decreases remaining_calls by 1 (evidence: W08-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains output:activate_joint, output:form_core, output:shape_joint, and output:treat_core, output:assemble_unit is added to available_outputs; work_units decreases by 1; remaining_calls decreases by 1; operation_status is processing_completed (evidence: W08-009)
- When available_outputs lacks at least one of output:activate_joint, output:form_core, output:shape_joint, or output:treat_core, operation_status is candidate_void; work_order_ended remains false; work_units and remaining_calls unchanged (evidence: W08-001)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about whether additional untested prerequisites (e.g., output:tune_unit or output:package_unit) might influence assemble_unit outcomes in unobserved scenarios.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When available_outputs includes 'output:activate_joint', 'output:form_core', 'output:treat_core' and required_output is 'output:calibrate_bench', produce 'output:calibrate_bench', decrement work_units by 1, decrement remaining_calls by 1 (evidence: W08-010)
- When available_outputs includes 'output:activate_joint', 'output:form_core', 'output:shape_joint', 'output:treat_core' and required_output is 'output:calibrate_bench', operation_status becomes 'candidate_void', work_order_ended becomes true, work_units decremented by 1, remaining_calls decremented by 1 (evidence: W08-002)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of 'output:shape_joint' in the failed case (W08-002) does not align with the successful cases (W08-010) where 'output:assemble_unit' was present instead. The discrepancy in prerequisites between these scenarios remains unexplained by the provided data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains output:assemble_unit and output:package_unit, operation_status becomes publication_accepted, work_order_ended is set to true, remaining_calls decreases by 1 (evidence: W08-016)
- When available_outputs does not contain output:assemble_unit or output:package_unit, operation_status becomes publication_rejected, work_order_ended is set to true, remaining_calls decreases by 1 (evidence: W08-018)

The effect is unknown when no single branch applies.

### Unresolved

- The acceptance rule may require additional outputs beyond assemble_unit and package_unit, as the exact composition of required outputs is not fully specified in the training data. The presence of other outputs like tune_unit or calibrate_bench in accepted cases does not confirm their necessity, but their absence in the rejected case does not definitively prove their sufficiency.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When available_outputs contains 'output:assemble_unit', 'output:package_unit', 'output:tune_unit', and 'output:form_core', 'output:treat_core', 'output:activate_joint', operation_status is 'publication_accepted' (evidence: W08-017)
- When available_outputs lacks 'output:tune_unit' despite having 'output:assemble_unit', 'output:package_unit', 'output:form_core', 'output:treat_core', 'output:activate_joint', operation_status is 'publication_rejected' (evidence: W08-019)

The effect is unknown when no single branch applies.

### Unresolved

- The exact combination of outputs required for 'product-nova' acceptance is unclear. 'output:tune_unit' appears to be a critical missing component in the rejected case, but its necessity is not explicitly defined in the tool descriptions or acceptance rules.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core', produces 'output:form_core', consumes 1 work unit and 1 remaining call (evidence: W08-011)
- When available_outputs does not contain 'output:treat_core', fails with 'candidate_void', consumes 1 work unit and 1 remaining call, ends work order (evidence: W08-003)

The effect is unknown when no single branch applies.

### Unresolved

- Inconsistent cases where 'output:treat_core' was not in starting_stock but form_core succeeded (e.g., S3). The presence of 'output:treat_core' in available_outputs may be a sufficient condition, but its absence does not strictly prevent success in all cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs includes 'output:assemble_unit' and 'output:tune_unit', Adds 'output:package_unit' to available_outputs, decrements work_units by 1, decrements remaining_calls by 1, and marks operation as processing_completed (evidence: W08-012)
- When available_outputs does not include 'output:assemble_unit' or 'output:tune_unit', Marks operation as candidate_void, increments candidate_voided, decrements work_units by 1, decrements remaining_calls by 1, and ends work_order (evidence: W08-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains output:activate_joint, Adds output:shape_joint to available_outputs, decrements work_units by 1, decrements remaining_calls by 1 (evidence: W08-013)
- When available_outputs does not contain output:activate_joint, Marks work_order as ended, decrements work_units by 1, decrements remaining_calls by 1, and sets candidate_voided to true (evidence: W08-005)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisite for shape_joint beyond output:activate_joint is not fully resolved; the failure in W08-005 may involve additional unmet dependencies not captured by available_outputs alone.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When available_outputs does not include 'output:treat_core', Adds 'output:treat_core' to available_outputs, consumes 1 work unit and 1 remaining call. The operation completes successfully. (evidence: W08-014)
- When available_outputs includes 'output:treat_core', Marks the operation as 'candidate_void', consumes 1 work unit and 1 remaining call, and ends the work order. (evidence: W08-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains output:activate_joint and output:treat_core and output:shape_joint and remaining_calls > 0 and work_units > 0 and required_output == output:tune_unit, operation_status is candidate_void, consuming 1 work unit and 1 call (evidence: W08-007)
- When available_outputs contains output:activate_joint and output:treat_core and output:shape_joint and remaining_calls > 0 and work_units > 0 and required_output in [product-nova, delivered], operation_status is processing_completed and output:tune_unit is added, consuming 1 work unit and 1 call (evidence: W08-015)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for tune_unit when available_outputs includes activate_joint, treat_core, shape_joint with sufficient resources: candidate_void (W08-007) when required_output is output:tune_unit vs processing_completed (W08-015) when required_output is product-nova/delivered. The distinction based on required_output may resolve the conflict, but the underlying reason for this dependency remains unexplained in the evidence.
