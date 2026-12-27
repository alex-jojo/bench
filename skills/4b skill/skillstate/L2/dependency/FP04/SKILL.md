# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_floor_slabs"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic', Add 'floor_slabs' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: FP04-004)
- When available_outputs missing 'assembled_plan' or 'metric_mosaic', Operation fails with 'missing_prerequisite' due to insufficient inputs (evidence: FP04-004)

The effect is unknown when no single branch applies.

### Unresolved

- Publication acceptance for 'floor_slabs' (R03, R11) is confirmed, but 'complete_model' (R09, R17) and 'walls_with_openings' (R02, R17) submissions are rejected despite 'floor_slabs' presence. No clear causal link identified.
- Case R17 incorrectly predicts 'candidate_void' instead of 'processing_completed', but no counterexamples exist to validate this discrepancy.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"build_wall_footprints"}

- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'wall_axes'] and work_units >= 1 and remaining_calls >= 1, add 'wall_footprints' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1 (evidence: FP04-009)
- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'wall_axes', 'split_axes'] and work_units >= 1 and remaining_calls >= 1, add 'wall_footprints' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1 (evidence: FP04-009)
- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'room_boundaries', 'wall_axes'] and work_units >= 1 and remaining_calls >= 1, add 'wall_footprints' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1 (evidence: FP04-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcome in case R17 where 'candidate_void' was predicted for 'build_wall_footprints' despite valid processing and output addition. The discrepancy may stem from external factors (e.g., submission rejection) rather than tool failure, but the tool's execution was consistent across all 10 cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"calibrate_mosaic"}

- When available_outputs contains 'assembled_plan' and 'source_sheets', add 'metric_mosaic' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: FP04-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"cut_openings"}

- When available_outputs contains 'wall_solids' and 'split_axes', add 'walls_with_openings' to available_outputs; consume 1 work unit; decrement remaining_calls by 1 (evidence: FP04-012)
- When available_outputs missing 'wall_solids' or 'split_axes', action results in 'candidate_void'; no changes to inventory (evidence: FP04-012)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about whether 'wall_solids' must be explicitly present in starting_stock or if it can be derived from prior processing steps (e.g., 'wall_solids' appears in S3's available_outputs but not O3's starting_stock).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extract_wall_axes"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', and 'source_sheets', add 'wall_axes' to available_outputs; decrement remaining_calls by 1, work_units by 1 (evidence: FP04-008)

The effect is unknown when no single branch applies.

### Unresolved

- The action 'extract_wall_axes' was applied in 5 cases, but one case (O5) shows inconsistent outcomes. While 'wall_axes' was added in 4 cases, the fifth case's result remains unobserved, creating uncertainty about its universal necessity. This suggests potential exceptions in dependency chains, though no direct contradictions were found in the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"extrude_walls"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets' and work_units >= 1, add 'wall_solids' to available_outputs; delta remaining_calls -1, delta work_units -1 (evidence: FP04-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"resolve_door_positions"}

- When available_outputs contains 'wall_solids' and 'wall_axes' and 'split_axes', produce 'door_positions' and consume 1 work unit, decrement remaining_calls by 1 (evidence: FP04-003)
- When available_outputs do not contain 'wall_solids' and 'wall_axes' and 'split_axes', candidate_void, consume 1 work unit, decrement remaining_calls by 1 (evidence: FP04-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence: resolve_door_positions succeeded in cases without 'wall_solids' (e.g., O2, R01) but failed in cases where 'wall_solids' was missing (e.g., O1, R08). The presence of 'wall_solids' is not universally required, but its absence consistently leads to failure in some cases. The rule must distinguish between scenarios where 'wall_solids' is a prerequisite and those where it is not, but the training data does not provide sufficient resolution for this ambiguity.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"split_intersections"}

- When available_outputs contains ['assembled_plan', 'metric_mosaic', 'source_sheets', 'wall_axes'], add 'split_axes' to available_outputs; note that 'walls_with_openings' and 'complete_model' require additional inputs like 'wall_solids' and 'openings' not fully validated in evidence (evidence: FP04-007)

The effect is unknown when no single branch applies.

### Unresolved

- Why 3 instances of 'split_intersections' resulted in 'candidate_void' despite producing 'split_axes' (possible missing prerequisites not observed in evidence)
- Dependency chain for 'walls_with_openings' and 'complete_model' requires unvalidated inputs beyond 'split_axes'

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"stitch_sheets"}

- When action.name == 'stitch_sheets' and arguments.work_order_id == opening.initial.work_order_id, produces assembled_plan; adds assembled_plan to available_outputs; decreases remaining_calls by 1; decreases work_units by 1; required_output 'walls_with_openings' remains unmet (evidence: FP04-002)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about whether 'assembled_plan' directly enables 'walls_with_openings' resolution without additional processing.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"trace_rooms"}

- When available_outputs contains 'assembled_plan' and 'metric_mosaic' and 'source_sheets', Add 'room_boundaries' to available_outputs; consume 1 work unit; decrement remaining_calls by 1; mark operation as 'processing_completed' (evidence: FP04-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"weld_endpoints"}

- When available_outputs contains 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes' and work_order_ended is false, add 'wall_network' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1 (evidence: FP04-010)

The effect is unknown when no single branch applies.
