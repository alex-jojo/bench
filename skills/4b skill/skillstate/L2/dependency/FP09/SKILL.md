# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When floor_slabs not in available_outputs and work_units >= 1 and remaining_calls >= 1, Add 'floor_slabs' to available_outputs; decrement work_units by 1 and remaining_calls by 1 (evidence: FP09-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in cases where 'floor_slabs' is present but submission is rejected (e.g., R04, R15) suggest unresolved dependencies beyond resource availability and output presence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When required_output in available_outputs, add 'wall_footprints' to available_outputs (evidence: FP09-009)
- When required_output not in available_outputs, candidate_void (evidence: FP09-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in FP09-009 when required_output is 'door_positions' but 'walls_with_openings' is absent: 'build_wall_footprints' succeeds in some cases (R15) and fails in others (R03, R04). This suggests the required_output is not the sole determinant, and additional factors (e.g., work_units, other dependencies) influence success. The presence of 'wall_footprints' in available_outputs after processing does not guarantee publication acceptance, as seen in R03 and R04.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets', Add 'east_metric' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1. Mark processing as completed with 'processing_completed' status. (evidence: FP09-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets', add 'west_metric' to available_outputs; decrease remaining_calls and work_units by 1; mark processing as completed (evidence: FP09-013)

The effect is unknown when no single branch applies.

### Unresolved

- Submission acceptance depends on downstream outputs like 'floor_slabs' or 'walls_with_openings', which are not guaranteed by this action alone.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'assembled_plan', 'split_axes', and 'wall_axes', and work_units >= 1, Add 'walls_with_openings' to available_outputs; decrease remaining_calls by 1 and work_units by 1. If 'walls_with_openings' is already present, no change to resources. (evidence: FP09-012)

The effect is unknown when no single branch applies.

### Unresolved

- The publication status of R03 (rejected) does not conflict with the successful execution of 'cut_openings' in other orders, as publication acceptance is a post-action outcome unrelated to the processing itself.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'source_sheets' and 'east_metric' or 'west_metric', add 'wall_axes' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: FP09-008)
- When wall_axes is present in available_outputs but required_output fails to publish, mark as unresolved: 'wall_axes' presence does not guarantee downstream task success (evidence: FP09-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in work orders R06, R07, R08, R17, R19 where 'wall_axes' is present but 'publish' fails, suggesting unresolved dependencies beyond 'wall_axes' presence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'assembled_plan' and 'wall_axes' and 'split_axes' and 'source_sheets' and 'wall_network' and 'east_metric' and 'west_metric', Add 'wall_solids' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, mark processing as completed. If 'door_positions' or 'floor_slabs' are missing, publication may fail despite 'wall_solids' presence. (evidence: FP09-011)
- When available_outputs missing 'door_positions' or 'floor_slabs' or 'assembled_plan', Publication may fail even with 'wall_solids' added, as required outputs are incomplete. 'wall_solids' is a necessary but not sufficient condition for acceptance. (evidence: FP09-011)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance depends on multiple outputs (e.g., 'door_positions', 'floor_slabs') beyond 'wall_solids', even with 'wall_solids' confirmed.
- Conflicting publication outcomes (rejected vs. accepted) for same action suggest systemic dependencies not captured by isolated 'wall_solids' addition.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric' and remaining_calls >= 1 and work_units >= 1, Add 'door_positions' to available_outputs; decrement remaining_calls by 1 and work_units by 1. This action is a prerequisite for door-position deliverables but not sufficient for publication without concurrent processing of walls, floors, or other required outputs. (evidence: FP09-003)

The effect is unknown when no single branch applies.

### Unresolved

- Publication outcomes vary based on missing dependencies like 'walls_with_openings' or 'floor_slabs' despite successful 'resolve_door_positions' execution.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'wall_axes', 'west_metric' and work_units >= 1, Add 'split_axes' to available_outputs; decrement work_units by 1 and remaining_calls by 1 (evidence: FP09-007)

The effect is unknown when no single branch applies.

### Unresolved

- Case R07 (O3) failed publication despite prerequisites, but no missing inputs or repeated processing were observed in the recorded evidence. The rule remains valid as the action reliably produces 'split_axes' when inputs are available, with no missing resources or repeated processing.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'east_metric', 'source_sheets', and 'west_metric', produce 'assembled_plan', consume 1 work_unit and 1 remaining_call, add 'assembled_plan' to available_outputs with processing_completed status. Success in 9/9 cases (R01-R19) with consistent resource deltas. (evidence: FP09-002)

The effect is unknown when no single branch applies.

### Unresolved

- Publication outcomes (accepted/rejected) depend on deliverables dependent on 'assembled_plan', not the stitch_sheets operation itself.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs does not contain 'room_boundaries', Add 'room_boundaries' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: FP09-006)

The effect is unknown when no single branch applies.

### Unresolved

- Publication success depends on additional outputs like 'floor_slabs' or 'walls_with_openings' being present, which are not addressed in this rule.
- Conflicting outcomes between 'publication_accepted' and 'publication_rejected' when 'room_boundaries' is present, but no clear rule governs this interaction.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'west_metric'], add 'wall_network' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: FP09-010)

The effect is unknown when no single branch applies.

### Unresolved

- Some 'publish' submissions (e.g., R08, R13) were rejected despite 'wall_network' being added, indicating additional dependencies may be required for final acceptance.
