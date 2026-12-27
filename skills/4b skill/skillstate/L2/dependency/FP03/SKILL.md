# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains 'assembled_plan', 'east_metric', and 'source_sheets' and remaining_calls ≥ 7 and work_units ≥ 6, Add 'floor_slabs' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP03-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains assembled_plan, east_metric, source_sheets, split_axes, wall_axes, wall_network, west_metric, add wall_footprints to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: FP03-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets', add 'east_metric' to available_outputs; decrement remaining_calls by 1, work_units by 1 (evidence: FP03-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets', add 'west_metric' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP03-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'walls_with_openings' and 'assembled_plan' in available_outputs and 'wall_axes' in available_outputs, status: processing_completed; concrete_effect: added: walls_with_openings, delta: remaining_calls -1, delta: work_units -1 (evidence: FP03-012)
- When required_output == 'complete_model' and 'assembled_plan' in available_outputs and 'wall_axes' in available_outputs and 'floor_slabs' in available_outputs, status: processing_completed; concrete_effect: added: walls_with_openings, delta: remaining_calls -1, delta: work_units -1 (evidence: FP03-012)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about whether 'floor_slabs' is a required input for 'complete_model' submission, as its presence varies across cases but does not directly affect 'cut_openings' action validity.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'west_metric'], add 'wall_axes' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1 (evidence: FP03-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'wall_axes' and 'split_axes' and 'wall_solids' not in available_outputs, adds 'wall_solids' to available_outputs, reduces work_units by 1, reduces remaining_calls by 1 (evidence: FP03-011)
- When available_outputs contains 'wall_axes' and 'split_axes' but 'wall_solids' is already present, action voided (processing cannot be repeated) (evidence: FP03-011)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about the exact inventory state causing voids in 4 cases (e.g., conflicting prerequisites or repeated processing despite 'wall_solids' already present).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'wall_solids' and 'wall_axes', processing_completed, added 'door_positions' to available_outputs (evidence: FP03-003)
- When available_outputs do not contain 'wall_solids' or 'wall_axes', candidate_void, work_order_ended, reduced remaining_calls and work_units (evidence: FP03-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence exists between buckets FP03-001 and FP03-003 regarding the exact prerequisites for 'resolve_door_positions'. While FP03-001 attributes failure to missing prerequisites, FP03-003 shows success in multiple cases with varying input states. The presence of 'wall_solids' in some successful cases and 'wall_axes' in others suggests a dependency on intermediate outputs not fully specified in the training data. The true prerequisite remains uncertain due to inconsistent evidence across examples.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'wall_axes', 'west_metric'] and required_output is 'split_axes', add 'split_axes' to available_outputs; mark processing as completed; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP03-007)

The effect is unknown when no single branch applies.

### Unresolved

- 3/10 cases failed to achieve 'processing_completed' after 'split_intersections', suggesting unresolved dependencies or resource constraints
- Publication_rejected outcomes in cases R04, R08, R15, R17, R19 indicate split_axes may not be sufficient for submission without validating other outputs
- Missing inventory items or processing constraints may have contributed to failures, but evidence cannot confirm specific causes

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'east_metric', 'source_sheets', and 'west_metric', Add 'assembled_plan' to available_outputs; consume 1 call and 1 work unit. If 'assembled_plan' is confirmed in the inventory, proceed to next action. (evidence: FP03-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'assembled_plan' and 'source_sheets' and work_units >= 1, Add 'room_boundaries' to available_outputs, consume 1 work unit, reduce remaining_calls by 1 (evidence: FP03-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'west_metric'] and work_units >= 1, add 'wall_network' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP03-010)

The effect is unknown when no single branch applies.
