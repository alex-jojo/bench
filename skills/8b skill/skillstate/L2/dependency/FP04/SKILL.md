# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and 'assembled_plan' in available_outputs and 'metric_mosaic' in available_outputs and 'room_boundaries' in available_outputs and 'source_sheets' in available_outputs and ('split_axes' in available_outputs or 'wall_axes' in available_outputs or 'wall_network' in available_outputs), add 'floor_slabs' to available_outputs, consume 1 call and 1 work unit (evidence: FP04-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', and 'wall_network' and remaining_calls > 0 and work_units > 0, add 'wall_footprints' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP04-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan' and 'source_sheets' and work_units >= 1 and remaining_calls >= 1, perform calibrate_mosaic, adding 'metric_mosaic' to available_outputs, decrementing remaining_calls by 1 and work_units by 1 (evidence: FP04-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'door_positions' and 'wall_solids', add 'walls_with_openings' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP04-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When required_output in ['door_positions', 'floor_slabs', 'walls_with_openings', 'complete_model'] and available_outputs == ['assembled_plan', 'metric_mosaic', 'source_sheets'], available_outputs becomes ['assembled_plan', 'metric_mosaic', 'source_sheets', 'wall_axes'], remaining_calls decreases by 1, work_units decreases by 1 (evidence: FP04-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When required_output == 'walls_with_openings' && available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network'], add 'wall_solids' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: FP04-011)
- When required_output == 'complete_model' && available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network'], add 'wall_solids' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: FP04-011)
- When required_output == 'floor_slabs' && available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network'], add 'wall_solids' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: FP04-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan' and 'wall_network', produce 'door_positions', consume 1 work unit and 1 call, status: processing_completed (evidence: FP04-003)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about whether additional inputs might be sufficient in some cases, but the evidence confirms 'assembled_plan' and 'wall_network' are essential.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'wall_axes' and required_output is not 'split_axes', add 'split_axes' to available_outputs, consume 1 call and 1 work unit, status becomes 'processing_completed' (evidence: FP04-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When required_output == 'walls_with_openings' && arguments.work_order_id == opening.initial.work_order_id && 'source_sheets' in available_outputs, add 'assembled_plan' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, set operation_status to processing_completed (evidence: FP04-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic' and 'source_sheets' and 'split_axes' and 'wall_axes' and 'wall_network' and required_output is 'room_boundaries', add 'room_boundaries' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, consume 1 call (evidence: FP04-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains ['assembled_plan','metric_mosaic','source_sheets','split_axes','wall_axes'] and remaining_calls > 0 and work_units > 0, add 'wall_network' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP04-010)

The effect is unknown when no single branch applies.
