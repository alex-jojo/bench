# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and 'assembled_plan' in available_outputs and 'east_metric' in available_outputs and 'source_sheets' in available_outputs and 'room_boundaries' in available_outputs and 'split_axes' in available_outputs and 'wall_axes' in available_outputs and 'wall_network' in available_outputs and 'west_metric' in available_outputs, add 'floor_slabs' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, set operation_status to 'processing_completed' (evidence: FP11-006)

The effect is unknown when no single branch applies.

### Unresolved

- The single contradiction in case R01 where 'build_floor_slabs' was executed successfully but publication was rejected introduces uncertainty about potential hidden prerequisites or environmental factors. However, the majority of 7/8 cases confirm the rule's validity.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When required_output == 'complete_model' and 'assembled_plan' in available_outputs and 'wall_axes' in available_outputs and 'wall_network' in available_outputs, add 'wall_footprints' to available_outputs, subtract 1 from work_units and remaining_calls (evidence: FP11-010)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'build_wall_footprints' when required_output is 'walls_with_openings' (case R05 accepted vs FP11-001 voided). Prerequisites may vary based on required_output context not fully resolved.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets' and (available_outputs contains 'west_metric' or required_output is 'walls_with_openings'), add 'east_metric' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP11-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets', add 'west_metric' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP11-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'walls_with_openings' or (required_output == 'complete_model' and 'door_positions' in available_outputs and 'wall_solids' in available_outputs), add 'walls_with_openings' to available_outputs, consume 1 work_unit, reduce remaining_calls by 1 (evidence: FP11-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric' and required_output is not 'wall_axes', add 'wall_axes' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP11-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'wall_axes' or 'wall_footprints', perform extrude_walls, adding 'wall_solids' to available_outputs, reducing remaining_calls by 1 and work_units by 1 (evidence: FP11-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'room_boundaries' or 'walls_with_openings', add 'door_positions' to available_outputs, consume 1 work unit and 1 call (evidence: FP11-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'wall_axes', produce 'split_axes', consume 1 call and 1 work unit, resulting in processing_completed (evidence: FP11-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'source_sheets', 'east_metric', and 'west_metric', add 'assembled_plan' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP11-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric'] and required_output is not 'room_boundaries', add 'room_boundaries' to available_outputs, consume 1 call and 1 work unit, mark as processing_completed (evidence: FP11-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'west_metric'] and required_output is not 'wall_network', add 'wall_network' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP11-011)

The effect is unknown when no single branch applies.
