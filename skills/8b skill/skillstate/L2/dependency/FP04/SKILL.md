# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and 'assembled_plan' in available_outputs and 'metric_mosaic' in available_outputs, add 'floor_slabs' to available_outputs, reduce work_units by 1, reduce remaining_calls by 1, set operation_status to 'processing_completed' (evidence: FP04-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains 'assembled_plan' and 'wall_axes' and remaining_calls > 0 and work_units > 0, add 'wall_footprints' to available_outputs, subtract 1 from remaining_calls and work_units (evidence: FP04-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When required_output == 'door_positions' and 'assembled_plan' in available_outputs and 'source_sheets' in available_outputs, add 'metric_mosaic' to available_outputs, consume 1 call and 1 work_unit (evidence: FP04-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'walls_with_openings' and 'wall_solids' in available_outputs and 'door_positions' in available_outputs, processing_completed, adding 'walls_with_openings' to available_outputs. Remaining calls decreased by 1, work_units decreased by 1. (evidence: FP04-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When required_output in ['door_positions', 'floor_slabs', 'walls_with_openings', 'complete_model'] and 'assembled_plan' in available_outputs and 'metric_mosaic' in available_outputs and 'source_sheets' in available_outputs, add 'wall_axes' to available_outputs, consume 1 call and 1 work unit, reduce remaining_calls by 1 and work_units by 1, with processing_completed status (evidence: FP04-008)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance for work orders requiring 'walls_with_openings' or 'complete_model' depends on additional outputs beyond 'wall_axes' (e.g., 'walls_with_openings' requires 'wall_solids' and 'door_positions'), which are not guaranteed by this rule

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', and 'wall_network' and work_units >= 1 and remaining_calls >= 1, add 'wall_solids' to available_outputs, reduce work_units by 1, reduce remaining_calls by 1, and mark operation as processing_completed (evidence: FP04-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', and 'wall_axes', add 'door_positions' to available_outputs, consume 1 work unit and 1 call (evidence: FP04-003)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance for 'resolve_door_positions' depends on additional factors not directly tied to its output. Some cases with 'door_positions' in inventory resulted in publication_rejected, indicating unobserved validation steps.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'wall_axes', add 'split_axes' to available_outputs, subtract 1 from remaining_calls and work_units (evidence: FP04-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'source_sheets' and work_order_id == opening.initial.work_order_id, produce 'assembled_plan', consume 1 call and 1 work_unit, add 'assembled_plan' to available_outputs (evidence: FP04-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When required_output == 'room_boundaries' and available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network'], add 'room_boundaries' to available_outputs, consume 1 work unit and 1 call, mark operation as processing_completed (evidence: FP04-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When required_output == 'wall_network' && available_outputs contains 'assembled_plan' && available_outputs contains 'metric_mosaic' && available_outputs contains 'source_sheets' && available_outputs contains 'split_axes' && available_outputs contains 'wall_axes', add 'wall_network' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, set operation_status to 'processing_completed' (evidence: FP04-010)

The effect is unknown when no single branch applies.
