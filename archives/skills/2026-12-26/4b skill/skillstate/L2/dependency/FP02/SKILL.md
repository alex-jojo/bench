# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', and 'split_axes' or 'wall_axes', Add 'floor_slabs' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1. Confirm 'floor_slabs' as a produced output in 6/8 cases with no conflicts. (evidence: FP02-003)

The effect is unknown when no single branch applies.

### Unresolved

- Publication_rejected in R03 and R04 does not invalidate the core processing success of 'build_floor_slabs' as confirmed in 6/8 cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', or 'wall_axes', Adds 'wall_footprints' to available_outputs, consumes 1 work unit and 1 call. No removals. Valid in 11 cases (R02, R06, R07, R08, R12, R13, R14, R16, R17, R18, R20). (evidence: FP02-008)
- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', or 'wall_network', Adds 'wall_footprints' to available_outputs, consumes 1 work unit and 1 call. No removals. Valid in 7 cases (R02, R06, R07, R12, R13, R14, R20). (evidence: FP02-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict in case R08: 'wall_footprints' was not present in before_outputs but added after the action. This suggests indirect dependencies or unobserved inventory constraints, leaving the exact dependency uncertain.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan' and 'source_sheets' and work_order_id matches opening.initial.work_order_id, add 'metric_mosaic' to available_outputs, consume 1 work_unit and 1 remaining_call (evidence: FP02-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'wall_solids' and 'wall_axes', add 'walls_with_openings' to available_outputs; consume 1 work_unit and 1 remaining_call (evidence: FP02-011)
- When available_outputs do not contain 'wall_solids' or 'wall_axes', operation voided; no changes to inventory (evidence: FP02-011)

The effect is unknown when no single branch applies.

### Unresolved

- Publication rejections in cases R02, R08, R15, R16 suggest dependencies on 'floor_slabs' or 'room_boundaries' for final model integration, but these are not explicitly required for 'cut_openings' itself.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', and 'source_sheets', Add 'wall_axes' to available_outputs; consume 1 work unit and 1 call; reduce remaining_calls by 1. Status: processing_completed. (evidence: FP02-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic' and work_units >= 12, add 'wall_solids' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1, set operation_status to 'processing_completed' (evidence: FP02-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic', execute 'resolve_door_positions' and add 'door_positions' to available_outputs (evidence: FP02-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes when 'walls_with_openings' and 'floor_slabs' are present or absent, even with 'assembled_plan' and 'metric_mosaic' in inventory.
- Uncertainty about indirect dependencies beyond observed prerequisites.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'wall_axes'] and remaining_calls >= 1 and work_units >= 1, Add 'split_axes' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1 (evidence: FP02-006)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'split_axes' is a prerequisite for 'walls_with_openings' or 'complete_model' remains unresolved due to varying input dependencies across cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'source_sheets' and 'remaining_calls' >= 1 and 'work_units' >= 1, Add 'assembled_plan' to available_outputs, decrement 'remaining_calls' by 1, decrement 'work_units' by 1, mark operation as 'processing_completed', and confirm 'assembled_plan' as a new artifact without removing existing outputs (evidence: FP02-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When room_boundaries not in available_outputs, processing_completed (evidence: FP02-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', add 'wall_network' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: FP02-009)

The effect is unknown when no single branch applies.
