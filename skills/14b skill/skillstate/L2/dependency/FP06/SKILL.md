# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' && available_outputs contains 'floor_slabs', publish succeeds with publication_accepted, adding 'floor_slabs' to available_outputs, consuming 1 work unit and 1 remaining call. (evidence: FP06-004)
- When required_output == 'walls_with_openings' && available_outputs contains 'walls_with_openings', publish succeeds with publication_accepted, adding 'walls_with_openings' to available_outputs, consuming 1 work unit and 1 remaining call. (evidence: FP06-004)
- When required_output == 'complete_model' && available_outputs contains 'floor_slabs' && available_outputs contains 'walls_with_openings', publish succeeds with publication_accepted, consuming 1 work unit and 1 remaining call. (evidence: FP06-004)
- When required_output != 'floor_slabs' && required_output != 'walls_with_openings' && required_output != 'complete_model', unresolved (evidence: FP06-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains assembled_plan, metric_mosaic, source_sheets, split_axes, wall_axes, wall_network, add wall_footprints to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: FP06-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains assembled_plan and source_sheets, and required_output is door_positions or walls_with_openings, metric_mosaic is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: FP06-005)
- When available_outputs contains assembled_plan, source_sheets, metric_mosaic, door_positions, split_axes, wall_axes, wall_network, and required_output is door_positions, publish succeeds with publication_accepted (evidence: FP06-005)
- When available_outputs contains assembled_plan, source_sheets, metric_mosaic, and required_output is walls_with_openings, publication status remains unresolved (evidence: FP06-005)

The effect is unknown when no single branch applies.

### Unresolved

- Whether walls_with_openings requires additional prerequisites beyond metric_mosaic and starting_stock items

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains wall_solids and door_positions, adds walls_with_openings to available_outputs, decreases remaining_calls by 1, and decreases work_units by 1 (evidence: FP06-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains assembled_plan, metric_mosaic, source_sheets and wall_axes is not present, Adds wall_axes to available_outputs, decrements remaining_calls by 1, decrements work_units by 1 (evidence: FP06-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains assembled_plan, metric_mosaic, source_sheets, split_axes, wall_axes, wall_footprints, wall_network, wall_solids is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: FP06-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains assembled_plan, source_sheets, and metric_mosaic, Adds door_positions to available_outputs, decreases remaining_calls by 1, and decreases work_units by 1 (evidence: FP06-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains assembled_plan, metric_mosaic, source_sheets, and wall_axes, Adds split_axes to available_outputs, consumes 1 work unit and 1 remaining call. Processing completes successfully. (evidence: FP06-007)

The effect is unknown when no single branch applies.

### Unresolved

- Submission acceptance for split_intersections depends on downstream outputs like door_positions, floor_slabs, or walls_with_openings being fully realized in inventory, which cannot be determined from the action's direct prerequisites or effects.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains source_sheets and required_output is walls_with_openings, add assembled_plan to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP06-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains wall_footprints, add room_boundaries to available_outputs, consume 1 work unit and 1 remaining call, operation status is processing_completed (evidence: FP06-006)
- When available_outputs does not contain wall_footprints, end work order with candidate_void, consume 1 work unit and 1 remaining call, no outputs added (evidence: FP06-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs includes wall_axes, Adds wall_network to available_outputs, decreases remaining_calls by 1, decreases work_units by 1 (evidence: FP06-010)

The effect is unknown when no single branch applies.
