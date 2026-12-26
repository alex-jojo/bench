# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains assembled_plan, east_metric, room_boundaries, source_sheets, split_axes, wall_axes, wall_network, west_metric and work_units >= 1 and remaining_calls >= 1, add floor_slabs to available_outputs, consume 1 work unit and 1 call, result in processing_completed (evidence: FP03-005)

The effect is unknown when no single branch applies.

### Unresolved

- The outlier case R04 shows a publication_rejected outcome for a work_order requiring walls_with_openings, but this does not directly conflict with the build_floor_slabs action's processing status. The action itself was recorded as processing_completed in all cases, with the rejection occurring at the publication stage for unrelated outputs.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs does not contain 'wall_footprints', add 'wall_footprints' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP03-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When required_output not in before_outputs and 'source_sheets' in before_outputs and 'west_metric' in before_outputs, add 'east_metric' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP03-004)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of 'door_positions' in some cases (e.g., R03) without direct production by 'calibrate_east_sheet' suggests additional prerequisites not captured by this rule.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets' and work_order_id matches opening.initial.work_order_id, add 'west_metric' to available_outputs, consume 1 remaining_call and 1 work_unit (evidence: FP03-013)

The effect is unknown when no single branch applies.

### Unresolved

- Publication success depends on additional prerequisites not captured by this rule (e.g., presence of required_output).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When required_output == 'walls_with_openings' and 'door_positions' in available_outputs, add 'walls_with_openings' to available_outputs, consume 1 work unit and 1 call (evidence: FP03-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When required_output is 'floor_slabs' or 'door_positions' and available_outputs includes 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric' and work_units >= 1 and remaining_calls >= 1, add 'wall_axes' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, and mark operation as processing_completed (evidence: FP03-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'wall_footprints' and 'wall_network', add 'wall_solids' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1 (evidence: FP03-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When required_output == 'door_positions' and available_outputs contains ['assembled_plan', 'east_metric', 'west_metric', 'split_axes', 'wall_axes'], add 'door_positions' to available_outputs, consume 1 work unit and 1 call (evidence: FP03-003)

The effect is unknown when no single branch applies.

### Unresolved

- The failure in bucket FP03-001 may indicate an exceptional case where additional prerequisites (e.g., 'floor_slabs') were implicitly required, but no direct evidence links this to the tool's operation. The presence of 'floor_slabs' in some inventories without being a documented prerequisite remains unexplained.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains 'wall_axes' and remaining_calls > 0 and work_units > 0, add 'split_axes' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP03-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'east_metric', 'source_sheets', and 'west_metric', after adding 'assembled_plan' to available_outputs, work_units decreases by 1 and remaining_calls decreases by 1 (evidence: FP03-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When required_output is not 'room_boundaries' and 'room_boundaries' not in available_outputs and 'assembled_plan' in available_outputs and 'east_metric' in available_outputs and 'source_sheets' in available_outputs and 'split_axes' in available_outputs and 'wall_axes' in available_outputs and 'wall_network' in available_outputs and 'west_metric' in available_outputs, add 'room_boundaries' to available_outputs, consume 1 work unit, consume 1 remaining call, and mark operation as processing_completed (evidence: FP03-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When required_output == 'floor_slabs' or required_output == 'complete_model' or required_output == 'door_positions' or required_output == 'walls_with_openings' and available_outputs contains 'assembled_plan' and 'east_metric' and 'source_sheets' and 'split_axes' and 'wall_axes' and 'west_metric', produces 'wall_network', consumes 1 call and 1 work unit, reduces remaining_calls and work_units by 1, and completes processing_successfully (evidence: FP03-010)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains in 3 cases where inventory details are unspecified, but no counterexamples exist.
