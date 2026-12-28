# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When required_output == 'output:activate_joint' and 'output:activate_joint' not in available_outputs, operation_receipts: [ { 'bucket_id': 'W06-007', 'state_id': 'S1', 'required_output': 'output:activate_joint', 'before_outputs': [], 'operation_status': 'processing_completed', 'added': ['output:activate_joint'], 'removed': [] } ] (evidence: W06-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains 'output:form_core' and 'output:shape_joint', processing_completed (evidence: W06-008)
- When available_outputs does not contain 'output:form_core' or 'output:shape_joint', candidate_void (evidence: W06-001)

The effect is unknown when no single branch applies.

### Unresolved

- Work orders with incomplete starting_stock (e.g., O10) may have different required prerequisites not fully specified in available_outputs.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When available_outputs contains 'output:calibrate_bench', no action required (evidence: W06-002, W06-009)
- When available_outputs does not contain 'output:calibrate_bench' and available_outputs contains 'output:activate_joint', produce 'output:calibrate_bench', consume 1 work unit and 1 remaining_call (evidence: W06-009)
- When available_outputs does not contain 'output:calibrate_bench' and available_outputs does not contain 'output:activate_joint', operation fails with 'missing_processing_prerequisite' (evidence: W06-002)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about exact prerequisites for calibrate_bench beyond 'output:activate_joint' based on conflicting case outcomes (R11 vs R07).
- Ambiguity in whether 'missing_processing_prerequisite' is due to missing inputs or undefined constraints per tool description.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'output:package_unit' and 'output:treat_core' and 'output:form_core' and 'output:activate_joint' and 'output:assemble_unit' and 'output:calibrate_bench' and 'output:shape_joint' and 'output:tune_unit', publication_accepted (evidence: W06-015)
- When available_outputs missing 'output:package_unit' or 'output:treat_core' or 'output:form_core' or 'output:assemble_unit' or 'output:calibrate_bench' or 'output:shape_joint' or 'output:tune_unit', publication_rejected (evidence: W06-017)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When available_outputs contains 'output:activate_joint' and 'output:shape_joint', publication_accepted. Required_output 'product-vela' met with pre-existing 'activate_joint' and 'shape_joint' outputs. Work_order_ended: true. Remaining_calls: 28. Work_units: 22. No outputs added/removed. Success hinges on exact pre-call outputs aligning with target acceptance rules. (evidence: W06-016)
- When available_outputs contains 'output:activate_joint' and not 'output:shape_joint', publication_rejected. Required_output 'product-vela' not met. Missing 'shape_joint' prerequisite. Work_order_ended: true. Remaining_calls: 27. Work_units: 20. Feedback: process_score 0.5. Terminal_cause: publication_rejected. (evidence: W06-018)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about whether other output combinations (e.g., 'assemble_unit' + 'form_core') could meet target criteria, but evidence confirms 'activate_joint' + 'shape_joint' are sufficient.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core' and 'output:form_core' is not in available_outputs, Add 'output:form_core' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1. If 'output:form_core' is not produced, mark as candidate_void. (evidence: W06-010)
- When available_outputs does not contain 'output:treat_core' or 'output:form_core' is already present, Mark as candidate_void due to missing prerequisite 'treat_core' or already completed output. (evidence: W06-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in W06-010 and W06-003: 'form_core' succeeds when 'treated_core' is present but fails in some cases (e.g., R15) despite its presence. The rule must distinguish between scenarios where 'treated_core' is sufficient and those where additional factors (e.g., process_score) invalidate the action.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'output:treat_core', execute package_unit with output:package_unit added to available_outputs (evidence: W06-011)
- When available_outputs contains 'output:treat_core' but 'treat_core' processing not completed, candidate_void due to missing prerequisite (evidence: W06-004)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'output:treat_core' in available_outputs implies 'treat_core' processing was completed

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint', add 'output:shape_joint' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: W06-012)
- When available_outputs does not contain 'output:activate_joint', mark as candidate_void; set work_order_ended to true; decrease work_units by 1; decrease remaining_calls by 1 (evidence: W06-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes between W06-005 (void) and W06-012 (success) when 'output:activate_joint' is present but 'treat_core' is also available. The presence of 'treat_core' does not resolve the dependency on 'activate_joint' for 'shape_joint'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When work_order_id == opening.initial.work_order_id and required_output not in available_outputs, output:treat_core is added to available_outputs; work_units decreases by 1; remaining_calls decreases by 1; operation_receipts confirm processing_completed (evidence: W06-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:treat_core' and 'output:activate_joint' and 'output:calibrate_bench', add 'output:tune_unit' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: W06-014)
- When available_outputs contains 'output:treat_core' but not 'output:activate_joint' or 'output:calibrate_bench', set operation_status to 'candidate_void'; mark work_order_ended as true; decrease work_units by 1; decrease remaining_calls by 1 (evidence: W06-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'tune_unit' when 'output:treat_core' and 'output:activate_joint' are present but 'output:calibrate_bench' is also present. The action may succeed or fail based on unobserved factors.
- Uncertainty about whether 'output:calibrate_bench' is a required prerequisite or if other unobserved dependencies affect the outcome.
