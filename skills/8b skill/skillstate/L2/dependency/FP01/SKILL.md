# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and 'room_boundaries' in available_outputs and 'wall_network' in available_outputs and 'assembled_plan' in available_outputs and 'west_metric' in available_outputs, add 'floor_slabs' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP01-004)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of 'door_positions' or 'wall_solids' in the inventory may influence publication outcomes, but no definitive rule was derived from the training data to resolve this ambiguity.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When required_output in available_outputs and work_order_ended == false, add wall_footprints to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, mark operation as processing_completed (evidence: FP01-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When required_output == 'floor_slabs' or required_output == 'door_positions' or required_output == 'walls_with_openings' or required_output == 'complete_model' and 'source_sheets' in available_outputs, add 'east_metric' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP01-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When required_output == 'door_positions' && available_outputs contains 'east_metric' && available_outputs contains 'source_sheets', add 'west_metric' to available_outputs, consume 1 work_unit and 1 call, set operation_status to 'processing_completed' (evidence: FP01-012)
- When required_output == 'floor_slabs' && available_outputs contains 'east_metric' && available_outputs contains 'source_sheets', add 'west_metric' to available_outputs, consume 1 work_unit and 1 call, set operation_status to 'processing_completed' (evidence: FP01-012)
- When required_output == 'walls_with_openings' && available_outputs contains 'east_metric' && available_outputs contains 'source_sheets', add 'west_metric' to available_outputs, consume 1 work_unit and 1 call, set operation_status to 'processing_completed' (evidence: FP01-012)

The effect is unknown when no single branch applies.

### Unresolved

- The action 'calibrate_west_sheet' produces 'west_metric' but does not directly satisfy the required_output for any work_order. Publication outcomes for required_outputs vary despite successful processing, indicating additional prerequisites not addressed by this action alone.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'walls_with_openings' and 'door_positions' in available_outputs and 'wall_solids' in available_outputs, add 'walls_with_openings' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP01-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric', add 'wall_axes' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP01-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When required_output == 'walls_with_openings' && available_outputs includes ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', 'west_metric'], add 'wall_solids' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, and mark operation_status as processing_completed (evidence: FP01-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs includes 'assembled_plan', 'east_metric', 'source_sheets', 'wall_axes', and 'west_metric', produce 'door_positions', consume 1 call and 1 work unit (evidence: FP01-002)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about whether missing intermediate outputs like 'wall_footprints' or 'wall_solids' indirectly affect the action's success, as only one case deviated from the pattern of direct input dependency.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'wall_axes', 'west_metric'] and required_output is not 'split_axes', add 'split_axes' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP01-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When required_output == 'door_positions' or required_output == 'floor_slabs' or required_output == 'complete_model' and 'east_metric' in available_outputs and 'west_metric' in available_outputs and 'source_sheets' in available_outputs, produce 'assembled_plan', consume 1 work_unit, reduce remaining_calls by 1 (evidence: FP01-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs includes ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric'] and required_output is not 'room_boundaries', add 'room_boundaries' to available_outputs, consume 1 call and 1 work unit, set operation_status to processing_completed (evidence: FP01-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'west_metric'] and required_output is not 'wall_network', add 'wall_network' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP01-009)

The effect is unknown when no single branch applies.
