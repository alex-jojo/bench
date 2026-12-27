# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains 'east_metric', 'source_sheets', and 'west_metric', Add 'floor_slabs' to available_outputs; decrease work_units by 1, remaining_calls by 1 (evidence: FP01-004)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance for 'floor_slabs' depends on additional factors beyond the action's execution (e.g., presence of 'walls_with_openings' or 'complete_model') as observed in training cases R04, R08, and R09.
- Conflicting submission outcomes (publication_rejected vs. publication_accepted) for the same action across different work orders suggest unresolved dependencies in the validation process.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When wall_axes in available_outputs, add wall_footprints to available_outputs; mark processing as completed (evidence: FP01-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting requirements between 'walls_with_openings' and 'complete_model' when 'wall_axes' is present.
- Uncertainty about whether 'room_boundaries' or 'source_sheets' are strictly required for successful submission.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets', add 'east_metric' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1 (evidence: FP01-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets' and work_units >= 1, add 'west_metric' to available_outputs, reduce remaining_calls and work_units by 1 each; if required_output is 'door_positions', publication may succeed (task_success: true) but others (floor_slabs, walls_with_openings) may fail (task_success: false) due to unobserved acceptance criteria (evidence: FP01-012)
- When available_outputs contains 'east_metric' and 'source_sheets' and work_units < 1, no change to inventory; operation voided (candidate_voided: true) due to insufficient resources (evidence: FP01-012)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting publication outcomes (task_success: true for R01 vs false for R06/R11/R17) despite identical 'west_metric' addition
- Uncertainty about required_output acceptance criteria beyond 'west_metric' availability

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'west_metric' and the required_output is 'walls_with_openings', Add 'walls_with_openings' to available_outputs, reduce remaining_calls by 1 and work_units by 1. The action is confirmed in 6 cases (R05, R09, R10, R14, R18) but rejected in R03, indicating 'walls_with_openings' is a required output for 'walls_with_openings' targets but not sufficient for 'complete_model' targets. (evidence: FP01-011)
- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'west_metric' and the required_output is 'complete_model', Add 'walls_with_openings' to available_outputs, reduce remaining_calls by 1 and work_units by 1. However, this does not guarantee acceptance for 'complete_model' targets due to unresolved dependencies on other outputs like 'floor_slabs' or 'wall_solids'. (evidence: FP01-011)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'walls_with_openings' alone is sufficient for 'complete_model' targets despite its inclusion in required_outputs.
- Conflicting outcomes between R03 (rejected) and other cases (accepted) when 'walls_with_openings' is present.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'west_metric'], add 'wall_axes' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP01-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When wall_solids not in available_outputs, add wall_solids to available_outputs, consume 1 work_unit, decrement remaining_calls by 1 (evidence: FP01-010)

The effect is unknown when no single branch applies.

### Unresolved

- Submission acceptance depends on additional outputs beyond wall_solids, which are not captured in this rule.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan', 'east_metric', and 'source_sheets', add 'door_positions' to available_outputs; consume 1 work unit and 1 call (evidence: FP01-002)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance depends on additional outputs like 'walls_with_openings' or 'complete_model', which are not directly tied to the 'resolve_door_positions' action's execution.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'wall_axes', 'west_metric'], add 'split_axes' to available_outputs; subtract 1 from work_units and remaining_calls (evidence: FP01-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'east_metric', 'source_sheets', and 'west_metric', Add 'assembled_plan' to available_outputs; decrease remaining_calls by 1 and work_units by 1 (evidence: FP01-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'source_sheets' and 'wall_axes', add 'room_boundaries' to available_outputs; mark processing as 'processing_completed' (evidence: FP01-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'wall_axes' and 'split_axes', add 'wall_network' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: FP01-009)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty in one execution where 'candidate_void' was recorded despite 'wall_axes' and 'split_axes' being present. However, all 12 operation_receipts show 'processing_completed' with 'wall_network' added, suggesting the rule is reliable except for this ambiguous case.
