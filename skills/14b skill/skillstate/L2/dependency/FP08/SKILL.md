# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' && available_outputs contains 'assembled_plan' && available_outputs contains 'metric_mosaic' && available_outputs contains 'room_boundaries', add 'floor_slabs' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP08-005)
- When required_output != 'floor_slabs' && available_outputs contains 'assembled_plan' && available_outputs contains 'metric_mosaic' && available_outputs contains 'room_boundaries', add 'floor_slabs' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP08-005)

The effect is unknown when no single branch applies.

### Unresolved

- For required_output 'walls_with_openings' or 'complete_model', publication requires additional steps beyond 'floor_slabs' (e.g., 'cut_openings', 'extrude_walls'). Cases R04, R09 show that 'floor_slabs' alone is insufficient for these targets.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains assembled_plan, metric_mosaic, source_sheets, split_axes, wall_axes, wall_network, wall_footprints is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1 (evidence: FP08-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains assembled_plan and work_units >= 1 and remaining_calls >= 1, add metric_mosaic to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: FP08-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'wall_solids' and 'door_positions', adds 'walls_with_openings' to available_outputs, decrements remaining_calls by 1, decrements work_units by 1 (evidence: FP08-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When required_output IN ["door_positions","floor_slabs"] AND available_outputs INCLUDES ["assembled_plan","metric_mosaic","source_sheets"] AND work_units >= 12 AND remaining_calls >= 14, processing completes with wall_axes added, work_units decreases by 1, remaining_calls decreases by 1; submission acceptance depends on presence of door_positions (R01) or floor_slabs (R02) in inventory (evidence: FP08-009)
- When required_output IN ["walls_with_openings","complete_model"] AND available_outputs INCLUDES ["assembled_plan","metric_mosaic","source_sheets"] AND work_units >= 12 AND remaining_calls >= 14, processing completes with wall_axes added, work_units decreases by 1, remaining_calls decreases by 1; submission rejected (R17/R18) due to missing walls_with_openings or complete_model in inventory (evidence: FP08-009)

The effect is unknown when no single branch applies.

### Unresolved

- The submission acceptance for R01/R02 vs. R17/R18 depends on factors beyond extract_wall_axes (e.g., presence of door_positions/floor_slabs vs. walls_with_openings/complete_model), but the action itself completes regardless of these outcomes.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains assembled_plan, metric_mosaic, source_sheets, split_axes, wall_axes, wall_footprints, wall_network, Adds wall_solids to available_outputs, decrements remaining_calls by 1, and decrements work_units by 1. Operation status is processing_completed. (evidence: FP08-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When required_output == 'door_positions' && available_outputs contains 'assembled_plan' && available_outputs contains 'wall_network', add 'door_positions' to available_outputs; consume 1 work unit; consume 1 remaining call; set work_order_ended to false; set candidate_voided to false (evidence: FP08-004)
- When required_output != 'door_positions' && available_outputs contains 'walls_with_openings', add 'door_positions' to available_outputs; consume 1 work unit; consume 1 remaining call; set work_order_ended to false; set candidate_voided to false (evidence: FP08-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When required_output is explicitly present in available_outputs before invoking publish, publication_accepted (evidence: FP08-008)
- When required_output is not present in available_outputs before invoking publish, publication_rejected (evidence: FP08-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains source_sheets and required_output is walls_with_openings, assembled_plan is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1 (evidence: FP08-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'assembled_plan' and 'wall_network', Adds 'room_boundaries' to available_outputs, decrements remaining_calls by 1, decrements work_units by 1, and marks operation as processing_completed. (evidence: FP08-007)
- When available_outputs does not contain 'assembled_plan' or 'wall_network', Sets candidate_voided to true, ends work_order, decrements remaining_calls by 1, decrements work_units by 1, and marks operation as candidate_void. (evidence: FP08-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains assembled_plan, metric_mosaic, source_sheets, split_axes, and wall_axes, Adds wall_network to available_outputs, decreases remaining_calls by 1, decreases work_units by 1 (evidence: FP08-011)

The effect is unknown when no single branch applies.
