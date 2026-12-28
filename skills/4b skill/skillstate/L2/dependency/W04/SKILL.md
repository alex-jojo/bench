# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When available_outputs contains 'form_core' and 'treat_core' and 'output:activate_joint' is not in available_outputs, add 'output:activate_joint' to available_outputs, reduce work_units by 1, reduce remaining_calls by 1 (evidence: W04-007)
- When available_outputs do not contain 'form_core' or 'treat_core' or 'output:activate_joint' is already present, mark as candidate_void, set work_order_ended to true, reduce work_units by 1, reduce remaining_calls by 1 (evidence: W04-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'activate_joint' when 'form_core' and 'treat_core' are present but 'output:activate_joint' is not in available_outputs (W04-007 vs W04-001).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When required_output in before_outputs and required_output == 'output:assemble_unit', add 'output:assemble_unit' to available_outputs; subtract 1 from work_units and remaining_calls (evidence: W04-008)
- When required_output not in before_outputs or required_output != 'output:assemble_unit', set operation_status to 'candidate_void' due to missing_processing_prerequisite; subtract 1 from work_units and remaining_calls (evidence: W04-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When action.name == 'calibrate_bench' && arguments.work_order_id == opening.initial.work_order_id, add output:calibrate_bench to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: W04-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains all required outputs (form_core, treat_core, calibrate_bench, tune_unit, package_unit) and work_units ≥ 4, publication_accepted (evidence: W04-015)
- When available_outputs missing package_unit and work_units < 4, publication_rejected (evidence: W04-017)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for deliver when package_unit is present but work_units < 4 (W04-015 vs W04-017)

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When required_output in available_outputs and all prerequisites are met, publication_accepted (evidence: W04-016)
- When required_output not in available_outputs or missing prerequisites, publication_rejected (evidence: W04-018)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:calibrate_bench' and 'output:treat_core' is not in available_outputs, execute form_core, producing output:form_core, reducing work_units by 1 and remaining_calls by 1 (evidence: W04-010)
- When available_outputs contains 'output:calibrate_bench' but 'output:treat_core' is in available_outputs, candidate_void form_core due to prerequisite conflict (evidence: W04-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for form_core when 'output:calibrate_bench' is present but 'output:treat_core' is also available.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains 'assemble_unit' and 'tune_unit', add 'output:package_unit' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: W04-011)
- When available_outputs does not contain 'assemble_unit' or 'tune_unit', mark as candidate_void; set work_order_ended to true; decrement work_units by 1; decrement remaining_calls by 1 (evidence: W04-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in W04-004 (candidate_void) and W04-011 (processing_completed) for same action, resolved by prerequisite presence/absence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When output:shape_joint in available_outputs, produce output:shape_joint, consume 1 work_unit and 1 remaining_call, add output:shape_joint to available_outputs (evidence: W04-012)
- When output:shape_joint not in available_outputs, mark as candidate_void, consume 1 work_unit and 1 remaining_call, no new outputs added (evidence: W04-005)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about work_unit consumption variability in W04-012 (1 vs 4 units).
- Conflict between W04-005 (candidate_void on missing output) and W04-012 (success when output is present).
- Discrepancy in resource tracking across different work_order_ids in W04-012.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When required_output == 'output:treat_core' and work_units >= 1 and remaining_calls >= 1, added:output:treat_core, delta:work_units:-1, delta:remaining_calls:-1 (evidence: W04-013)
- When required_output != 'output:treat_core' and output:calibrate_bench in available_outputs, unresolved:conflicting_prerequisite (evidence: W04-013)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting prerequisite when required_output is not 'output:treat_core' but 'calibrate_bench' is present in available_outputs (cases O7, O8, O9).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:calibrate_bench', produce 'output:tune_unit', consume 1 work unit and 1 remaining call, add 'output:tune_unit' to available_outputs (evidence: W04-014)
- When available_outputs does not contain 'output:calibrate_bench', result in 'candidate_void' due to missing prerequisite, no changes to available_outputs or resources (evidence: W04-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'tune_unit' in O1 (S1) and O2 (S2) when 'calibrate_bench' is present in one but not the other, but the rule resolves this via available_outputs state.
