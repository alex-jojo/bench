# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains 'walls_with_openings' and 'door_positions', Add 'floor_slabs' to available_outputs; consume 1 work unit and 1 remaining call. Submission succeeds only if required outputs are confirmed. (evidence: FP12-005)
- When available_outputs do not contain 'walls_with_openings' or 'door_positions', Publication rejected; 'floor_slabs' added but submission fails due to missing dependencies. (evidence: FP12-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in R09 and R17 where 'floor_slabs' was produced but 'complete_model' submissions failed due to missing 'walls_with_openings' or 'door_positions'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When required_output == 'walls_with_openings' and 'walls_with_openings' not in available_outputs, candidate_voided = True, remaining_calls = remaining_calls - 1, work_units = work_units - 1 (evidence: FP12-001)
- When required_output != 'walls_with_openings' or 'walls_with_openings' in available_outputs, available_outputs = available_outputs + ['wall_footprints'], remaining_calls = remaining_calls - 1, work_units = work_units - 1 (evidence: FP12-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan' and 'source_sheets' and work_order_id matches opening.initial.work_order_id, add 'metric_mosaic' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1. Operation_status: processing_completed with no failures. (evidence: FP12-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'wall_solids' and 'room_boundaries', add 'walls_with_openings' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: FP12-013)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict in case R04: 'cut_openings' produced 'walls_with_openings' (processing success), but 'complete_model' submission was rejected (publication_rejected). This suggests 'walls_with_openings' may not be sufficient for 'complete_model' acceptance, though the processing itself was valid.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', and 'source_sheets', add 'wall_axes' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: FP12-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes between R09 (publication_rejected) and other cases may indicate hidden prerequisites not captured in the rule.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'assembled_plan' and 'wall_axes', Add 'wall_solids' to available_outputs. Decrease remaining_calls by 1. Decrease work_units by 1. (evidence: FP12-012)
- When available_outputs contains 'assembled_plan' and 'room_boundaries', Add 'wall_solids' to available_outputs. Decrease remaining_calls by 1. Decrease work_units by 1. (evidence: FP12-012)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'door_positions' or 'floor_slabs' are mandatory prerequisites for 'publish' when 'wall_solids' is present.
- Uncertainty about the necessity of 'door_positions' in cases where 'wall_solids' exists but 'floor_slabs' is missing.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs does not contain 'walls_with_openings', candidate_void (evidence: FP12-002)
- When available_outputs contains 'walls_with_openings', add 'door_positions' to available_outputs (evidence: FP12-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', 'wall_axes', add 'split_axes' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: FP12-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'source_sheets' and remaining_calls >= 1 and work_units >= 1, add 'assembled_plan' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; set operation_status to 'processing_completed' (evidence: FP12-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic' and 'source_sheets' and 'split_axes' and 'wall_axes' and 'wall_network', add 'room_boundaries' to available_outputs; consume 1 work unit; decrement remaining_calls by 1; mark 'trace_rooms' as processing_completed (evidence: FP12-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'assembled_plan' and 'split_axes' and 'wall_axes' and work_units >= 1 and remaining_calls >= 1, add 'wall_network' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1; mark operation as 'processing_completed' (evidence: FP12-011)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in two unresolved cases (in_bucket[6] and in_bucket[10]) where 'wall_network' was added despite null predictions, suggesting potential edge conditions affecting prediction accuracy without impacting the core skill's validity.
