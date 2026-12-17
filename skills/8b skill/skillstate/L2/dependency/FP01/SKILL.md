# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and 'floor_slabs' not in available_outputs, add 'floor_slabs' to available_outputs; reduce work_units by 1; reduce remaining_calls by 1; set operation_status to 'processing_completed' (evidence: FP01-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When required_output == 'walls_with_openings' && available_outputs includes ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric'] && remaining_calls >= 1 && work_units >= 1, add 'wall_footprints' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, set operation_status to 'processing_completed' (evidence: FP01-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets', add 'east_metric' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP01-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets' and required_output is not 'west_metric', add 'west_metric' to available_outputs, subtract 1 from work_units and remaining_calls, set operation_status to 'processing_completed' (evidence: FP01-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'walls_with_openings' and 'door_positions' in available_outputs and 'wall_solids' in available_outputs and work_units >= 1 and remaining_calls >= 1, add 'walls_with_openings' to available_outputs; work_units -= 1; remaining_calls -= 1; operation_status = 'processing_completed' (evidence: FP01-011)

The effect is unknown when no single branch applies.

### Unresolved

- The case R03 shows a conflicting prediction where 'publication_rejected' occurred despite 'processing_completed' status, but this does not invalidate the general rule as no counterexamples contradict the prerequisite conditions.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric' and required_output is not 'wall_axes', add 'wall_axes' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP01-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When required_output == 'walls_with_openings' || required_output == 'complete_model' && available_outputs includes 'wall_axes' && available_outputs includes 'wall_network' && available_outputs includes 'assembled_plan' && available_outputs includes 'wall_footprints' && available_outputs includes 'split_axes' && available_outputs includes 'east_metric' && available_outputs includes 'west_metric' && available_outputs includes 'source_sheets', produce 'wall_solids', consume 1 call and 1 work unit (evidence: FP01-010)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisite inputs for 'extrude_walls' vary across cases (e.g., 'room_boundaries' in some, missing in others), and one case showed a null prediction despite 'processing_completed' status. The precise dependency on starting_stock items like 'wall_footprints' or 'room_boundaries' remains uncertain.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan' and 'wall_axes' and 'door_positions' is not present, add 'door_positions' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP01-002)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance/rejection depends on additional factors beyond the presence of 'door_positions', as seen in mixed outcomes (accepted/rejected) with identical pre-action inventories.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'wall_axes' and work_units >= 1, add 'split_axes' to available_outputs, work_units -= 1, remaining_calls -= 1 (evidence: FP01-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'east_metric', 'source_sheets', and 'west_metric', produce 'assembled_plan', consume 1 call and 1 work unit, add 'assembled_plan' to available_outputs, reduce remaining_calls by 1 and work_units by 1 (evidence: FP01-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When required_output == 'floor_slabs' && available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric' && work_units >= 1 && remaining_calls >= 1, produce 'room_boundaries', consume 1 work_unit and 1 call, add 'room_boundaries' to available_outputs, remove 'room_boundaries' from processing queue (evidence: FP01-005)
- When required_output == 'walls_with_openings' && available_outputs contains 'assembled_plan', 'door_positions', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', 'west_metric' && work_units >= 1 && remaining_calls >= 1, produce 'room_boundaries', consume 1 work_unit and 1 call, add 'room_boundaries' to available_outputs, remove 'room_boundaries' from processing queue (evidence: FP01-005)
- When required_output == 'complete_model' && available_outputs contains 'assembled_plan', 'door_positions', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric' && work_units >= 1 && remaining_calls >= 1, produce 'room_boundaries', consume 1 work_unit and 1 call, add 'room_boundaries' to available_outputs, remove 'room_boundaries' from processing queue (evidence: FP01-005)

The effect is unknown when no single branch applies.

### Unresolved

- Publication success/failure depends on additional factors beyond 'trace_rooms' execution (e.g., R04 case shows 'room_boundaries' present but publication rejected).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains ['assembled_plan', 'split_axes', 'wall_axes'] and optionally ['east_metric', 'west_metric', 'source_sheets'], add 'wall_network' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, and mark operation as processing_completed (evidence: FP01-009)

The effect is unknown when no single branch applies.
