# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and 'floor_slabs' not in available_outputs, add 'floor_slabs' to available_outputs; consume 1 work unit; decrease remaining_calls by 1 (evidence: FP06-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains 'wall_axes' and 'source_sheets', add 'wall_footprints' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; set operation_status to 'processing_completed' (evidence: FP06-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan' and 'source_sheets', add 'metric_mosaic' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, mark operation as processing_completed (evidence: FP06-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When action == 'cut_openings' and required_output == 'walls_with_openings', add 'walls_with_openings' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: FP06-012)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance for 'walls_with_openings' is ambiguous: 6/11 cases required it as a prerequisite, 5/11 showed no correlation. Unobserved factors may influence acceptance.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', and 'source_sheets', add 'wall_axes' to available_outputs; consume 1 work_unit; decrement remaining_calls by 1; mark operation as 'processing_completed' (evidence: FP06-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'wall_axes' and work_units >= 7, Add 'wall_solids' to available_outputs, consume 1 call and 1 work unit. If 'door_positions' or 'floor_slabs' are missing, publication may fail. (evidence: FP06-011)
- When available_outputs lack 'assembled_plan', 'metric_mosaic', or 'wall_axes', or work_units < 7, Publication fails due to missing prerequisites or insufficient resources. 'wall_solids' not added. (evidence: FP06-011)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty in case R17 where 'complete_model' was required but 'door_positions' was present, leading to publication rejection despite sufficient work_units.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic', add 'door_positions' to available_outputs; consume 1 work unit; decrement remaining_calls by 1 (evidence: FP06-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in publication acceptance despite consistent processing of 'resolve_door_positions' (some accepted, some rejected) suggest additional contextual factors beyond the presence of 'assembled_plan' and 'metric_mosaic' may influence final submission validity.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'wall_axes', Add 'split_axes' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP06-007)

The effect is unknown when no single branch applies.

### Unresolved

- The single discrepancy in FP06-007 where 'candidate_void' was incorrectly predicted instead of 'processing_completed' remains unresolved. However, all other instances confirm 'split_axes' is reliably added with 'processing_completed' status.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'source_sheets' and 'assembled_plan' is absent, produce 'assembled_plan' by combining 'source_sheets', consume 1 work unit and 1 remaining call, add 'assembled_plan' to available_outputs (evidence: FP06-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic', add 'room_boundaries' to available_outputs; consume 1 work_unit; reduce remaining_calls by 1 (evidence: FP06-006)
- When available_outputs do not contain 'walls_with_openings' and 'assembled_plan' is present, candidate_void; no changes to available_outputs (evidence: FP06-001)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'walls_with_openings' is strictly required for 'trace_rooms' execution, given conflicting evidence from operation_receipts and skill descriptions.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'wall_axes' and 'split_axes', add 'wall_network' to available_outputs; consume 1 work unit and 1 remaining call; record 'wall_network' as produced by 'weld_endpoints' (evidence: FP06-010)

The effect is unknown when no single branch applies.
