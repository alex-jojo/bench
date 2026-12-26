# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When available_outputs does not contain 'output:activate_joint' and required_output is 'output:activate_joint' or required_output is a product that requires 'output:activate_joint' in its acceptance rule, Adds 'output:activate_joint' to available_outputs, decrements work_units by 1, and decrements remaining_calls by 1. (evidence: W01-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains at least one of [output:form_core, output:shape_joint, output:treat_core, output:calibrate_bench, output:activate_joint], produces output:assemble_unit, consumes 1 work unit, reduces remaining_calls by 1, adds output:assemble_unit to available_outputs (evidence: W01-007)
- When available_outputs lacks all of [output:form_core, output:shape_joint, output:treat_core, output:calibrate_bench, output:activate_joint], operation_status becomes candidate_void, work_order_ended is true, consumes 1 work unit, reduces remaining_calls by 1 (evidence: W01-001)

The effect is unknown when no single branch applies.

### Unresolved

- The explicit prerequisites for assemble_unit are not stated in its tool description, making the success/failure conditions inferred rather than directly verifiable. The distinction between foundational components (e.g., form_core, shape_joint, treat_core) and their absence remains partially unresolved due to lack of explicit dependency definitions in the tool's metadata.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When required_output == 'output:calibrate_bench' && available_outputs does not include 'output:calibrate_bench' && work_units >= 1 && remaining_calls >= 1, available_outputs adds 'output:calibrate_bench', work_units decreases by 1, remaining_calls decreases by 1 (evidence: W01-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'output:package_unit', operation_status is 'publication_accepted' (evidence: W01-014)
- When available_outputs does not contain 'output:package_unit', operation_status is 'publication_rejected' (evidence: W01-016)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When required_output == 'product-luma' && 'output:assemble_unit' in available_outputs, operation_status = 'publication_accepted'; work_order_ended = true; remaining_calls -= 1; no outputs removed (evidence: W01-015)
- When required_output == 'product-nova' && 'output:assemble_unit' in available_outputs && 'output:tune_unit' in available_outputs, operation_status = 'publication_accepted'; work_order_ended = true; remaining_calls -= 1; no outputs removed (evidence: W01-015)
- When required_output == 'product-luma' && 'output:assemble_unit' not in available_outputs, operation_status = 'publication_rejected'; work_order_ended = true; remaining_calls -= 1; no outputs removed (evidence: W01-017)
- When required_output == 'product-nova' && ('output:assemble_unit' not in available_outputs || 'output:tune_unit' not in available_outputs), operation_status = 'publication_rejected'; work_order_ended = true; remaining_calls -= 1; no outputs removed (evidence: W01-017)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'product-nova' requires additional outputs beyond 'output:assemble_unit' and 'output:tune_unit' not explicitly listed in the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core', processing completes, adding 'output:form_core' to available_outputs, decrementing work_units by 1 and remaining_calls by 1 (evidence: W01-009)
- When available_outputs does not contain 'output:treat_core', operation is voided, marking work_order as ended, decrementing work_units by 1 and remaining_calls by 1 (evidence: W01-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'output:tune_unit', Adds 'output:package_unit' to available_outputs, decrements work_units by 1, decrements remaining_calls by 1, and marks operation as processing_completed. (evidence: W01-010)
- When available_outputs does not contain 'output:tune_unit', Marks operation as candidate_void, decrements remaining_calls by 1, decrements work_units by 1, and does not add new outputs. (evidence: W01-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint', Adds 'output:shape_joint' to available_outputs, decreases work_units by 1, decreases remaining_calls by 1, and does not end the work order. (evidence: W01-011)
- When available_outputs does not contain 'output:activate_joint', Marks work_order_ended as true, sets candidate_voided to true, decreases work_units by 1, decreases remaining_calls by 1, and removes 'output:form_core' from available_outputs. (evidence: W01-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When required_output == 'output:treat_core' && available_outputs does not contain 'output:treat_core' && work_units >= 1 && remaining_calls >= 1, add 'output:treat_core' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: W01-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:assemble_unit' and 'output:calibrate_bench', operation_status is 'processing_completed' and 'output:tune_unit' is added to available_outputs (evidence: W01-013)
- When available_outputs does not contain 'output:assemble_unit' or 'output:calibrate_bench', operation_status is 'candidate_void' and available_outputs is cleared (evidence: W01-005)

The effect is unknown when no single branch applies.
