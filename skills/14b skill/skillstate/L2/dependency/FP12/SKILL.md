# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs includes assembled_plan, metric_mosaic, room_boundaries, source_sheets, split_axes, wall_axes, wall_network, processing_completed: adds floor_slabs, consumes 1 work unit and 1 remaining call (evidence: FP12-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains assembled_plan, wall_axes, and metric_mosaic, processing completes, adding wall_footprints to inventory (evidence: FP12-010)
- When available_outputs lacks assembled_plan, wall_axes, or metric_mosaic, operation voided due to missing prerequisites for build_wall_footprints (evidence: FP12-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains assembled_plan and source_sheets, add metric_mosaic to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: FP12-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'wall_solids', adds 'walls_with_openings' to available_outputs, decrements remaining_calls by 1, decrements work_units by 1 (evidence: FP12-013)
- When required_output is 'complete_model' and available_outputs contains 'floor_slabs', submission accepted if 'walls_with_openings' and 'floor_slabs' are both present (evidence: FP12-013)

The effect is unknown when no single branch applies.

### Unresolved

- Submission acceptance for 'complete_model' requires both 'walls_with_openings' and 'floor_slabs', but 'floor_slabs' is not produced by 'cut_openings' and must be derived from other operations.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains assembled_plan and source_sheets, Adds wall_axes to available_outputs, decrements remaining_calls by 1, and decrements work_units by 1 (evidence: FP12-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs includes 'wall_axes' and 'wall_network' and 'split_axes' and 'assembled_plan' and 'metric_mosaic', Adds 'wall_solids' to available_outputs, decrements remaining_calls by 1, and decrements work_units by 1. This output is a prerequisite for 'cut_openings' and 'walls_with_openings', but submission success depends on additional dependencies like 'door_positions' and 'floor_slabs' being present in the inventory. (evidence: FP12-012)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty persists about whether 'resolve_door_positions' and 'build_floor_slabs' are explicitly required prerequisites for submission, as some cases execute 'extrude_walls' without confirming them. Pre-call conditions must verify 'door_positions' and 'floor_slabs' availability alongside 'wall_solids' for valid submission.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs includes assembled_plan, metric_mosaic, room_boundaries, source_sheets, split_axes, wall_axes, wall_network, adds door_positions to inventory (evidence: FP12-004)

The effect is unknown when no single branch applies.

### Unresolved

- publication acceptance depends on required_output artifacts beyond door_positions, but no clear rule links missing artifacts to rejection

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains wall_axes, available_outputs adds split_axes, work_units decreases by 1, remaining_calls decreases by 1 (evidence: FP12-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'source_sheets', add 'assembled_plan' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, mark operation_status as 'processing_completed'. (evidence: FP12-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains assembled_plan and wall_network, room_boundaries is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1 (evidence: FP12-007)

The effect is unknown when no single branch applies.

### Unresolved

- Submission acceptance for required_output depends on prerequisites like door_positions, walls_with_openings, and floor_slabs being present in inventory, but this dependency is not directly enforced by trace_rooms itself. Cases like R02, R08, R09, R14, R17 show that even with room_boundaries, missing required outputs lead to publication rejection. The exact set of prerequisites varies by required_output, and no single rule captures all combinations.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs includes assembled_plan, metric_mosaic, source_sheets, split_axes, and wall_axes, Adds wall_network to available_outputs, decrements remaining_calls by 1, and decrements work_units by 1. (evidence: FP12-011)

The effect is unknown when no single branch applies.

### Unresolved

- Submission via 'publish' succeeds only if the work_order's required_output is explicitly present in available_outputs at submission time. This depends on subsequent processing steps (e.g., trace_rooms, extrude_walls, cut_openings) and is not directly determined by 'weld_endpoints' alone.
