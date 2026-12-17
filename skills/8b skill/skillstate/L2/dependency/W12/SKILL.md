# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When required_output == 'output:activate_joint' and work_units >= 1 and remaining_calls >= 1 and available_outputs does not contain 'output:activate_joint', add 'output:activate_joint' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1, set operation_status to 'processing_completed' (evidence: W12-007)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about the null prediction case in bucket W12-007, but the tool's execution remains consistent across examples with valid pre-call conditions.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When required_output == 'output:assemble_unit' && available_outputs contains 'output:form_core' && available_outputs contains 'output:treat_core' && remaining_calls > 0 && work_units > 0, add 'output:assemble_unit' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: W12-008)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of 'form_core' and 'treat_core' is confirmed as prerequisites, but other potential dependencies (e.g., 'shape_joint' or 'calibrate_bench') may influence success in some cases. The initial failure in W12-001 suggests contextual factors or unobserved prerequisites, but majority evidence supports the stated rule.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When required_output == 'output:calibrate_bench' && available_outputs contains 'output:form_core' && available_outputs contains 'output:shape_joint' && available_outputs contains 'output:activate_joint' && available_outputs contains 'output:treat_core', produce output:calibrate_bench, consume 1 work unit, reduce remaining_calls by 1, add 'output:calibrate_bench' to available_outputs (evidence: W12-009)
- When required_output != 'output:calibrate_bench' && available_outputs does not contain 'output:form_core' || available_outputs does not contain 'output:shape_joint' || available_outputs does not contain 'output:activate_joint' || available_outputs does not contain 'output:treat_core', operation fails with candidate_void status, consume 1 work unit, reduce remaining_calls by 1, no change to available_outputs (evidence: W12-002)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for 'calibrate_bench' are not fully specified in the training data. The success of the operation depends on the presence of 'output:form_core', 'output:shape_joint', 'output:activate_joint', and 'output:treat_core' in available_outputs, but this is inferred from the successful cases. The failure case (W12-002) may involve additional or different prerequisites not explicitly documented.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'output:package_unit' and required_output is 'delivered', deliver action results in publication_accepted, consumes 1 call, ends work order with work_order_ended = true (evidence: W12-015)
- When available_outputs does not contain 'output:package_unit' and required_output is 'delivered', deliver action results in publication_rejected, consumes 1 call, ends work order with work_order_ended = true (evidence: W12-017)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about whether other outputs (e.g., 'output:assemble_unit', 'output:tune_unit') might also be required for delivery acceptance beyond 'package_unit'. The evidence only shows 'package_unit' as the distinguishing factor between accepted and rejected outcomes.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When available_outputs contains all of output:assemble_unit, output:calibrate_bench, output:form_core, output:shape_joint, output:treat_core, output:tune_unit and required_output:product-orion is fulfilled, publication_accepted (evidence: W12-016)
- When available_outputs is missing any of output:assemble_unit, output:calibrate_bench, output:form_core, output:shape_joint, output:treat_core, output:tune_unit or required_output:product-orion is incomplete, publication_rejected (evidence: W12-018)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core', produce 'output:form_core', consume 1 work unit and 1 call (evidence: W12-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'output:assemble_unit' and 'output:tune_unit', produce 'output:package_unit' and consume 1 work_unit and 1 remaining_call (evidence: W12-011)
- When available_outputs lacks 'output:assemble_unit' or 'output:tune_unit', operation_status 'candidate_void' with work_order_ended: true, candidate_voided: true, consume 1 work_unit and 1 remaining_call (evidence: W12-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint' and remaining_work_units >= 1, add 'output:shape_joint' to available_outputs, consume 1 work_unit, and reduce remaining_calls by 1 (evidence: W12-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When required_output == 'output:treat_core' and action == 'treat_core', add 'output:treat_core' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: W12-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:activate_joint' and 'output:assemble_unit' and 'output:calibrate_bench' and 'output:form_core' and 'output:shape_joint' and 'output:treat_core' and required_output is 'output:tune_unit', add 'output:tune_unit' to available_outputs, consume 1 work_unit and 1 remaining_call, set operation_status to 'processing_completed' (evidence: W12-014)

The effect is unknown when no single branch applies.
