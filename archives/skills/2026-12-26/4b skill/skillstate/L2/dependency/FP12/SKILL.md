# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', and 'source_sheets', Add 'floor_slabs' to available_outputs; decrement work_units by 1 and remaining_calls by 1 (evidence: FP12-005)
- When available_outputs missing 'walls_with_openings' or 'complete_model', Publication rejected despite 'floor_slabs' being added (evidence: FP12-005)

The effect is unknown when no single branch applies.

### Unresolved

- Submission status depends on presence of 'walls_with_openings' and 'complete_model' beyond 'floor_slabs' addition

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs does not contain 'wall_axes', candidate_void (evidence: FP12-001)
- When available_outputs contains 'wall_axes', processing_completed (evidence: FP12-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan' and 'source_sheets' and remaining_calls >= 1 and work_units >= 1, add 'metric_mosaic' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, mark operation as processing_completed (evidence: FP12-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'assembled_plan' and 'wall_network' and 'metric_mosaic' and 'room_boundaries' and 'source_sheets' and 'split_axes' and 'wall_axes' and 'wall_footprints' and 'wall_solids', Add 'walls_with_openings' to available_outputs; consume 1 work unit and 1 remaining_call; set operation_status to 'processing_completed' (evidence: FP12-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', or 'source_sheets' and arguments.work_order_id == opening.initial.work_order_id, Add 'wall_axes' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1. The action succeeded in all 5 cases (R01, R03, R06, R09, R11). (evidence: FP12-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic', add 'wall_solids' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: FP12-012)
- When available_outputs missing 'wall_network' or 'wall_footprints', action voided (candidate_void); no changes to inventory (evidence: FP12-012)

The effect is unknown when no single branch applies.

### Unresolved

- Dependency on 'wall_network' or 'wall_footprints' not fully resolved in all cases
- Conflicting outcomes when 'wall_solids' is added but required outputs for 'walls_with_openings' are missing

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'walls_with_openings', add 'door_positions' to available_outputs; consume 1 work unit and 1 remaining_call (evidence: FP12-004)
- When available_outputs does not contain 'walls_with_openings', result in 'candidate_void' due to missing prerequisite 'walls_with_openings' (evidence: FP12-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in FP12-004 where 'walls_with_openings' was absent but 'resolve_door_positions' was applied successfully in some cases (e.g., R05, R10, R13, R18, R19, R20) and failed in others (e.g., R02, R04, R09, R16, R17). This suggests potential inconsistencies in the training data or unresolved dependencies beyond 'walls_with_openings'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'wall_axes', add 'split_axes' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP12-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains source_sheets and remaining_calls >= 1 and work_units >= 1, Add assembled_plan to available_outputs, reduce remaining_calls by 1, reduce work_units by 1. Mark operation as processing_completed. Confirm no failures. Proceed to verify walls_with_openings for submission. (evidence: FP12-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network'], Add 'room_boundaries' to available_outputs; decrement work_units by 1, decrement remaining_calls by 1 (evidence: FP12-007)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance after trace_rooms depends on concurrent completion of 'walls_with_openings' and resource availability (work_units/remaining_calls).
- Conflicting outcomes in cases R02 and R07 suggest publication_rejected may depend on missing prerequisites like 'door_positions' or 'floor_slabs' even with 'room_boundaries' present.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes'], add 'wall_network' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP12-011)

The effect is unknown when no single branch applies.
