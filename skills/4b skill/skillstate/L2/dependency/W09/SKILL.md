# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When available_outputs contains 'starting_stock' and work_units >= 1, add 'output:activate_joint' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: W09-007)

The effect is unknown when no single branch applies.

### Unresolved

- The exact minimum work_units requirement for 'activate_joint' remains uncertain due to a case where work_units dropped to 21 after activation, contradicting the hypothesis of 24. The data does not explicitly label this as a failure, leaving the precise threshold unresolved.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains 'output:assemble_unit', add 'output:assemble_unit' to available_outputs, consume 1 work_unit and 1 remaining_call (evidence: W09-008)
- When available_outputs does not contain 'output:assemble_unit', operation_status: candidate_void, no changes to state (evidence: W09-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes between W09-001 and W09-008 for 'assemble_unit' when required_output is 'product-luma' (O2).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When available_outputs does not include 'output:calibrate_bench' and work_units >= 1, produce 'output:calibrate_bench', consume 1 work_unit, add 'output:calibrate_bench' to available_outputs (evidence: W09-009)
- When available_outputs includes 'output:calibrate_bench' and work_units >= 1, candidate_void: missing_processing_prerequisite (evidence: W09-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes between W09-002 (candidate_void) and W09-009 (processing_completed) for 'calibrate_bench' when required_output is 'output:calibrate_bench' and available_outputs already include it.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When required_output == 'delivered' and available_outputs contains 'output:form_core' and 'output:assemble_unit', operation_status: publication_accepted, work_units: -5, remaining_calls: -1, work_order_ended: true (evidence: W09-015)
- When required_output == 'delivered' and (available_outputs missing 'output:form_core' or available_outputs missing 'output:assemble_unit'), operation_status: publication_rejected, work_units: -6, remaining_calls: -1, work_order_ended: true (evidence: W09-017)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'deliver' action when required_output is 'delivered' but starting_stock differs across work orders (O1/O2/O3 vs O4).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When required_output in available_outputs and required_output in starting_stock, publication_accepted (evidence: W09-016)
- When required_output not in available_outputs or required_output not in starting_stock, publication_rejected (evidence: W09-018)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in W09-018 suggests acceptance rules may not strictly enforce presence of required_output, as some rejections occurred with available_outputs containing required_output.
- The tool description for finish_work_order lacks explicit acceptance criteria, making it ambiguous whether required_output must be fully validated before submission.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When output:treat_core in available_outputs, added:output:form_core, delta:work_units:-1, delta:remaining_calls:-1, status:processing_completed (evidence: W09-010)
- When output:treat_core not in available_outputs, status:candidate_void, delta:work_units:-1, delta:remaining_calls:-1, added:output:activate_joint, added:output:shape_joint (evidence: W09-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When required_output == 'output:package_unit' AND available_outputs DOES NOT CONTAIN 'output:assemble_unit' AND available_outputs DOES NOT CONTAIN 'output:calibrate_bench' AND available_outputs DOES NOT CONTAIN 'output:treat_core', status:candidate_void, work_units:-1, remaining_calls:-1, candidate_voided:True (evidence: W09-004)
- When required_output == 'output:package_unit' AND available_outputs CONTAINS 'output:assemble_unit' AND available_outputs CONTAINS 'output:calibrate_bench' AND available_outputs CONTAINS 'output:treat_core', status:processing_completed, available_outputs:+output:package_unit, work_units:-1, remaining_calls:-1 (evidence: W09-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'treat_core', add 'output:shape_joint' to available_outputs, consume 1 work_unit, reduce remaining_calls by 1 (evidence: W09-012)
- When available_outputs does not contain 'treat_core', set candidate_voided to true, set work_order_ended to true, consume 3 work_units, reduce remaining_calls by 1 (evidence: W09-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between W09-005 and W09-012: 'shape_joint' fails when 'treat_core' is present but succeeds when it is not, indicating ambiguity in prerequisite enforcement.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When required_output == 'output:treat_core' and work_units >= 1, added: ['output:treat_core'], delta: {work_units: -1, remaining_calls: -1} (evidence: W09-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:form_core' and 'output:shape_joint', processing_completed (evidence: W09-014)
- When available_outputs does not contain 'output:form_core' or 'output:shape_joint', candidate_void (evidence: W09-006)

The effect is unknown when no single branch applies.
