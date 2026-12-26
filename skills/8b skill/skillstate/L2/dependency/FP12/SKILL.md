# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' && available_outputs does not include 'floor_slabs' && work_units >= 1 && remaining_calls >= 1, add 'floor_slabs' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: FP12-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains 'assembled_plan', 'wall_axes', and 'wall_network', add 'wall_footprints' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP12-010)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of 'assembled_plan', 'wall_axes', and 'wall_network' is necessary but not sufficient for success, as evidenced by FP12-001 where these inputs were present but the action failed with 'candidate_void' status. Other prerequisites (e.g., unresolved door positions or unsplit axes) may influence outcome, but no additional conditions are observed in examples.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs includes 'assembled_plan' and work_units > 0 and remaining_calls > 0, add 'metric_mosaic' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1, and mark operation as processing_completed (evidence: FP12-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'walls_with_openings' or required_output == 'complete_model' and 'door_positions' in available_outputs and 'wall_solids' in available_outputs, add 'walls_with_openings' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP12-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs includes 'assembled_plan', 'metric_mosaic', and 'source_sheets', add 'wall_axes' to available_outputs, reduce remaining_calls by 1, and reduce work_units by 1 (evidence: FP12-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When required_output in ['walls_with_openings', 'complete_model'] and 'assembled_plan' in available_outputs and 'metric_mosaic' in available_outputs and 'wall_axes' in available_outputs and 'wall_network' in available_outputs, add 'wall_solids' to available_outputs, consume 1 work unit, and decrease remaining_calls by 1 (evidence: FP12-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'walls_with_openings', add 'door_positions' to available_outputs, reduce work_units by 1, reduce remaining_calls by 1 (evidence: FP12-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for resolve_door_positions when 'walls_with_openings' is absent (FP12-002) and present (FP12-004). The rule assumes 'walls_with_openings' is a prerequisite, but no direct evidence links its absence to candidate_void in all cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'wall_axes', add 'split_axes' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, and set operation_status to 'processing_completed' with no irreversible failure (evidence: FP12-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When arguments.work_order_id == opening.initial.work_order_id && available_outputs contains 'source_sheets' && required_output == 'walls_with_openings', add 'assembled_plan' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, mark operation as processing_completed (evidence: FP12-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When required_output == 'door_positions' or required_output == 'floor_slabs' and 'assembled_plan' and 'metric_mosaic' and 'source_sheets' and 'split_axes' and 'wall_axes' and 'wall_network' in available_outputs, add 'room_boundaries' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP12-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'split_axes' and 'wall_axes', produces 'wall_network', consumes 1 work unit (evidence: FP12-011)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for 'weld_endpoints' remain uncertain due to lack of explicit tool requirements, though 'split_axes' and 'wall_axes' are consistently present in pre-call inventories.
