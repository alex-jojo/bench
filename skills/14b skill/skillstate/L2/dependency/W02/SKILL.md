# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When available_outputs does not include output:activate_joint and work_units >= 1 and remaining_calls >= 1, output:activate_joint is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: W02-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs includes output:form_core, output:calibrate_bench, and output:treat_core, processing_completed with output:assemble_unit added to available_outputs, work_units decreased by 1, remaining_calls decreased by 1 (evidence: W02-007)
- When available_outputs lacks at least one of output:form_core, output:calibrate_bench, or output:treat_core, candidate_void with work_order_ended set to true, work_units decreased by 1, remaining_calls decreased by 1 (evidence: W02-001)

The effect is unknown when no single branch applies.

### Unresolved

- In W02-001, bucket_id W02-001's state S2 had available_outputs including output:form_core, output:calibrate_bench, and output:treat_core, yet the effect was candidate_void, contradicting the rule derived from W02-007. This discrepancy indicates uncertainty about the exact prerequisite requirements for assemble_unit.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When remaining_calls >= 1 && work_units >= 1, available_outputs adds output:calibrate_bench; remaining_calls decreases by 1; work_units decreases by 1 (evidence: W02-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'output:package_unit', publication_accepted (evidence: W02-014)
- When available_outputs does not contain 'output:package_unit', publication_rejected (evidence: W02-016)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When available_outputs contains all required outputs for the target product (product-luma or product-nova) as per acceptance rules, publication_accepted, work_order_ended becomes true, remaining_calls decreases by 1 (evidence: W02-015)
- When available_outputs lacks at least one required output for the target product (product-luma or product-nova) as per acceptance rules, publication_rejected, work_order_ended becomes true, remaining_calls decreases by 1 (evidence: W02-017)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core' and required_output is 'output:form_core', add 'output:form_core' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: W02-009)
- When available_outputs does not contain 'output:treat_core' and required_output is 'output:form_core', mark work_order as candidate_voided, decrement work_units by 1, decrement remaining_calls by 1 (evidence: W02-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains output:assemble_unit and output:tune_unit and work_units ≥ 1, operation_status is processing_completed; output:package_unit is added to available_outputs; work_units decreases by 1; remaining_calls decreases by 1; work_order_ended remains false; candidate_voided remains false (evidence: W02-010)
- When available_outputs does not contain output:assemble_unit or output:tune_unit or work_units < 1, operation_status is candidate_void; work_order_ended becomes true; candidate_voided becomes true; work_units decreases by 1 (if ≥1); remaining_calls decreases by 1 (evidence: W02-003)

The effect is unknown when no single branch applies.

### Unresolved

- Whether additional untested prerequisites (beyond assemble_unit and tune_unit) could affect package_unit execution
- Whether work_units < 1 alone triggers candidate_void without missing prerequisites

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint', add 'output:shape_joint' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1; work_order_ended remains false; candidate_voided remains false (evidence: W02-011)
- When available_outputs does not contain 'output:activate_joint', set work_order_ended to true; set candidate_voided to true; decrement work_units by 1; decrement remaining_calls by 1 (evidence: W02-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When available_outputs does not include 'output:treat_core' and work_units ≥ 1 and remaining_calls ≥ 1, Adds 'output:treat_core' to available_outputs, decreases work_units by 1, and decreases remaining_calls by 1 (evidence: W02-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:assemble_unit', processing completes, adds 'output:tune_unit' to available_outputs, decreases work_units by 1 and remaining_calls by 1 (evidence: W02-013)
- When available_outputs does not contain 'output:assemble_unit', operation is voided, work_order_ended becomes true, work_units and remaining_calls decrease by 1 (evidence: W02-005)

The effect is unknown when no single branch applies.
