# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains 'east_metric' and 'source_sheets', add 'floor_slabs' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: FP11-006)
- When available_outputs missing 'east_metric' or 'source_sheets', operation voided; no changes to inventory (evidence: FP11-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting predictions in R04 and R09 (candidate_void vs. processing_completed) resolved by observed outcomes validating 'floor_slabs' addition in all cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains 'walls_with_openings', add 'wall_footprints' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1 (evidence: FP11-010)
- When available_outputs does not contain 'walls_with_openings', set operation_status to 'candidate_void' (evidence: FP11-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets', add 'east_metric' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP11-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets', adds 'west_metric' to available_outputs, reduces remaining_calls by 1, reduces work_units by 1 (evidence: FP11-014)
- When required_output is 'floor_slabs' and 'source_sheets' is present, processing completes successfully, but submission may fail if 'walls_with_openings' is not fully resolved (evidence: FP11-014)

The effect is unknown when no single branch applies.

### Unresolved

- Submission acceptance for 'floor_slabs' (R01) vs 'walls_with_openings' (R17) depends on unmet dependencies despite successful processing of 'calibrate_west_sheet'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'walls_with_openings' and required_output is 'walls_with_openings', add 'walls_with_openings' to available_outputs, subtract 1 work_unit and 1 remaining_call (evidence: FP11-013)
- When available_outputs contains 'walls_with_openings' but required_output is 'complete_model', add 'walls_with_openings' to available_outputs, subtract 1 work_unit and 1 remaining_call (evidence: FP11-013)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance for 'walls_with_openings' depends on additional factors beyond immediate processing (e.g., presence of 'floor_slabs' in case R02).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'source_sheets' and 'west_metric', add 'wall_axes' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1 (evidence: FP11-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When assembled_plan in available_outputs and east_metric in available_outputs and work_units >= 12, add wall_solids to available_outputs; delta remaining_calls -1; delta work_units -1 (evidence: FP11-012)
- When assembled_plan in available_outputs and east_metric in available_outputs and work_units < 12, no change to inventory; work_units remains unchanged (evidence: FP11-012)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in FP11-012 bucket where candidate_void prediction contradicted processing_completed result, but actual inventory states resolved the discrepancy.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When required_output is present in available_outputs, add 'door_positions' to available_outputs (evidence: FP11-004)
- When required_output is not present in available_outputs, mark as candidate_void (evidence: FP11-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'resolve_door_positions' when required_output is missing: FP11-002 (candidate_void) vs. other cases where required_output is missing but action succeeded (e.g., S4, S5).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'wall_axes', 'west_metric'] and required_output is not null, add 'split_axes' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1 (evidence: FP11-008)

The effect is unknown when no single branch applies.

### Unresolved

- One training case incorrectly predicted 'candidate_void' for split_intersections, but the actual outcome was 'processing_completed'. This suggests a potential edge case where the system's prediction model failed, though the action's execution was valid.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'east_metric', 'source_sheets', and 'west_metric', Add 'assembled_plan' to available_outputs; consume 1 work_unit and 1 call. If 'assembled_plan' is not already present, confirm it as a new output. (evidence: FP11-003)

The effect is unknown when no single branch applies.

### Unresolved

- The null prediction in one case (case R06) does not invalidate the successful completion of 'stitch_sheets' when prerequisites are met.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric'], add 'room_boundaries' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1; mark operation as processing_completed (evidence: FP11-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'assembled_plan', 'east_metric', and 'source_sheets', adds 'wall_network' to available_outputs; decreases work_units and remaining_calls by 1 (evidence: FP11-011)

The effect is unknown when no single branch applies.
