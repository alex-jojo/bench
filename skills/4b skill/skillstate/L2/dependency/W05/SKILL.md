# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When available_outputs does not contain 'output:activate_joint' and work_units >= 1 and remaining_calls >= 1, add 'output:activate_joint' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1, mark operation as processing_completed (evidence: W05-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicts between L1 hypotheses not observed in this bucket set.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs does not contain 'output:assemble_unit' and required_prerequisites are missing, candidate_void (evidence: W05-001)
- When available_outputs contains required_prerequisites and 'output:assemble_unit' is not present, processing_completed (evidence: W05-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When available_outputs contains 'output:calibrate_bench', operation_status: processing_completed, added: ['output:calibrate_bench'], removed: [], work_units: -1, remaining_calls: -1 (evidence: W05-009)
- When available_outputs does not contain 'output:calibrate_bench', operation_status: candidate_void, work_order_ended: true, work_units: -1, remaining_calls: -1 (evidence: W05-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting interpretations of 'calibrate_bench' required output: the tool's description states it produces 'output:calibrate_bench', but training evidence shows it fails when this output is absent. This contradiction suggests the required output is a prerequisite, not a product, despite the tool's description.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains all required outputs for delivery, publication_accepted (evidence: W05-015, W05-015, W05-015)
- When available_outputs contain required outputs but delivery is rejected, publication_rejected (evidence: W05-017)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about whether 'assemble_unit' is a direct prerequisite for delivery acceptance
- Conflicting evidence between accepted and rejected cases with identical available_outputs

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When available_outputs contains 'output:treat_core' and 'output:form_core' (from starting_stock or processing) and 'output:assemble_unit' is missing, publication_accepted. The required_output 'product-vela' is met via treated_core from starting_stock and form_core processing, bypassing full assembly steps per acceptance criteria. (evidence: W05-016)
- When available_outputs contains 'output:activate_joint' (from starting_stock) but 'output:assemble_unit' and 'output:form_core' are missing, publication_rejected. Required intermediate processing (assemble_unit, form_core) is incomplete despite starting_stock presence, failing acceptance criteria. (evidence: W05-018)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for finish_work_order when 'output:treat_core' is present but 'output:assemble_unit' is missing (accepted vs rejected).
- Unclear if 'output:form_core' from starting_stock satisfies acceptance criteria in O1.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core' and 'form_core' not in episode_completed_operations, add 'output:form_core' to available_outputs, consume 1 work unit and 1 call (evidence: W05-010)
- When available_outputs contains 'output:treat_core' and 'form_core' in episode_completed_operations, mark as candidate_void (evidence: W05-010)
- When available_outputs does not contain 'output:treat_core', mark as candidate_void (evidence: W05-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs does not contain 'form_core', operation_status: candidate_void (evidence: W05-004)
- When available_outputs contains 'form_core', operation_status: processing_completed; added: 'package_unit'; removed: []; delta: work_units -1, remaining_calls -1 (evidence: W05-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint', processing_completed, added 'output:shape_joint', consumed 1 work_unit and 1 remaining_call (evidence: W05-012)
- When available_outputs does not contain 'output:activate_joint', candidate_void, no changes to state (evidence: W05-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in W05-012 suggests 'output:activate_joint' is sufficient for 'shape_joint' success, but W05-005 indicates indirect dependencies (e.g., calibration or forming) may also be required despite 'output:activate_joint' presence. The recorded results (processing_completed in W05-012) take precedence, but the void in W05-005 may reflect unobserved dependencies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When pre_action_states.state.remaining_calls > 0 and pre_action_states.state.work_units > 0 and required_output == 'output:treat_core', add output:treat_core to available_outputs; subtract 1 from work_units; subtract 1 from remaining_calls (evidence: W05-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:activate_joint' and work_units >= 21 and required_output is 'output:tune_unit', add 'output:tune_unit' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: W05-014)
- When available_outputs contains 'output:activate_joint' but required_output is 'output:tune_unit' and (form_core or treat_core not in available_outputs or work_units < 21), set operation_status to 'candidate_void', mark candidate_voided as true, decrement work_units by 1, decrement remaining_calls by 1 (evidence: W05-006)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'form_core' and 'treat_core' must be explicitly processed before 'tune_unit' can succeed, despite their presence in starting_stock.
- Uncertainty about work_unit consumption consistency across different cases (e.g., 24→20 vs. 21→20).
