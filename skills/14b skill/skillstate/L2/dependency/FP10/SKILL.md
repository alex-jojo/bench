# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains room_boundaries, adds floor_slabs to available_outputs, decreases remaining_calls by 1, and decreases work_units by 1 (evidence: FP10-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs includes 'wall_axes' and 'wall_network', adds 'wall_footprints' to available_outputs, consumes 1 work unit, and decrements remaining_calls by 1 (evidence: FP10-009)
- When available_outputs does not include 'wall_axes' or 'wall_network', results in 'candidate_void' status, ends the work order, and decrements work_units and remaining_calls (evidence: FP10-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan', Adds 'metric_mosaic' to available_outputs, decreases work_units by 1, decreases remaining_calls by 1 (evidence: FP10-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'complete_model' && available_outputs contains 'floor_slabs' && available_outputs contains 'wall_solids' && available_outputs contains 'door_positions', add 'walls_with_openings' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP10-012)
- When required_output == 'walls_with_openings' && available_outputs contains 'wall_solids' && available_outputs contains 'door_positions', add 'walls_with_openings' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP10-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains assembled_plan, metric_mosaic, and source_sheets, add wall_axes to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP10-008)

The effect is unknown when no single branch applies.

### Unresolved

- Whether extract_wall_axes is sufficient for publication acceptance depends on additional prerequisites not captured in this rule. For example, R06 (required_output: floor_slabs) and R09 (required_output: complete_model) failed publication despite wall_axes being present, indicating other missing dependencies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains wall_axes, wall_network, and assembled_plan, Adds wall_solids to inventory, consumes 1 work unit, reduces remaining_calls by 1 (evidence: FP10-011)
- When available_outputs lacks wall_axes or wall_network or assembled_plan, Operation fails (candidate_voided) (evidence: FP10-011)

The effect is unknown when no single branch applies.

### Unresolved

- Deliverable acceptance (e.g., publication) depends on downstream operations like cut_openings and resolve_door_positions completing successfully, which is not captured in this rule.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When required_output == 'door_positions' && available_outputs contains 'door_positions', publication_accepted (evidence: FP10-003)
- When required_output == 'walls_with_openings' && available_outputs contains 'walls_with_openings', publication_accepted (evidence: FP10-003)
- When required_output == 'complete_model' && available_outputs contains 'floor_slabs' && available_outputs contains 'walls_with_openings' && available_outputs contains 'door_positions', publication_accepted (evidence: FP10-003)
- When required_output == 'complete_model' && (available_outputs does not contain 'floor_slabs' || available_outputs does not contain 'walls_with_openings' || available_outputs does not contain 'door_positions'), publication_rejected (evidence: FP10-003)

The effect is unknown when no single branch applies.

### Unresolved

- The rule assumes that 'complete_model' requires all three components (floor_slabs, walls_with_openings, door_positions) based on cases R10 and R19, but the training data does not explicitly state this as a universal requirement. Some cases (e.g., R04, R17) show partial inventories with 'walls_with_openings' but still fail, suggesting additional unmentioned prerequisites may exist. The exact composition of 'complete_model' remains partially ambiguous.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains wall_axes, Adds split_axes to available_outputs, decreases remaining_calls by 1, decreases work_units by 1, and results in processing_completed (evidence: FP10-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains source_sheets and required_output is walls_with_openings, execute stitch_sheets, add assembled_plan to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: FP10-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'assembled_plan' and 'wall_axes', Adds 'room_boundaries' to available_outputs, decrements work_units by 1, and decrements remaining_calls by 1 (evidence: FP10-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains assembled_plan, metric_mosaic, source_sheets, split_axes, and wall_axes, Adds wall_network to available_outputs, decrements remaining_calls by 1, and decrements work_units by 1. (evidence: FP10-010)

The effect is unknown when no single branch applies.

### Unresolved

- Publication via publish depends on required_output being present in available_outputs, which varies per work_order and is not determined by weld_endpoints execution alone.
