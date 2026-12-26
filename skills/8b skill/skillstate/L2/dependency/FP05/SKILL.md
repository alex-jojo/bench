# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and available_outputs contains 'assembled_plan', 'east_metric', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', 'west_metric', add 'floor_slabs' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, and mark as processing_completed (evidence: FP05-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When required_output is in ['floor_slabs', 'complete_model', 'walls_with_openings', 'door_positions'] and available_outputs contains all of ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric'] and 'wall_footprints' is not in available_outputs, add 'wall_footprints' to available_outputs, consume 1 work unit, set operation_status to 'processing_completed' (evidence: FP05-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets' and 'west_metric' and required_output is 'door_positions' or 'floor_slabs' or 'walls_with_openings' or 'complete_model', produces 'east_metric', consumes 1 call and 1 work unit, adds 'east_metric' to available_outputs (evidence: FP05-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets' and required_output is not 'west_metric', add 'west_metric' to available_outputs, consume 1 call and 1 work unit, mark operation as processing_completed (evidence: FP05-013)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance/rejection depends on downstream processing steps not captured by this rule
- Conflicting outcomes for identical pre-action states across different work orders

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'door_positions', 'wall_solids', and 'split_axes', add 'walls_with_openings' to available_outputs, reduce remaining_calls by 1, and reduce work_units by 1 (evidence: FP05-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric', add 'wall_axes' to available_outputs, consume 1 call and 1 work unit, and mark the operation as processing_completed (evidence: FP05-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', and 'west_metric', add 'wall_solids' to available_outputs, consume 1 call and 1 work unit. Operation status: processing_completed. (evidence: FP05-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs does not include 'door_positions' and contains 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric', add 'door_positions' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP05-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When required_output == 'split_axes' and 'assembled_plan' in available_outputs and 'east_metric' in available_outputs and 'source_sheets' in available_outputs and 'wall_axes' in available_outputs and 'west_metric' in available_outputs, add 'split_axes' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP05-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains east_metric, source_sheets, and west_metric and no irreversible failures recorded, add assembled_plan to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP05-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When required_output in ['floor_slabs', 'complete_model'] and 'assembled_plan' in available_outputs, add 'room_boundaries' to available_outputs; subtract 1 call and 1 work unit (evidence: FP05-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When required_output is in ['door_positions', 'floor_slabs', 'complete_model', 'walls_with_openings'] and available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'west_metric'], produces 'wall_network', consumes 1 work unit and 1 call, adds 'wall_network' to available_outputs, reduces remaining_calls by 1 and work_units by 1. This is confirmed by operation_receipts across all 13 work orders where 'weld_endpoints' was executed with processing_completed status and no failures. (evidence: FP05-010)

The effect is unknown when no single branch applies.
