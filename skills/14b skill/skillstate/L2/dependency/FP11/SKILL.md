# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' && available_outputs contains 'assembled_plan' && available_outputs contains 'east_metric' && available_outputs contains 'room_boundaries' && available_outputs contains 'source_sheets' && available_outputs contains 'split_axes' && available_outputs contains 'wall_axes' && available_outputs contains 'wall_network' && available_outputs contains 'west_metric', Adds 'floor_slabs' to available_outputs, consumes 1 work unit, and 1 remaining call. Submission is accepted when 'floor_slabs' is the required_output (e.g., R01, R13, R20). (evidence: FP11-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains 'room_boundaries', Adds 'wall_footprints' to available_outputs, consumes 1 work unit and 1 remaining call. The operation status is 'processing_completed'. (evidence: FP11-010)
- When available_outputs does not contain 'room_boundaries', Marks the candidate as voided, consumes 1 work unit and 1 remaining call. The operation status is 'candidate_void'. (evidence: FP11-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When required_output in available_outputs, publication_accepted (evidence: FP11-005)
- When required_output not in available_outputs, publication_rejected (evidence: FP11-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs includes 'east_metric' and 'source_sheets', Adds 'west_metric' to available_outputs, consumes 1 work unit and 1 remaining call (evidence: FP11-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'walls_with_openings' && 'walls_with_openings' in available_outputs, publish is accepted, work_units decreases by 1, remaining_calls decreases by 1, 'walls_with_openings' added to available_outputs (evidence: FP11-013)
- When required_output == 'complete_model' && 'walls_with_openings' in available_outputs && 'floor_slabs' in available_outputs, publish is accepted, work_units decreases by 1, remaining_calls decreases by 1, 'walls_with_openings' added to available_outputs (evidence: FP11-013)
- When required_output == 'complete_model' && ('walls_with_openings' not in available_outputs || 'floor_slabs' not in available_outputs), publish is rejected, work_units decreases by 1, remaining_calls decreases by 1, 'walls_with_openings' added to available_outputs (evidence: FP11-013)

The effect is unknown when no single branch applies.

### Unresolved

- Whether other required_outputs (not 'walls_with_openings' or 'complete_model') have implicit dependencies not captured in the training data

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs includes assembled_plan, east_metric, source_sheets, west_metric and required_output is floor_slabs or door_positions or walls_with_openings or complete_model, Adds wall_axes to available_outputs, decreases remaining_calls by 1, decreases work_units by 1 (evidence: FP11-009)

The effect is unknown when no single branch applies.

### Unresolved

- Success of publish depends on subsequent steps completing required outputs like floor_slabs or door_positions, which is not captured in this rule's immediate effect

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains wall_network and wall_axes, Adds wall_solids to available_outputs, decreases work_units by 1, decreases remaining_calls by 1 (evidence: FP11-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When required_output == 'door_positions' && available_outputs contains 'door_positions', publish() is valid and completes the work order with publication_accepted. (evidence: FP11-004)
- When required_output != 'door_positions' && available_outputs contains 'door_positions' && required_output not fully present in available_outputs, publish() is invalid and results in publication_rejected. (evidence: FP11-004, FP11-002)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'door_positions' alone is sufficient for deliverables requiring additional components like 'walls_with_openings' or 'floor_slabs' when not explicitly tested in the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains wall_axes, add split_axes to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: FP11-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'east_metric', 'source_sheets', and 'west_metric', Adds 'assembled_plan' to available_outputs, decreases work_units and remaining_calls by 1 (evidence: FP11-003)

The effect is unknown when no single branch applies.

### Unresolved

- The 'stitch_sheets' action's success does not guarantee final deliverable acceptance, as seen in cases like R06, R07, R17, and R19 where publication was rejected despite successful 'stitch_sheets' execution. The failure in these cases was due to missing required outputs (e.g., 'floor_slabs', 'door_positions') rather than the 'stitch_sheets' action itself. This indicates that while 'stitch_sheets' is a necessary step, it is not sufficient for deliverable acceptance without additional processing steps.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When :{, room_boundaries is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: FP11-007)
- When required_output is complete_model and walls_with_openings or door_positions are missing, publication_rejected (evidence: FP11-007)
- When required_output is door_positions and room_boundaries is present, publication_accepted (evidence: FP11-007)
- When required_output is floor_slabs and room_boundaries and floor_slabs are present, publication_accepted (evidence: FP11-007)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance for complete_model depends on both walls_with_openings and door_positions being present, but these are not direct outputs of trace_rooms.
- The relationship between required_output and submission acceptance is not fully captured by trace_rooms execution alone.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains wall_axes and split_axes, add wall_network to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: FP11-011)

The effect is unknown when no single branch applies.

### Unresolved

- Submission acceptance depends on required_output being confirmed in inventory, not directly on wall_network presence. Cases like R02 (complete_model rejected despite wall_network) indicate this dependency, but no rule is derived for submission logic itself.
