# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"activate_joint"}

- When available_outputs does not include 'output:activate_joint', Adds 'output:activate_joint' to available_outputs, decrements remaining_calls by 1, and decrements work_units by 1 (evidence: W03-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"assemble_unit"}

- When available_outputs contains output:form_core and output:shape_joint, Adds output:assemble_unit to available_outputs, decrements remaining_calls by 1, and consumes 1 work unit (evidence: W03-007)
- When available_outputs does not contain output:form_core or does not contain output:shape_joint, Marks operation as candidate_void, decrements remaining_calls by 1, and consumes 1 work unit (evidence: W03-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_bench"}

- When available_outputs contains no conflicting outputs and work_order_id matches opening.initial.work_order_id, output:calibrate_bench is added to available_outputs; work_units decreases by 1; remaining_calls decreases by 1 (evidence: W03-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"deliver"}

- When available_outputs contains 'output:assemble_unit' and 'output:package_unit' and 'output:treat_core' and 'output:form_core' and 'output:calibrate_bench', operation_status is 'publication_accepted' (evidence: W03-014)
- When available_outputs contains 'output:activate_joint' but lacks 'output:assemble_unit' or 'output:package_unit', operation_status is 'publication_rejected' (evidence: W03-016)

The effect is unknown when no single branch applies.

### Unresolved

- The required_output 'delivered' depends on specific combinations of available_outputs that are not fully clarified by the counterexamples. The presence of 'output:assemble_unit' and 'output:package_unit' appears critical for acceptance, but their absence in the rejected case contradicts their presence in available_outputs. This suggests a possible discrepancy between available_outputs and actual processing completion, or incomplete specification of the product's acceptance rules.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"finish_work_order"}

- When available_outputs contains required_output and (required_output == 'product-solis' and available_outputs includes 'output:shape_joint') or (required_output == 'product-luma' and available_outputs includes 'output:assemble_unit' and 'output:form_core' and 'output:shape_joint' and 'output:treat_core'), operation_status is publication_accepted (evidence: W03-015)
- When available_outputs does not contain required_output or (required_output == 'product-luma' and available_outputs lacks 'output:assemble_unit' or 'output:form_core' or 'output:shape_joint' or 'output:treat_core'), operation_status is publication_rejected (evidence: W03-017)

The effect is unknown when no single branch applies.

### Unresolved

- For 'product-luma' submissions, the acceptance rules are not explicitly defined in the training data. The presence of 'output:calibrate_bench' and 'output:tune_unit' in rejected cases (W03-017) suggests these may not be sufficient for acceptance, but the exact required outputs for 'product-luma' remain unspecified. The training data shows 'product-luma' accepted with 'output:assemble_unit', 'output:form_core', 'output:shape_joint', and 'output:treat_core' (W03-015), but it is unclear if these are mandatory or if other combinations could also succeed.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"form_core"}

- When available_outputs contains output:treat_core, produces output:form_core, consumes 1 work unit and 1 remaining call (evidence: W03-009)
- When available_outputs does not contain output:treat_core, operation fails with candidate_void, consumes 1 work unit and 1 remaining call, ends work order (evidence: W03-002)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about whether other outputs (e.g., output:activate_joint, output:shape_joint) could substitute for output:treat_core in exceptional cases. No counterexamples confirm alternative prerequisites beyond the observed failure in W03-002.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"package_unit"}

- When available_outputs includes 'output:assemble_unit' and 'output:tune_unit', processing_completed: adds 'output:package_unit' to available_outputs, decrements work_units by 1, decrements remaining_calls by 1 (evidence: W03-010)
- When available_outputs lacks 'output:assemble_unit' or 'output:tune_unit', candidate_void: sets work_order_ended to true, decrements work_units by 1, decrements remaining_calls by 1 (evidence: W03-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"shape_joint"}

- When work_order_ended is false and candidate_voided is false and available_outputs contains no explicit prerequisites for shape_joint, add output:shape_joint to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, mark operation as processing_completed (evidence: W03-011)
- When work_order_ended is false and candidate_voided is false and available_outputs contains no explicit prerequisites for shape_joint and starting_stock indicates no prior processing, mark operation as candidate_void, decrement remaining_calls by 1, decrement work_units by 1, end work_order (evidence: W03-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for shape_joint: successful execution in 11 cases (W03-011) vs. candidate_void in 1 case (W03-004). The failure in W03-004 occurred despite no explicit prerequisites being required, suggesting an unobserved dependency or anomaly in the failure case.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"treat_core"}

- When available_outputs does not contain output:treat_core and work_units >= 1 and remaining_calls >= 1, output:treat_core is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: W03-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"tune_unit"}

- When available_outputs contains 'output:calibrate_bench' and required_output is 'output:tune_unit', output:tune_unit is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: W03-013)
- When available_outputs does not contain 'output:calibrate_bench' and required_output is 'output:tune_unit', operation_status is 'candidate_void', work_order_ended becomes true, work_units decreases by 1, remaining_calls decreases by 1 (evidence: W03-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting observations indicate that 'tune_unit' may or may not require 'output:calibrate_bench' as a prerequisite. Some cases show success with 'calibrate_bench' present (W03-013), while others (W03-005) suggest failure when it is absent, but the skill notes counterexamples where 'tune_unit' succeeded without 'form_core' or 'shape_joint', which are not directly addressed in this rule. The exact prerequisite conditions remain uncertain due to inconsistent data.
