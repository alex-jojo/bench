# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains 'assembled_plan', 'east_metric', and 'west_metric' and work_units >= 1, produce 'floor_slabs', consume 1 work unit, decrement remaining_calls by 1 (evidence: FP07-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting operation_receipts in bucket FP07-006 indicate inconsistent system validation of 'build_floor_slabs' when inputs are present, but all receipts show 'processing_completed' with 'floor_slabs' added. The system's failure to correctly identify valid processing opportunities in two cases (O2 and O6) remains unresolved.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', and 'wall_axes', add 'wall_footprints' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: FP07-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_east_sheet"}

- When available_outputs contains 'source_sheets' and required_output not in available_outputs, add 'east_metric' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP07-005)

The effect is unknown when no single branch applies.

### Unresolved

- Publication rejection for R15 and R19 depends on unresolved dependencies like 'walls_with_openings' or 'door_positions' not being fully validated, which are not directly addressed by this rule.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_west_sheet"}

- When available_outputs contains 'east_metric' and 'source_sheets', add 'west_metric' to available_outputs; subtract 1 from work_units and remaining_calls (evidence: FP07-014)

The effect is unknown when no single branch applies.

### Unresolved

- The addition of 'west_metric' is an intermediate step but not a final deliverable. Submission of 'walls_with_openings' failed in multiple cases despite 'west_metric' being present, indicating additional processing (e.g., 'cut_openings') is required for final acceptance.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'walls_with_openings' and required_output is 'walls_with_openings', Add 'walls_with_openings' to available_outputs, mark 'processing_completed', reduce work_units by 1, and decrement remaining_calls by 1 (evidence: FP07-013)
- When available_outputs contains 'walls_with_openings' and required_output is 'complete_model', Add 'walls_with_openings' to available_outputs, mark 'processing_completed', reduce work_units by 1, and decrement remaining_calls by 1 (evidence: FP07-013)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about whether 'publication_accepted' (observed in case R02) is a valid outcome for 'cut_openings' when 'walls_with_openings' is present. The training data shows 'processing_completed' as the expected status, but one case shows 'publication_accepted' as the outcome. This discrepancy may indicate a data inconsistency or a separate acceptance criterion not captured by the processing status.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'west_metric' and 'work_units' >= 1, add 'wall_axes' to available_outputs; decrease 'work_units' by 1; decrease 'remaining_calls' by 1; set 'operation_status' to 'processing_completed' (evidence: FP07-009)

The effect is unknown when no single branch applies.

### Unresolved

- Missing 'door_positions' and 'walls_with_openings' prevent 'publish' submission despite 'wall_axes' availability
- Conflicting 'publication_rejected' outcomes for 'door_positions' and 'walls_with_openings' require further dependency resolution

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'wall_axes' and 'split_axes', add 'wall_solids' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: FP07-012)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about whether 'wall_axes' availability in some cases is a transient state or a persistent inventory constraint.
- Conflict between 'extrude_walls' success in R06 (O2) and R10 (O3) vs rejection in R02 (O1) and R15 (O4) when 'wall_axes' and 'split_axes' are present, suggesting secondary dependencies like 'door_positions' influence submission outcomes.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', 'west_metric', execute resolve_door_positions, adding 'door_positions' to available_outputs and consuming 1 work_unit and 1 remaining_call (evidence: FP07-004)
- When available_outputs lack 'room_boundaries', 'wall_footprints', or 'wall_solids', resolve_door_positions fails with candidate_void status, no changes to available_outputs (evidence: FP07-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for resolve_door_positions when 'room_boundaries' and 'wall_footprints' are present but 'wall_solids' is absent (S3 in FP07-004 vs S1 in FP07-001).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains ['assembled_plan', 'east_metric', 'source_sheets', 'wall_axes', 'west_metric'], add 'split_axes' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: FP07-008)

The effect is unknown when no single branch applies.

### Unresolved

- The split_intersections action succeeded in 9/10 cases but failed in 1 case (R19) due to publication_rejected, which may indicate an unobserved dependency in the publication step rather than the split_intersections action itself.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When available_outputs contains 'east_metric' and 'west_metric', add 'assembled_plan' to available_outputs, consume 1 remaining_call and 1 work_unit (evidence: FP07-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'walls_with_openings', add 'room_boundaries' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: FP07-007)
- When available_outputs does not contain 'walls_with_openings', set candidate_void to true; do not add 'room_boundaries'; decrease work_units by 1; decrease remaining_calls by 1 (evidence: FP07-002)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'split_axes' presence in some cases (e.g., R13, R14) directly influences 'trace_rooms' success despite 'walls_with_openings' availability, as evidenced by publication rejections in R04 and R09.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'assembled_plan', 'east_metric', 'source_sheets', 'west_metric' and 'wall_network' is not in available_outputs, add 'wall_network' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: FP07-011)

The effect is unknown when no single branch applies.
