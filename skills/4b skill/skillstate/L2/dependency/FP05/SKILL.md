# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When required_output == 'floor_slabs' and 'assembled_plan' in available_outputs and 'east_metric' in available_outputs and 'wall_axes' in available_outputs and 'source_sheets' in available_outputs and 'west_metric' in available_outputs, added: { 'floor_slabs': 1 }, delta: { 'work_units': -1, 'remaining_calls': -1 } (evidence: FP05-005)

The effect is unknown when no single branch applies.

### Unresolved

- Submission acceptance for 'floor_slabs' varies across cases (4 accepted, 3 rejected) despite consistent generation of 'floor_slabs' in available_outputs.
- Dependency on 'assembled_plan' and 'wall_axes' for 'complete_model' submission is not fully resolved in evidence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric'], add 'wall_footprints' to available_outputs; mark operation as 'processing_completed'; decrement work_units by 1; decrement remaining_calls by 1 (evidence: FP05-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict in FP05-009 (R03): 'build_wall_footprints' resulted in 'candidate_void' despite required inputs being present. No explicit rule resolves this discrepancy.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets' and the action is 'calibrate_east_sheet', Add 'east_metric' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: FP05-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets', Add 'west_metric' to available_outputs, consume 1 work unit, reduce remaining_calls by 1. This action is valid when starting_stock includes 'east_metric' and 'source_sheets', as confirmed in cases R01, R07, and R17. (evidence: FP05-013)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance outcomes (accepted/rejected) depend on downstream processing and required outputs, not the calibration action itself.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'assembled_plan' and 'wall_axes', add 'walls_with_openings' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: FP05-012)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'door_positions' is a required input for 'publish' acceptance despite not being a direct prerequisite for 'cut_openings'

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric', add 'wall_axes' to available_outputs, consume 1 call and 1 work unit (evidence: FP05-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', 'west_metric'], Add 'wall_solids' to available_outputs, consume 1 work_unit and 1 remaining_call. Confirm via state_diff showing 'wall_solids' added across all 6 cases (R03, R06, R09, R14, R16, R20). (evidence: FP05-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'walls_with_openings' and 'complete_model', Add 'door_positions' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: FP05-003)
- When available_outputs do not contain 'walls_with_openings' or 'complete_model', Publication_rejected; no changes to inventory (evidence: FP05-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting submission outcomes for 'door_positions' depend on unresolved dependencies like 'walls_with_openings' or 'complete_model' in some cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'wall_axes', 'west_metric'], add 'split_axes' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1; no candidate_voided (evidence: FP05-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'east_metric', 'source_sheets', and 'west_metric', add 'assembled_plan' to available_outputs; decrease 'work_units' by 1; decrease 'remaining_calls' by 1; set 'operation_status' to 'processing_completed' (evidence: FP05-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'walls_with_openings', add 'room_boundaries' to available_outputs; proceed with processing (evidence: FP05-006)
- When available_outputs does not contain 'walls_with_openings', void candidate; reduce work_units by 1, decrease remaining_calls by 1 (evidence: FP05-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'trace_rooms' when 'walls_with_openings' is present in some states but not others (e.g., S5 vs S3).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When wall_network not in available_outputs and work_units >= 1, wall_network added to available_outputs; work_units -= 1; remaining_calls -= 1; operation_status = processing_completed (evidence: FP05-010)

The effect is unknown when no single branch applies.

### Unresolved

- One case in FP05-010 shows null prediction for 'weld_endpoints' when conditions appear met, suggesting an unobserved exception or system constraint not captured in evidence.
