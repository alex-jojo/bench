# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains 'assembled_plan', 'east_metric', and 'source_sheets' and remaining_calls ≥ 1 and work_units ≥ 1, Add 'floor_slabs' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP11-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric', produce 'wall_footprints' and add to available_outputs (evidence: FP11-010)
- When available_outputs missing 'wall_solids' or 'door_positions', candidate_void due to missing prerequisites (evidence: FP11-001)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'wall_solids' and 'door_positions' are strictly required or if alternative paths exist in cases where they are missing.
- Uncertainty about the exact dependency chain between 'build_wall_footprints' and other operations like 'extrude_walls' or 'resolve_door_positions'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets' and 'west_metric', add 'east_metric' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP11-005)
- When available_outputs contains 'source_sheets' but not 'west_metric', add 'east_metric' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP11-005)
- When available_outputs contains 'west_metric' but not 'source_sheets', add 'east_metric' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP11-005)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance depends on presence of required outputs (e.g., 'door_positions', 'floor_slabs') even if 'east_metric' is added. Conflicting outcomes in R03 (accepted) vs R07/R19 (rejected) suggest publication success is not guaranteed by this action alone.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets', produces 'west_metric', consumes 1 call and 1 work unit; reduces remaining_calls by 1, work_units by 1; adds 'west_metric' to available_outputs (evidence: FP11-014)

The effect is unknown when no single branch applies.

### Unresolved

- Submission acceptance varies across work orders (R01 accepted, R06/R17 rejected) despite 'west_metric' being produced, indicating additional prerequisites beyond this action's effect.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'walls_with_openings' and work_units ≥ 1, add 'walls_with_openings' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: FP11-013)
- When available_outputs does not contain 'walls_with_openings' and work_units ≥ 1, add 'walls_with_openings' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: FP11-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'source_sheets' and 'west_metric' or 'east_metric', Add 'wall_axes' to available_outputs, consume 1 call and 1 work unit. Success in all 9 cases with 'wall_axes' confirmed in post-processing states. No failures recorded. (evidence: FP11-009)

The effect is unknown when no single branch applies.

### Unresolved

- Ambiguous prediction status in one case (null) for 'extract_wall_axes', but 'wall_axes' is consistently added in all post-processing states.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'assembled_plan', 'east_metric', and 'wall_axes' and work_units >= 1, Add 'wall_solids' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: FP11-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric' and 'floor_slabs' is missing, candidate_void (evidence: FP11-002)
- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric' and 'floor_slabs' is present, add 'door_positions' to available_outputs (evidence: FP11-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'resolve_door_positions' when 'floor_slabs' is present but 'wall_axes' and 'split_axes' are insufficient (FP11-002 vs FP11-004).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'wall_axes', 'west_metric'], add 'split_axes' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1; status: processing_completed (evidence: FP11-008)

The effect is unknown when no single branch applies.

### Unresolved

- Submission acceptance depends on required_output alignment with available_outputs after split_axes is added.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'east_metric', 'source_sheets', and 'west_metric', and work_units ≥ 12, Add 'assembled_plan' to available_outputs; decrement remaining_calls by 1 and work_units by 1 (evidence: FP11-003)
- When available_outputs missing any of 'east_metric', 'source_sheets', or 'west_metric', or work_units < 12, Action voided; no changes to inventory (evidence: FP11-003)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty in case R06 (work_order_id 'floor-plan-FP11-training-R06') where 'assembled_plan' was not present in before_outputs but action was still executed. This suggests potential unobserved dependencies or tool-specific constraints affecting 'stitch_sheets' success beyond the three metrics and work_units.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When action == 'trace_rooms' and required_output == 'room_boundaries', add 'room_boundaries' to available_outputs, consume 1 work_unit (evidence: FP11-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicts between 'room_boundaries' as prerequisite for 'floor_slabs' vs. 'complete_model' submissions (R01/R03 accepted vs. R02/R04 rejected) remain unexplained by observed inventory changes alone.
- Uncertainty about whether 'candidate_void' states in S8 (work_order_ended: false) affect 'trace_rooms' execution despite 'room_boundaries' being added in all 12 cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'assembled_plan' and 'wall_axes', add 'wall_network' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: FP11-011)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in 2 cases (R02 and R04) where 'assembled_plan' and 'wall_axes' were present but 'publication_rejected' occurred, suggesting unresolved dependencies beyond the stated prerequisites.
