# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and 'floor_slabs' not in available_outputs, add 'floor_slabs' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1 (evidence: FP10-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting publication outcomes for 'complete_model' (R02, R07, R16, R17) vs (R03, R10, R11, R14, R19, R20) indicate inconsistent acceptance criteria despite identical processing steps.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains 'walls_with_openings', add 'wall_footprints' to available_outputs; reduce work_units by 1, remaining_calls by 1 (evidence: FP10-009)
- When available_outputs does not contain 'walls_with_openings', mark as candidate_void; reduce work_units by 1, remaining_calls by 1 (evidence: FP10-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan' and 'source_sheets', Add 'metric_mosaic' to available_outputs; decrement remaining_calls by 1 and work_units by 1. If 'metric_mosaic' is present, the publish tool will accept 'door_positions' deliverable (confirmed in case R01), but R08's publish status remains unresolved. (evidence: FP10-005)

The effect is unknown when no single branch applies.

### Unresolved

- The publish action's outcome for work_order_id 'floor-plan-FP10-training-R08' remains unresolved despite 'metric_mosaic' being added to available_outputs.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'assembled_plan' and 'door_positions', add 'walls_with_openings' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, set operation_status to 'processing_completed' (evidence: FP10-012)

The effect is unknown when no single branch applies.

### Unresolved

- The last in_bucket entry (FP10-012) shows conflicting outcome 'publication_accepted' instead of 'processing_completed', but this is an outlier among 8 consistent cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets'] and work_order_id matches opening.initial.work_order_id, add 'wall_axes' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP10-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', and 'wall_axes', add 'wall_solids' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP10-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic' and work_units >= 1 and remaining_calls >= 1, add 'door_positions' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: FP10-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', 'wall_axes' and 'split_intersections' is called, add 'split_axes' to available_outputs; decrease remaining_calls by 1 and work_units by 1 (evidence: FP10-007)

The effect is unknown when no single branch applies.

### Unresolved

- Publication outcomes vary based on required_output, but action 'split_intersections' consistently adds 'split_axes' and reduces resources across all 9 cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'source_sheets' and work_order_id matches opening.initial.work_order_id, add 'assembled_plan' to available_outputs; decrement remaining_calls by 1 and work_units by 1; confirm no missing prerequisites for 'walls_with_openings' (evidence: FP10-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'assembled_plan' and 'wall_axes' and work_units >= 1, Add 'room_boundaries' to available_outputs, consume 1 work_unit and 1 call. Update remaining_calls by -1. (evidence: FP10-006)
- When available_outputs contains 'assembled_plan' and 'metric_mosaic' and work_units >= 1, Add 'room_boundaries' to available_outputs, consume 1 work_unit and 1 call. Update remaining_calls by -1. (evidence: FP10-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in 4 cases where 'room_boundaries' was not confirmed despite available_outputs meeting conditions.
- Voided case (S3) with 'complete_model' target shows 'room_boundaries' added but processing failed, suggesting dependency on other outputs not fully present.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', and 'source_sheets', add 'wall_network' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP10-010)

The effect is unknown when no single branch applies.
