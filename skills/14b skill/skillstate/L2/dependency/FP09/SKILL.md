# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' && available_outputs contains 'floor_slabs', Adds 'floor_slabs' to inventory, consumes 1 work unit and 1 call. Submission succeeds if required_output is 'floor_slabs' and no other required outputs are missing. (evidence: FP09-005)
- When required_output != 'floor_slabs' && available_outputs contains 'floor_slabs', Adds 'floor_slabs' to inventory, consumes 1 work unit and 1 call. Submission may fail if required_output requires additional outputs (e.g., 'walls_with_openings' for 'complete_model'). (evidence: FP09-005)

The effect is unknown when no single branch applies.

### Unresolved

- Cases where required_output depends on multiple outputs (e.g., 'complete_model') but only 'floor_slabs' is checked here.
- Uncertainty about whether other dependencies (e.g., 'walls_with_openings') are implicitly required when required_output is not 'floor_slabs'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When required_output is walls_with_openings or complete_model and wall_footprints not in available_outputs and (assembled_plan in available_outputs and east_metric in available_outputs and source_sheets in available_outputs and split_axes in available_outputs and wall_axes in available_outputs and wall_network in available_outputs and west_metric in available_outputs) and door_positions not in available_outputs and room_boundaries not in available_outputs, execute build_wall_footprints results in candidate_void, consumes one call, decrements remaining_calls and work_units by 1, and ends the work order (evidence: FP09-001)
- When required_output is walls_with_openings or complete_model and wall_footprints not in available_outputs and (assembled_plan in available_outputs and east_metric in available_outputs and source_sheets in available_outputs and split_axes in available_outputs and wall_axes in available_outputs and wall_network in available_outputs and west_metric in available_outputs) and (door_positions in available_outputs or room_boundaries in available_outputs), execute build_wall_footprints, which adds wall_footprints to available_outputs, decrements remaining_calls and work_units by 1 (evidence: FP09-009)

The effect is unknown when no single branch applies.

### Unresolved

- The action build_wall_footprints may succeed or fail when required_output is walls_with_openings or complete_model and wall_footprints is not in available_outputs, depending on factors not fully captured by the provided conditions.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets', Adds 'east_metric' to available_outputs, decrements work_units by 1, decrements remaining_calls by 1 (evidence: FP09-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When required_output is present in available_outputs, publication_accepted (evidence: FP09-013)
- When required_output is absent from available_outputs, publication_rejected (evidence: FP09-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs includes wall_solids and door_positions, adds walls_with_openings to available_outputs, decreases work_units by 1, decreases remaining_calls by 1 (evidence: FP09-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains assembled_plan, east_metric, source_sheets, and west_metric, wall_axes is added to available_outputs; remaining_calls decreases by 1; work_units decreases by 1 (evidence: FP09-008)
- When available_outputs contains assembled_plan, east_metric, source_sheets, and west_metric but required_output is not present in available_outputs, wall_axes is added to available_outputs; remaining_calls decreases by 1; work_units decreases by 1; publication may be rejected if required_output is missing (evidence: FP09-008)

The effect is unknown when no single branch applies.

### Unresolved

- The success of publication depends on required_output being present in available_outputs, which may require additional steps like resolve_door_positions or build_floor_slabs. Cases with same inputs but different outcomes (e.g., R01 vs R06) show this dependency.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains wall_network and wall_axes, add wall_solids to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: FP09-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', and 'split_axes', door_positions is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1 (evidence: FP09-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains wall_axes, split_axes is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1 (evidence: FP09-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains east_metric, source_sheets, and west_metric, assembled_plan is added to available_outputs; work_units decreases by 1; remaining_calls decreases by 1 (evidence: FP09-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains assembled_plan, east_metric, source_sheets, split_axes, wall_axes, wall_network, west_metric, Adds room_boundaries to available_outputs, consumes 1 work unit, reduces remaining_calls by 1. Submission requires required_output (floor_slabs, walls_with_openings, or complete_model) to be present in available_outputs. For complete_model, both floor_slabs and walls_with_openings must be present along with door_positions. (evidence: FP09-006)

The effect is unknown when no single branch applies.

### Unresolved

- Whether additional hidden prerequisites beyond available_outputs affect submission acceptance for complete_model (e.g., wall_solids or wall_footprints not explicitly listed in case_outcomes).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains split_axes and wall_axes, Adds wall_network to available_outputs, decreases remaining_calls by 1, decreases work_units by 1 (evidence: FP09-010)

The effect is unknown when no single branch applies.
