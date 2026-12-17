# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When required_output == 'output:activate_joint' and work_order_id matches opening.initial.work_order_id and remaining_calls > 0 and work_units > 0, add 'output:activate_joint' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: W08-008)

The effect is unknown when no single branch applies.

### Unresolved

- The skill description notes one instance of candidate_void outcome without clear cause. While 4/5 cases show successful output generation, the void status in one case remains unexplained and unresolved.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains 'output:activate_joint', 'output:form_core', 'output:shape_joint', and 'output:treat_core' and remaining_calls > 0 and work_units > 0, add 'output:assemble_unit' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, operation_status becomes 'processing_completed' (evidence: W08-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When required_output == 'output:calibrate_bench' and available_outputs contains all of ['output:activate_joint', 'output:form_core', 'output:shape_joint', 'output:treat_core'], produce 'output:calibrate_bench', consume 1 work unit and 1 call, add 'output:calibrate_bench' to available_outputs (evidence: W08-010)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'calibrate_bench' in bucket W08-002 suggest uncertainty about prerequisite requirements. The failure case indicates missing_processing_prerequisite, but tool description does not specify inputs. Evidence from successful cases (W08-010) shows consistent resource consumption and output generation, but the failure case remains unexplained by available data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'output:package_unit' and action is 'deliver', publication_accepted with remaining_calls -1 and work_order_ended set to true (evidence: W08-016)
- When available_outputs does not contain 'output:package_unit' and action is 'deliver', publication_rejected with remaining_calls -1 and work_order_ended set to true (evidence: W08-018)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about other potential dependencies not tested in the provided buckets.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When available_outputs contains all required_output dependencies including 'output:tune_unit' and 'output:package_unit', publication_accepted with work_order_ended = true and remaining_calls reduced by 1 (evidence: W08-017)
- When available_outputs lacks 'output:tune_unit' or 'output:package_unit', publication_rejected with work_order_ended = true and remaining_calls reduced by 1 (evidence: W08-019)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about unobserved dependencies beyond 'tune_unit' and 'package_unit' affecting product-nova acceptance.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When required_output == 'output:form_core' and 'output:form_core' not in available_outputs and work_units >= 1 and remaining_calls >= 1, add 'output:form_core' to available_outputs, consume 1 work_unit, decrement remaining_calls by 1 (evidence: W08-011)

The effect is unknown when no single branch applies.

### Unresolved

- The failure case (W08-003) suggests a potential prerequisite misidentification, but the majority of successful cases (W08-011) show consistent processing outcomes. The exact prerequisite for success remains unspecified in the data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When submission_tool == 'deliver' and required_output == 'output:package_unit' and available_outputs contains 'output:treat_core' and available_outputs contains 'output:activate_joint' and available_outputs contains 'output:shape_joint' and available_outputs contains 'output:form_core' and available_outputs contains 'output:assemble_unit' and available_outputs contains 'output:tune_unit', add 'output:package_unit' to available_outputs, consume 1 work_unit and 1 call (evidence: W08-012)
- When submission_tool == 'finish_work_order' and required_output == 'output:package_unit' and available_outputs contains 'output:treat_core' and available_outputs contains 'output:activate_joint' and available_outputs contains 'output:shape_joint' and available_outputs contains 'output:form_core' and available_outputs contains 'output:assemble_unit' and available_outputs contains 'output:tune_unit', result in 'candidate_void' status, consume 1 work_unit and 1 call (evidence: W08-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint' and required_output is 'output:shape_joint', produce 'output:shape_joint', consume 1 work_unit and 1 remaining_call (evidence: W08-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When available_outputs does not contain 'output:treat_core' and required_output is 'output:treat_core', add 'output:treat_core' to available_outputs, consume 1 work_unit, reduce remaining_calls by 1, and mark operation as processing_completed (evidence: W08-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'calibrate_bench', add 'output:tune_unit' to available_outputs, consume 1 work_unit and 1 remaining_call (evidence: W08-015)
- When available_outputs does not contain 'calibrate_bench', operation status 'candidate_void', consume 1 work_unit and 1 remaining_call (evidence: W08-007)

The effect is unknown when no single branch applies.
