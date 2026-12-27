# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', and 'source_sheets', add 'floor_slabs' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1; set operation_status to 'processing_completed' (evidence: FP06-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs does not contain 'wall_footprints', Add 'wall_footprints' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP06-009)

The effect is unknown when no single branch applies.

### Unresolved

- Two cases showed null predictions for 'build_wall_footprints' despite expected 'processing_completed', indicating potential uncertainty in processing validation.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan' and 'source_sheets', processing_completed, added 'metric_mosaic' to available_outputs, work_units -= 1, remaining_calls -= 1 (evidence: FP06-005)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'metric_mosaic' alone is sufficient for 'publish' acceptance without 'door_positions' (conflict between R01 and R08 outcomes)

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'assembled_plan' and 'door_positions', add 'walls_with_openings' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: FP06-012)

The effect is unknown when no single branch applies.

### Unresolved

- Two cases (R03 and R17) showed conflicting predictions (candidate_void vs. processing_completed) for 'cut_openings', despite confirmed presence of required inputs. The system's decision to void candidate_void in these cases may be due to hidden constraints not captured in the inventory state.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets'] and work_order_id matches opening.initial.work_order_id, add 'wall_axes' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, mark operation as 'processing_completed' (evidence: FP06-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network'], add 'wall_solids' to available_outputs; reduce work_units by 1, remaining_calls by 1 (evidence: FP06-011)

The effect is unknown when no single branch applies.

### Unresolved

- Publication of 'complete_model' requires 'door_positions' and 'floor_slabs' to be confirmed in addition to 'wall_solids' and 'walls_with_openings'
- The necessity of 'walls_with_openings' for 'complete_model' is uncertain due to inconsistent presence in training cases

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic' and 'source_sheets' and 'split_axes' and 'wall_axes' and 'wall_network' and 'wall_footprints' and 'wall_solids' and 'walls_with_openings' or 'complete_model', Add 'door_positions' to available_outputs, consume 1 work_unit and 1 remaining_call. If 'walls_with_openings' or 'complete_model' is confirmed, publication is accepted; otherwise, publication is rejected. (evidence: FP06-003)
- When available_outputs lacks 'walls_with_openings' or 'complete_model', Add 'door_positions' to available_outputs, consume 1 work_unit and 1 remaining_call. Publication is rejected due to missing required outputs. (evidence: FP06-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting submission outcomes between R04 and R05 for same action with different required outputs.
- Uncertainty in determining required outputs for 'complete_model' vs 'walls_with_openings' in overlapping cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'wall_axes'] and work_units >= 1 and remaining_calls >= 1, add 'split_axes' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; set operation_status to 'processing_completed' (evidence: FP06-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'source_sheets' and remaining_calls >= 1 and work_units >= 1, add 'assembled_plan' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, mark operation as 'processing_completed' (evidence: FP06-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs does not include 'walls_with_openings', candidate_voided = true; work_units -= 1; remaining_calls -= 1; work_order_ended = true (evidence: FP06-001)
- When available_outputs includes 'room_boundaries', available_outputs += 'room_boundaries'; work_units -= 1; remaining_calls -= 1; work_order_ended = false (evidence: FP06-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'trace_rooms' when 'walls_with_openings' and 'room_boundaries' coexist in available_outputs.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'wall_axes', add 'wall_network' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: FP06-010)

The effect is unknown when no single branch applies.
