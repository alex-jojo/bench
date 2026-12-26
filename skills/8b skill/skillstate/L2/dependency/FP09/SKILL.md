# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains 'source_sheets', 'east_metric', and 'west_metric', add 'floor_slabs' to available_outputs, consume 1 work unit, and decrement remaining_calls by 1 (evidence: FP09-005)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty persists in publication acceptance for work orders requiring outputs other than 'floor_slabs', even when 'floor_slabs' is produced. The action's direct effect (producing 'floor_slabs') is confirmed, but downstream task success depends on work order-specific requirements.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When required_output != 'walls_with_openings' && available_outputs.includes('assembled_plan') && available_outputs.includes('wall_network') && available_outputs.includes('wall_axes'), add 'wall_footprints' to available_outputs, consume 1 call and 1 work unit (evidence: FP09-009)
- When required_output == 'walls_with_openings' && available_outputs.includes('door_positions') && available_outputs.includes('wall_solids'), add 'wall_footprints' to available_outputs, consume 1 call and 1 work unit (evidence: FP09-009)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for 'build_wall_footprints' are not definitively resolved due to conflicting evidence in buckets FP09-001 and FP09-009. The presence of 'walls_with_openings' in some cases and its absence in others suggests it may not be a direct prerequisite. Further analysis of inventory deltas and operation receipts is required to distinguish between direct and indirect dependencies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When required_output in ['door_positions', 'complete_model'] and 'east_metric' not in available_outputs, add 'east_metric' to available_outputs, consume 1 call and 1 work unit (evidence: FP09-004)

The effect is unknown when no single branch applies.

### Unresolved

- The publication success of R07 and R19 depends on additional prerequisites beyond 'east_metric' (e.g., 'door_positions' for R07, 'walls_with_openings' for R19). The action 'calibrate_east_sheet' alone does not guarantee task success.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets' and required_output is not 'west_metric', add 'west_metric' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP09-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'walls_with_openings' and 'door_positions' in available_outputs and 'wall_solids' in available_outputs, produce 'walls_with_openings', consume 1 work_unit, decrease remaining_calls by 1 (evidence: FP09-012)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance may depend on additional post-creation validation not captured by prerequisites

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric', add 'wall_axes' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP09-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When required_output in ['walls_with_openings', 'complete_model'] and 'wall_network' in available_outputs, produce 'wall_solids', consume 1 work unit and 1 call (evidence: FP09-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan', 'east_metric', and 'west_metric' and required_output is 'door_positions', add 'door_positions' to available_outputs, consume 1 work unit and 1 call (evidence: FP09-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'wall_axes' and required_output is not 'split_axes', add 'split_axes' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, set operation_status to 'processing_completed' (evidence: FP09-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains east_metric, source_sheets, and west_metric, add assembled_plan to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP09-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When required_output == 'room_boundaries' and available_outputs contains 'assembled_plan' and available_outputs contains 'east_metric' and available_outputs contains 'source_sheets' and available_outputs contains 'split_axes' and available_outputs contains 'wall_axes' and available_outputs contains 'wall_network' and available_outputs contains 'west_metric' and remaining_calls >= 1 and work_units >= 1, add 'room_boundaries' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, set operation_status to 'processing_completed' (evidence: FP09-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'west_metric'] and remaining_calls > 0 and work_units > 0, add 'wall_network' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, and mark operation_status as 'processing_completed' (evidence: FP09-010)

The effect is unknown when no single branch applies.
