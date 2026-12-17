# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output 'floor_slabs' not in available_outputs and work_units >= 1 and remaining_calls >= 1 and candidate_voided == false, add 'floor_slabs' to available_outputs, subtract 1 from work_units and remaining_calls, set operation_status to processing_completed (evidence: FP10-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network'] and required_output is 'walls_with_openings', operation_status is candidate_void, work_units decreases by 1, remaining_calls decreases by 1, available_outputs removes ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network'] (evidence: FP10-001)
- When available_outputs contains ['assembled_plan', 'door_positions', 'metric_mosaic', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network'] and required_output is 'walls_with_openings', operation_status is processing_completed, work_units decreases by 1, remaining_calls decreases by 1, available_outputs adds ['wall_footprints'] (evidence: FP10-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan' and remaining_work_units >= 1, add 'metric_mosaic' to available_outputs; decrement remaining_calls by 1 and work_units by 1 (evidence: FP10-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'walls_with_openings' and 'door_positions' in available_outputs and 'wall_solids' in available_outputs, add 'walls_with_openings' to available_outputs, consume 1 work unit and 1 call (evidence: FP10-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', and 'source_sheets' and work_order_id matches opening.initial.work_order_id, add 'wall_axes' to available_outputs, consume 1 remaining call and 1 work unit (evidence: FP10-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When required_output == 'walls_with_openings' && available_outputs does not contain 'wall_solids' && work_units >= 1 && remaining_calls >= 1, add 'wall_solids' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1, set operation_status to 'processing_completed' (evidence: FP10-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When required_output == 'door_positions' and 'door_positions' not in available_outputs, add 'door_positions' to available_outputs, consume 1 call and 1 work unit (evidence: FP10-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'wall_axes', add 'split_axes' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP10-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'source_sheets' and arguments.work_order_id == opening.initial.work_order_id, add 'assembled_plan' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, set operation_status to processing_completed (evidence: FP10-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', 'wall_axes', and 'wall_network' and action is 'trace_rooms', add 'room_boundaries' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP10-006)

The effect is unknown when no single branch applies.

### Unresolved

- Two cases show null predictions for 'trace_rooms' possibly due to missing 'wall_network' or other unobserved factors
- Uncertainty remains about whether 'wall_network' is a direct prerequisite or an incidental stock

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', and 'wall_axes', add 'wall_network' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: FP10-010)

The effect is unknown when no single branch applies.
