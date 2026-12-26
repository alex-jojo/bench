# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When available_outputs contains output:form_core and output:treat_core and work_units >= 1 and remaining_calls >= 1, produce output:activate_joint, decrement work_units by 1, decrement remaining_calls by 1, add output:activate_joint to available_outputs (evidence: W04-007)
- When available_outputs contains output:calibrate_bench and output:tune_unit and work_units >= 1 and remaining_calls >= 1, produce output:activate_joint, decrement work_units by 1, decrement remaining_calls by 1, add output:activate_joint to available_outputs (evidence: W04-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains output:form_core and output:treat_core and output:shape_joint, processing_completed with output:assemble_unit added to available_outputs, consuming 1 work unit and 1 remaining call (evidence: W04-008)
- When available_outputs contains output:form_core and output:treat_core but not output:shape_joint, candidate_void with work_order_ended set to true, consuming 1 work unit and 1 remaining call (evidence: W04-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When available_outputs does not contain 'output:calibrate_bench' and work_units >= 1 and remaining_calls >= 1, Adds 'output:calibrate_bench' to available_outputs, decrements work_units by 1 and remaining_calls by 1 (evidence: W04-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains output:form_core, output:treat_core, output:calibrate_bench, output:assemble_unit, and output:package_unit, operation_status is publication_accepted, work_order_ended becomes true, remaining_calls decreases by 1 (evidence: W04-015)
- When available_outputs lacks output:package_unit, operation_status is publication_rejected, work_order_ended becomes true, remaining_calls decreases by 1 (evidence: W04-017)

The effect is unknown when no single branch applies.

### Unresolved

- Whether additional outputs beyond form_core, treat_core, calibrate_bench, assemble_unit, and package_unit are required for deliver success
- Whether the absence of other outputs (e.g., output:tune_unit) could also cause rejection

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When required_output == 'product-solis' && available_outputs contains 'output:form_core' && available_outputs contains 'output:treat_core' && available_outputs contains 'output:shape_joint', operation_status becomes 'publication_accepted' (evidence: W04-016)
- When required_output == 'product-luma' && available_outputs contains 'output:form_core' && available_outputs contains 'output:treat_core' && available_outputs contains 'output:assemble_unit', operation_status becomes 'publication_accepted' (evidence: W04-016)
- When required_output == 'product-solis' && available_outputs contains 'output:form_core' && available_outputs contains 'output:treat_core' && available_outputs does not contain 'output:shape_joint', operation_status becomes 'publication_rejected' (evidence: W04-018)
- When required_output == 'product-luma' && available_outputs contains 'output:form_core' && available_outputs contains 'output:treat_core' && available_outputs does not contain 'output:assemble_unit', operation_status becomes 'publication_rejected' (evidence: W04-018)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty exists when required_output is not product-solis or product-luma, or when available_outputs include other combinations not explicitly tested in the provided buckets.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs does not include output:form_core and remaining_calls > 0 and work_units > 0, output:form_core is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: W04-010)
- When available_outputs includes output:calibrate_bench and output:tune_unit and remaining_calls > 0 and work_units > 0, operation_status is candidate_void, work_units decreases by 1, remaining_calls decreases by 1, available_outputs are removed (evidence: W04-003)

The effect is unknown when no single branch applies.

### Unresolved

- The missing prerequisite in W04-003 is not explicitly identified in the available_outputs or other state factors, making it impossible to distinguish from successful cases based on the provided data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'output:assemble_unit' and 'output:tune_unit', Adds 'output:package_unit' to available_outputs. Decrements work_units and remaining_calls by 1. Operation status is 'processing_completed'. (evidence: W04-011)
- When available_outputs does not contain 'output:assemble_unit' or does not contain 'output:tune_unit', Operation status is 'candidate_void'. No changes to available_outputs. Decrements remaining_calls by 1. (evidence: W04-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains output:activate_joint, add output:shape_joint to available_outputs; consume 1 work unit; decrement remaining_calls by 1; mark operation as processing_completed (evidence: W04-012)
- When available_outputs does not contain output:activate_joint, mark work_order as candidate_void; end work_order; consume 1 work unit; decrement remaining_calls by 1 (evidence: W04-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When required_output == 'output:treat_core' && available_outputs does not include 'output:treat_core' && work_units >= 1 && remaining_calls >= 1, available_outputs adds 'output:treat_core', work_units decreases by 1, remaining_calls decreases by 1 (evidence: W04-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:calibrate_bench', Adds 'output:tune_unit' to available_outputs, decrements work_units by 1, decrements remaining_calls by 1, and marks operation as processing_completed. (evidence: W04-014)
- When available_outputs does not contain 'output:calibrate_bench', Marks operation as candidate_void, ends work_order, decrements work_units by 1, decrements remaining_calls by 1. (evidence: W04-006)

The effect is unknown when no single branch applies.
