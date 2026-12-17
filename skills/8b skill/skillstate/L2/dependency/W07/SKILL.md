# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When required_output == 'output:activate_joint' and work_units >= 1 and remaining_calls >= 1, add 'output:activate_joint' to available_outputs, subtract 1 from work_units and remaining_calls (evidence: W07-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When required_output == 'output:assemble_unit' and available_outputs contains ['output:activate_joint', 'output:form_core', 'output:shape_joint', 'output:treat_core'] and work_units >= 1 and remaining_calls >= 1, add 'output:assemble_unit' to available_outputs, subtract 1 from work_units, subtract 1 from remaining_calls, set operation_status to 'processing_completed' (evidence: W07-008)
- When required_output == 'output:assemble_unit' and (available_outputs does not contain 'output:form_core' or available_outputs does not contain 'output:shape_joint'), set candidate_voided to true, subtract 1 from remaining_calls, subtract 1 from work_units, set operation_status to 'candidate_void' (evidence: W07-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When required_output == "output:calibrate_bench" and "output:calibrate_bench" not in available_outputs, call calibrate_bench, adding "output:calibrate_bench" to available_outputs, consuming 1 work unit and 1 remaining call, with operation_status: processing_completed (evidence: W07-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'output:package_unit' and 'output:assemble_unit' and 'output:tune_unit', publication_accepted with work_order_ended = true, remaining_calls = -1 (evidence: W07-015)
- When available_outputs does not contain 'output:package_unit', publication_rejected with work_order_ended = true, remaining_calls = -1 (evidence: W07-017)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisite for publication_rejection in W07-017 remains uncertain despite the presence of 'output:assemble_unit' and 'output:tune_unit' in pre-call states. The absence of 'output:package_unit' is the only consistent differentiator between accepted and rejected outcomes.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When available_outputs contains 'output:tune_unit' and 'output:package_unit' and 'output:assemble_unit' and 'output:form_core' and 'output:shape_joint' and 'output:activate_joint' and 'output:calibrate_bench', publication_accepted (evidence: W07-016)
- When available_outputs does not contain 'output:tune_unit' or 'output:package_unit' or 'output:assemble_unit' or 'output:form_core' or 'output:shape_joint' or 'output:activate_joint' or 'output:calibrate_bench', publication_rejected (evidence: W07-018)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core' and required_output is not 'output:form_core', add 'output:form_core' to available_outputs, deduct 1 work_unit and 1 remaining_call (evidence: W07-010)
- When available_outputs does not contain 'output:treat_core' and required_output is not 'output:form_core', operation_status is 'candidate_void', deduct 1 work_unit and 1 remaining_call (evidence: W07-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When required_output == 'output:package_unit' and 'package_unit' in tools and work_units >= 1 and remaining_calls >= 1, add 'output:package_unit' to available_outputs, subtract 1 from work_units, subtract 1 from remaining_calls (evidence: W07-011)
- When required_output == 'output:package_unit' and 'package_unit' in tools and work_units >= 1 and remaining_calls >= 1 and 'calibrate_bench' in available_outputs, add 'output:package_unit' to available_outputs, subtract 1 from work_units, subtract 1 from remaining_calls (evidence: W07-011)

The effect is unknown when no single branch applies.

### Unresolved

- The failure in bucket W07-004 suggests an unobserved dependency or operational anomaly, but recorded results prioritize successful executions. The presence of 'output:tune_unit' and 'output:calibrate_bench' in pre-call inventory is confirmed, yet the failure indicates an unaccounted factor beyond documented prerequisites.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint' and required_output is 'output:shape_joint', produce 'output:shape_joint', consume 1 work_unit and 1 remaining_call (evidence: W07-012)
- When available_outputs does not contain 'output:activate_joint' and required_output is 'output:shape_joint', result in candidate_void, consume 1 work_unit and 1 remaining_call (evidence: W07-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When required_output == 'output:treat_core' and 'output:treat_core' not in available_outputs and work_units >= 1 and remaining_calls >= 1, add 'output:treat_core' to available_outputs, reduce work_units by 1, reduce remaining_calls by 1 (evidence: W07-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When required_output == 'output:tune_unit' and 'output:tune_unit' not in before_outputs, add 'output:tune_unit' to available_outputs, consume 1 work_unit and 1 remaining_call (evidence: W07-014)
- When required_output == 'output:tune_unit' and 'output:tune_unit' in before_outputs, operation fails with candidate_void status (evidence: W07-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'tune_unit' when 'output:tune_unit' is absent in before_outputs: success in some cases (W07-014) and failure in others (W07-006). The discrepancy may stem from unobserved prerequisites or work_order-specific conditions not captured in the provided data.
