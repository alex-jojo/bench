# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and 'floor_slabs' not in available_outputs, Add 'floor_slabs' to available_outputs; decrement work_units by 1, decrement remaining_calls by 1 (evidence: FP02-003)
- When required_output == 'complete_model' and 'floor_slabs' not in available_outputs, Add 'floor_slabs' to available_outputs; decrement work_units by 1, decrement remaining_calls by 1 (evidence: FP02-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting publication outcomes (accepted/rejected) for 'complete_model' when 'walls_with_openings' is present/absent, indicating unresolved dependencies beyond 'floor_slabs'.
- Uncertainty about whether 'door_positions' or 'wall_solids' are required for 'publication_accepted' in cases with 'complete_model'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'wall_axes' and work_units >= 1, Add 'wall_footprints' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, and mark operation as 'processing_completed' (evidence: FP02-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan' and 'source_sheets' and remaining_calls >= 1 and work_units >= 1, add 'metric_mosaic' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; mark operation as processing_completed (evidence: FP02-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'walls_with_openings' and available_outputs contains ['assembled_plan', 'door_positions', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', 'wall_solids'], add 'walls_with_openings' to available_outputs; subtract 1 from work_units and remaining_calls (evidence: FP02-011)

The effect is unknown when no single branch applies.

### Unresolved

- Publication rejections in some cases (e.g., R02, R15, R16) indicate missing prerequisites like 'floor_slabs' or 'complete_model' may affect submission acceptance, but these conflicts are not resolved in the rule.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', and 'source_sheets', Add 'wall_axes' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP02-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', and 'wall_axes', add 'wall_solids' to available_outputs; consume 1 work_unit; reduce remaining_calls by 1 (evidence: FP02-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', 'wall_axes', and 'wall_network', Add 'door_positions' to available_outputs, consume 1 work_unit and 1 remaining_call. Apply processing_completed status with no failures. (evidence: FP02-002)

The effect is unknown when no single branch applies.

### Unresolved

- Publication outcomes vary independently of processing success, as evidenced by R02 (rejected) and R01 (accepted) with identical pre-call inventory.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', 'wall_axes' and work_units >= 1, add 'split_axes' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1; mark operation as 'processing_completed' (evidence: FP02-006)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance depends on required_output alignment with available_outputs after split_axes is added, but this is not captured in the rule's effect.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'source_sheets', produces 'assembled_plan' but 'walls_with_openings' remains unverified; requires subsequent processing to satisfy 'walls_with_openings' requirement (evidence: FP02-001)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty persists regarding whether 'assembled_plan' alone satisfies the 'walls_with_openings' requirement, as evidenced by the rejected publication in case R10 despite 'assembled_plan' being present.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'assembled_plan' and 'wall_axes', add 'room_boundaries' to available_outputs; subtract 1 work_unit; decrement remaining_calls by 1 (evidence: FP02-005)
- When available_outputs does not contain 'assembled_plan' or 'wall_axes', action invalid; no change to inventory (evidence: FP02-005)

The effect is unknown when no single branch applies.

### Unresolved

- The exact dependency chain between 'assembled_plan', 'wall_axes', and 'trace_rooms' remains unresolved due to conflicting evidence in training cases R02, R03, R04, R16, and R19.
- Whether 'room_boundaries' is a direct prerequisite or an intermediate output for subsequent processing (e.g., 'build_floor_slabs', 'cut_openings') is not definitively established.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'split_axes' and 'wall_axes', produce 'wall_network' and mark 'weld_endpoints' as applied (evidence: FP02-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in bucket FP02-009 where 'candidate_void' occurred despite 'split_axes' and 'wall_axes' presence, suggesting potential unobserved dependencies or resource constraints.
