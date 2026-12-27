# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When opening.initial.required_output == 'output:activate_joint' and available_outputs contains no 'output:activate_joint', Add 'output:activate_joint' to available_outputs; decrease work_units by 1 and remaining_calls by 1 (evidence: W12-007)
- When opening.initial.required_output == 'output:calibrate_bench' and available_outputs contains no 'output:activate_joint', Add 'output:activate_joint' to available_outputs; decrease work_units by 1 and remaining_calls by 1 (evidence: W12-007)
- When opening.initial.required_output == 'product-orion' and available_outputs contains no 'output:activate_joint', Add 'output:activate_joint' to available_outputs; decrease work_units by 1 and remaining_calls by 1 (evidence: W12-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains 'output:form_core' and 'output:treat_core', status:processing_completed, effect:add 'output:assemble_unit' to available_outputs (evidence: W12-008)
- When available_outputs does not contain 'output:form_core' or 'output:treat_core', status:candidate_void, effect:operation failed due to missing prerequisite (evidence: W12-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When available_outputs contains 'output:calibrate_bench' and required_output is 'output:calibrate_bench' and 'treat_core' is in available_outputs, operation_status:candidate_void (evidence: W12-002)
- When available_outputs does not contain 'output:calibrate_bench' and required_output is 'output:calibrate_bench' and 'treat_core' is in available_outputs, operation_status:processing_completed (evidence: W12-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'calibrate_bench' when 'treat_core' is present but 'output:calibrate_bench' is already available (W12-002 vs W12-009).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains all of [output:activate_joint, output:assemble_unit, output:calibrate_bench, output:form_core, output:package_unit, output:shape_joint, output:treat_core, output:tune_unit], publication_accepted (evidence: W12-015)
- When available_outputs is missing at least one of [output:activate_joint, output:assemble_unit, output:calibrate_bench, output:form_core, output:package_unit, output:shape_joint, output:treat_core, output:tune_unit], publication_rejected (evidence: W12-017)

The effect is unknown when no single branch applies.

### Unresolved

- Whether work_units ≥23 is a prerequisite for publication_accepted, as S4 had 19 work_units and was rejected.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When required_output:product-orion is present in starting_stock and all outputs in its acceptance rule are available in available_outputs, publication_accepted (evidence: W12-016)
- When required_output:product-orion is missing from starting_stock or critical outputs (assemble_unit, package_unit) are absent in available_outputs, publication_rejected (evidence: W12-018)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about exact required outputs for product-orion acceptance rule (e.g., whether assemble_unit and package_unit are mandatory).
- Conflict between bucket W12-016 (publication_accepted) and W12-018 (publication_rejected) when starting_stock contains partial pre-existing outputs.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core' and work_units >= 24, add 'output:form_core' to available_outputs; decrement work_units by 1, remaining_calls by 1 (evidence: W12-010)
- When available_outputs does not contain 'output:treat_core' or work_units < 24, mark as candidate_void; work_order_ended becomes true, work_units drops by 1, remaining_calls decreases by 1 (evidence: W12-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting prerequisites between 'treat_core' and 'activate_joint' in some workflows (e.g., O1 vs O2).
- Uncertainty about whether 'treat_core' is a direct prerequisite or an indirect ancestor in all cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'form_core', 'treat_core', 'shape_joint', 'activate_joint', and 'tune_unit', add 'output:package_unit' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1 (evidence: W12-011)
- When available_outputs missing any of 'form_core', 'treat_core', 'shape_joint', 'activate_joint', or 'tune_unit', operation_status: candidate_void (evidence: W12-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for package_unit when required outputs are present (W12-004 vs W12-011)
- Uncertainty about exact outputs required for package_unit when starting_stock varies

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint', produce 'output:shape_joint', consume 1 work_unit, reduce remaining_calls by 1, add 'output:shape_joint' to available_outputs (evidence: W12-012)
- When available_outputs do not contain 'output:activate_joint', operation fails as 'candidate_void' due to missing prerequisite (evidence: W12-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When required_output == 'output:treat_core' and available_outputs contains none of ['output:treat_core'] and work_units >= 1 and remaining_calls >= 1, added: output:treat_core; delta: work_units -1; delta: remaining_calls -1; operation_status: processing_completed (evidence: W12-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:activate_joint' and 'output:calibrate_bench' and 'output:shape_joint' and 'work_units' >= 24 and 'assemble_unit' not in starting_stock, add 'output:tune_unit' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: W12-014)
- When available_outputs does not contain 'output:activate_joint' or 'work_units' < 24 or 'assemble_unit' in starting_stock, set candidate_voided to true, set work_order_ended to true, decrease work_units by 1, decrease remaining_calls by 1 (evidence: W12-006)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about whether 'assemble_unit' in available_outputs blocks 'tune_unit' execution when 'assemble_unit' is not in starting_stock.
- Conflict between 'assemble_unit' presence in starting_stock and 'tune_unit' success in some cases where 'assemble_unit' is in available_outputs.
