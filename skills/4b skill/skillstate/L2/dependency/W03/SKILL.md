# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When arguments.work_order_id == opening.initial.work_order_id and required_output == 'output:activate_joint', Add 'output:activate_joint' to available_outputs, consume 1 work unit, decrease remaining_calls by 1. Operation status: processing_completed. (evidence: W03-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains 'form_core' and 'calibrate_bench', add 'output:assemble_unit' to available_outputs; consume 1 work_unit and 1 remaining_call (evidence: W03-007)
- When available_outputs missing 'form_core' or 'calibrate_bench', operation_status: candidate_void; consume 1 work_unit and 1 remaining_call (evidence: W03-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When available_outputs does not contain output:calibrate_bench and work_units >= 1 and remaining_calls >= 1, add output:calibrate_bench to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: W03-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'package_unit', publication_accepted (evidence: W03-014)
- When available_outputs does not contain 'package_unit', publication_rejected (evidence: W03-016)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When required_output is a subset of available_outputs, publication_accepted (evidence: W03-015)
- When required_output is not a subset of available_outputs, publication_rejected (evidence: W03-017)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When treat_core in starting_stock, processing_completed (evidence: W03-009)
- When treat_core not in starting_stock, candidate_void (evidence: W03-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When required_output:package_unit AND (available_outputs does not include form_core OR available_outputs does not include assemble_unit) AND (starting_stock includes treated_core AND starting_stock includes activated_joint AND starting_stock includes shaped_joint), candidate_void: missing_processing_prerequisite (evidence: W03-003)
- When required_output:package_unit AND (available_outputs includes form_core AND available_outputs includes assemble_unit) AND (starting_stock includes treated_core AND starting_stock includes formed_core AND starting_stock includes calibrated_fixture), processing_completed: added output:package_unit (evidence: W03-010)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes between W03-003 and W03-010 when starting_stock includes treated_core and formed_core but available_outputs differ by assemble_unit presence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint' and work_units >= 1, add 'output:shape_joint' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: W03-011)
- When available_outputs does not contain 'output:shape_joint' and 'output:activate_joint' is present, operation_status: candidate_void; no changes to state (evidence: W03-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between W03-004 and W03-011: 'shape_joint' fails when 'output:shape_joint' is absent but succeeds when 'form_core' and 'treat_core' are present. The terminal_cause 'missing_processing_prerequisite' is unverified by inventory changes, as 'shape_joint' was added in successful cases. Uncertainty persists about direct dependencies, especially with conflicting evidence between starting_stock and available_outputs.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When work_order_id == opening.initial.work_order_id AND work_units >= 1 AND remaining_calls >= 1, add output:treat_core to available_outputs; subtract 1 from work_units and remaining_calls; mark operation as processing_completed (evidence: W03-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:tune_unit' and required_output is 'output:tune_unit', processing_completed (evidence: W03-013)
- When available_outputs does not contain 'output:tune_unit' and required_output is 'output:tune_unit', candidate_void (evidence: W03-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'tune_unit' when required_output is 'output:tune_unit' and available_outputs lack it. Evidence shows both success and failure based on work_order_id and starting_stock, but no definitive rule resolves the contradiction.
