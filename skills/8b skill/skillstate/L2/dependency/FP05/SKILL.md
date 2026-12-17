# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' && available_outputs contains 'assembled_plan' && available_outputs contains 'east_metric' && available_outputs contains 'room_boundaries' && work_order_id == opening.initial.work_order_id, processing_completed with floor_slabs added to available_outputs, remaining_calls reduced by 1, work_units reduced by 1 (evidence: FP05-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'west_metric', and 'source_sheets' and 'split_axes' and 'wall_axes' and 'wall_network', add 'wall_footprints' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP05-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets', add 'east_metric' to available_outputs, consume 1 work unit and 1 call (evidence: FP05-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets' and required_output is not 'west_metric', add 'west_metric' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP05-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'wall_solids' and 'door_positions', add 'walls_with_openings' to available_outputs, consume 1 call and 1 work unit, resulting in processing_completed status (evidence: FP05-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric' and required_output is not 'wall_axes', add 'wall_axes' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, and mark operation as processing_completed (evidence: FP05-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'wall_footprints' and 'wall_axes' and 'wall_network', operation_status becomes 'processing_completed', 'wall_solids' is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: FP05-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains assembled_plan, east_metric, source_sheets, split_axes, wall_axes, wall_network, and west_metric, add door_positions to available_outputs, consume 1 call and 1 work unit (evidence: FP05-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs does not contain 'split_axes' and required_output is not 'split_axes', add 'split_axes' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP05-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains east_metric, source_sheets, and west_metric, add assembled_plan to available_outputs; consume 1 call and 1 work unit; reduce remaining_calls by 1; operation_status is processing_completed (evidence: FP05-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When required_output == 'floor_slabs' or required_output == 'walls_with_openings' and 'assembled_plan' in available_outputs and 'wall_network' in available_outputs and 'wall_axes' in available_outputs, add 'room_boundaries' to available_outputs and consume 1 work unit, reduce remaining_calls by 1 (evidence: FP05-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When required_output == 'wall_network' and 'split_axes' in available_outputs and 'wall_axes' in available_outputs, operation_status == 'processing_completed' and 'wall_network' is added to available_outputs and work_units -= 1 and remaining_calls -= 1 (evidence: FP05-010)

The effect is unknown when no single branch applies.
