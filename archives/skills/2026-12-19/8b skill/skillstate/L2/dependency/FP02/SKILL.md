# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs includes 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', and 'wall_network', produce 'floor_slabs', reduce work_units by 1, reduce remaining_calls by 1, and mark as processing_completed (evidence: FP02-003)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about cases where starting_stock lacks some elements, but no counterexamples exist to challenge the rule.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When required_output == 'walls_with_openings' && available_outputs includes ['assembled_plan','metric_mosaic','source_sheets','split_axes','wall_axes','wall_network'] && remaining_calls > 0 && work_units > 0, add 'wall_footprints' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, and set operation_status to processing_completed with no irreversible failure (evidence: FP02-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan' and 'source_sheets', call calibrate_mosaic, adding 'metric_mosaic' to available_outputs, consuming 1 call and 1 work unit (evidence: FP02-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'wall_solids' and 'door_positions' and required_output is 'walls_with_openings' or 'complete_model' or 'floor_slabs', add 'walls_with_openings' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP02-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When required_output matches 'door_positions', 'walls_with_openings', 'complete_model', or 'floor_slabs', Add 'wall_axes' to available_outputs; decrease remaining_calls by 1 and work_units by 1. Operation status: processing_completed. Pre-call inventory includes 'assembled_plan', 'metric_mosaic', and 'source_sheets'; post-call inventory includes 'wall_axes' in all cases. (evidence: FP02-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When required_output == 'walls_with_openings' && available_outputs contains 'wall_axes' && available_outputs contains 'assembled_plan' && available_outputs contains 'metric_mosaic' && available_outputs contains 'source_sheets' && available_outputs contains 'split_axes' && available_outputs contains 'wall_footprints' && available_outputs contains 'wall_network', produce 'wall_solids', consume 1 work unit and 1 call (evidence: FP02-010)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty persists regarding unstated prerequisites or inventory variations that may affect success in edge cases, though no counterexamples exist in the data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When required_output == 'door_positions' and available_outputs contains 'assembled_plan' and 'metric_mosaic' and work_units >= 1 and remaining_calls >= 1, add 'door_positions' to available_outputs, consume 1 work unit and 1 call (evidence: FP02-002)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of 'assembled_plan' and 'metric_mosaic' is necessary but not sufficient for success. Cases where required_output did not match 'door_positions' resulted in publication_rejected despite successful execution of 'resolve_door_positions'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'wall_axes'], add 'split_axes' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP02-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'source_sheets' and required_output is 'walls_with_openings', add 'assembled_plan' to available_outputs, consume 1 call and 1 work_unit (evidence: FP02-001)

The effect is unknown when no single branch applies.

### Unresolved

- The publication_rejected outcome for the submit action may indicate hidden requirements not directly tied to the stitch_sheets operation, but no direct prerequisite conflicts were identified for the stitched output.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs does not include 'room_boundaries', add 'room_boundaries' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP02-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes'] and remaining_calls > 0 and work_units > 0, add 'wall_network' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP02-009)

The effect is unknown when no single branch applies.
