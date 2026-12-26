# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and 'assembled_plan' in available_outputs and 'east_metric' in available_outputs and 'west_metric' in available_outputs, add 'floor_slabs' to available_outputs, subtract 1 from work_units, subtract 1 from remaining_calls (evidence: FP07-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When required_output in ['floor_slabs', 'complete_model', 'door_positions'] and 'assembled_plan' in available_outputs and 'east_metric' in available_outputs and 'source_sheets' in available_outputs and 'split_axes' in available_outputs and 'wall_axes' in available_outputs and 'wall_network' in available_outputs and 'west_metric' in available_outputs, add 'wall_footprints' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP07-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets', add 'east_metric' to available_outputs; remaining_calls decreases by 1; work_units decreases by 1 (evidence: FP07-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets' and required_output is not 'west_metric', produce 'west_metric', consume 1 work unit and 1 call (evidence: FP07-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'assembled_plan', 'door_positions', 'wall_axes', 'wall_footprints', 'wall_network', 'wall_solids', 'west_metric', and 'east_metric', add 'walls_with_openings' to available_outputs, reduce remaining_calls by 1, and reduce work_units by 1 (evidence: FP07-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'west_metric'], add 'wall_axes' to available_outputs, remaining_calls -= 1, work_units -= 1 (evidence: FP07-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs includes 'assembled_plan', 'wall_axes', 'wall_network', 'wall_footprints', 'split_axes', 'east_metric', 'west_metric', and 'source_sheets', add 'wall_solids' to available_outputs, reduce remaining_calls by 1, and consume 1 work unit (evidence: FP07-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When required_output == 'door_positions' and available_outputs contains 'assembled_plan' and 'wall_network' and 'wall_axes' and 'split_axes', produce 'door_positions' and reduce work_units by 1, remaining_calls by 1 (evidence: FP07-004)
- When required_output == 'door_positions' and available_outputs does not contain 'assembled_plan' or 'wall_network' or 'wall_axes' or 'split_axes', candidate_voided = true, work_units reduced by 1, remaining_calls reduced by 1 (evidence: FP07-001)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for 'resolve_door_positions' may depend on additional context not captured in the provided training data. Conflicting outcomes (success and failure) occur despite similar inventory states, indicating potential dependencies or external factors not explicitly documented.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When required_output in available_outputs and 'assembled_plan' in available_outputs and 'east_metric' in available_outputs and 'source_sheets' in available_outputs and 'wall_axes' in available_outputs and 'west_metric' in available_outputs, add 'split_axes' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, and mark operation as processing_completed (evidence: FP07-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'east_metric', 'source_sheets', and 'west_metric' and work_units >= 1, add 'assembled_plan' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP07-003)

The effect is unknown when no single branch applies.

### Unresolved

- assembled_plan alone is insufficient for publication acceptance in all deliverables (e.g., 'door_positions' and 'walls_with_openings' require additional outputs like 'room_boundaries' or 'wall_solids')
- publication acceptance depends on specific deliverable requirements beyond the immediate action's output

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs does not contain 'room_boundaries', operation_status is candidate_void, remaining_calls decreases by 1, work_units decreases by 1 (evidence: FP07-002)
- When available_outputs contains 'room_boundaries', available_outputs adds 'room_boundaries', remaining_calls decreases by 1, work_units decreases by 1 (evidence: FP07-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'assembled_plan' and 'wall_axes', add 'wall_network' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP07-011)

The effect is unknown when no single branch applies.
