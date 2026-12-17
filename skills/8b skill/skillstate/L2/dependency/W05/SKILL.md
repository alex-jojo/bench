# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When required_output == 'output:activate_joint' and action == 'activate_joint', add 'output:activate_joint' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: W05-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains 'output:form_core' and 'output:activate_joint' and 'output:shape_joint' and 'output:treat_core', processing_completed with added 'output:assemble_unit', remaining_calls -1, work_units -1 (evidence: W05-008)
- When available_outputs does not contain 'output:form_core' or 'output:activate_joint' or 'output:shape_joint' or 'output:treat_core', candidate_void with work_units -1, remaining_calls -1 (evidence: W05-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When required_output == 'output:calibrate_bench' and available_outputs does not contain 'output:calibrate_bench', add 'output:calibrate_bench' to available_outputs, consume 1 work unit and 1 remaining call (evidence: W05-009)
- When required_output != 'output:calibrate_bench' and available_outputs does not contain 'output:calibrate_bench', add 'output:calibrate_bench' to available_outputs, consume 1 work unit and 1 remaining call but does not fulfill required_output (evidence: W05-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'calibrate_bench' in W05-002 (candidate_void) vs W05-009 (processing_completed). The failure in W05-002 may stem from unmet prerequisites or mismatched required_output, but tool description does not specify prerequisites. The rule assumes 'calibrate_bench' produces 'output:calibrate_bench' regardless of required_output, with success dependent on order requirements.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'output:package_unit' and required_output 'delivered' is present, publication_accepted, work_order_ended: true, remaining_calls: -1 (evidence: W05-015)
- When available_outputs does not contain 'output:package_unit', publication_rejected, work_order_ended: true, remaining_calls: -1 (evidence: W05-017)

The effect is unknown when no single branch applies.

### Unresolved

- Whether other outputs (e.g., 'output:form_core') are required in addition to 'output:package_unit' for 'deliver' success

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When available_outputs contains 'output:calibrate_bench' and available_outputs contains 'output:form_core' and available_outputs contains 'output:treat_core' and not (available_outputs contains 'output:activate_joint' or available_outputs contains 'output:assemble_unit' or available_outputs contains 'output:shape_joint'), publication_accepted with work_order_ended set to true, remaining_calls decreased by 1, and available_outputs removed (evidence: W05-016)
- When available_outputs contains 'output:activate_joint' or available_outputs contains 'output:assemble_unit' or available_outputs contains 'output:shape_joint', publication_rejected with work_order_ended set to true, remaining_calls decreased by 1, and available_outputs removed (evidence: W05-018)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core' and required_output is 'output:form_core', add 'output:form_core' to available_outputs, consume 1 work_unit, decrement remaining_calls by 1 (evidence: W05-010)
- When available_outputs does not contain 'output:treat_core' and required_output is 'output:form_core', result in candidate_void status, consume 1 work_unit, decrement remaining_calls by 1 (evidence: W05-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'output:tune_unit' and required_output is 'output:package_unit', processing_completed with added 'output:package_unit', consuming 1 work_unit and 1 call (evidence: W05-011)
- When available_outputs does not contain 'output:tune_unit' and required_output is 'output:package_unit', candidate_void due to missing prerequisite 'output:tune_unit', consuming 1 work_unit and 1 call (evidence: W05-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint' and required_output is 'output:shape_joint', produce 'output:shape_joint', consume 1 work_unit and 1 remaining_call (evidence: W05-012)
- When available_outputs does not contain 'output:activate_joint' and required_output is 'output:shape_joint', result in candidate_void status, consume 1 work_unit and 1 remaining_call (evidence: W05-005)

The effect is unknown when no single branch applies.

### Unresolved

- Potential secondary dependencies for 'shape_joint' not observed in training data
- Uncertainty if other prerequisites exist beyond 'output:activate_joint'

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When action.name == 'treat_core' and arguments.work_order_id == opening.initial.work_order_id, add 'output:treat_core' to available_outputs, consume 1 work unit, decrement remaining_calls by 1 (evidence: W05-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When required_output is 'output:tune_unit' and available_outputs contains 'output:treat_core' and 'output:form_core' and 'output:shape_joint', perform 'tune_unit' action, which adds 'output:tune_unit' to available_outputs and consumes 1 work unit, reducing remaining_calls by 1 (evidence: W05-014)
- When required_output is 'delivered' and available_outputs contains 'output:treat_core' and 'output:form_core' and 'output:shape_joint', perform 'tune_unit' action, which adds 'output:tune_unit' to available_outputs and consumes 1 work unit, reducing remaining_calls by 1 (evidence: W05-014)
- When available_outputs contains 'output:treat_core' and (required_output is 'output:tune_unit' or required_output is 'delivered') and (missing 'output:form_core' or missing 'output:shape_joint'), action 'tune_unit' results in 'candidate_void' status, indicating missing prerequisites (e.g., 'output:form_core' or 'output:shape_joint') (evidence: W05-006)

The effect is unknown when no single branch applies.

### Unresolved

- The exact combination of prerequisites required for 'tune_unit' success is unresolved. While 'output:treat_core' is necessary, the presence of 'output:form_core' and 'output:shape_joint' appears to be critical in some cases, but their dependency varies based on the required_output and other unobserved factors.
