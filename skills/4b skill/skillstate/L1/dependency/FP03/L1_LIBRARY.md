# L1 Skill Library

## FP03-001

The action 'resolve_door_positions' failed with 'candidate_void' due to missing prerequisites. The work order ended, reducing remaining calls by 1 and work units by 1. Available outputs before the call included 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric', but the required inputs for door positioning (e.g., 'wall_solids' or 'wall_axes') were not confirmed. The failure indicates an unresolved dependency on intermediate outputs like 'wall_solids' or 'wall_axes' to locate door openings. Hypothesis: The missing prerequisite is 'wall_solids' or 'wall_axes', which are needed to resolve door positions, as these outputs were not present in the pre-call inventory.

## FP03-002

The action 'stitch_sheets' was executed eight times, each time adding 'assembled_plan' to available_outputs while consuming one call and one work unit. Pre-call inventory included 'east_metric', 'source_sheets', and 'west_metric' in all cases. Submissions for 'floor_slabs' (R01, R07) and 'door_positions' (R03, R06) were accepted (R01, R03) or rejected (R06, R07) based on required outputs. The 'assembled_plan' was confirmed in all eight instances, with no missing inputs during processing. A testable hypothesis is that 'assembled_plan' is a prerequisite for 'complete_model' (R19) but not for 'walls_with_openings' (R13), as evidenced by differing submission outcomes.

## FP03-003

The action 'resolve_door_positions' was executed across multiple work orders (R02-R18), adding 'door_positions' to available_outputs in all cases. Processing completed successfully in every instance, consuming 1 work unit and 1 remaining call. Submissions for 'door_positions' (R03, R05, R11, R14, R16, R18) were accepted (task_success: true), while submissions for 'complete_model' (R02, R08, R09) were rejected (task_success: false). The required output 'door_positions' was confirmed in all 10 cases, but final model acceptance depended on additional dependencies beyond this step.

## FP03-004

The action 'calibrate_east_sheet' was executed with work_order_id 'floor-plan-FP03-training-R03', 'R07', 'R13', and 'R19'. It produced 'east_metric' (added to available_outputs) and consumed 1 call and 1 work_unit in each case. Pre-call inventory included 'source_sheets' and 'west_metric' (varied by case), with 'east_metric' absent before the action. The operation status was 'processing_completed' in all instances, confirming the output's validity. No outputs were removed, and the action's success depends on the presence of 'source_sheets' (required for calibration). The immediate effect aligns with the task's requirement to calibrate the east fragment, producing 'east_metric' as a confirmed output.

## FP03-005

The action 'build_floor_slabs' with work_order_id 'floor-plan-FP03-training-R01' successfully added 'floor_slabs' to available_outputs, consuming 1 remaining_call and 1 work_unit. This aligns with 8 instances across cases R01-R20 where 'floor_slabs' was consistently added after processing, with 7 cases showing 'processing_completed' status and 1 case (R04) failing due to insufficient resources. The immediate effect confirms 'floor_slabs' as a confirmed output, with 7 cases ending with 'publication_accepted' and 1 with 'publication_rejected' depending on downstream validation. Hypothesis: The presence of 'assembled_plan', 'east_metric', and 'source_sheets' in starting_stock (observed in 7/8 cases) predicts successful 'build_floor_slabs' execution when remaining_calls ≥ 7 and work_units ≥ 6.

## FP03-006

The 'trace_rooms' action was executed across multiple cases (R01-R20), adding 'room_boundaries' to the available_outputs in each instance. Each processing call consumed 1 work unit and reduced remaining_calls by 1. Submissions for 'floor_slabs' (R01, R12, R20) were accepted, while 'complete_model' (R02, R08, R09, R14) and 'walls_with_openings' (R04, R05) had mixed outcomes (accepted/rejected). The immediate effect was the addition of 'room_boundaries' as a required output for subsequent processing steps, with no overlapping prerequisites identified beyond the shared 'assembled_plan' and 'source_sheets' in starting_stock.

## FP03-007

