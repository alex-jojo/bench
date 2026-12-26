# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric', produces 'floor_slabs', consumes 1 work_unit and 1 remaining_call; status: processing_completed (evidence: FP03-005)
- When available_outputs contains 'assembled_plan', 'east_metric', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', 'wall_solids', 'west_metric', produces 'floor_slabs', consumes 1 work_unit and 1 remaining_call; status: processing_completed (evidence: FP03-005)

The effect is unknown when no single branch applies.

### Unresolved

- Publication of 'floor_slabs' depends on 'walls_with_openings' or 'complete_model' being present in available_outputs
- Conflicting bucket entry (FP03-005, S7) incorrectly predicts 'null' instead of 'processing_completed' for 'build_floor_slabs'

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When required_output == 'complete_model' and available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric'], Add 'wall_footprints' to available_outputs, consume 1 work_unit, decrement 1 remaining_call. Status: processing_completed. Note: Confirmed output addition in all 7 cases, but sufficiency for 'complete_model' remains uncertain due to 4 cases with incorrect 'candidate_void' predictions. (evidence: FP03-009)
- When required_output == 'door_positions' and available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric'], Add 'wall_footprints' to available_outputs, consume 1 work_unit, decrement 1 remaining_call. Status: processing_completed. Note: Output addition confirmed in 3 cases, but required_output mismatch may invalidate this branch. (evidence: FP03-009)
- When required_output == 'walls_with_openings' and available_outputs contains ['assembled_plan', 'east_metric', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric'], Add 'wall_footprints' to available_outputs, consume 1 work_unit, decrement 1 remaining_call. Status: processing_completed. Note: Output addition confirmed in 2 cases, but required_output mismatch may invalidate this branch. (evidence: FP03-009)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about 'build_wall_footprints' sufficiency for 'complete_model' due to 4 cases with incorrect 'candidate_void' predictions.
- Possible discrepancy between output addition and required_output alignment in branches with 'door_positions' and 'walls_with_openings'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets' and 'west_metric' or 'source_sheets' alone, Add 'east_metric' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1. Processing completes successfully, but subsequent submissions depend on inventory completeness and resource limits. (evidence: FP03-004)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'east_metric' is a required input for 'assembled_plan' or other deliverables not explicitly tied to 'source_sheets' and 'west_metric'.
- Conflicting outcomes for 'complete_model' (R19) and 'floor_slabs' (R07) may stem from resource limits, not missing inputs.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets', add 'west_metric' to available_outputs; decrement work_units by 1 (from 12→11) and remaining_calls by 1 (14→13) (evidence: FP03-013)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'calibrate_west_sheet' is a prerequisite for 'assembled_plan' but not sufficient for 'walls_with_openings' submission (conflicting hypotheses in skill description)

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs does not contain 'walls_with_openings', Add 'walls_with_openings' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: FP03-012)

The effect is unknown when no single branch applies.

### Unresolved

- The necessity of 'floor_slabs' for 'complete_model' publication remains unconfirmed due to conflicting evidence across training cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When required_output in ['door_positions', 'floor_slabs'] and available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'west_metric'], Add 'wall_axes' to available_outputs, decrement remaining_calls and work_units by 1. The operation was confirmed as processing_completed in 9 distinct cases with consistent outcomes. (evidence: FP03-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When assembled_plan in available_outputs or east_metric in available_outputs or source_sheets in available_outputs or split_axes in available_outputs or wall_axes in available_outputs or wall_footprints in available_outputs or wall_network in available_outputs, add 'wall_solids' to available_outputs; consume 1 remaining_call and 1 work_unit (evidence: FP03-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs includes 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', add 'door_positions' to available_outputs (evidence: FP03-003)
- When available_outputs includes 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'wall_footprints' is absent, candidate_void due to missing prerequisites (evidence: FP03-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'resolve_door_positions' when prerequisites are met: 10/10 successful completions (FP03-003) vs 1/10 voided candidate (FP03-001). The voided case (FP03-001) includes 'wall_axes' and 'wall_network' in available_outputs but still voids the candidate, suggesting unaccounted dependencies. The successful cases (FP03-003) show 'door_positions' is added when 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', and 'wall_network' are present, but 'wall_footprints' and 'wall_solids' are sometimes absent. The exact prerequisite dependency remains unresolved.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'wall_axes' and 'assembled_plan', 'east_metric', 'west_metric', add 'split_axes' to available_outputs; decrement work_units by 1, remaining_calls by 1 (evidence: FP03-007)

The effect is unknown when no single branch applies.

### Unresolved

- One case (S3) showed a conflicting 'candidate_void' prediction for split_intersections, but 9 out of 10 cases confirmed 'processing_completed' with 'split_axes' added. The discrepancy may reflect unobserved dependencies or an edge case not captured in the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'east_metric', 'source_sheets', and 'west_metric', Add 'assembled_plan' to available_outputs; decrease work_units by 1 (from 12→11), decrease remaining_calls by 1 (from 14→13) (evidence: FP03-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', and work_units >= 1, Add 'room_boundaries' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: FP03-006)

The effect is unknown when no single branch applies.

### Unresolved

- One case (S1) showed a null prediction for 'room_boundaries' addition, but the action was still applied successfully. This may indicate a data inconsistency but does not invalidate the general pattern of successful execution.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'west_metric' and work_units >= 1, add 'wall_network' to available_outputs, reduce work_units by 1, decrease remaining_calls by 1 (evidence: FP03-010)
- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'west_metric' but work_units < 1, no change to inventory, invalid_action_format (evidence: FP03-010)
- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'west_metric' and 'wall_network' is missing, add 'wall_network' to available_outputs, reduce work_units by 1, decrease remaining_calls by 1 (evidence: FP03-010)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in two cases (R01 and R02) where 'wall_network' was present but publication acceptance varied, suggesting dependencies on additional resources not captured in this rule.
- Uncertainty about direct prerequisites when multiple conditions fit, particularly with tied explanations or one outcome.
