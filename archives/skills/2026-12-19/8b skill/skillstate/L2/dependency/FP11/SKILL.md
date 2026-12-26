# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and available_outputs contains ['assembled_plan', 'east_metric', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric'], add 'floor_slabs' to available_outputs, consume 1 call and 1 work unit, reduce remaining_calls by 1 and work_units by 1, set operation_status to 'processing_completed' (evidence: FP11-006)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of 'floor_slabs' alone may not guarantee publication success, as seen in cases R04 and R09 where additional prerequisites like 'door_positions' or 'walls_with_openings' were required for final deliverables.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When required_output == 'walls_with_openings' && available_outputs includes 'assembled_plan' && available_outputs includes 'wall_axes' && available_outputs includes 'source_sheets', add 'wall_footprints' to available_outputs, consume 1 work unit and 1 call (evidence: FP11-010)

The effect is unknown when no single branch applies.

### Unresolved

- The action 'build_wall_footprints' failed in one case (FP11-001) despite having 'assembled_plan', 'wall_axes', and 'source_sheets' in starting_stock. This contradicts the general success pattern observed in other cases (FP11-010), but the exact cause remains unresolved.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets', add 'east_metric' to available_outputs, consume 1 call and 1 work unit (evidence: FP11-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains east_metric and source_sheets, add west_metric to available_outputs, consume 1 call and 1 work unit (evidence: FP11-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'door_positions' and 'wall_solids', add 'walls_with_openings' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, and mark operation as processing_completed (evidence: FP11-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric' and required_output is not 'wall_axes', add 'wall_axes' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, and mark operation as processing_completed (evidence: FP11-009)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about edge conditions in the 'unknown' case where the action's success might depend on unstated prerequisites, but no contradictions exist in the majority of observed outcomes.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'wall_network', add 'wall_solids' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: FP11-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric', add 'door_positions' to available_outputs, consume 1 call and 1 work unit, and mark operation as processing_completed (evidence: FP11-004)

The effect is unknown when no single branch applies.

### Unresolved

- Some work orders (e.g., R02) had the same pre-call inventory but resulted in publication_rejected, indicating additional dependencies not captured in the inventory checks.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'wall_axes', 'west_metric'] and remaining_calls > 0 and work_units > 0, add 'split_axes' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, and mark operation as processing_completed (evidence: FP11-008)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty persists in cases where split_intersections was called with the required inventory but resulted in publication_rejected (e.g., R04, R09, R15, R17, R19). This suggests potential dependencies on unobserved factors or variable success conditions not captured in the inventory state.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'east_metric', 'source_sheets', and 'west_metric', produces 'assembled_plan', consumes 1 call and 1 work unit (evidence: FP11-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When required_output != 'room_boundaries' and 'room_boundaries' not in available_outputs, add 'room_boundaries' to available_outputs, consume 1 call and 1 work unit (evidence: FP11-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'split_axes' and 'wall_axes', add 'wall_network' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP11-011)

The effect is unknown when no single branch applies.

### Unresolved

- The null prediction case in bucket FP11-011 shows an uncertain outcome for 'weld_endpoints' when 'wall_network' is not explicitly tracked in pre-action states, creating ambiguity about its direct prerequisite status.
