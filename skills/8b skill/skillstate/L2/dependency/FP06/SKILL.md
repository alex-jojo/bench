# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and 'floor_slabs' not in available_outputs and 'assembled_plan' in available_outputs and 'metric_mosaic' in available_outputs, add 'floor_slabs' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP06-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains assembled_plan and metric_mosaic and source_sheets (or split_axes/wall_axes variants) and work_units >= 1 and remaining_calls >= 1, produce wall_footprints, consume 1 work unit and 1 remaining call (evidence: FP06-009)

The effect is unknown when no single branch applies.

### Unresolved

- Dependency on additional outputs like floor_slabs and walls_with_openings for submission success
- Ambiguity in required starting_stock variants (split_axes/wall_axes) across work orders
- Uncertainty about indirect prerequisites for publication acceptance

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan' and required_output is 'door_positions' or 'walls_with_openings', add 'metric_mosaic' to available_outputs, decrease remaining_calls by 1, reduce work_units by 1 (evidence: FP06-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'walls_with_openings' and 'assembled_plan' in available_outputs and 'door_positions' in available_outputs and 'metric_mosaic' in available_outputs and 'source_sheets' in available_outputs and 'split_axes' in available_outputs and 'wall_axes' in available_outputs and 'wall_footprints' in available_outputs and 'wall_network' in available_outputs and 'wall_solids' in available_outputs, add 'walls_with_openings' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: FP06-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs includes 'assembled_plan', 'metric_mosaic', and 'source_sheets', add 'wall_axes' to available_outputs, reduce remaining_calls by 1, and reduce work_units by 1 (evidence: FP06-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When required_output contains 'walls_with_openings' and available_outputs includes 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network' but not 'wall_solids', add 'wall_solids' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, and mark operation_status as processing_completed (evidence: FP06-011)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance/rejection varies based on downstream requirements not captured in this rule (e.g., 'door_positions' availability or 'walls_with_openings' prerequisites).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic' and 'source_sheets' and 'split_axes' and 'wall_axes' and 'wall_network', add 'door_positions' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP06-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'wall_axes' and required_output is not 'split_axes', produce 'split_axes', consume 1 call and 1 work unit, add 'split_axes' to available_outputs (evidence: FP06-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'source_sheets' and required_output is 'walls_with_openings', add 'assembled_plan' to available_outputs, consume 1 call and 1 work unit (evidence: FP06-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When required_output == 'room_boundaries' and available_outputs contains 'assembled_plan' and available_outputs contains 'wall_network', add 'room_boundaries' to available_outputs, consume 1 call and 1 work unit (evidence: FP06-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', and 'wall_axes', produce 'wall_network', consume 1 call and 1 work unit (evidence: FP06-010)

The effect is unknown when no single branch applies.

### Unresolved

- Publication rejection in some cases (R03, R06, R07, R09, R13) occurred despite successful 'weld_endpoints' execution, indicating potential dependencies or validation steps beyond the immediate action. The exact cause of these rejections remains unresolved as they may involve post-action checks or external factors not captured in the provided evidence.
