# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and 'assembled_plan' in available_outputs and 'east_metric' in available_outputs and 'room_boundaries' in available_outputs and 'source_sheets' in available_outputs and 'split_axes' in available_outputs and 'wall_axes' in available_outputs and 'wall_footprints' in available_outputs and 'wall_network' in available_outputs and 'west_metric' in available_outputs, available_outputs += ['floor_slabs'], remaining_calls -= 1, work_units -= 1, operation_status == 'processing_completed' (evidence: FP07-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric'] or subsets thereof, produce 'wall_footprints', consume 1 work_unit and 1 remaining_call, result in processing_completed (evidence: FP07-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets' and 'west_metric' is not present, execute calibrate_east_sheet, adding 'east_metric' to available_outputs, consuming 1 call and 1 work unit (evidence: FP07-005)
- When available_outputs contains 'source_sheets' and 'west_metric' is present, execute calibrate_east_sheet, adding 'east_metric' to available_outputs, consuming 1 call and 1 work unit (evidence: FP07-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When required_output in ['walls_with_openings', 'door_positions', 'floor_slabs'] and 'east_metric' in available_outputs and 'source_sheets' in available_outputs, add 'west_metric' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP07-014)

The effect is unknown when no single branch applies.

### Unresolved

- Publication_rejected outcomes in all cases suggest additional requirements beyond west_metric calibration, but training evidence only confirms west_metric addition as a direct effect of calibrate_west_sheet

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'door_positions' and 'wall_solids' and work_units >= 1 and remaining_calls >= 1, add 'walls_with_openings' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1 (evidence: FP07-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric', add 'wall_axes' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP07-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs includes ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', 'west_metric'] and remaining_calls >= 1 and work_units >= 1, processing_completed with added ['wall_solids'], remaining_calls -1, work_units -1 (evidence: FP07-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'wall_axes' or 'wall_solids', produce 'door_positions' and consume 1 work unit, decrement remaining_calls by 1 (evidence: FP07-004)
- When available_outputs does not contain 'wall_axes' or 'wall_solids', result in candidate_void, consume 1 call, decrement remaining_calls by 1 and work_units by 1 (evidence: FP07-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs includes 'wall_axes' and 'assembled_plan', 'east_metric', 'source_sheets', 'west_metric' (from starting_stock) and no other missing prerequisites, produces 'split_axes', consumes 1 call and 1 work unit, reduces remaining_calls by 1 and work_units by 1, with processing_completed status (evidence: FP07-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When required_output == 'assembled_plan' && available_outputs contains ['east_metric', 'source_sheets', 'west_metric'] && work_order_id == opening.initial.work_order_id, add 'assembled_plan' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, set operation_status to 'processing_completed' (evidence: FP07-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'assembled_plan' and 'wall_network' and 'wall_axes' or 'wall_footprints' are present, produces 'room_boundaries', consumes 1 work unit and 1 call, adds 'room_boundaries' to available_outputs (evidence: FP07-007)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about the exact prerequisites for 'trace_rooms' success. While 'assembled_plan' and 'wall_network' are consistently present in successful cases, other dependencies like 'wall_axes' or 'wall_footprints' may also be required. The failure in FP07-002 suggests additional factors not captured in the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'west_metric'] and required_output is not 'wall_network', add 'wall_network' to available_outputs, reduce work_units by 1, reduce remaining_calls by 1, and mark operation as processing_completed (evidence: FP07-011)

The effect is unknown when no single branch applies.
