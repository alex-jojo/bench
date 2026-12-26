# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and available_outputs contains 'assembled_plan' and 'metric_mosaic' and 'source_sheets' and ('split_axes' or 'wall_axes' or 'wall_network'), add 'floor_slabs' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, status 'processing_completed' (evidence: FP02-003)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about exact input dependencies: some cases lack explicit mention of all required inputs but still succeed. The hypothesis is validated by repeated successful execution across scenarios with consistent resource deltas and output generation.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', and 'wall_axes', add 'wall_footprints' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1; status becomes processing_completed (evidence: FP02-008)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty in cases where 'build_wall_footprints' was processed (processing_completed) but subsequent publication was rejected (R02, R07, R13, R16). This may indicate missing prerequisites not explicitly listed in starting_stock or unobserved inventory changes affecting final deliverable acceptance.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan' and 'source_sheets', add 'metric_mosaic' to available_outputs, consume 1 call and 1 work unit (evidence: FP02-004)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of 'door_positions' or 'wall_axes' in the inventory may be required for successful publication in work_order_id 'floor-plan-FP02-training-R10', as the same inputs led to rejection despite meeting the stated starting_stock requirements.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'door_positions' and 'wall_solids' and work_units >= 1 and remaining_calls >= 1, perform cut_openings, adding 'walls_with_openings' to available_outputs, decreasing work_units by 1 and remaining_calls by 1 (evidence: FP02-011)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about indirect interactions with 'floor_slabs' or 'room_boundaries' not directly observed in training outcomes.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', and 'source_sheets', add 'wall_axes' to available_outputs, consume 1 call and 1 work unit (evidence: FP02-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When required_output == 'walls_with_openings' && available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network'], add 'wall_solids' to available_outputs, reduce remaining_calls by 1, consume 1 work unit (evidence: FP02-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When required_output == 'door_positions' && available_outputs contains 'assembled_plan' && available_outputs contains 'metric_mosaic' && available_outputs contains 'source_sheets' && available_outputs contains 'split_axes' && available_outputs contains 'wall_axes' && available_outputs contains 'wall_network', add 'door_positions' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, set operation_status to 'processing_completed' (evidence: FP02-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'wall_axes'] and required_output is not 'split_axes', add 'split_axes' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP02-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When required_output == 'walls_with_openings' and 'walls_with_openings' not in available_outputs and 'assembled_plan' in available_outputs, call 'cut_openings' with work_order_id == opening.initial.work_order_id (evidence: FP02-001)

The effect is unknown when no single branch applies.

### Unresolved

- The absence of 'walls_with_openings' in available_outputs at publication time may require 'cut_openings' but depends on whether 'walls_solids' or 'door_positions' are present in the inventory. The training evidence does not confirm if 'cut_openings' requires additional inputs beyond the confirmed inventory.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When required_output == 'floor_slabs' and 'assembled_plan' in available_outputs and 'metric_mosaic' in available_outputs and 'source_sheets' in available_outputs and 'split_axes' in available_outputs and 'wall_axes' in available_outputs and 'wall_network' in available_outputs, call trace_rooms, which adds 'room_boundaries' to available_outputs, consumes 1 work unit and 1 call (evidence: FP02-005)
- When required_output == 'complete_model' and 'assembled_plan' in available_outputs and 'door_positions' in available_outputs and 'metric_mosaic' in available_outputs and 'source_sheets' in available_outputs and 'split_axes' in available_outputs and 'wall_axes' in available_outputs and 'wall_network' in available_outputs, call trace_rooms, which adds 'room_boundaries' to available_outputs, consumes 1 work unit and 1 call (evidence: FP02-005)

The effect is unknown when no single branch applies.

### Unresolved

- The eighth entry in the skill description predicts candidate_void while expecting processing_completed, creating uncertainty about error handling. This ambiguity affects the reliability of the trace_rooms action's outcome in certain contexts.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When required_output == 'door_positions' && available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes'] && remaining_calls >= 1 && work_units >= 1, add 'wall_network' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, and publication outcome depends on presence of required_output and other inventory items (evidence: FP02-009)
- When required_output == 'floor_slabs' && available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes'] && remaining_calls >= 1 && work_units >= 1, add 'wall_network' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, and publication outcome depends on presence of required_output and other inventory items (evidence: FP02-009)
- When required_output == 'walls_with_openings' && available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes'] && remaining_calls >= 1 && work_units >= 1, add 'wall_network' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, and publication outcome depends on presence of required_output and other inventory items (evidence: FP02-009)
- When required_output == 'complete_model' && available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes'] && remaining_calls >= 1 && work_units >= 1, add 'wall_network' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, and publication outcome depends on presence of required_output and other inventory items (evidence: FP02-009)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance/rejection varies based on presence of required_output and other inventory items not fully captured in this rule
- One case contradicted expected processing_completed status, two others showed uncertainty in outcomes
