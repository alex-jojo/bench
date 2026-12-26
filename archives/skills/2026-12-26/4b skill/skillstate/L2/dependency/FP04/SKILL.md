# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', and 'source_sheets', Add 'floor_slabs' to available_outputs; decrease work_units by 1, decrease remaining_calls by 1. If 'walls_with_openings' is present, submission success depends on concurrent completion of 'walls_with_openings'. (evidence: FP04-004)

The effect is unknown when no single branch applies.

### Unresolved

- Submission acceptance for 'build_floor_slabs' depends on concurrent 'walls_with_openings' completion, which varies by case.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network'], add 'wall_footprints' to available_outputs; consume 1 work_unit and 1 remaining_call; operation_status: processing_completed (evidence: FP04-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting publication outcomes (publication_rejected vs publication_accepted) for 'complete_model' in work orders R02, R06, R13, R17 vs R10, R12, R16, R19, but action 'build_wall_footprints' execution is consistently validated across 10 cases with 'wall_footprints' added to available_outputs.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan' and 'source_sheets', produces 'metric_mosaic', reduces work_units by 1, reduces remaining_calls by 1, adds 'metric_mosaic' to available_outputs (evidence: FP04-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic' and 'wall_solids', add 'walls_with_openings' to available_outputs; decrease remaining_calls by 1; consume 1 work unit (evidence: FP04-012)

The effect is unknown when no single branch applies.

### Unresolved

- Submission acceptance depends on alignment with required_output ('complete_model' vs 'walls_with_openings') and unobserved validation checks.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', and 'source_sheets', Add 'wall_axes' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; record operation_status as 'processing_completed' (evidence: FP04-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', Add 'wall_solids' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1 (evidence: FP04-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'walls_with_openings', add 'door_positions' to available_outputs; consume 1 work_unit and 1 call; no removals (evidence: FP04-003)
- When available_outputs does not contain 'walls_with_openings', mark as candidate_void; consume 1 call; no changes to inventory (evidence: FP04-001)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'walls_with_openings' is universally required or conditionally sufficient for 'resolve_door_positions' (conflict between FP04-001 and FP04-003)

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'wall_axes', add 'split_axes' to available_outputs; subtract 1 from work_units and 1 from remaining_calls (evidence: FP04-007)

The effect is unknown when no single branch applies.

### Unresolved

- Submission failures for 'complete_model' (R09, R18) and 'walls_with_openings' (R02, R17) suggest unresolved dependencies on 'wall_axes', 'source_sheets', or 'metric_mosaic' despite processed outputs like 'split_axes'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'source_sheets' and required_output is 'walls_with_openings', operation_status: processing_completed, added: ['assembled_plan'], removed: [], changes: {remaining_calls: -1, work_units: -1} (evidence: FP04-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic' and 'source_sheets', Add 'room_boundaries' to available_outputs, consume 1 work unit, decrement 1 remaining call (evidence: FP04-006)
- When available_outputs missing 'split_axes' or 'wall_axes', Add 'room_boundaries' to available_outputs, consume 1 work unit, decrement 1 remaining call (evidence: FP04-006)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about whether 'trace_rooms' requires prior steps like 'split_intersections' or 'weld_endpoints' for successful 'room_boundaries' production in 4 cases.
- Inconsistent publication outcomes (accepted/rejected) after 'room_boundaries' addition, suggesting context-dependent dependencies not captured in this rule.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes'] and required_output is 'wall_network', Add 'wall_network' to available_outputs, consume 1 work unit and 1 remaining call. This operation is valid when wall connectivity is required for subsequent processing steps like 'cut_openings' and 'extrude_walls'. (evidence: FP04-010)

The effect is unknown when no single branch applies.
