# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When required_output == 'output:activate_joint' && work_units >= 1 && remaining_calls >= 1, add 'output:activate_joint' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: W05-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs includes output:activate_joint and output:form_core, output:assemble_unit is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1, work_order_ended becomes true (evidence: W05-008)
- When available_outputs includes output:activate_joint but not output:form_core, operation_status is candidate_void, work_units decreases by 1, remaining_calls decreases by 1, work_order_ended becomes true (evidence: W05-001)

The effect is unknown when no single branch applies.

### Unresolved

- In some cases, assemble_unit failed even when output:form_core was present (e.g., bucket W05-001, state S2). This suggests additional prerequisites not captured by available_outputs alone. The exact conditions for success remain uncertain due to conflicting evidence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When available_outputs does not contain output:calibrate_bench, Adds output:calibrate_bench to available_outputs, consumes 1 work unit, and decrements remaining_calls by 1 (evidence: W05-009)
- When available_outputs contains output:calibrate_bench, No change to available_outputs, consumes 1 work unit, and decrements remaining_calls by 1 (evidence: W05-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs includes 'output:package_unit', operation_status becomes 'publication_accepted', work_order_ended becomes true, remaining_calls decreases by 1, and all available_outputs are removed from inventory. No work_units are consumed. (evidence: W05-015)
- When available_outputs does not include 'output:package_unit', operation_status becomes 'publication_rejected', work_order_ended becomes true, remaining_calls decreases by 1, and all available_outputs are removed from inventory. No work_units are consumed. (evidence: W05-017)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When available_outputs contains output:form_core and output:treat_core, publication_accepted (evidence: W05-016)
- When available_outputs contains output:form_core and output:treat_core but lacks output:package_unit and output:tune_unit, publication_rejected (evidence: W05-018)

The effect is unknown when no single branch applies.

### Unresolved

- The exact required outputs for product-vela acceptance are not fully determined by the evidence. The acceptance in W05-016 may have relied on form_core and treat_core, while the rejection in W05-018 may have been due to missing package_unit or tune_unit, but this is not explicitly confirmed by the provided rules or inventory counts.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains 'output:treat_core', produces 'output:form_core', decreases work_units by 1, decreases remaining_calls by 1 (evidence: W05-010)
- When available_outputs does not contain 'output:treat_core', operation_status 'candidate_void', decreases work_units by 1, decreases remaining_calls by 1, ends work_order (evidence: W05-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs contains output:assemble_unit and output:tune_unit, output:package_unit is added to available_outputs; work_units decreases by 1; remaining_calls decreases by 1; work_order_ended remains false; candidate_voided remains false (evidence: W05-011)
- When available_outputs does not contain output:assemble_unit or output:tune_unit, operation_status is candidate_void; work_order_ended becomes true; candidate_voided becomes true; work_units decreases by 1; remaining_calls decreases by 1 (evidence: W05-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When available_outputs contains 'output:activate_joint', operation_status is 'processing_completed' and 'output:shape_joint' is added to available_outputs, with work_units and remaining_calls each decremented by 1 (evidence: W05-012)
- When available_outputs does not contain 'output:activate_joint', operation_status is 'candidate_void' and work_order_ended is set to true, with work_units and remaining_calls each decremented by 1 (evidence: W05-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When :{, added:[ (evidence: W05-013)
- When effect, supporting_buckets (evidence: W05-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:activate_joint' and 'output:treat_core', produces 'output:tune_unit', consumes 1 work unit and 1 call (evidence: W05-014)
- When available_outputs lacks 'output:activate_joint' or 'output:treat_core', operation status 'candidate_void', consumes 1 work unit and 1 call (evidence: W05-006)

The effect is unknown when no single branch applies.

### Unresolved

- In W05-006, the failure in R16 and R17 may involve unobserved prerequisites beyond activate_joint and treat_core (e.g., assemble_unit or calibrate_bench), though available_outputs in successful cases (W05-014) included these. The rule assumes activate_joint and treat_core are sufficient, but the absence of counterexamples with these inputs present yet failure unresolved.
