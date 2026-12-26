# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains assembled_plan, metric_mosaic, source_sheets and required_output is floor_slabs, adds floor_slabs to available_outputs, decrements remaining_calls by 1, decrements work_units by 1 (evidence: FP04-004)
- When available_outputs contains assembled_plan, metric_mosaic, source_sheets and required_output is complete_model, adds floor_slabs to available_outputs, decrements remaining_calls by 1, decrements work_units by 1 (evidence: FP04-004)
- When available_outputs contains assembled_plan, metric_mosaic, source_sheets and required_output is walls_with_openings, adds floor_slabs to available_outputs, decrements remaining_calls by 1, decrements work_units by 1 (evidence: FP04-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains 'wall_footprints' and required_output is 'walls_with_openings' or 'complete_model' and available_outputs includes 'walls_with_openings' and 'door_positions' and 'floor_slabs', publish succeeds, work_order_ended becomes true, remaining_calls decreases by 1, work_units decreases by 1 (evidence: FP04-009)
- When available_outputs contains 'wall_footprints' but required_output is 'door_positions' or 'floor_slabs' or 'complete_model' and at least one of 'walls_with_openings', 'door_positions', 'floor_slabs' is missing, publish fails, work_order_ended becomes true, remaining_calls decreases by 1, work_units decreases by 1 (evidence: FP04-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains assembled_plan, add metric_mosaic to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: FP04-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'walls_with_openings' && available_outputs contains 'walls_with_openings', Add 'walls_with_openings' to inventory; consume 1 work unit and 1 remaining call. Submission accepted if required_output is 'walls_with_openings' and 'walls_with_openings' is present. (evidence: FP04-012)
- When required_output == 'complete_model' && available_outputs contains 'floor_slabs' && available_outputs contains 'walls_with_openings', Add 'walls_with_openings' to inventory; consume 1 work unit and 1 remaining call. Submission accepted if required_output is 'complete_model' and both 'floor_slabs' and 'walls_with_openings' are present. (evidence: FP04-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When :{, { (evidence: FP04-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains wall_solids and required_output is walls_with_openings, publish succeeds if walls_with_openings is present in available_outputs (evidence: FP04-011)
- When available_outputs contains wall_solids and required_output is complete_model, publish succeeds if floor_slabs and walls_with_openings are both present in available_outputs (evidence: FP04-011)
- When available_outputs contains wall_solids and required_output is door_positions, publish fails due to missing door_positions (evidence: FP04-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains door_positions and required_output is door_positions, publication_accepted (evidence: FP04-003)
- When available_outputs contains door_positions but required_output is not door_positions, publication_rejected (evidence: FP04-003, FP04-001)
- When available_outputs does not contain door_positions, candidate_void (evidence: FP04-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains wall_axes, split_axes is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1 (evidence: FP04-007)

The effect is unknown when no single branch applies.

### Unresolved

- split_axes presence alone does not guarantee publication acceptance; required_output fulfillment depends on unexecuted steps like resolve_door_positions (for door_positions) or cut_openings (for walls_with_openings), which are not confirmed in cases where split_intersections succeeded but submissions failed (e.g., R02, R06, R07, R17, R18).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains source_sheets and required_output is walls_with_openings, assembled_plan is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1 (evidence: FP04-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'assembled_plan', Adds 'room_boundaries' to available_outputs, decreases remaining_calls by 1, and decreases work_units by 1 (evidence: FP04-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs includes assembled_plan, metric_mosaic, source_sheets, split_axes, wall_axes, Adds wall_network to available_outputs, decreases remaining_calls by 1, decreases work_units by 1 (evidence: FP04-010)

The effect is unknown when no single branch applies.
