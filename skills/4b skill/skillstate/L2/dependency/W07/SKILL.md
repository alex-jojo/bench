# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When required_output == 'output:activate_joint' and available_outputs contains nothing and work_units >= 1 and remaining_calls >= 1, add 'output:activate_joint' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, mark operation as 'processing_completed' (evidence: W07-007)
- When required_output == 'output:activate_joint' and available_outputs contains 'output:activate_joint' and work_units >= 1 and remaining_calls >= 1, no change to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, mark operation as 'processing_completed' (evidence: W07-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains all of ['output:activate_joint', 'output:form_core', 'output:shape_joint', 'output:treat_core'], processing_completed, added: ['output:assemble_unit'], removed: [], work_units: -1, remaining_calls: -1 (evidence: W07-008)
- When available_outputs missing at least one of ['output:activate_joint', 'output:form_core', 'output:shape_joint', 'output:treat_core'], candidate_void, operation_status: 'candidate_void', work_units: -1, remaining_calls: -1 (evidence: W07-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes between W07-001 (candidate_void) and W07-008 (processing_completed) resolved by prerequisite presence in available_outputs.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When available_outputs does not contain 'output:calibrate_bench', operation_status: candidate_void; work_units: -1; remaining_calls: -1; candidate_voided: true (evidence: W07-002)
- When available_outputs contains 'output:calibrate_bench', operation_status: processing_completed; work_units: -1; remaining_calls: -1; available_outputs: +['output:calibrate_bench'] (evidence: W07-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes between W07-002 (failure) and W07-009 (success) depend on the presence of 'output:calibrate_bench' in available_outputs, which is explicitly required by the action's description. The evidence confirms that the required output must be present for the action to succeed, aligning with the 'processing_completed' effect in W07-009. The failure in W07-002 is resolved by the absence of the required output, as noted in the skill description. No further uncertainty remains.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'package_unit', publication_accepted (evidence: W07-015)
- When available_outputs does not contain 'package_unit', publication_rejected (evidence: W07-017)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When required_output == 'product-nova' and available_outputs contains all outputs in acceptance rule, publication_accepted (evidence: W07-016)
- When required_output == 'product-nova' and available_outputs does not contain all outputs in acceptance rule, publication_rejected (evidence: W07-018)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'product-nova' is an output or a composite of required intermediate steps
- Exact mapping of acceptance rule outputs to available_outputs in the first case

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core', add 'output:form_core' to available_outputs, consume 1 work_unit and 1 remaining_call, mark operation as processing_completed (evidence: W07-010)
- When available_outputs does not contain 'output:treat_core', mark operation as candidate_void, no changes to available_outputs or resources (evidence: W07-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes between W07-003 and W07-010 when 'output:treat_core' is present but required_output differs (e.g., O2 vs O1).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'output:activate_joint' and 'output:treat_core', add 'output:package_unit' to available_outputs (evidence: W07-011)
- When available_outputs contains 'output:form_core' and 'output:treat_core' and 'output:assemble_unit', candidate_void (evidence: W07-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence between W07-004 and W07-011 indicates that 'form_core' may be a required prerequisite for 'package_unit' (W07-004) but is not strictly required in successful cases (W07-011). The exact dependency on 'form_core' remains unresolved.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'form_core' and 'treat_core' and 'form_core' is in episode_completed_operations and 'treat_core' is in episode_completed_operations, execute shape_joint, add 'output:shape_joint' to available_outputs, consume 1 work unit and 1 remaining call (evidence: W07-012)
- When available_outputs contains 'form_core' and 'treat_core' but 'form_core' or 'treat_core' is not in episode_completed_operations, operation_status: candidate_void, candidate_voided: true, work_units: -1, remaining_calls: -1 (evidence: W07-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'shape_joint' when 'form_core' and 'treat_core' are present but processing steps are incomplete (W07-005) vs. when processing steps are complete (W07-012).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When required_output == 'output:treat_core' and 'output:treat_core' not in available_outputs, execute treat_core; add 'output:treat_core' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: W07-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'treat_core' and 'activate_joint', add 'output:tune_unit' to available_outputs; consume 1 work_unit and 1 remaining_call (evidence: W07-014)
- When available_outputs lacks 'treat_core' or 'activate_joint', operation_status: candidate_void; no changes to available_outputs (evidence: W07-006)

The effect is unknown when no single branch applies.
