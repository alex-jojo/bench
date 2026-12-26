# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains room_boundaries and wall_network, Adds floor_slabs to available_outputs, decreases remaining_calls by 1, decreases work_units by 1 (evidence: FP01-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When required_output == 'walls_with_openings' && available_outputs does not contain 'wall_footprints', Adds 'wall_footprints' to available_outputs, decrements remaining_calls by 1, and decrements work_units by 1. (evidence: FP01-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets', adds 'east_metric' to available_outputs, decrements remaining_calls by 1, decrements work_units by 1 (evidence: FP01-003)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'west_metric' is a prerequisite for 'calibrate_east_sheet' remains uncertain, as it was absent in one case (S3) yet the action succeeded without voiding the candidate. The correlation between 'west_metric' presence and success (3/4 cases) does not confirm a strict requirement.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains east_metric and source_sheets, Adds west_metric to available_outputs, decreases work_units by 1, decreases remaining_calls by 1 (evidence: FP01-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'walls_with_openings' && available_outputs contains 'wall_solids' && available_outputs contains 'door_positions', add 'walls_with_openings' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP01-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When :{, available_outputs includes wall_axes, work_units decreases by 1, remaining_calls decreases by 1 (evidence: FP01-007)
- When available_outputs contains assembled_plan, east_metric, source_sheets, and west_metric, available_outputs includes wall_axes, work_units decreases by 1, remaining_calls decreases by 1 (evidence: FP01-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains assembled_plan, east_metric, source_sheets, split_axes, wall_axes, wall_footprints, wall_network, west_metric and work_units >= 1 and remaining_calls >= 1, add wall_solids to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: FP01-010)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance after extrude_walls depends on additional outputs like door_positions (for complete_model) or floor_slabs (for complete_model), which are not guaranteed by this action alone. Cases R03 and R15 show that even with wall_solids, missing required outputs can lead to publication rejection. The presence of room_boundaries in some states (S2, S3, S6) but not others suggests it may be conditionally relevant but not strictly required for extrude_walls execution.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When required_output == 'door_positions' && available_outputs contains 'assembled_plan' && available_outputs contains 'east_metric' && available_outputs contains 'source_sheets' && available_outputs contains 'split_axes' && available_outputs contains 'wall_axes' && available_outputs contains 'wall_network' && available_outputs contains 'west_metric', add 'door_positions' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; publication_accepted if required_output is 'door_positions' and no other prerequisites are needed (evidence: FP01-002)
- When required_output != 'door_positions' && available_outputs contains 'door_positions', add 'door_positions' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; publication_rejected if required_output is 'complete_model' or 'walls_with_openings' without additional prerequisites like 'floor_slabs' or 'wall_solids' (evidence: FP01-002)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'resolve_door_positions' alone is sufficient for 'walls_with_openings' when 'wall_solids' is present but 'floor_slabs' is missing (cases R04, R05, R18 show mixed outcomes based on other inventory items)

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains wall_axes and required_output is door_positions or floor_slabs or walls_with_openings or complete_model, split_axes is added to available_outputs, consuming 1 work unit and 1 remaining call. Publication success depends on required_output being confirmed in inventory before submission, independent of split_axes. (evidence: FP01-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When required_output in ["door_positions", "floor_slabs"] and available_outputs contains "east_metric" and available_outputs contains "west_metric", add "assembled_plan" to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: FP01-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains assembled_plan, east_metric, source_sheets, split_axes, wall_axes, wall_network, and west_metric, Adds room_boundaries to available_outputs, decreases work_units by 1, and decreases remaining_calls by 1 (evidence: FP01-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains wall_axes and split_axes, Adds wall_network to available_outputs, decreases work_units by 1, and decreases remaining_calls by 1 (evidence: FP01-009)

The effect is unknown when no single branch applies.
