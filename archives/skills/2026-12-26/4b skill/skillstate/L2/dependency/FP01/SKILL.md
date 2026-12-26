# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric', Apply 'build_floor_slabs' to generate 'floor_slabs', reducing work_units by 1 and remaining_calls by 1. Add 'floor_slabs' to available_outputs. (evidence: FP01-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in R04: 'build_floor_slabs' was executed with required inputs present, but publication was rejected. No clear cause identified in training evidence. Uncertainty remains about contextual factors affecting publication acceptance beyond inventory status.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains assembled_plan, east_metric, source_sheets, split_axes, wall_axes, wall_network, west_metric, add wall_footprints to available_outputs; decrease work_units by 1; decrease remaining_calls by 1; mark operation_status as processing_completed (evidence: FP01-008)

The effect is unknown when no single branch applies.

### Unresolved

- The bucket FP01-008 reports conflicting operation_status values (null/candidate_void) in two instances, but operation_receipts confirm all seven executions resulted in processing_completed. This discrepancy may stem from data entry errors in the bucket's internal state_counts, which should be resolved by cross-referencing with the verified protocol_receipts.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets', Add 'east_metric' to available_outputs; decrement remaining_calls and work_units by 1 (evidence: FP01-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets' and remaining_calls >= 1 and work_units >= 1, add 'west_metric' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1; confirm 'west_metric' as a prerequisite for tasks requiring west-based data (e.g., 'stitch_sheets', 'resolve_door_positions') (evidence: FP01-012)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about whether 'west_metric' alone suffices for deliverables like 'floor_slabs' or 'walls_with_openings' (cases R06, R11, R17 show publication_rejected despite 'west_metric' availability).
- Conflict between 'calibrate_west_sheet' success (processing_completed) and subsequent publication outcomes (accepted/rejected) for different work orders.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'assembled_plan' and 'wall_axes' and work_units >= 1, Add 'walls_with_openings' to available_outputs; decrease remaining_calls by 1 and work_units by 1; set operation_status to 'processing_completed' (evidence: FP01-011)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance after 'walls_with_openings' addition depends on external factors not captured in training data

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'west_metric'], Add 'wall_axes' to available_outputs, consume 1 work unit, decrement 1 remaining_call, mark operation as processing_completed (evidence: FP01-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', 'west_metric'], add 'wall_solids' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP01-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan', add 'door_positions' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP01-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting dependencies in cases where 'assembled_plan' is present but submission fails (e.g., R03, R04, R08, R15) may require additional checks beyond 'assembled_plan' presence.
- Uncertainty about whether 'assembled_plan' alone guarantees submission success, as some cases with both 'assembled_plan' and 'door_positions' failed.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'wall_axes' and 'source_sheets', add 'split_axes' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP01-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'east_metric', 'source_sheets', and 'west_metric', add 'assembled_plan' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP01-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric', 'door_positions', 'wall_footprints', 'wall_solids', 'walls_with_openings, Add 'room_boundaries' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: FP01-005)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'room_boundaries' alone guarantees submission acceptance for 'floor_slabs' or 'complete_model' (e.g., R04 vs R09)
- Dependency on 'walls_with_openings' or 'floor_slabs' for 'complete_model' acceptance (R08 vs R09)

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'west_metric' and work_units >= 1, Add 'wall_network' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: FP01-009)

The effect is unknown when no single branch applies.

### Unresolved

- Three instances showed conflicting outcomes (candidate_void vs processing_completed) for 'weld_endpoints', but recorded results (processing_completed) take precedence. The root cause of discrepancies remains unresolved without cross-feedback or counterexamples.
