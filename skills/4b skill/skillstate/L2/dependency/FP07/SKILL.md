# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'west_metric' and work_units >= 1, add 'floor_slabs' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1; mark 'floor_slabs' as confirmed in inventory (evidence: FP07-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'west_metric', and 'split_axes', add 'wall_footprints' to available_outputs; mark processing as completed; decrease work_units by 1; decrease remaining_calls by 1 (evidence: FP07-010)
- When available_outputs missing any of 'assembled_plan', 'east_metric', 'west_metric', or 'split_axes', candidate_void; no changes to inventory (evidence: FP07-010)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in R01 and R15 for 'build_wall_footprints' when 'assembled_plan' is present but 'split_axes' is missing, leading to inconsistent publication results.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets', add 'east_metric' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1; mark operation as processing_completed (evidence: FP07-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets', add 'west_metric' to available_outputs; decrement work_units by 1, remaining_calls by 1; mark processing as completed (evidence: FP07-014)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for required_outputs ('door_positions', 'floor_slabs', 'walls_with_openings') after calibrating 'west_metric' despite confirmed processing, but this is not part of the immediate rule effect.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'wall_solids' and work_order_id matches opening.initial.work_order_id, Add 'walls_with_openings' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1. Processing status: processing_completed. No removed items. Prerequisite: 'wall_solids' must be present in pre-call inventory. (evidence: FP07-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'west_metric'], add 'wall_axes' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1; status: processing_completed (evidence: FP07-009)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance for 'door_positions' and 'floor_slabs' depends on unresolved criteria despite 'wall_axes' being consistently produced.
- Uncertainty about broader dependencies of 'wall_axes' beyond 'door_positions' and 'walls_with_openings'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', 'west_metric' and required_output is 'walls_with_openings' or 'complete_model', add 'wall_solids' to available_outputs, subtract 1 work_unit, and mark 'wall_solids' as a required intermediate for 'walls_with_openings' and 'complete_model' (evidence: FP07-012)
- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', 'west_metric' and required_output is 'floor_slabs', add 'wall_solids' to available_outputs, subtract 1 work_unit, but note that 'floor_slabs' remains unresolved as a required_output for 'complete_model' acceptance (evidence: FP07-012)

The effect is unknown when no single branch applies.

### Unresolved

- Publication rejection for R02 and R15 cannot be attributed to missing 'door_positions' or 'floor_slabs' without direct evidence linking their absence to submission outcomes.
- The exact prerequisites for 'complete_model' acceptance remain unresolved, as evidenced by conflicting submission outcomes despite 'wall_solids' being present in all cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs does not contain 'door_axis_data', candidate_void (evidence: FP07-001)
- When available_outputs contains 'door_axis_data', processing_completed (evidence: FP07-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in FP07-001 and FP07-004 when 'door_axis_data' is missing or present, but the exact dependency on 'door_axis_data' is ambiguous. The 'candidate_void' status in FP07-001 may reflect unresolved process requirements rather than direct input absence, while FP07-004 shows successful completion when 'door_axis_data' is not explicitly present. The presence of 'wall_axes' and 'wall_network' in S1 (FP07-001) suggests partial dependencies, but the required 'door_axis_data' is not in the inventory. This creates uncertainty about whether 'door_axis_data' is a strict prerequisite or if other factors (e.g., operation order) influence the outcome.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When split_axes not in available_outputs, split_axes added to available_outputs; 1 work_unit and 1 remaining_call consumed; processing_completed status applied (evidence: FP07-008)

The effect is unknown when no single branch applies.

### Unresolved

- split_axes is a prerequisite for door_positions and walls_with_openings, but its absence in some cases (R07, R15, R19) led to publication rejection, while its presence in others (R01, R03, R06, R12, R18) allowed acceptance. The exact conditions for publication acceptance beyond split_axes remain unresolved.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains east_metric, source_sheets, and west_metric, add assembled_plan to available_outputs; decrement remaining_calls by 1; consume 1 work_unit; mark operation as processing_completed (evidence: FP07-003)

The effect is unknown when no single branch applies.

### Unresolved

- Publication outcomes for deliverables like floor_slabs (R01, R08, R15) and complete_model (R19) vary between accepted and rejected, indicating unresolved acceptance criteria.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'room_boundaries', execute 'trace_rooms' to produce 'room_boundaries' (if not already present) and proceed to next action (evidence: FP07-007)
- When available_outputs do not contain 'room_boundaries' and 'walls_with_openings' is missing, candidate_void: 'trace_rooms' failed due to missing prerequisites (specifically 'walls_with_openings' or overlapping dependencies like 'wall_solids' or 'wall_footprints') (evidence: FP07-002)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for 'trace_rooms' remain ambiguous: while 'room_boundaries' is consistently added in successful cases, the absence of 'walls_with_openings' in some scenarios does not always prevent execution, suggesting overlapping dependencies may be critical in certain contexts.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs does not contain 'wall_network', Add 'wall_network' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: FP07-011)

The effect is unknown when no single branch applies.

### Unresolved

- The addition of 'wall_network' does not guarantee submission acceptance, as some cases failed due to missing required outputs like 'complete_model' or 'floor_slabs'.
