# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and 'assembled_plan' in available_outputs and 'metric_mosaic' in available_outputs and 'room_boundaries' in available_outputs and 'source_sheets' in available_outputs and 'split_axes' in available_outputs and 'wall_axes' in available_outputs and 'wall_footprints' in available_outputs and 'wall_network' in available_outputs, add 'floor_slabs' to available_outputs, consume 1 remaining call and 1 work unit, and result in processing_completed status (evidence: FP08-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When required_output == 'wall_footprints' and 'wall_footprints' not in available_outputs, add 'wall_footprints' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP08-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When required_output == 'metric_mosaic' and 'assembled_plan' in available_outputs, added: ['metric_mosaic'], remaining_calls: -1, work_units: -1 (evidence: FP08-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'walls_with_openings' and 'door_positions' in available_outputs and 'wall_solids' in available_outputs, add 'walls_with_openings' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP08-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', and 'source_sheets', and remaining_calls > 0 and work_units > 0, add 'wall_axes' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP08-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', and 'wall_network', add 'wall_solids' to available_outputs, reduce remaining_calls by 1, and decrease work_units by 1 (evidence: FP08-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When required_output == 'door_positions' and available_outputs contains 'wall_axes' and available_outputs contains 'assembled_plan', produces 'door_positions' with processing_completed status and consumes 1 work unit (evidence: FP08-004)
- When required_output != 'door_positions' or available_outputs does not contain 'wall_axes' or available_outputs does not contain 'assembled_plan', action is invalid or prerequisites missing, resulting in candidate_void status (evidence: FP08-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'resolve_door_positions' when 'wall_axes' and 'assembled_plan' are present: some cases succeed (processing_completed) while others fail (candidate_void) despite meeting prerequisites. This suggests potential unobserved dependencies or environmental factors affecting success.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When required_output is door_positions or floor_slabs or walls_with_openings or complete_model AND available_outputs includes assembled_plan, metric_mosaic, source_sheets, wall_axes AND work_units >= 1 AND remaining_calls >= 1, add split_axes to available_outputs, consume 1 work_unit and 1 remaining_call (evidence: FP08-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'source_sheets' and required_output is 'walls_with_openings', processing_completed with added output 'assembled_plan', remaining_calls decreased by 1, work_units decreased by 1 (evidence: FP08-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains assembled_plan and metric_mosaic and source_sheets and split_axes and wall_axes and wall_footprints and wall_network and work_units >= 1 and remaining_calls >= 1, add room_boundaries to available_outputs, consume 1 work unit and 1 call (evidence: FP08-007)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of room_boundaries alone does not guarantee publication acceptance, as seen in case R03 and R09 where room_boundaries was present but the order was rejected. Additional prerequisites or contextual factors may influence final acceptance.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'wall_axes' and 'split_axes' and required_output is not 'wall_network', add 'wall_network' to available_outputs, reduce work_units by 1, reduce remaining_calls by 1, status becomes processing_completed (evidence: FP08-011)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about the necessity of 'split_axes' in all contexts, as one case showed null prediction despite prerequisites being met. Further evidence is needed to confirm if 'split_axes' is always required or if its absence can be tolerated in specific scenarios.
