# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric'] and required_output is 'floor_slabs', add 'floor_slabs' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: FP09-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains 'walls_with_openings', Add 'wall_footprints' to available_outputs, reduce work_units by 1, reduce remaining_calls by 1 (evidence: FP09-009)
- When available_outputs does not contain 'walls_with_openings', Void candidate due to missing required_output 'walls_with_openings' (evidence: FP09-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'build_wall_footprints' when 'walls_with_openings' is present in some cases but not others, though evidence consistently ties success to its presence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets' and 'west_metric', add 'east_metric' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP09-004)

The effect is unknown when no single branch applies.

### Unresolved

- Submission acceptance for 'calibrate_east_sheet' depends on unresolved dependencies 'assembled_plan' and 'floor_slabs' being present in available_outputs, as evidenced by conflicting publication outcomes (accepted in R02, rejected in R07/R19).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets', add 'west_metric' to available_outputs; decrement 'remaining_calls' and 'work_units' by 1 (evidence: FP09-013)

The effect is unknown when no single branch applies.

### Unresolved

- Publication outcomes depend on required_output (e.g., 'door_positions' vs. 'walls_with_openings')
- Conflicting acceptance statuses for 'floor_slabs' and 'walls_with_openings' when 'west_metric' is present

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'assembled_plan', 'door_positions', and 'east_metric', add 'walls_with_openings' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1 (evidence: FP09-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'source_sheets' and 'west_metric', add 'wall_axes' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: FP09-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in R06 and R07 where 'extract_wall_axes' was performed but 'publish' failed, suggesting downstream dependencies may affect success even with correct inputs.
- Uncertainty about whether 'source_sheets' and 'west_metric' are sufficient prerequisites or if additional inputs (e.g., 'door_positions') are required for 'extract_wall_axes' to succeed.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'assembled_plan' and 'wall_axes', add 'wall_solids' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP09-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric' and the action is 'resolve_door_positions', Add 'door_positions' to available_outputs, decrement 'remaining_calls' by 1, decrement 'work_units' by 1, mark operation as 'processing_completed' (evidence: FP09-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'wall_axes', 'west_metric', adds 'split_axes' to available_outputs; submission success for 'door_positions' or 'complete_model' is uncertain due to mixed outcomes in 11 cases (evidence: FP09-007)
- When available_outputs missing 'wall_axes' or 'source_sheets', submission failure for 'door_positions' or 'complete_model' is likely in 3/6 cases where prerequisites are absent (evidence: FP09-007)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about causation between 'split_axes' and submission success for 'door_positions' or 'complete_model' (8/11 successes vs 3/6 failures)
- Missing inventory items (e.g., 'wall_axes') are treated as unknown in 6/11 cases where submission failed

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'source_sheets', 'east_metric', and 'west_metric', added: ['assembled_plan'], delta: {work_units: -1, remaining_calls: -1} (evidence: FP09-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric'], add 'room_boundaries' to available_outputs; set processing_status to 'processing_completed'; decrement work_units by 1 and remaining_calls by 1 (evidence: FP09-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'west_metric'] and work_units >= 1 and remaining_calls >= 1, add 'wall_network' to available_outputs; subtract 1 from work_units and remaining_calls (evidence: FP09-010)

The effect is unknown when no single branch applies.
