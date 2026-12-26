# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and 'assembled_plan' in available_outputs and 'metric_mosaic' in available_outputs and 'source_sheets' in available_outputs, add 'floor_slabs' to available_outputs, consume 1 call and 1 work unit, decrement remaining_calls by 1 (evidence: FP12-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains 'assembled_plan' and 'wall_axes' and 'wall_network', add 'wall_footprints' to available_outputs, consume 1 work unit, reduce remaining_calls by 1, and set operation_status to 'processing_completed' (evidence: FP12-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan' and 'source_sheets' and required_output is 'door_positions' or 'walls_with_openings', add 'metric_mosaic' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, and mark operation as processing_completed (evidence: FP12-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'walls_with_openings' && 'walls_with_openings' not in available_outputs && 'wall_solids' in available_outputs && 'door_positions' in available_outputs, execute 'cut_openings' producing 'walls_with_openings', consuming 1 work unit and 1 call, adding 'walls_with_openings' to available_outputs while reducing remaining_calls by 1 and work_units by 1 (evidence: FP12-013)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for work_order_id 'floor-plan-FP12-training-R04' and 'floor-plan-FP12-training-R16' where 'walls_with_openings' was produced but publication status differed. Inventory state differences may affect prerequisite validity.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic' and 'source_sheets', add 'wall_axes' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP12-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When required_output in ['walls_with_openings', 'complete_model'] and 'wall_axes' in available_outputs or 'wall_network' in available_outputs, add 'wall_solids' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1, set operation_status to 'processing_completed' (evidence: FP12-012)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains in one case (R04) where 'wall_solids' was produced but publication was rejected, potentially indicating missing prerequisites not captured in starting_stock.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When required_output == 'door_positions' and 'walls_with_openings' in available_outputs, add 'door_positions' to available_outputs, consume 1 work unit and 1 remaining call (evidence: FP12-004)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of 'walls_with_openings' as a prerequisite is confirmed by the failure case (FP12-002), but successful executions (FP12-004) show it may not always be required. Further evidence is needed to resolve this conflict.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'wall_axes', add 'split_axes' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP12-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When required_output == 'walls_with_openings' and 'source_sheets' in available_outputs and work_units >= 1 and remaining_calls >= 1, available_outputs += ['assembled_plan'], remaining_calls -= 1, work_units -= 1, operation_status == 'processing_completed' (evidence: FP12-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When required_output == 'door_positions' && available_outputs includes ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network'] && remaining_calls >= 1 && work_units >= 1, add 'room_boundaries' to available_outputs, consume 1 call and 1 work unit. This action is valid if the pre-call inventory contains all required inputs and sufficient resources. (evidence: FP12-007)
- When required_output == 'floor_slabs' && available_outputs includes ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network'] && remaining_calls >= 1 && work_units >= 1, add 'room_boundaries' to available_outputs, consume 1 call and 1 work unit. This action is valid if the pre-call inventory contains all required inputs and sufficient resources. (evidence: FP12-007)
- When required_output == 'complete_model' && available_outputs includes ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network'] && remaining_calls >= 1 && work_units >= 1, add 'room_boundaries' to available_outputs, consume 1 call and 1 work unit. This action is valid if the pre-call inventory contains all required inputs and sufficient resources. (evidence: FP12-007)

The effect is unknown when no single branch applies.

### Unresolved

- The final submission status for deliverables like 'door_positions' and 'complete_model' depends on unresolved prerequisites such as 'walls_with_openings' and 'floor_slabs', which are not directly addressed by the 'trace_rooms' action.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', and 'wall_axes', produce 'wall_network', consume 1 call and 1 work unit, add 'wall_network' to available_outputs, reduce remaining_calls by 1, and reduce work_units by 1 (evidence: FP12-011)

The effect is unknown when no single branch applies.
