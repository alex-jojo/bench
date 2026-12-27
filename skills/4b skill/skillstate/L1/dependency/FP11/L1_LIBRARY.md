# L1 Skill Library

## FP11-001

The action 'build_wall_footprints' was attempted with work_order_id 'floor-plan-FP11-training-R08', but resulted in 'candidate_void'. Pre-call inventory included 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric'. The operation failed due to missing prerequisites (e.g., 'walls_with_openings' not confirmed), leading to work_order_ended: true, candidate_voided: true, and work_units: 5. Immediate effect: 'walls_with_openings' not generated. Hypothesis: The failure stems from unresolved dependencies (e.g., missing 'walls_with_openings' input) despite available outputs, suggesting a missing prerequisite for 'build_wall_footprints' to succeed. Testable: If 'walls_with_openings' is confirmed, 'build_wall_footprints' may resolve.

## FP11-002

The action 'resolve_door_positions' was called with work_order_id 'floor-plan-FP11-training-R11', but resulted in 'candidate_void' due to missing prerequisites. The pre-call inventory included 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric', but 'floor_slabs' (required_output) was not confirmed. The operation consumed 1 work unit and 1 remaining call, ending the work order. The voided candidate indicates unresolved dependencies, though the exact cause (missing input, repeated operation, or resource depletion) is not explicitly recorded in the evidence. The submission tool 'publish' remains untriggered until all artifacts for 'floor_slabs' are confirmed.

## FP11-003

The action 'stitch_sheets' was executed for work_order_id 'floor-plan-FP11-training-R01', adding 'assembled_plan' to available_outputs. This operation consumed 1 remaining_call and 1 work_unit, reducing them to 12 and 10 respectively. The tool merged east_metric, source_sheets, and west_metric into a unified plan, aligning with starting_stock fragments. Immediate effect: 'assembled_plan' is now confirmed, with no failures or resource depletion. The output is critical for subsequent steps requiring integrated drawing data.

## FP11-004

The action 'resolve_door_positions' was executed with work_order_id 'floor-plan-FP11-training-R02' (case R02), adding 'door_positions' to available_outputs while consuming 1 call and 1 work unit. Immediate effects included delta changes to remaining_calls (-1) and work_units (-1). Subsequent submissions for 'door_positions' (R03) succeeded (publication_accepted), while others (R02, R04, R09) failed (publication_rejected). Key prerequisites: 'assembled_plan', 'east_metric', and 'source_sheets' were present pre-call. Hypothesis: 'door_positions' addition depends on 'assembled_plan' and 'source_sheets' availability, with submission success tied to matching required_output and inventory completeness.

## FP11-005

Calibrate east sheet to generate east_metric, consuming 1 call and 1 work unit. Action: calibrate_east_sheet with work_order_id 'floor-plan-FP11-training-R03', 'R07', 'R08', 'R19'. Immediate effect: 'east_metric' added to available_outputs, remaining_calls reduced by 1 (13), work_units reduced by 1 (11). All four cases show processing_completed with no failures. Hypothesis: Calibrating east sheet adds 'east_metric' and consumes resources when starting_stock includes 'source_sheets' and 'west_metric' (present in 3/4 cases).

## FP11-006

The 'build_floor_slabs' action was executed across eight cases (R01, R04, R09, R13, R14, R17, R18, R20) with consistent success, adding 'floor_slabs' to available_outputs in each instance. Each call consumed 1 remaining_call and 1 work_unit, reducing inventory counts by 1 for both metrics. The action's output 'floor_slabs' was confirmed in all eight cases, with no conflicts or voids recorded. While some submissions (e.g., R04, R09, R17) failed publication, the processing of 'build_floor_slabs' itself was validated as 'processing_completed' in all cases, with 'floor_slabs' appearing in all post-action available_outputs. The immediate effect was the addition of 'floor_slabs' and the decrement of remaining_calls/work_units, with no missing inputs or repeated operations detected in the pre-call inventory.

## FP11-007

The action 'trace_rooms' was executed across 12 cases, each adding 'room_boundaries' to available_outputs while consuming 1 call and 1 work unit. All 12 instances resulted in 'processing_completed' with no failures, confirming 'room_boundaries' as a new output in every case. The inventory now includes 'room_boundaries' alongside existing outputs like 'assembled_plan', 'east_metric', and 'wall_network', with remaining_calls reduced by 1 and work_units decreased by 1 in each execution. No prerequisites were missing, as all starting_stock components were present.

