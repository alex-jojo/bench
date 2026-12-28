# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When required_output is 'output:activate_joint' and work_units >= 1 and remaining_calls >= 1, added: output:activate_joint, removed: [], delta: {work_units: -1, remaining_calls: -1}, operation_status: processing_completed (evidence: W01-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains 'output:form_core' and 'output:treat_core', output:assemble_unit added to available_outputs; work_units decreased by 1; remaining_calls decreased by 1 (evidence: W01-007)
- When available_outputs do not contain 'output:form_core' or 'output:treat_core', operation_status: candidate_void; work_order_ended: true; work_units decreased by 1; remaining_calls decreased by 1 (evidence: W01-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When required_output not in starting_stock or calibration is a universal prerequisite, Execute calibrate_bench, consuming 1 work unit and 1 call. Add output:calibrate_bench to available_outputs. (evidence: W01-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting predictions in two cases (in_bucket[2] and in_bucket[11]) where candidate_void was null despite successful processing of calibrate_bench, suggesting uncertainty about its necessity when starting_stock already includes required outputs.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'output:package_unit', publication_accepted (evidence: W01-014)
- When available_outputs does not contain 'output:package_unit', publication_rejected (evidence: W01-016)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of 'output:package_unit' in available_outputs is the sole differentiator between the two deliver outcomes, but other outputs (e.g., 'output:assemble_unit', 'output:form_core') may also influence qualification. However, the evidence does not explicitly link these to the outcome, so the rule remains based on 'package_unit' presence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When all(required_output in available_outputs) and (required_output == 'product-luma' and 'output:assemble_unit' in available_outputs) and (required_output == 'product-nova' and 'output:assemble_unit' in available_outputs and 'output:package_unit' in available_outputs), publication_accepted (evidence: W01-015)
- When required_output not in available_outputs or (required_output == 'product-luma' and 'output:assemble_unit' not in available_outputs) or (required_output == 'product-nova' and ('output:assemble_unit' not in available_outputs or 'output:package_unit' not in available_outputs)), publication_rejected (evidence: W01-017)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core', produce 'output:form_core', consume 1 work_unit, decrement remaining_calls by 1, add 'output:form_core' to available_outputs (evidence: W01-009)
- When available_outputs do not contain 'output:treat_core', result in 'candidate_void' due to missing prerequisite 'output:treat_core' (evidence: W01-002)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about work_units threshold for 'form_core' success (succeeded with 23 units in one case).
- Ambiguity in whether 'calibrate_bench' or 'shape_joint' are direct prerequisites for 'form_core' when 'treat_core' is present.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'tune_unit', add 'output:package_unit' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: W01-010)
- When available_outputs does not contain 'tune_unit', mark as candidate_void; decrement work_units by 1; decrement remaining_calls by 1 (evidence: W01-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint' and 'output:shape_joint' is not in available_outputs, Add 'output:shape_joint' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: W01-011)
- When available_outputs contains 'output:activate_joint' and 'output:shape_joint' is in available_outputs, No action required; 'output:shape_joint' is already available (evidence: W01-011)
- When available_outputs does not contain 'output:activate_joint' and 'output:shape_joint' is not in available_outputs, Operation fails with 'missing_processing_prerequisite' (evidence: W01-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence between W01-004 and W01-011: W01-004 claims 'shape_joint' fails without 'treat_core' processing, while W01-011 shows success with 'activated_joint' present. Case outcomes override L1 claims, confirming 'shape_joint' succeeds when 'activated_joint' is present.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When required_output == 'output:treat_core' and available_outputs contains nothing, add 'output:treat_core' to available_outputs; subtract 1 from work_units and remaining_calls; mark operation as processing_completed (evidence: W01-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When required_output == 'output:tune_unit' AND 'output:tune_unit' NOT IN before_outputs, operation_status: candidate_void (evidence: W01-005)
- When required_output != 'output:tune_unit' OR 'output:tune_unit' IN before_outputs, operation_status: processing_completed, added: ['output:tune_unit'] (evidence: W01-013)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for 'tune_unit' action depends on the required_output and the presence of 'output:tune_unit' in starting_stock. However, the exact mechanism for how the required_output influences the action's success is not fully clarified by the training evidence, as some cases with different required_outputs still produce 'output:tune_unit'.
