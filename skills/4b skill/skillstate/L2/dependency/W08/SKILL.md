# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When available_outputs does not contain 'output:activate_joint' and work_units >= 1 and remaining_calls >= 1, Add 'output:activate_joint' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1, set operation_status to 'processing_completed' (evidence: W08-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains 'output:form_core' and 'output:shape_joint' and 'output:treat_core', add 'output:assemble_unit' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: W08-009)
- When available_outputs missing 'output:form_core' or 'output:shape_joint' or 'output:treat_core', set operation_status to 'candidate_void', set candidate_voided to true, decrement work_units by 1, decrement remaining_calls by 1 (evidence: W08-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When starting_stock contains 'activated_joint', 'formed_core', and 'treated_core', output:calibrate_bench is added to available_outputs; work_units decreases by 1; remaining_calls decreases by 1 (evidence: W08-010)
- When starting_stock does not contain 'activated_joint', 'formed_core', or 'treated_core', operation voids with 'candidate_void' status; work_units decreases by 1; remaining_calls decreases by 1 (evidence: W08-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes between W08-002 and W08-010 require explicit starting_stock confirmation for all cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When all(required_output in available_outputs) and (required_output == 'delivered'), publication_accepted (evidence: W08-016)
- When not(all(required_output in available_outputs)) or (required_output != 'delivered'), publication_rejected (evidence: W08-018)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When all(required_output in available_outputs), publication_accepted (evidence: W08-017, W08-019)
- When any(required_output not in available_outputs), publication_rejected (evidence: W08-017, W08-019)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core', produce 'output:form_core' by executing form_core, consuming 1 work_unit and reducing remaining_calls by 1 (evidence: W08-011)
- When available_outputs does not contain 'output:treat_core', form_core fails with 'candidate_void' status, consuming 1 work_unit and reducing remaining_calls by 1 (evidence: W08-003)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'shape_joint' is a required prerequisite for 'form_core' when 'treat_core' is present
- Uncertainty about whether 'treat_core' is the sole prerequisite or if 'shape_joint' is also required

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', and 'output:treat_core', add 'output:package_unit' to available_outputs; consume 1 work_unit; reduce remaining_calls by 1 (evidence: W08-012)
- When available_outputs lack at least one of the required outputs, fail with 'candidate_void' due to missing prerequisite; consume 1 work_unit; reduce remaining_calls by 1 (evidence: W08-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes between 'candidate_void' and 'processing_completed' when required outputs are present but prerequisites (e.g., core treatment, joint activation) are unmet.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint', add 'output:shape_joint' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1; mark operation as 'processing_completed' (evidence: W08-013)
- When available_outputs does not contain 'output:activate_joint', mark operation as 'candidate_void'; set work_order_ended to true; decrease work_units by 1; decrease remaining_calls by 1 (evidence: W08-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in W08-005 and W08-013 buckets: shape_joint succeeded with 'output:treat_core' alone (W08-005) but requires 'output:activate_joint' (W08-013). The tool's description lacks explicit prerequisites, leading to uncertainty about whether 'output:activate_joint' is a required input or a contextual factor.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When required_output in starting_stock, candidate_void (evidence: W08-006)
- When required_output not in starting_stock, processing_completed, added: [output:treat_core] (evidence: W08-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:form_core' and 'output:treat_core', processing_completed (evidence: W08-015)
- When available_outputs does not contain 'output:form_core' or 'output:treat_core', candidate_void (evidence: W08-007)

The effect is unknown when no single branch applies.

### Unresolved

- The 'tune_unit' operation fails in cases where 'output:form_core' and 'output:treat_core' are present, suggesting an unresolved dependency or unmet condition not captured by available_outputs.