## FP11-008

The action 'split_intersections' was executed across 11 cases, adding 'split_axes' to available_outputs in each, reducing remaining_calls by 1 and work_units by 1 per call. All 11 processing instances completed successfully, with no failures or missing prerequisites, confirming 'split_axes' as a new output and updating resource counts. Immediate effects included the addition of 'split_axes' and decrements in calls/work_units, with no outputs removed or replaced. Submission outcomes varied, but processing status remained 'processing_completed' for all.

## FP11-009

The action 'extract_wall_axes' with argument binding 'work_order_id' from 'opening.initial.work_order_id' added 'wall_axes' to available_outputs, decreased remaining_calls by 1 and work_units by 1. This processing_completed status confirms the operation succeeded, with no failures or replacements. The immediate effect includes 'wall_axes' in available_outputs, and resource costs of 1 work unit and 1 call. A testable hypothesis: pre-call inventory with 'source_sheets' and 'west_metric' enables this action, and the addition of 'wall_axes' confirms the operation's success under these conditions.

## FP11-010

The action 'build_wall_footprints' was executed across six distinct work orders (FP11-R02, R05, R10, R14, R16, R18) with consistent parameters. Each invocation added 'wall_footprints' to the available_outputs, reducing remaining_calls by 1 and work_units by 1 per call. The operation status was 'processing_completed' in all cases, with no failures or replacements. The pre-call inventory included 'assembled_plan', 'east_metric', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', and 'wall_network' across all cases, while 'floor_slabs' and 'wall_solids' were present in some but not all. The immediate effect was the addition of 'wall_footprints' to the output set, with no conflicts or missing prerequisites identified in the confirmed inventory.

## FP11-011

The action 'weld_endpoints' was executed across 13 cases, each time adding 'wall_network' to the available_outputs. The operation status was 'processing_completed' in all instances, with work_units decreasing by 1 and remaining_calls decreasing by 1 per call. The immediate effect added 'wall_network' to the inventory, confirming no failures. Prerequisites were met via existing outputs like 'assembled_plan', 'east_metric', and 'source_sheets'. The action's success relied on pre-call inventory containing these elements, with no missing inputs or repeated operations. A testable hypothesis: if 'wall_network' is present in the inventory, 'weld_endpoints' will succeed, as evidenced by 13 successful executions across 13 cases.

## FP11-012

The action 'extrude_walls' was executed in six cases, adding 'wall_solids' to available_outputs in all instances. Each call reduced remaining_calls by 1 and work_units by 1, with no removed outputs. The immediate effect confirmed 'wall_solids' as a new artifact, validated by the addition in all six cases. Pre-call inventory included 'assembled_plan', 'east_metric', and other base outputs, while 'wall_solids' was absent before processing. The action succeeded in all cases, with no voided candidates. A testable hypothesis: the presence of 'assembled_plan' and 'east_metric' in starting_stock, combined with sufficient work_units (≥12), enables 'extrude_walls' to produce 'wall_solids' without failure.

## FP11-013

The action 'cut_openings' was executed across six cases, adding 'walls_with_openings' to available_outputs in all instances. Each call consumed 1 work unit and 1 remaining_call, reducing resources by 1 each time. While four cases achieved publication acceptance for 'walls_with_openings' (R05, R10, R14, R16), one case (R02) failed publication due to missing prerequisites. The consistent addition of 'walls_with_openings' confirms the action's success in producing the required output, though submission acceptance depends on additional factors beyond the immediate processing effect. A hypothesis: If 'walls_with_openings' is present in available_outputs and the required_output matches, publication is likely accepted, but missing dependencies (e.g., 'floor_slabs' in R02) may cause rejection.

## FP11-014

The action 'calibrate_west_sheet' with work_order_id 'floor-plan-FP11-training-R01' added 'west_metric' to available_outputs, reducing remaining_calls (14→13) and work_units (12→11). This processing completed successfully in four parallel cases, producing 'west_metric' in all instances. However, submission for 'floor_slabs' (R01) was accepted, while 'door_positions' (R06) and 'walls_with_openings' (R17) were rejected due to unmet dependencies. The key prerequisite is 'source_sheets' from starting_stock, with 'east_metric' as a shared input across all cases.
