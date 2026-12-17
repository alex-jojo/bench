# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When required_output == 'output:activate_joint' and arguments.work_order_id == opening.initial.work_order_id, add 'output:activate_joint' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: W03-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs includes output:form_core, output:treat_core, and output:shape_joint, produce output:assemble_unit, consume 1 work unit and 1 call (evidence: W03-007)
- When available_outputs lacks any of output:form_core, output:treat_core, or output:shape_joint, action fails with missing prerequisites, consume 1 call and 1 work unit (evidence: W03-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When required_output == 'output:calibrate_bench' and work_order_ended == false, execute 'calibrate_bench', consuming 1 work unit and 1 remaining call, adding 'output:calibrate_bench' to available_outputs (evidence: W03-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'package_unit', publication_accepted (evidence: W03-014)
- When available_outputs does not contain 'package_unit', publication_rejected (evidence: W03-016)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When available_outputs contains all items in required_output and work_units > 0, publication_accepted; work_order_ended: true; remaining_calls: -1; work_units: -1 (evidence: W03-015)
- When available_outputs does not contain all items in required_output or work_units == 0, publication_rejected; work_order_ended: true; remaining_calls: -1; work_units: -1 (evidence: W03-017)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When required_output == 'output:form_core' and 'output:treat_core' in available_outputs, perform form_core, adding 'output:form_core' to available_outputs, consuming 1 work unit and 1 remaining call (evidence: W03-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'output:assemble_unit' and 'output:tune_unit' and required_output == 'output:package_unit', processing_completed, added: ['output:package_unit'], work_units: -1, remaining_calls: -1 (evidence: W03-010)
- When available_outputs does not contain 'output:assemble_unit' or 'output:tune_unit' and required_output == 'output:package_unit', candidate_void, work_units: -1, remaining_calls: -1, candidate_voided: true, work_order_ended: true (evidence: W03-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When before_outputs contains 'output:activate_joint', produce 'output:shape_joint', consume 1 work unit and 1 call, add 'output:shape_joint' to available_outputs (evidence: W03-011)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains for 2 cases where 'output:activate_joint' was absent but the action was attempted, yielding no clear outcome.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When action.name == 'treat_core' and required_output == 'output:treat_core' and available_outputs does not contain 'output:treat_core', add 'output:treat_core' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1, set operation_status to 'processing_completed' (evidence: W03-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:calibrate_bench', add 'output:tune_unit' to available_outputs, subtract 1 work_unit and 1 remaining_call (evidence: W03-013)
- When available_outputs does not contain 'output:calibrate_bench', mark as candidate_void, subtract 1 work_unit and 1 remaining_call (evidence: W03-005)

The effect is unknown when no single branch applies.

### Unresolved

- The rule remains uncertain for scenarios where 'calibrate_bench' is present but other unobserved prerequisites may affect success. Further evidence is required to confirm if additional inputs are necessary.