The action 'split_intersections' was executed across 10 cases, adding 'split_axes' to available_outputs in each instance. Each call reduced remaining_calls by 1 and work_units by 1, with no failures. The immediate effect was 'processing_completed' for all 10 cases, confirming 'split_axes' as a confirmed output. The hypothesis is that 'split_axes' is a prerequisite for subsequent wall processing steps, but submission success depends on additional outputs like 'walls_with_openings' and 'door_positions' being validated in parallel.

## FP03-008

The 'extract_wall_axes' action was successfully executed across multiple work orders (R01, R03, R06, R07, R08, R10, R11, R17, R19), adding 'wall_axes' to available_outputs in each case. This operation consumed 1 remaining_call and 1 work_unit per execution, reducing remaining_calls by 1 (from 12–14 to 11–13) and work_units by 1 (from 10–12 to 9–11). The 'wall_axes' output was confirmed in all post-action states, with no removals or failures. The work_order_ended remains false, indicating ongoing processing. The immediate effect was processing_completed with 'wall_axes' added, aligning with the required output for room boundary analysis.

## FP03-009

The action 'build_wall_footprints' added 'wall_footprints' to the available_outputs, consuming 1 work_unit and 1 remaining_call. This operation was successfully completed in 7 distinct cases (R02, R14, R15, R16, R17, R18, R19), each time confirming the presence of 'wall_footprints' in the inventory. The pre-call inventory included 'assembled_plan', 'east_metric', and other base outputs, with 'wall_footprints' absent before execution. The immediate effect was the addition of 'wall_footprints' and a 1-unit decrement in work_units and remaining_calls across all cases. A hypothesis is that the availability of 'wall_axes' and 'split_axes' in the starting_stock enabled this operation, though the exact dependency chain remains unverified.

## FP03-010

The action 'weld_endpoints' was executed 12 times across 12 cases, each time adding 'wall_network' to the available_outputs. Each call consumed 1 remaining_call and 1 work_unit, reducing them by 1 per invocation. The operation status was consistently 'processing_completed' with no failures. The immediate effect was the addition of 'wall_network' to the inventory, with no outputs removed. The prerequisite inventory included 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', and 'west_metric' across all cases. A hypothesis: If 'wall_axes' and 'source_sheets' are present and work_units ≥ 1, 'weld_endpoints' will succeed, as observed in all 12 cases.

## FP03-011

The action 'extrude_walls' was executed across multiple work orders (R02, R05, R09, R14, R16, R17, R18) with work_order_id 'floor-plan-FP03-training-*', producing 'wall_solids' in all cases. This added 'wall_solids' to available_outputs (count: 7), reduced remaining_calls by 1 (from 14→11) and work_units by 1 (from 12→11) per invocation. No outputs were removed. Subsequent submissions for 'complete_model' and 'walls_with_openings' showed mixed outcomes (4 accepted, 3 rejected), but the immediate effect of 'extrude_walls' was consistently adding 'wall_solids' to the inventory.

## FP03-012

The action 'cut_openings' with work_order_id 'floor-plan-FP03-training-R02' added 'walls_with_openings' to available_outputs, completing processing. Submissions for 'complete_model' (R02, R09, R14, R18) were accepted when 'walls_with_openings' was confirmed, while 'walls_with_openings' (R05, R16) were accepted directly. The required output 'complete_model' depends on 'walls_with_openings' and 'floor_slabs', which were present in 3/6 cases. A hypothesis: submission acceptance hinges on both 'walls_with_openings' and 'floor_slabs' being confirmed in the inventory.

## FP03-013

Calibrate the west fragment (calibrate_west_sheet) to produce west_metric, adding it to available_outputs and consuming 1 remaining_call and 1 work_unit. This action is valid when east_metric and source_sheets are present (starting_stock), and its output is required for subsequent steps like stitch_sheets or wall model processing. Immediate effect: west_metric added, remaining_calls=13, work_units=11. Submissions for floor_slabs (R01) succeeded, while others failed due to missing dependencies or repeated operations, but this action itself is confirmed as processing_completed with no voided candidates.
