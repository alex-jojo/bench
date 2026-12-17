# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When available_outputs contains 'output:form_core' and available_outputs contains 'output:treat_core', operation_status: processing_completed; added: ['output:activate_joint']; remaining_calls: -1; work_units: -1 (evidence: W04-007)
- When available_outputs does not contain 'output:form_core' or available_outputs does not contain 'output:treat_core', operation_status: candidate_void; removed: ['output:calibrate_bench', 'output:treat_core', 'output:tune_unit']; remaining_calls: -1; work_units: -1 (evidence: W04-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When required_output == 'output:assemble_unit' and 'output:form_core' in available_outputs and 'output:treat_core' in available_outputs, execute assemble_unit, consuming 1 work unit and 1 remaining call. available_outputs adds 'output:assemble_unit'. (evidence: W04-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in bucket W04-002 shows 'assemble_unit' failed despite 'output:form_core' and 'output:treat_core' in available_outputs. The failure may indicate an unobserved prerequisite or tool-specific condition not captured in the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When required_output == 'output:calibrate_bench' and available_outputs does not contain 'output:calibrate_bench' and work_units >= 1 and remaining_calls >= 1, add 'output:calibrate_bench' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: W04-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'output:treat_core' and 'output:form_core' and 'output:calibrate_bench' and 'output:package_unit' and required_output == 'delivered' and work_order_ended == false, operation_status is publication_accepted, remaining_calls decreases by 1, work_order_ended becomes true (evidence: W04-015)
- When available_outputs contains 'output:treat_core' and 'output:form_core' and 'output:calibrate_bench' but not 'output:package_unit' and required_output == 'delivered' and work_order_ended == false, operation_status is publication_rejected, remaining_calls decreases by 1, work_order_ended becomes true (evidence: W04-017)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of 'output:package_unit' as a required output for 'deliver' is inferred from the contrast between accepted and rejected cases, but no explicit training triple directly states this dependency. The skill remains uncertain about whether other outputs or conditions might also be prerequisites.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When required_output == 'product-solis' and 'output:activate_joint' in available_outputs and 'output:form_core' in available_outputs and 'output:shape_joint' in available_outputs and 'output:treat_core' in available_outputs, publication_accepted (evidence: W04-016)
- When required_output == 'product-luma' and 'output:assemble_unit' in available_outputs and 'output:form_core' in available_outputs and 'output:shape_joint' in available_outputs and 'output:treat_core' in available_outputs, publication_accepted (evidence: W04-016)
- When required_output == 'product-solis' and ('output:assemble_unit' not in available_outputs or 'output:package_unit' not in available_outputs), publication_rejected (evidence: W04-018)
- When required_output == 'product-luma' and ('output:assemble_unit' not in available_outputs or 'output:package_unit' not in available_outputs), publication_rejected (evidence: W04-018)

The effect is unknown when no single branch applies.

### Unresolved

- The exact required outputs for product-solis and product-luma may vary based on hidden acceptance criteria not explicitly stated in the training data. The rule assumes that 'assemble_unit' and 'package_unit' are critical for product-luma, while 'activate_joint' and 'shape_joint' are critical for product-solis, based on observed outcomes.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core' and remaining_calls > 0 and work_units > 0, add 'output:form_core' to available_outputs, subtract 1 from work_units, subtract 1 from remaining_calls (evidence: W04-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'output:formed_core', 'output:treated_core', and 'output:calibrated_fixture', and remaining_calls >= 1, and work_units >= 1, add 'output:package_unit' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: W04-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint' and 'output:form_core' and 'output:treat_core', add 'output:shape_joint' to available_outputs, subtract 1 work_unit and 1 remaining_call (evidence: W04-005, W04-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When required_output == 'output:treat_core' && work_units >= 1 && remaining_calls >= 1, add 'output:treat_core' to available_outputs; subtract 1 from work_units and remaining_calls (evidence: W04-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When required_output == "output:tune_unit" && work_units >= 1 && remaining_calls >= 1 && available_outputs does not contain "output:tune_unit" && (before_outputs does not contain "output:calibrate_bench" || before_outputs contains "output:calibrate_bench"), add "output:tune_unit" to available_outputs, decrease work_units by 1, decrease remaining_calls by 1, set operation_status to "processing_completed" (evidence: W04-014)
- When required_output == "output:tune_unit" && work_units >= 1 && remaining_calls >= 1 && available_outputs contains "output:tune_unit", decrease work_units by 1, decrease remaining_calls by 1, set operation_status to "processing_completed" (evidence: W04-014)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about the exact prerequisites for successful execution. While the majority of cases show reliable production of "output:tune_unit" with sufficient resources, the single failure case (W04-006) suggests potential edge conditions not fully explained by the training data.
