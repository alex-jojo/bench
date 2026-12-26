# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When work_order_ended is false and remaining_calls > 0 and work_units > 0, Adds output:activate_joint to available_outputs, decreases remaining_calls by 1, decreases work_units by 1 (evidence: W11-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains 'output:form_core' or 'output:treat_core' and work_units >= 1, produce 'output:assemble_unit', decrement work_units by 1, decrement remaining_calls by 1 (evidence: W11-009)

The effect is unknown when no single branch applies.

### Unresolved

- The failure in bucket W11-001 (status: candidate_void) occurred despite 'output:treat_core' being available in most cases. The tool's required inputs are unspecified, and the hypothesis of missing prerequisites is contradicted by counterexamples where 'output:treat_core' was present. The exact cause of failure remains uncertain due to lack of explicit input requirements for 'assemble_unit'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When available_outputs contains 'output:shape_joint', Adds 'output:calibrate_bench' to available_outputs, decrements remaining_calls by 1, and decrements work_units by 1. (evidence: W11-010)
- When available_outputs does not contain 'output:shape_joint', Marks work_order_ended as true, sets candidate_voided to true, decrements remaining_calls by 1, and decrements work_units by 1. (evidence: W11-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs includes output:assemble_unit, output:calibrate_bench, output:form_core, output:package_unit, output:treat_core, and output:tune_unit, operation_status is publication_accepted, work_order_ended becomes true, remaining_calls decreases by 1, and no new outputs are added (evidence: W11-016)
- When available_outputs lacks output:assemble_unit, output:calibrate_bench, output:form_core, output:package_unit, output:treat_core, or output:tune_unit, operation_status is publication_rejected, work_order_ended becomes true, remaining_calls decreases by 1, and no new outputs are added (evidence: W11-018)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When required_output == 'product-orion' && available_outputs contains 'output:activate_joint' && available_outputs contains 'output:calibrate_bench' && available_outputs contains 'output:shape_joint' && available_outputs contains 'output:tune_unit', operation_status becomes 'publication_accepted', work_order_ended becomes true, remaining_calls decreases by 1 (evidence: W11-017)
- When required_output == 'product-orion' && available_outputs does not contain 'output:activate_joint' || available_outputs does not contain 'output:calibrate_bench' || available_outputs does not contain 'output:shape_joint' || available_outputs does not contain 'output:tune_unit', operation_status becomes 'publication_rejected', work_order_ended becomes true, remaining_calls decreases by 1 (evidence: W11-019)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs does not include output:form_core and required_output is output:form_core, produce output:form_core, consume 1 work unit, consume 1 call, add output:form_core to available_outputs (evidence: W11-011)
- When available_outputs includes output:form_core and required_output is output:form_core, no action needed, work_order_ended remains false (evidence: W11-011)

The effect is unknown when no single branch applies.

### Unresolved

- W11-003: form_core failed with candidate_void despite available_outputs containing output:activate_joint, output:calibrate_bench, output:shape_joint, output:tune_unit but not output:treat_core. No explicit input requirement in tool description, but failure suggests potential hidden prerequisite not reflected in provided data

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'output:assemble_unit', 'output:tune_unit', and 'output:treat_core', operation_status is 'processing_completed', 'output:package_unit' is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1 (evidence: W11-012)
- When available_outputs lacks 'output:assemble_unit' or 'output:tune_unit' or 'output:treat_core', operation_status is 'candidate_void', 'work_order_ended' becomes true, remaining_calls decreases by 1, work_units decreases by 1 (evidence: W11-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint', produces 'output:shape_joint', consumes 1 work unit, decrements remaining_calls by 1 (evidence: W11-013)
- When available_outputs does not contain 'output:activate_joint', operation fails with 'candidate_void', consumes 1 work unit, decrements remaining_calls by 1 (evidence: W11-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When available_outputs does not include output:treat_core and work_units >= 1 and work_order_ended is false, available_outputs adds output:treat_core, work_units decreases by 1, remaining_calls decreases by 1 (evidence: W11-014)
- When available_outputs includes output:treat_core or work_units < 1 or work_order_ended is true, no change to available_outputs, work_units, or remaining_calls (evidence: W11-006)

The effect is unknown when no single branch applies.

### Unresolved

- The failure in W11-006 may stem from resource limits (work_units) or unobserved prerequisites, but the evidence does not confirm output:form_core as a necessary input.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:activate_joint' and 'output:calibrate_bench', produce 'output:tune_unit', decrement work_units by 1, decrement remaining_calls by 1 (evidence: W11-015)
- When available_outputs contains 'output:activate_joint' but not 'output:calibrate_bench', operation_status is 'candidate_void', work_order_ended is true, work_units decremented by 1, remaining_calls decremented by 1 (evidence: W11-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'tune_unit' when 'output:activate_joint' is present in available_outputs. One case resulted in 'processing_completed' with 'output:tune_unit' produced (buckets: W11-015) when 'output:calibrate_bench' was also present, while another resulted in 'candidate_void' with work_order_ended (bucket: W11-007) when 'output:calibrate_bench' was absent. The difference in outcomes aligns with the presence of 'output:calibrate_bench' as a prerequisite, but this dependency is not explicitly stated in the provided pre-action state facts or tool descriptions. The recorded results suggest an unrecorded prerequisite or environmental factor may be involved.
