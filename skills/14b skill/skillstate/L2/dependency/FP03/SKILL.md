# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains 'room_boundaries' and 'assembled_plan', add 'floor_slabs' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: FP03-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains assembled_plan, wall_axes, and split_axes, Adds wall_footprints to available_outputs, decrements remaining_calls by 1, and decrements work_units by 1. Operation status becomes processing_completed. (evidence: FP03-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets', Adds 'east_metric' to inventory, consumes 1 work unit, reduces remaining_calls by 1 (evidence: FP03-004)
- When available_outputs contains 'source_sheets' and 'west_metric', Adds 'east_metric' to inventory, consumes 1 work unit, reduces remaining_calls by 1 (evidence: FP03-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets', Adds 'west_metric' to available_outputs, consumes 1 work unit, and 1 remaining call. Processing completes successfully if inputs are present. (evidence: FP03-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'walls_with_openings' && available_outputs contains 'walls_with_openings', publish succeeds, work_order_ended becomes true, work_units decreases by 1, remaining_calls decreases by 1, walls_with_openings is added to available_outputs (evidence: FP03-012)
- When required_output == 'complete_model' && available_outputs contains 'walls_with_openings' && available_outputs contains 'floor_slabs', publish succeeds, work_order_ended becomes true, work_units decreases by 1, remaining_calls decreases by 1, walls_with_openings is added to available_outputs (evidence: FP03-012)
- When required_output == 'complete_model' && available_outputs does not contain 'floor_slabs', publish fails, work_order_ended becomes true, work_units decreases by 1, remaining_calls decreases by 1, walls_with_openings is added to available_outputs (evidence: FP03-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs includes assembled_plan, east_metric, source_sheets, and west_metric, wall_axes is added to available_outputs; remaining_calls decreases by 1; work_units decreases by 1 (evidence: FP03-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains assembled_plan, east_metric, source_sheets, split_axes, wall_axes, wall_network, west_metric, wall_solids is added to available_outputs; remaining_calls decreases by 1; work_units decreases by 1 (evidence: FP03-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs does not include 'door_positions' and 'resolve_door_positions' has not been completed before, produce 'door_positions' and consume 1 work unit and 1 remaining call (evidence: FP03-003)
- When available_outputs does not include 'door_positions' and 'resolve_door_positions' has been completed before, void the candidate and consume 1 work unit and 1 remaining call (evidence: FP03-001)

The effect is unknown when no single branch applies.

### Unresolved

- The void in FP03-001 may be due to system tracking errors or unobserved prior completions, as inventory checks alone cannot confirm all prerequisites.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains assembled_plan, east_metric, source_sheets, wall_axes, west_metric, split_axes is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1 (evidence: FP03-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains east_metric, source_sheets, and west_metric, assembled_plan is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1 (evidence: FP03-002)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance depends on subsequent processing (e.g., trace_rooms, resolve_door_positions) completing required outputs like floor_slabs or door_positions, which is not directly determined by stitch_sheets execution alone.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains assembled_plan, east_metric, source_sheets, split_axes, wall_axes, wall_network, west_metric and required_output is floor_slabs, complete_model, or door_positions, Adds room_boundaries to available_outputs, consumes 1 work unit and 1 remaining call, with processing status processing_completed. (evidence: FP03-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains assembled_plan, east_metric, source_sheets, split_axes, wall_axes, west_metric, Adds wall_network to available_outputs, decreases work_units by 1, decreases remaining_calls by 1 (evidence: FP03-010)

The effect is unknown when no single branch applies.
