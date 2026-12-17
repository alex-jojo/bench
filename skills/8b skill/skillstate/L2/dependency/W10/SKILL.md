# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When required_output == 'output:activate_joint' && work_units >= 1 && remaining_calls >= 1, add 'output:activate_joint' to available_outputs, subtract 1 work_unit and 1 remaining_call (evidence: W10-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains 'output:form_core' and 'output:treat_core', produce 'output:assemble_unit', consume 1 work_unit and 1 remaining_call (evidence: W10-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When available_outputs contains 'output:assemble_unit' and 'output:form_core' and 'output:shape_joint' and 'output:treat_core' and 'output:activate_joint', produce 'output:calibrate_bench', reduce remaining_calls by 1, reduce work_units by 1 (evidence: W10-009)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about exact dependency triggers for candidate_void status in edge cases where required outputs are present but action fails.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'output:package_unit', deliver work_order_id:{{opening.initial.work_order_id}} leads to publication_accepted (evidence: W10-015, W10-017)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of other outputs like 'output:activate_joint' or 'output:treat_core' in starting_stock does not definitively correlate with delivery success. No additional prerequisites beyond 'output:package_unit' are observed in the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When required_output == 'product-luma' and available_outputs includes ['output:activate_joint', 'output:form_core', 'output:shape_joint', 'output:treat_core'], operation_status: publication_accepted, work_order_ended: true, remaining_calls: -1, available_outputs: [] (evidence: W10-016)
- When required_output == 'product-vela' and available_outputs includes ['output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core'], operation_status: publication_accepted, work_order_ended: true, remaining_calls: -1, available_outputs: [] (evidence: W10-016)
- When required_output == 'product-luma' and available_outputs does not include ['output:activate_joint', 'output:form_core', 'output:shape_joint', 'output:treat_core'], operation_status: publication_rejected, work_order_ended: true, remaining_calls: -1, available_outputs: [] (evidence: W10-018)
- When required_output == 'product-vela' and available_outputs does not include ['output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core'], operation_status: publication_rejected, work_order_ended: true, remaining_calls: -1, available_outputs: [] (evidence: W10-018)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core', add 'output:form_core' to available_outputs, subtract 1 from work_units, subtract 1 from remaining_calls (evidence: W10-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'output:form_core' and 'output:treat_core' and 'output:tune_unit', add 'output:package_unit' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: W10-011)
- When available_outputs does not contain 'output:form_core' or 'output:treat_core' or 'output:tune_unit', mark work_order_ended and candidate_voided, decrement work_units by 1, decrement remaining_calls by 1 (evidence: W10-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint' and required_output is 'output:shape_joint', produce 'output:shape_joint', consume 1 call and 1 work unit (evidence: W10-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When required_output == 'output:treat_core' and work_order_id == opening.initial.work_order_id and available_outputs does not contain 'output:treat_core', add 'output:treat_core' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1; set operation_status to 'processing_completed' (evidence: W10-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:calibrate_bench', add 'output:tune_unit' to available_outputs, work_units -= 1, remaining_calls -= 1 (evidence: W10-014)
- When available_outputs does not contain 'output:calibrate_bench', operation_status: candidate_void, work_order_ended: true, candidate_voided: true, work_units -= 1, remaining_calls -= 1 (evidence: W10-006)

The effect is unknown when no single branch applies.
