# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and 'assembled_plan' in available_outputs and 'metric_mosaic' in available_outputs and 'source_sheets' in available_outputs, added: {'floor_slabs'}, delta: {'remaining_calls': -1, 'work_units': -1} (evidence: FP10-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'build_floor_slabs' in cases where 'floor_slabs' was added but publication_rejected occurred due to missing dependencies (e.g., O1, O3, O7, O9, O16, O17).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic', produce 'wall_footprints' and add to available_outputs (evidence: FP10-009)
- When available_outputs does not contain 'assembled_plan' or 'metric_mosaic', candidate_void due to missing prerequisites (evidence: FP10-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in FP10-001 and FP10-009 suggests 'walls_with_openings' may be a downstream dependency, but its absence does not definitively void 'build_wall_footprints' when 'assembled_plan' and 'metric_mosaic' are present.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan' and 'source_sheets', produce 'metric_mosaic', consume 1 work_unit and 1 remaining_call, mark operation as processing_completed. Add 'metric_mosaic' to available_outputs, remove none. If 'metric_mosaic' is required for 'door_positions' publication, confirm validity of intermediate output. (evidence: FP10-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'walls_with_openings' and available_outputs contains ['assembled_plan', 'door_positions', 'metric_mosaic', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network'], add 'walls_with_openings' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1; status: processing_completed (evidence: FP10-012)
- When required_output == 'complete_model' and available_outputs contains ['assembled_plan', 'door_positions', 'floor_slabs', 'metric_mosaic', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network'], add 'walls_with_openings' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1; status: processing_completed (evidence: FP10-012)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes between processing completion and publication acceptance for work_order R04 (rejected) vs R05 (accepted) when 'walls_with_openings' is present. The rule assumes processing success based on tool application, but publication depends on additional deliverables not captured here.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets'] and arguments.work_order_id == opening.initial.work_order_id, add 'wall_axes' to available_outputs; decrement remaining_calls and work_units by 1 (evidence: FP10-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When assembled_plan in available_outputs and door_positions in available_outputs and room_boundaries in available_outputs and work_units >= 1 and remaining_calls >= 1, add 'wall_solids' to available_outputs; subtract 1 from work_units; subtract 1 from remaining_calls (evidence: FP10-011)
- When assembled_plan in available_outputs and door_positions not in available_outputs or room_boundaries not in available_outputs or work_units < 1 or remaining_calls < 1, action voided due to missing prerequisites or insufficient resources (evidence: FP10-011)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty in input alignment for work_order_id R16 and R11, where 'candidate_void' occurred despite expected success.
- Ambiguity in resource depletion triggers for work_units and remaining_calls when thresholds are marginal.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan' and 'wall_axes', add 'door_positions' to available_outputs; consume 1 work_unit; decrement remaining_calls by 1 (evidence: FP10-003)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance depends on factors beyond input presence, as evidenced by R02 (publication_rejected) and R04 (publication_rejected) despite successful processing.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'wall_axes', add 'split_axes' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1; mark operation as 'processing_completed' (evidence: FP10-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'source_sheets' and arguments.work_order_id == opening.initial.work_order_id, add 'assembled_plan' to available_outputs; decrement remaining_calls by 1 and work_units by 1; mark operation as processing_completed (evidence: FP10-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'wall_axes', adds 'room_boundaries' to available_outputs; decreases work_units by 1; decreases remaining_calls by 1 (evidence: FP10-006)
- When available_outputs contains 'assembled_plan', 'door_positions', 'metric_mosaic', 'source_sheets', and 'wall_axes', adds 'room_boundaries' to available_outputs; decreases work_units by 1; decreases remaining_calls by 1 (evidence: FP10-006)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'complete_model' submissions (R04, R09, R14, R17) require outputs not explicitly listed in their starting_stock (e.g., 'split_axes', 'wall_network')
- Whether 'candidate_void' status for 'complete_model' indicates missing dependencies or simply a failed submission

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes' and work_units >= 1, Add 'wall_network' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: FP10-010)

The effect is unknown when no single branch applies.
