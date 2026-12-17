# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When required_output == 'output:activate_joint' and available_outputs does not contain 'output:activate_joint' and work_units >= 1 and remaining_calls >= 1, execute 'activate_joint', adding 'output:activate_joint' to available_outputs, consuming 1 work_unit and 1 remaining_call (evidence: W06-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains 'output:form_core' and 'output:treat_core' and 'output:activate_joint' and 'output:shape_joint', produces 'output:assemble_unit' and consumes 1 work unit and 1 remaining call (evidence: W06-008)
- When available_outputs lacks any of 'output:form_core', 'output:treat_core', 'output:activate_joint', or 'output:shape_joint', fails as 'candidate_void' with 'missing_processing_prerequisite' and consumes 1 work unit and 1 remaining call (evidence: W06-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When available_outputs contains 'output:activate_joint' and 'output:shape_joint' and 'output:form_core' and 'output:treat_core', add 'output:calibrate_bench' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, set operation_status to 'processing_completed' (evidence: W06-009)
- When available_outputs does not contain 'output:calibrate_bench' and 'output:activate_joint' and 'output:shape_joint' and 'output:form_core' and 'output:treat_core', set candidate_voided to true, work_order_ended to true, decrement work_units by 1, remove 'output:activate_joint', 'output:form_core', and 'output:treat_core' from available_outputs, set operation_status to 'candidate_void' (evidence: W06-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains all of ['output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:treat_core', 'output:tune_unit', 'output:activate_joint', 'output:shape_joint', 'output:package_unit'] and submission_tool is 'deliver' and required_output is 'delivered', operation_status is 'publication_accepted', remaining_calls decreases by 1, work_order_ended is set to true (evidence: W06-015)
- When available_outputs does not contain all of ['output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:treat_core', 'output:tune_unit', 'output:activate_joint', 'output:shape_joint', 'output:package_unit'] or submission_tool is not 'deliver' or required_output is not 'delivered', operation_status is 'publication_rejected', remaining_calls decreases by 1, work_order_ended is set to true (evidence: W06-017)

The effect is unknown when no single branch applies.

### Unresolved

- The deliver action in bucket W06-017 was rejected despite having all required outputs present. This contradicts the hypothesis that presence of all outputs guarantees success, indicating potential unobserved conditions or errors in the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When available_outputs includes 'output:activate_joint', 'output:calibrate_bench', and 'output:shape_joint', and required_output 'product-vela' is not explicitly listed in available_outputs, operation_status is 'publication_accepted' with work_order_ended = true and remaining_calls = previous_remaining_calls - 1 (evidence: W06-016)
- When available_outputs includes 'output:activate_joint', 'assemble_unit', 'form_core', 'shape_joint', and 'treat_core' but lacks 'assemble_unit' or 'package_unit', operation_status is 'publication_rejected' with work_order_ended = true and remaining_calls = previous_remaining_calls - 1 (evidence: W06-018)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for 'product-vela' acceptance remain unresolved. The presence of 'output:activate_joint', 'calibrate_bench', and 'shape_joint' is necessary but not sufficient, as demonstrated by the rejection in W06-018 when additional outputs were missing. The derivation of 'product-vela' from intermediate outputs is not explicitly defined in the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core' and required_output == 'output:form_core', produce 'output:form_core', consume 1 work unit, reduce remaining_calls by 1, add 'output:form_core' to available_outputs (evidence: W06-010)
- When available_outputs does not contain 'output:treat_core' and required_output == 'output:form_core', operation fails with 'candidate_void' status, consume 1 work unit, reduce remaining_calls by 1, work_order_ended becomes true (evidence: W06-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When required_output not in available_outputs and 'output:package_unit' not in available_outputs, perform package_unit action, which adds 'output:package_unit' to available_outputs and consumes 1 work unit and 1 call (evidence: W06-011)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for package_unit action: success in W06-011 (O2/O3/O4) and failure in W06-004 (O1) despite identical pre-action conditions. The failure in W06-004 may involve unobserved prerequisites or work_order-specific constraints not captured in the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint' and required_output is 'output:shape_joint', produce 'output:shape_joint', consume 1 work unit and 1 call, add 'output:shape_joint' to available_outputs (evidence: W06-012)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for shape_joint: W06-005 (candidate_void) vs W06-012 (processing_completed). Resolved by requiring 'output:activate_joint' in available_outputs as prerequisite, based on successful cases with this condition.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When action.name == 'treat_core' and arguments.work_order_id == opening.initial.work_order_id, available_outputs adds 'output:treat_core', work_units decreases by 1, remaining_calls decreases by 1, operation_status is 'processing_completed' (evidence: W06-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:activate_joint' and 'output:form_core' and 'output:treat_core', produce 'output:tune_unit' by calling tune_unit, consuming 1 work unit and 1 call (evidence: W06-014)

The effect is unknown when no single branch applies.

### Unresolved

- The failure in bucket W06-006 suggests an unobserved prerequisite, but the exact requirement cannot be determined from the data. The presence of activate_joint, form_core, and treat_core in successful cases (bucket W06-014) indicates these are necessary, but other dependencies may exist.
