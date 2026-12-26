# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and 'room_boundaries' in available_outputs and 'wall_network' in available_outputs, add 'floor_slabs' to available_outputs, consume 1 call and 1 work unit (evidence: FP03-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains 'wall_network' and 'assembled_plan' and 'split_axes', add 'wall_footprints' to available_outputs, consume 1 call and 1 work unit (evidence: FP03-009)
- When available_outputs lacks 'wall_network' or 'assembled_plan' or 'split_axes', action voided or failed, no change to inventory (evidence: FP03-009)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains when starting_stock lacks critical elements like 'room_boundaries' or 'source_sheets', which may indirectly affect outcomes but are not direct prerequisites for this action.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets' and 'west_metric' and remaining_calls > 0 and work_units >= 1, add 'east_metric' to available_outputs, consume 1 call and 1 work_unit (evidence: FP03-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets' and action is 'calibrate_west_sheet', add 'west_metric' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP03-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'door_positions' and required_output is 'walls_with_openings' or 'complete_model', execute 'cut_openings' adding 'walls_with_openings' to available_outputs, consuming 1 call and 1 work unit with processing_completed status (evidence: FP03-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs includes 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric', add 'wall_axes' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP03-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'assembled_plan', 'wall_axes', 'wall_footprints', 'wall_network', 'split_axes', 'east_metric', 'west_metric', 'source_sheets', processing_completed adds 'wall_solids' to available_outputs, remaining_calls decreases by 1, work_units decreases by 1 (evidence: FP03-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan' and 'wall_axes' and 'split_axes', add 'door_positions' to available_outputs, consume 1 call and 1 work unit (evidence: FP03-003)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for 'resolve_door_positions' may include additional items like 'room_boundaries' or 'wall_solids', but their absence in some successful cases and presence in others makes this uncertain. The action's success depends on the presence of 'assembled_plan', 'wall_axes', and 'split_axes', but other factors may also influence outcomes.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When required_output == 'walls_with_openings' && available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'wall_axes', 'west_metric'] && remaining_calls > 0 && work_units > 0, add 'split_axes' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, and mark operation as processing_completed (evidence: FP03-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs includes 'source_sheets', 'east_metric', and 'west_metric', produce 'assembled_plan', decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP03-002)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance depends on additional factors beyond 'assembled_plan' production (e.g., presence of 'floor_slabs' or 'walls_with_openings' in R01 vs R06/R07).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When required_output != 'room_boundaries' and available_outputs does not include 'room_boundaries' and work_units >= 1 and remaining_calls >= 1, add 'room_boundaries' to available_outputs, consume 1 work_unit and 1 remaining_call (evidence: FP03-006)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about indirect dependencies in the null prediction case where 'room_boundaries' was not predicted but the operation still completed.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When required_output == 'floor_slabs' or required_output == 'complete_model' or required_output == 'door_positions' and available_outputs contains all of ['assembled_plan','east_metric','source_sheets','split_axes','wall_axes','west_metric'], add 'wall_network' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP03-010)

The effect is unknown when no single branch applies.
