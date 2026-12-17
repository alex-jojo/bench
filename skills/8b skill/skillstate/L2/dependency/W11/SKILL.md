# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When required_output == 'output:activate_joint' and 'output:activate_joint' not in available_outputs, add 'output:activate_joint' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1 (evidence: W11-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains 'output:form_core' and 'output:treat_core' and required_output is 'output:assemble_unit', add 'output:assemble_unit' to available_outputs, deduct 1 work_unit and 1 remaining_call (evidence: W11-009)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about alternative dependencies or hidden constraints not observed in examples. The cross_feedback counterexample failed due to missing 'output:form_core', confirming the hypothesis. Prerequisites are necessary but not sufficient; other factors may influence success.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When required_output == 'output:calibrate_bench' and available_outputs contains 'output:activate_joint' and available_outputs contains 'output:shape_joint', add 'output:calibrate_bench' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: W11-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'output:assemble_unit' and 'output:package_unit' and 'output:tune_unit' and 'output:form_core' and 'output:treat_core' and 'output:activate_joint' and 'output:calibrate_bench' and 'output:shape_joint' and 'output:tune_unit', publication_accepted with work_order_ended set to true and remaining_calls reduced by 1 (evidence: W11-016)
- When available_outputs does not contain 'output:assemble_unit' or 'output:package_unit' or 'output:tune_unit' or 'output:form_core' or 'output:treat_core' or 'output:activate_joint' or 'output:calibrate_bench' or 'output:shape_joint' or 'output:tune_unit', publication_rejected with work_order_ended set to true and remaining_calls reduced by 1 (evidence: W11-018)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When available_outputs contains 'output:activate_joint', 'output:calibrate_bench', 'output:shape_joint', and 'output:tune_unit', and required_output is 'product-orion', publication_accepted, work_order_ended becomes true, remaining_calls decreases by 1, and work_units remain unchanged (evidence: W11-017)
- When available_outputs contains 'output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', and 'output:treat_core', and required_output is 'product-orion', publication_rejected, work_order_ended becomes true, remaining_calls decreases by 1, and work_units remain unchanged (evidence: W11-019)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core' and required_output is 'output:form_core', execute 'form_core' to produce 'output:form_core', consume 1 work unit and 1 call, add 'output:form_core' to available_outputs (evidence: W11-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core', and 'output:tune_unit', add 'output:package_unit' to available_outputs, consume 1 work unit and 1 call (evidence: W11-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint' and required_output is 'output:shape_joint', add 'output:shape_joint' to available_outputs, work_units -= 1, remaining_calls -= 1 (evidence: W11-013)
- When available_outputs does not contain 'output:activate_joint' and required_output is 'output:shape_joint', operation_status = candidate_void, work_units -= 1, remaining_calls -= 1, work_order_ended = true (evidence: W11-005)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for shape_joint may include additional inputs not explicitly documented in the tool description, as the failure in W11-005 could not be definitively attributed to known outputs like 'output:activate_joint'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When available_outputs does not contain 'output:treat_core' and required_output is 'output:treat_core', add 'output:treat_core' to available_outputs, consume 1 work unit and 1 remaining call (evidence: W11-014)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'treat_core' when 'output:treat_core' is already present in available_outputs (bucket W11-006). The recorded result (candidate_void) takes precedence, but no explicit rule differentiates this case from successful execution. The action may fail if the output is already present, but this scenario lacks sufficient evidence to form a deterministic rule.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When required_output == 'output:tune_unit' and 'output:tune_unit' not in available_outputs, add 'output:tune_unit' to available_outputs, consume 1 work_unit and 1 remaining_call (evidence: W11-015)

The effect is unknown when no single branch applies.

### Unresolved

- The failure case (W11-007) indicates a missing prerequisite, but no explicit dependency is listed in tool descriptions. The rule assumes success when 'output:tune_unit' is not present, based on majority of successful cases.
