# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When required_output == 'output:activate_joint' and available_outputs == [] and work_units >= 1 and remaining_calls >= 1, added: ['output:activate_joint'], removed: [], changes: { 'work_units': -1, 'remaining_calls': -1, 'available_outputs': ['output:activate_joint'] }, status: 'processing_completed' (evidence: W11-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains 'output:treat_core', add 'output:assemble_unit' to available_outputs, consume 1 work unit, decrement remaining_calls by 1 (evidence: W11-009)
- When available_outputs does not contain 'output:treat_core', operation_status: candidate_void, set candidate_voided to true, decrement work_units by 1, decrement remaining_calls by 1 (evidence: W11-001)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'treat_core' is a necessary prerequisite for 'assemble_unit' remains uncertain due to conflicting evidence: while the original evidence shows its absence before the call, counterexamples demonstrate its presence after the call. This inconsistency suggests the failure's cause is unresolved without further data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When treat_core in available_outputs, add output:calibrate_bench to available_outputs, consume 1 work_unit, mark operation as processing_completed (evidence: W11-010)
- When treat_core not in available_outputs, operation fails with candidate_void, no changes to available_outputs or work_units (evidence: W11-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes between W11-002 and W11-010 for calibrate_bench depend on whether 'treat_core' is processed, not just 'treated_core' present in starting_stock.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'output:form_core' and 'output:treat_core', publication_accepted (evidence: W11-016)
- When available_outputs does not contain 'output:form_core' or 'output:treat_core', publication_rejected (evidence: W11-018)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When available_outputs contains 'output:activate_joint', 'output:calibrate_bench', 'output:shape_joint', and 'output:tune_unit', publication_accepted (evidence: W11-017)
- When available_outputs missing 'output:assemble_unit' or 'output:form_core' despite presence of 'output:treat_core', publication_rejected (evidence: W11-019)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'output:assemble_unit' and 'output:form_core' absence in W11-019 is due to unmet prerequisites or deliberate omission
- Uncertainty about exact sequence of processing steps required for 'product-orion' beyond the four outputs in W11-017

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core' and work_units >= 24, add 'output:form_core' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: W11-011)
- When available_outputs does not contain 'output:treat_core' or work_units < 24, operation_status: candidate_void; work_order_ended: true; work_units: -1; remaining_calls: -1 (evidence: W11-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in W11-011 suggests 'treated_core' presence is sufficient but not necessary for 'form_core' success (e.g., O4, O9).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'output:treat_core' and 'output:activate_joint' and (available_outputs contains 'output:form_core' or available_outputs contains 'output:assemble_unit'), execute 'package_unit' and add 'output:package_unit' to available_outputs, consume 1 work_unit and 1 remaining_call (evidence: W11-012)
- When available_outputs contains 'output:treat_core' and 'output:activate_joint' and (available_outputs does not contain 'output:form_core' and available_outputs does not contain 'output:assemble_unit'), attempt 'package_unit' results in 'candidate_void' due to missing prerequisites 'output:form_core' or 'output:assemble_unit' (evidence: W11-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in W11-012 and W11-004 for O5 (work_order_id 'w01-suite-W11-training-R10') where 'package_unit' was executed despite missing 'output:form_core' and 'output:assemble_unit' in starting_stock.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint', processing_completed (evidence: W11-013)
- When available_outputs does not contain 'output:activate_joint', candidate_void (evidence: W11-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When output:treat_core in available_outputs, operation_status:candidate_void (evidence: W11-006)
- When output:treat_core not in available_outputs, operation_status:processing_completed; added:output:treat_core; removed:[]; consumed_work_units:1 (evidence: W11-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When output:activate_joint in available_outputs, add output:tune_unit to available_outputs; subtract 1 from work_units and remaining_calls (evidence: W11-015)
- When output:activate_joint not in available_outputs, mark as candidate_void; no changes to state (evidence: W11-007)

The effect is unknown when no single branch applies.
