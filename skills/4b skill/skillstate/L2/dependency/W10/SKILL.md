# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When work_units >= 24 and remaining_calls >= 32 and available_outputs does not contain 'output:activate_joint', add 'output:activate_joint' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1; mark operation as processing_completed (evidence: W10-007)

The effect is unknown when no single branch applies.

### Unresolved

- The one unknown case in bucket W10-007 (prediction null but output added) suggests potential hidden dependencies or exceptions not captured by the rule. This may require further evidence to resolve.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs does not contain 'output:assemble_unit' and available_outputs contains 'output:form_core' and 'output:treat_core', execute 'assemble_unit', add 'output:assemble_unit' to available_outputs, consume 1 work_unit and 1 remaining_call (evidence: W10-008)
- When available_outputs contains 'output:assemble_unit', action not required (evidence: W10-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'assemble_unit' when 'output:assemble_unit' is absent but 'output:form_core' and 'output:treat_core' are present: W10-001 (candidate_void) vs W10-008 (processing_completed). Resolution depends on whether 'output:form_core' and 'output:treat_core' are prerequisites for 'assemble_unit', which is not explicitly stated in the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When available_outputs contains 'output:treat_core' and 'output:form_core', processing_completed (evidence: W10-009)
- When available_outputs does not contain 'output:treat_core' or 'output:form_core', candidate_void (evidence: W10-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in W10-002 and W10-009 about prerequisites for calibrate_bench. The skill in W10-002 attributes failure to missing prerequisites, while W10-009 shows success with no explicit prerequisite checks. The resolution depends on whether 'treat_core' and 'form_core' are required for calibrate_bench, but the data includes cases where 'treat_core' is present yet the action fails (S1).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'output:package_unit', publication_accepted (evidence: W10-015, W10-015, W10-015)
- When available_outputs does not contain 'output:package_unit', publication_rejected (evidence: W10-017)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'output:package_unit' is a required output for delivery acceptance, or if other factors (e.g., work_units, starting_stock) influence the outcome.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When required_output in available_outputs, publication_accepted (evidence: W10-016)
- When required_output not in available_outputs, publication_rejected (evidence: W10-018)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core' and required_output is 'output:form_core', produce 'output:form_core', consume 1 work unit, reduce remaining_calls by 1, add 'output:form_core' to available_outputs (evidence: W10-010)
- When available_outputs do not contain 'output:treat_core' and required_output is 'output:form_core', fail with 'candidate_void' status, no changes to available_outputs or resources (evidence: W10-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in W10-010 suggests 'form_core' can succeed without 'treated core' in some states, but training data shows 'treated core' is present in all successful cases. The counterexample may involve different starting_stock configurations not captured in this dataset.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'output:treat_core', 'output:form_core', and 'output:tune_unit', add 'output:package_unit' to available_outputs, consume 1 work_unit and 1 remaining_call (evidence: W10-011)
- When available_outputs do not contain 'output:treat_core', 'output:form_core', or 'output:tune_unit', mark as candidate_void, consume 1 work_unit and 1 remaining_call (evidence: W10-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in W10-004 and W10-011: 'package_unit' fails when 'treat_core' and 'form_core' are present but 'tune_unit' is missing, yet succeeds when 'tune_unit' is present. The rule requires 'tune_unit' for success, but this is not explicitly stated in the training evidence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint', add 'output:shape_joint' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: W10-012)
- When available_outputs does not contain 'output:activate_joint', set candidate_voided to true; do not add 'output:shape_joint' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: W10-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When required_output == 'output:treat_core' and available_outputs contains none of ['output:treat_core'], add 'output:treat_core' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: W10-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:form_core' and 'output:shape_joint', add 'output:tune_unit' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: W10-014)
- When available_outputs do not contain 'output:form_core' or 'output:shape_joint', operation_status: candidate_void; set candidate_voided to true; decrement work_units by 1; decrement remaining_calls by 1 (evidence: W10-006)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'output:tune_unit' presence alone is sufficient without verifying 'form_core' and 'shape_joint' in the case of O2 (work_order_id w01-suite-W10-training-R07) where 'output:tune_unit' was present pre-call but operation status was 'candidate_void'.
