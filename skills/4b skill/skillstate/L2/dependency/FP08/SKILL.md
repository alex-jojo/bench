# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic', Add 'floor_slabs' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: FP08-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network'] and work_units >= 1 and remaining_calls >= 1, add 'wall_footprints' to available_outputs; subtract 1 from work_units and 1 from remaining_calls; set operation_status to 'processing_completed' (evidence: FP08-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan' and 'source_sheets' and work_units >= 12, add 'metric_mosaic' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, set operation_status to 'processing_completed' (evidence: FP08-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'assembled_plan' and 'wall_axes' and required_output is 'walls_with_openings', Add 'walls_with_openings' to available_outputs, consume 1 work unit and 1 remaining call. This output is a required intermediate for submissions targeting 'walls_with_openings' (e.g., R05, R10, R13, R14, R16, R19, R20), though publication acceptance may vary due to missing prerequisites (e.g., 'floor_slabs' in R15) or conflicting requirements. (evidence: FP08-013)
- When available_outputs contains 'assembled_plan' and 'split_axes' and 'wall_axes' and required_output is 'walls_with_openings', Add 'walls_with_openings' to available_outputs, consume 1 work unit and 1 remaining call. This output is a required intermediate for submissions targeting 'walls_with_openings' (e.g., R05, R10, R13, R14, R16, R19, R20), though publication acceptance may vary due to missing prerequisites (e.g., 'floor_slabs' in R15) or conflicting requirements. (evidence: FP08-013)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance for 'walls_with_openings' depends on full inventory alignment with required_output specifications (e.g., 'floor_slabs' in R15).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When wall_axes not in available_outputs, add wall_axes to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP08-009)
- When wall_axes in available_outputs, void candidate; no changes to inventory or resources (evidence: FP08-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic', Apply 'extrude_walls' to generate 'wall_solids', consume 1 work unit, reduce remaining_calls by 1, and add 'wall_solids' to available_outputs (evidence: FP08-012)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting predictions (candidate_void vs. processing_completed) in four cases, but 'wall_solids' is consistently added to available_outputs when 'extrude_walls' is executed with valid resources.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic', add 'door_positions' to available_outputs; consume 1 work_unit and 1 remaining_call; status: processing_completed (evidence: FP08-004)
- When candidate_voided is true or required_output not in available_outputs, status: candidate_void; work_order_ended and candidate_voided set to true; no new outputs added (evidence: FP08-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting hypotheses about prerequisites: 'wall_axes' or 'split_axes' missing (FP08-001) vs 'assembled_plan' and 'metric_mosaic' presence (FP08-004) both cited as factors, but no clear resolution in training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'wall_axes'] and work_units >= 1 and remaining_calls >= 1, add 'split_axes' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1; status: processing_completed (evidence: FP08-008)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance criteria for R07, R09, R17, R18 remain inconsistent despite split_intersections processing success

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'source_sheets' and remaining_calls ≥ 1 and work_units ≥ 1, add 'assembled_plan' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; set operation_status to 'processing_completed' (evidence: FP08-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic', add 'room_boundaries' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: FP08-007)
- When available_outputs do not contain 'assembled_plan' or 'metric_mosaic', candidate_voided = true, work_order_ended = true (evidence: FP08-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence: FP08-002 (candidate_void due to missing 'walls_with_openings') and FP08-007 (success without 'walls_with_openings'). The presence of 'walls_with_openings' is not a prerequisite for trace_rooms, as it was absent in successful cases. The failed case may have been due to a different missing prerequisite not captured in the provided data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes'] and 'wall_axes' is present, Add 'wall_network' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP08-011)

The effect is unknown when no single branch applies.
