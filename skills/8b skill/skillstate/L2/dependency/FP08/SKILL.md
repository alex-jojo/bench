# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', and 'wall_network', add 'floor_slabs' to available_outputs, reduce remaining_calls by 1, and decrease work_units by 1 (evidence: FP08-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When required_output == 'door_positions' or required_output == 'floor_slabs' or required_output == 'complete_model' or required_output == 'walls_with_openings' and available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', add 'wall_footprints' to available_outputs, remaining_calls -= 1, work_units -= 1, operation_status == 'processing_completed' (evidence: FP08-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When required_output == 'metric_mosaic' and 'assembled_plan' in available_outputs and 'source_sheets' in available_outputs, call 'calibrate_mosaic' with work_order_id from opening.initial.work_order_id, adding 'metric_mosaic' to available_outputs. Consumes 1 call and 1 work unit. No removals or failures recorded. (evidence: FP08-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'door_positions' and 'wall_solids', add 'walls_with_openings' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP08-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When required_output in ['door_positions', 'floor_slabs', 'walls_with_openings', 'complete_model'] and 'assembled_plan' in available_outputs and 'metric_mosaic' in available_outputs and 'source_sheets' in available_outputs, add 'wall_axes' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP08-009)

The effect is unknown when no single branch applies.

### Unresolved

- If the required_output is not one of the specified types or any of the prerequisite outputs are missing, the action's necessity and outcome cannot be determined from the provided evidence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains assembled_plan, metric_mosaic, source_sheets, split_axes, wall_axes, wall_footprints, wall_network, produce wall_solids, consume 1 work unit and 1 call, add wall_solids to available_outputs, reduce remaining_calls by 1, and set operation_status to processing_completed (evidence: FP08-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When required_output == 'door_positions' and available_outputs contains 'assembled_plan' and available_outputs contains 'wall_axes' and available_outputs contains 'room_boundaries' and available_outputs contains 'split_axes' and available_outputs contains 'wall_footprints' and available_outputs contains 'wall_network', add 'door_positions' to available_outputs and reduce remaining_calls by 1 and reduce work_units by 1 (evidence: FP08-004)
- When required_output == 'door_positions' and available_outputs does not contain 'walls_with_openings' and available_outputs contains 'wall_solids' and available_outputs contains 'wall_network', candidate_voided becomes true and remaining_calls decreases by 1 and work_units decreases by 1 (evidence: FP08-001)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of 'walls_with_openings' as a prerequisite for 'resolve_door_positions' conflicts with cases where the action succeeded without it. Further evidence is needed to determine if 'walls_with_openings' is universally required or context-dependent.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'wall_axes' and work_units >= 1 and remaining_calls >= 1, add 'split_axes' to available_outputs, subtract 1 from work_units, subtract 1 from remaining_calls (evidence: FP08-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When required_output == 'assembled_plan' and action.name == 'stitch_sheets' and 'source_sheets' in before_outputs, produce 'assembled_plan', consume 1 call and 1 work_unit, add 'assembled_plan' to available_outputs, remove 'source_sheets' from available_outputs (evidence: FP08-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'wall_axes' and 'wall_network' and work_units >= 7, processing_completed, adds 'room_boundaries' to available_outputs, consumes 1 work unit and 1 call (evidence: FP08-007)

The effect is unknown when no single branch applies.

### Unresolved

- The failure case (FP08-002) shows trace_rooms could void the candidate when prerequisites are missing, but the exact missing item (e.g., 'room_boundaries' or other dependencies) is not definitively resolved by the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When required_output == 'door_positions' or required_output == 'floor_slabs' or required_output == 'walls_with_openings' or required_output == 'complete_model' and available_outputs contains 'assembled_plan' and 'metric_mosaic' and 'source_sheets' and 'split_axes' and 'wall_axes', produce 'wall_network', consume 1 call and 1 work unit, add 'wall_network' to available_outputs, reduce remaining_calls by 1 and work_units by 1 (evidence: FP08-011)

The effect is unknown when no single branch applies.
