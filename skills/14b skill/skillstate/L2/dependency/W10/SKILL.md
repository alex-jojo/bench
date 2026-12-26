# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When available_outputs contains no conflicting items and work_units >= 1 and remaining_calls >= 1, add output:activate_joint, decrement work_units by 1, decrement remaining_calls by 1 (evidence: W10-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs includes 'output:form_core', Adds 'output:assemble_unit' to available_outputs, decrements work_units by 1, and decrements remaining_calls by 1. Operation status is 'processing_completed'. (evidence: W10-008)
- When available_outputs does not include 'output:form_core', Operation status is 'candidate_void', ends the work order. Consumes 1 work unit and 1 remaining call. (evidence: W10-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When available_outputs contains 'output:form_core', operation_status is 'processing_completed', 'output:calibrate_bench' is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: W10-009)
- When available_outputs does not contain 'output:form_core', operation_status is 'candidate_void', work_order_ended becomes true, work_units decreases by 1, remaining_calls decreases by 1 (evidence: W10-002)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about potential additional prerequisites beyond 'output:form_core'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs includes output:assemble_unit, output:package_unit, output:treat_core, output:shape_joint, output:activate_joint, output:form_core, output:calibrate_bench, and output:tune_unit, operation_status becomes publication_accepted, work_order_ended becomes true, remaining_calls decreases by 1 (evidence: W10-015)
- When available_outputs lacks output:package_unit, operation_status becomes publication_rejected, work_order_ended becomes true, remaining_calls decreases by 1 (evidence: W10-017)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When available_outputs contains 'output:assemble_unit' and required_output is 'product-luma' or 'product-vela', operation_status is 'publication_accepted' and work_order_ended becomes true (evidence: W10-016)
- When available_outputs does not contain 'output:assemble_unit' or required_output is not 'product-luma' or 'product-vela', operation_status is 'publication_rejected' and work_order_ended becomes true (evidence: W10-018)

The effect is unknown when no single branch applies.

### Unresolved

- Inconsistent outcomes for 'finish_work_order' when 'assemble_unit' is present but submission is rejected (e.g., O4). The rule based on 'assemble_unit' presence may not fully capture acceptance criteria.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains output:treat_core, Adds output:form_core to available_outputs, decreases work_units by 1, decreases remaining_calls by 1 (evidence: W10-010)
- When available_outputs does not contain output:treat_core, Operation fails with missing_processing_prerequisite, marks work_order as candidate_void, decreases work_units by 1, decreases remaining_calls by 1 (evidence: W10-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs includes output:assemble_unit and output:tune_unit and remaining_calls >= 1 and work_units >= 1, add output:package_unit to available_outputs, decrement work_units by 1, decrement remaining_calls by 1, do not end work_order (evidence: W10-011)
- When available_outputs does not include output:assemble_unit or output:tune_unit or remaining_calls < 1 or work_units < 1, end work_order, decrement work_units by 1, decrement remaining_calls by 1, remove all available_outputs (evidence: W10-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint', produces 'output:shape_joint', consumes 1 work unit, decrements remaining_calls by 1 (evidence: W10-012)
- When available_outputs does not contain 'output:activate_joint', operation fails with candidate_void status, ends work_order, decrements work_units and remaining_calls by 1 (evidence: W10-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When available_outputs does not contain output:treat_core and work_units >= 1 and remaining_calls >= 1, available_outputs adds output:treat_core, work_units decreases by 1, remaining_calls decreases by 1 (evidence: W10-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:assemble_unit' or 'output:form_core', produces 'output:tune_unit', consumes 1 work unit and 1 remaining call, adds 'output:tune_unit' to available_outputs (evidence: W10-014)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence: 'tune_unit' succeeded in cases where 'assemble_unit' or 'form_core' were present (W10-014), but also failed in a case (W10-006) where those outputs were present. This suggests uncertainty about whether 'assemble_unit' or 'form_core' are actual prerequisites or if other factors caused the failure in W10-006.
