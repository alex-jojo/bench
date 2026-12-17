# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When required_output == 'output:activate_joint' and 'output:activate_joint' not in available_outputs, add 'output:activate_joint' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1, set operation_status to 'processing_completed' (evidence: W09-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains 'output:form_core' and 'output:treat_core', add 'output:assemble_unit' to available_outputs, consume 1 work unit and 1 call (evidence: W09-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When required_output != 'output:calibrate_bench' and 'output:activate_joint' in available_outputs, produce 'output:calibrate_bench', consume 1 work_unit and 1 remaining_call (evidence: W09-009)
- When required_output == 'output:calibrate_bench' and 'output:activate_joint' in available_outputs, fail with 'missing_processing_prerequisite', consume 1 work_unit and 1 remaining_call (evidence: W09-002)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of 'output:activate_joint' is necessary but not sufficient for success; other prerequisites may exist but are not explicitly documented in training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'output:package_unit' and required_output is 'delivered', publication_accepted with remaining_calls -1 and work_order_ended true (evidence: W09-015)
- When available_outputs does not contain 'output:package_unit' and required_output is 'delivered', publication_rejected with remaining_calls -1 and work_order_ended true (evidence: W09-017)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When available_outputs contains all required outputs for required_output and work_order_ended is false, operation_status: publication_accepted, work_order_ended: true, remaining_calls: -1, available_outputs: removed [all outputs] (evidence: W09-016)
- When available_outputs is missing at least one required output for required_output and work_order_ended is false, operation_status: publication_rejected, work_order_ended: true, remaining_calls: -1, available_outputs: removed [all outputs] (evidence: W09-018)

The effect is unknown when no single branch applies.

### Unresolved

- The exact required outputs for product-luma and product-vela are inferred from bucket evidence but not explicitly listed in the rule. The rule assumes all required outputs are present if available_outputs includes the necessary components, but the specific components vary by product type.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core', add 'output:form_core' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: W09-010)
- When available_outputs does not contain 'output:treat_core', mark as candidate_void, decrease work_units by 1, decrease remaining_calls by 1 (evidence: W09-003)

The effect is unknown when no single branch applies.

### Unresolved

- The necessity of 'output:treat_core' as a direct prerequisite is supported by 11 successful cases, but the failure in W09-003 may involve unobserved factors. Other outputs like 'output:activate_joint' or 'output:shape_joint' do not consistently correlate with success or failure.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'output:tune_unit', add 'output:package_unit' to available_outputs, consume 1 work unit and 1 remaining call (evidence: W09-011)
- When available_outputs does not contain 'output:tune_unit', result in candidate_void status, consume 1 work unit and 1 remaining call (evidence: W09-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint', produce 'output:shape_joint', consume 1 work unit and 1 call (evidence: W09-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When required_output == 'output:treat_core' && available_outputs does not contain 'output:treat_core' && work_units >= 1 && remaining_calls >= 1, add 'output:treat_core' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: W09-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:form_core' and 'output:assemble_unit' and 'output:treat_core', add 'output:tune_unit' to available_outputs; consume 1 work unit and 1 call (evidence: W09-014)
- When available_outputs does not contain 'output:form_core' or 'output:assemble_unit' or 'output:treat_core', operation fails with 'candidate_void' status; consume 1 work unit and 1 call (evidence: W09-006)

The effect is unknown when no single branch applies.
