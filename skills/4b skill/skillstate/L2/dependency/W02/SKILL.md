# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When required_output == 'output:activate_joint' and 'output:activate_joint' not in available_outputs, add 'output:activate_joint' to available_outputs; subtract 1 from work_units and remaining_calls (evidence: W02-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains 'form_core' and 'treat_core' in starting_stock, processing_completed, added 'output:assemble_unit' to available_outputs, work_units decreased by 1, remaining_calls decreased by 1 (evidence: W02-007)
- When available_outputs missing 'form_core' or 'treat_core' in starting_stock, candidate_void, work_order_ended set to true, work_units decreased by 1, remaining_calls decreased by 1 (evidence: W02-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence between W02-001 and W02-007 about whether 'form_core' and 'treat_core' are required prerequisites for 'assemble_unit'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When required_output == 'output:calibrate_bench' and available_outputs contains 'output:activate_joint' or 'output:form_core' or 'output:shape_joint' or 'output:treat_core', add 'output:calibrate_bench' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1; mark operation_status as processing_completed (evidence: W02-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'output:package_unit', publication_accepted (evidence: W02-014)
- When available_outputs does not contain 'output:package_unit', publication_rejected (evidence: W02-016)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When required_output in available_outputs and all required_outputs are present in available_outputs, publication_accepted (evidence: W02-015)
- When required_output not in available_outputs or required_outputs are incomplete in available_outputs, publication_rejected (evidence: W02-017)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core', add 'output:form_core' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1; set operation_status to 'processing_completed' (evidence: W02-009)
- When available_outputs does not contain 'output:treat_core', set operation_status to 'candidate_void'; set work_order_ended to true; decrease work_units by 1; decrease remaining_calls by 1 (evidence: W02-002)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'treated core' is the only prerequisite for 'form_core' or if other factors (e.g., work_unit counts) could influence success/failure

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When required_output == 'package_unit' and submission_tool == 'finish_work_order', candidate_void; work_units -= 1; remaining_calls -= 1; candidate_voided = true; work_order_ended = true; available_outputs = [] (evidence: W02-003)
- When required_output == 'delivered' and submission_tool == 'deliver', processing_completed; available_outputs += ['package_unit']; remaining_calls -= 1; work_units -= 1; delivery_acceptance = pending (evidence: W02-010)

The effect is unknown when no single branch applies.

### Unresolved

- delivery_acceptance status depends on unresolved acceptance criteria beyond packaging

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint' and 'output:calibrate_bench' is not in available_outputs, processing_completed, added 'output:shape_joint' to available_outputs, reduced work_units by 1, reduced remaining_calls by 1 (evidence: W02-011)
- When available_outputs contains 'output:activate_joint' but 'output:calibrate_bench' is in available_outputs and not processed, candidate_void, operation_status: missing_processing_prerequisite, work_units reduced by 1, remaining_calls reduced by 1 (evidence: W02-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for shape_joint: successful processing when 'output:calibrate_bench' is not in available_outputs (W02-011) vs. failure when 'output:calibrate_bench' is present but unprocessed (W02-004).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When arguments.work_order_id == opening.initial.work_order_id, add 'output:treat_core' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1, mark operation as processing_completed (evidence: W02-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:treat_core' and 'output:form_core' and 'output:shape_joint', add 'output:tune_unit' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: W02-013)
- When available_outputs do not contain 'output:form_core' or 'output:shape_joint', mark as candidate_void; decrease work_units by 1; decrease remaining_calls by 1 (evidence: W02-005)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'output:form_core' and 'output:shape_joint' are considered prerequisites for 'tune_unit' in all cases, or if their presence is context-dependent on the required_output type.
