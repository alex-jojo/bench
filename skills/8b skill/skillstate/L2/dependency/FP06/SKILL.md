# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and 'floor_slabs' not in available_outputs, add 'floor_slabs' to available_outputs, consume 1 work unit, reduce remaining_calls by 1, status: processing_completed (evidence: FP06-004)

The effect is unknown when no single branch applies.

### Unresolved

- Case R20 shows a null prediction for 'build_floor_slabs' despite expected 'processing_completed', creating uncertainty about its outcome. The action's necessity for deliverables like 'complete_model' remains unobserved in some contexts.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When required_output in ['walls_with_openings', 'complete_model', 'floor_slabs'] and 'assembled_plan' in available_outputs and 'metric_mosaic' in available_outputs and 'source_sheets' in available_outputs and 'split_axes' in available_outputs and 'wall_axes' in available_outputs and 'wall_network' in available_outputs and work_units >= 1 and remaining_calls >= 1, after_outputs contains 'wall_footprints', work_units -= 1, remaining_calls -= 1, operation_status == 'processing_completed' (evidence: FP06-009)

The effect is unknown when no single branch applies.

### Unresolved

- The bucket FP06-009 includes one instance where the operation_status was null despite expected 'processing_completed', introducing uncertainty about that specific case. However, the majority of cases confirm the action's reliability.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan' and 'source_sheets' and work_units >= 1, add 'metric_mosaic' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP06-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'door_positions' and 'wall_solids', action produces 'walls_with_openings', consumes 1 work unit and 1 call, reducing remaining_calls by 1 and work_units by 1 (evidence: FP06-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When required_output == 'door_positions' and available_outputs contains 'assembled_plan' and 'metric_mosaic', add 'wall_axes' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP06-008)
- When required_output == 'floor_slabs' and available_outputs contains 'assembled_plan' and 'metric_mosaic', add 'wall_axes' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP06-008)
- When required_output == 'complete_model' and available_outputs contains 'assembled_plan' and 'metric_mosaic', add 'wall_axes' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP06-008)
- When required_output == 'walls_with_openings' and available_outputs contains 'assembled_plan' and 'metric_mosaic', add 'wall_axes' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP06-008)

The effect is unknown when no single branch applies.

### Unresolved

- The fifth case (O5) with starting_stock containing only 'source_sheets' shows uncertainty about whether 'source_sheets' is a prerequisite for 'extract_wall_axes'. No contrasting examples exist to confirm or deny this dependency.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When required_output == 'walls_with_openings' && available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network'], processing_completed with 'wall_solids' added, work_units reduced by 1, remaining_calls reduced by 1 (evidence: FP06-011)
- When required_output == 'complete_model' && available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network'], processing_completed with 'wall_solids' added, work_units reduced by 1, remaining_calls reduced by 1 (evidence: FP06-011)
- When required_output == 'floor_slabs' && available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network'], processing_completed with 'wall_solids' added, work_units reduced by 1, remaining_calls reduced by 1 (evidence: FP06-011)

The effect is unknown when no single branch applies.

### Unresolved

- Publication success after 'extrude_walls' depends on additional factors beyond 'wall_solids' presence (e.g., 'door_positions', resource constraints). No clear pattern links 'wall_solids' to publication outcomes beyond its necessary role in the workflow.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When required_output == 'door_positions' and 'assembled_plan' in available_outputs and 'metric_mosaic' in available_outputs and 'source_sheets' in available_outputs, add 'door_positions' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, mark operation_status as 'processing_completed' (evidence: FP06-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in case_outcomes (R03, R09, R15, R17) suggest additional dependencies for publication success not captured by this rule. The rule focuses on the direct effect of resolve_door_positions, but publication acceptance may require additional outputs like 'walls_with_openings' or 'floor_slabs' depending on the work_order.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'wall_axes' and required_output is not 'split_axes', add 'split_axes' to available_outputs, consume 1 call and 1 work unit (evidence: FP06-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'source_sheets' and 'walls_with_openings' is not in available_outputs, produce 'assembled_plan', consume 1 call and 1 work unit (evidence: FP06-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When required_output == 'floor_slabs' && available_outputs contains 'assembled_plan' && available_outputs contains 'metric_mosaic' && available_outputs contains 'source_sheets' && available_outputs contains 'split_axes' && available_outputs contains 'wall_axes' && available_outputs contains 'wall_footprints' && available_outputs contains 'wall_network', add 'room_boundaries' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1, set operation_status to 'processing_completed' (evidence: FP06-006)
- When required_output == 'walls_with_openings' && available_outputs contains 'assembled_plan' && available_outputs contains 'metric_mosaic' && available_outputs contains 'source_sheets' && available_outputs contains 'split_axes' && available_outputs contains 'wall_axes' && available_outputs contains 'wall_footprints' && available_outputs contains 'wall_network', add 'room_boundaries' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1, set operation_status to 'processing_completed' (evidence: FP06-006)
- When required_output == 'complete_model' && available_outputs contains 'assembled_plan' && available_outputs contains 'door_positions' && available_outputs contains 'metric_mosaic' && available_outputs contains 'source_sheets' && available_outputs contains 'split_axes' && available_outputs contains 'wall_axes' && available_outputs contains 'wall_footprints' && available_outputs contains 'wall_network', add 'room_boundaries' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1, set operation_status to 'processing_completed' (evidence: FP06-006)
- When required_output == 'walls_with_openings' && available_outputs does not contain 'door_positions' && available_outputs contains 'assembled_plan' && available_outputs contains 'metric_mosaic' && available_outputs contains 'source_sheets' && available_outputs contains 'split_axes' && available_outputs contains 'wall_axes' && available_outputs contains 'wall_footprints' && available_outputs contains 'wall_network', set operation_status to 'candidate_void', remove 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network' from available_outputs, decrease work_units by 1, decrease remaining_calls by 1, set work_order_ended to true (evidence: FP06-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs includes 'split_axes' and 'wall_axes' and required_output is 'wall_network', produce 'wall_network', consume 1 work unit and 1 call (evidence: FP06-010)

The effect is unknown when no single branch applies.
