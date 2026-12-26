# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When required_output == 'output:activate_joint' && available_outputs does not include 'output:activate_joint' && remaining_calls > 0 && work_units > 0, Adds 'output:activate_joint' to available_outputs, decreases remaining_calls by 1, decreases work_units by 1 (evidence: W12-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains output:form_core, Adds output:assemble_unit to available_outputs, decrements remaining_calls and work_units by 1. (evidence: W12-008)
- When available_outputs does not contain output:form_core, Operation results in candidate_void, ending the work_order with no output:assemble_unit added. (evidence: W12-001)

The effect is unknown when no single branch applies.

### Unresolved

- The failure in W12-001 (candidate_void) occurs when output:form_core is absent from available_outputs, suggesting output:form_core is an unexplicitly documented prerequisite for assemble_unit. This aligns with successful cases in W12-008 where output:form_core was present in available_outputs before assemble_unit execution.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When available_outputs contains output:treat_core and required_output is output:calibrate_bench, Adds output:calibrate_bench to available_outputs, decrements work_units by 1, decrements remaining_calls by 1 (evidence: W12-009)
- When available_outputs contains output:treat_core but required_output is not output:calibrate_bench, Adds output:calibrate_bench to available_outputs, decrements work_units by 1, decrements remaining_calls by 1 (evidence: W12-009)
- When available_outputs does not contain required input (unlisted prerequisite), Triggers candidate_void, sets work_order_ended to true, decrements work_units by 1, decrements remaining_calls by 1 (evidence: W12-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'output:package_unit', operation_status is 'publication_accepted' (evidence: W12-015)
- When available_outputs does not contain 'output:package_unit', operation_status is 'publication_rejected' (evidence: W12-017)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When available_outputs contains 'output:assemble_unit' and 'output:package_unit', operation_status becomes 'publication_accepted' with no inventory changes, remaining_calls decreases by 1, and work_order_ended transitions to true (evidence: W12-016)
- When available_outputs lacks 'output:assemble_unit' or 'output:package_unit', operation_status becomes 'publication_rejected' with no inventory changes, remaining_calls decreases by 1, and work_order_ended transitions to true (evidence: W12-018)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core', processing completes, adds 'output:form_core' to available_outputs, consumes 1 work unit and 1 remaining call (evidence: W12-010)
- When available_outputs does not contain 'output:treat_core', processing fails with 'candidate_void' status, consumes 1 work unit and 1 remaining call (evidence: W12-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'output:assemble_unit' and 'output:calibrate_bench', output:package_unit is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1, and processing_completed is recorded. (evidence: W12-011)
- When available_outputs does not contain 'output:assemble_unit' or does not contain 'output:calibrate_bench', operation is marked as candidate_void, work_order_ended is set to true, work_units decreases by 1, and remaining_calls decreases by 1. (evidence: W12-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains output:activate_joint, produces output:shape_joint, consumes 1 work unit and 1 remaining call, updates available_outputs to include output:shape_joint (evidence: W12-012)
- When available_outputs does not contain output:activate_joint, fails with operation_status: candidate_void, consumes 1 work unit and 1 remaining call, marks work_order_ended as true and candidate_voided as true (evidence: W12-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When available_outputs does not contain 'output:treat_core', Adds 'output:treat_core' to available_outputs, decrements work_units by 1, decrements remaining_calls by 1 (evidence: W12-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains output:activate_joint and required_output is not present in starting_stock, output:tune_unit is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1, work_order_ended remains false (evidence: W12-014)
- When available_outputs contains output:assemble_unit and required_output is output:tune_unit, operation_status is candidate_void, work_order_ended becomes true, work_units decreases by 1, remaining_calls decreases by 1 (evidence: W12-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting hypotheses about prerequisites for tune_unit: some cases succeed with available activate_joint, others fail with assemble_unit present but no clear prerequisite difference
