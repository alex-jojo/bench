# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and 'floor_slabs' not in available_outputs, add 'floor_slabs' to available_outputs, consume 1 work_unit and 1 remaining_call (evidence: FP09-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When required_output == 'walls_with_openings' && available_outputs contains 'wall_axes' && available_outputs contains 'wall_network' && available_outputs does not contain 'wall_solids', operation_status: candidate_void; remaining_calls: -1; work_units: -1; work_order_ended: true; removed_outputs: walls_with_openings (evidence: FP09-001)
- When required_output == 'walls_with_openings' && available_outputs contains 'wall_axes' && available_outputs contains 'wall_network' && available_outputs contains 'wall_solids', operation_status: processing_completed; added_outputs: wall_footprints; remaining_calls: -1; work_units: -1 (evidence: FP09-009)
- When required_output == 'complete_model' && available_outputs contains 'wall_axes' && available_outputs contains 'wall_network' && available_outputs does not contain 'wall_solids', operation_status: processing_completed; added_outputs: wall_footprints; remaining_calls: -1; work_units: -1 (evidence: FP09-009)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisite for 'build_wall_footprints' when required_output is 'door_positions' remains uncertain due to inconsistent inventory states across cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets' and ('west_metric' in available_outputs or required_output is 'walls_with_openings'), add 'east_metric' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP09-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets' and work_units >= 1 and remaining_calls >= 1, add 'west_metric' to available_outputs, subtract 1 from remaining_calls and work_units (evidence: FP09-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'door_positions' and 'wall_solids', add 'walls_with_openings' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, operation_status is processing_completed (evidence: FP09-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric', add 'wall_axes' to available_outputs, consume 1 call and 1 work unit (evidence: FP09-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains assembled_plan, wall_network, and door_positions, and work_order_id matches opening.initial.work_order_id, add wall_solids to available_outputs, consume 1 work unit and 1 call, mark operation as processing_completed (evidence: FP09-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When required_output == 'door_positions' and 'door_positions' not in available_outputs, call resolve_door_positions, adding 'door_positions' to available_outputs, consuming 1 call and 1 work unit (evidence: FP09-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'wall_axes', produces 'split_axes', consumes 1 call and 1 work unit, and marks the operation as processing_completed (evidence: FP09-007)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'split_intersections' is strictly necessary for subsequent steps like 'resolve_door_positions' or 'build_floor_slabs' remains unresolved due to lack of counterexamples

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'east_metric', 'source_sheets', and 'west_metric', produce 'assembled_plan', consume 1 call and 1 work unit, reduce remaining_calls by 1 and work_units by 1 (evidence: FP09-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When required_output == 'floor_slabs' && available_outputs includes ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric'], add 'room_boundaries' to available_outputs, consume 1 call and 1 work unit, status becomes processing_completed (evidence: FP09-006)
- When required_output == 'complete_model' && available_outputs includes ['assembled_plan', 'door_positions', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric'], add 'room_boundaries' to available_outputs, consume 1 call and 1 work unit, status becomes processing_completed (evidence: FP09-006)
- When required_output == 'walls_with_openings' && available_outputs includes ['assembled_plan', 'door_positions', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric'], add 'room_boundaries' to available_outputs, consume 1 call and 1 work unit, status becomes processing_completed (evidence: FP09-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'west_metric'] and remaining_calls > 0 and work_units > 0, action adds 'wall_network' to available_outputs, consumes 1 call and 1 work unit, decreases remaining_calls by 1 and work_units by 1. The tool's execution successfully joins coincident endpoints into a wall network. (evidence: FP09-010)

The effect is unknown when no single branch applies.
