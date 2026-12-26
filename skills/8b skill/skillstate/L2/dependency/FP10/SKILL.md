# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains 'room_boundaries' and 'wall_network' and 'metric_mosaic' and work_units >= 7, add 'floor_slabs' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP10-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When required_output == 'walls_with_openings' && available_outputs contains 'assembled_plan' && available_outputs contains 'metric_mosaic' && available_outputs contains 'source_sheets' && available_outputs contains 'split_axes' && available_outputs contains 'wall_axes' && available_outputs contains 'wall_network' && available_outputs does not contain 'wall_solids' && available_outputs does not contain 'door_positions', processing_completed with 'wall_footprints' added to available_outputs, remaining_calls decreased by 1, work_units decreased by 1 (evidence: FP10-009)
- When required_output == 'walls_with_openings' && available_outputs contains 'assembled_plan' && available_outputs contains 'metric_mosaic' && available_outputs contains 'source_sheets' && available_outputs contains 'split_axes' && available_outputs contains 'wall_axes' && available_outputs contains 'wall_network' && available_outputs contains 'wall_solids' && available_outputs contains 'door_positions', processing_completed with 'wall_footprints' added to available_outputs, remaining_calls decreased by 1, work_units decreased by 1 (evidence: FP10-009)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for 'build_wall_footprints' are not fully specified in the training data. While the action consistently produces 'wall_footprints' when executed, its success depends on the presence of specific inputs not explicitly listed in the evidence. The failure in bucket FP10-001 suggests that missing prerequisites (e.g., 'wall_solids' or 'door_positions') may prevent the action from completing successfully, but these are not directly tied to the 'build_wall_footprints' tool itself.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan' and 'source_sheets' and required_output is not 'metric_mosaic', add 'metric_mosaic' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, set operation_status to 'processing_completed' (evidence: FP10-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'door_positions' and 'wall_solids', processing_completed adds 'walls_with_openings' to available_outputs, reduces remaining_calls by 1, and work_units by 1 (evidence: FP10-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains assembled_plan, metric_mosaic, and source_sheets, add wall_axes to available_outputs; decrease remaining_calls by 1; decrease work_units by 1; operation_status is processing_completed (evidence: FP10-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When required_output == 'wall_solids' and 'wall_solids' not in available_outputs and 'assembled_plan' in available_outputs and 'wall_axes' in available_outputs, add 'wall_solids' to available_outputs, consume 1 work_unit and 1 remaining_call (evidence: FP10-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic' and 'wall_axes' and 'wall_network', add 'door_positions' to available_outputs, consume 1 call and 1 work unit, and confirm 'processing_completed' status (evidence: FP10-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs includes ['assembled_plan', 'metric_mosaic', 'source_sheets', 'wall_axes'] and required_output is not 'split_axes', split_axes is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1, and the action consumes 1 call and 1 work unit (evidence: FP10-007)

The effect is unknown when no single branch applies.

### Unresolved

- Publication success depends on additional prerequisites like 'door_positions', 'floor_slabs', and 'walls_with_openings' which are not guaranteed by 'split_intersections' alone. Two cases showed 'publication_rejected' despite 'split_axes' being present, indicating missing dependencies or unobserved factors.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'source_sheets' and arguments.work_order_id == opening.initial.work_order_id, add 'assembled_plan' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: FP10-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When required_output in ['floor_slabs', 'walls_with_openings', 'complete_model'] and 'room_boundaries' not in available_outputs, add 'room_boundaries' to available_outputs, consume 1 call and 1 work unit, reduce remaining_calls by 1 and work_units by 1 (evidence: FP10-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs includes assembled_plan, metric_mosaic, source_sheets, split_axes, wall_axes, add wall_network to available_outputs, consume 1 work unit and 1 call (evidence: FP10-010)

The effect is unknown when no single branch applies.
