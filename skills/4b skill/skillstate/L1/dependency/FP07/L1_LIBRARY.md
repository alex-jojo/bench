# L1 Skill Library

## FP07-001

The action 'resolve_door_positions' with work_order_id 'floor-plan-FP07-training-R11' failed as a 'candidate_void' due to missing prerequisites. Pre-call inventory included 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric'. The operation consumed 1 work unit, reducing remaining calls from 9 to 8 and work_units from 7 to 6. The voided candidate indicates unresolved dependencies, likely missing inputs or repeated operations, though the exact cause remains undetermined. Hypothesis: The failure stems from unmet prerequisites in the pre-call inventory, such as missing door-axis data or conflicting wall-network configurations, which prevent the resolution of door positions in model coordinates.

## FP07-002

The action 'trace_rooms' failed with 'candidate_void' due to missing prerequisites. Pre-call inventory included 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric', but 'walls_with_openings' (required_output) was absent. Resources: work_units=6, remaining_calls=8. Post-action: work_order ended, candidate_voided=true, work_units=5, remaining_calls=7. Hypothesis: 'trace_rooms' requires 'walls_with_openings' or overlapping dependencies (e.g., 'wall_solids' or 'wall_footprints') not present in the initial inventory, leading to a voided candidate despite available outputs.

## FP07-003

The action 'stitch_sheets' was executed across 8 cases (R01, R05, R07, R08, R11, R15, R17, R19) with work_order_ids like 'floor-plan-FP07-training-R01' and 'floor-plan-FP07-training-R19'. Each call added 'assembled_plan' to available_outputs, reduced remaining_calls by 1, and consumed 1 work_unit. The action's immediate effect was consistent: 'processing_completed' with 'assembled_plan' added. However, subsequent 'publish' attempts for deliverables like 'floor_slabs' (R01, R08, R15) and 'complete_model' (R19) had mixed outcomes (accepted/rejected), reflecting unresolved acceptance criteria. The pre-call inventory included 'east_metric', 'source_sheets', and 'west_metric' as starting_stock, with no missing inputs for the stitch_sheets operation.

## FP07-004

The action 'resolve_door_positions' was executed successfully in all 10 cases, adding 'door_positions' to the available_outputs. Each call consumed 1 work unit and 1 remaining_call, reducing work_units from 8 to 7 and remaining_calls from 10 to 9. The output 'door_positions' was added to the inventory in all cases, with no failures reported. However, subsequent publish attempts for 'complete_model' were rejected in 4 cases (R02, R09, R10, R16) while 'door_positions' was accepted in 6 cases (R03, R12, R20, R06, R14, R16). The immediate effect confirms 'door_positions' as a valid output, but its acceptance depends on additional requirements not fully resolved in the evidence.

## FP07-005

The action 'calibrate_east_sheet' was executed four times with work_order_ids 'floor-plan-FP07-training-R05', 'R11', 'R15', and 'R19', each adding 'east_metric' to available_outputs and consuming 1 call and 1 work unit. Immediate effects included adding 'east_metric' (produced by calibrate_east_sheet) to inventory, reducing remaining_calls from 14 to 13 and work_units from 12 to 11. No outputs were removed. Subsequent submissions for 'floor_slabs' (R15) and 'complete_model' (R19) failed publication, but the calibrate_east_sheet processing itself was confirmed as successful (processing_completed) with no voided candidates. The key prerequisite was the presence of 'source_sheets' in starting_stock, which was confirmed in all four cases.

## FP07-006

The action 'build_floor_slabs' was executed seven times across seven distinct work orders (R01, R04, R09, R10, R13, R16, R18) with varying starting stocks. Each invocation added 'floor_slabs' to available_outputs, reduced remaining_calls by 1, and consumed 1 work_unit. The operation status was 'processing_completed' in all cases, with 'floor_slabs' confirmed in the inventory after each call. Submissions for 'floor_slabs' (R01, R13, R18) were accepted, while 'walls_with_openings' (R04) and 'complete_model' (R09, R09) faced rejection due to missing dependencies. The required output 'floor_slabs' was consistently added, validated by the presence of 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric' in all pre-call inventories. A testable hypothesis: the success of 'build_floor_slabs' depends on the presence of 'assembled_plan' and 'east_metric' in the starting_stock, and sufficient work_units (≥12) to complete the operation without resource depletion.

## FP07-007

The action 'trace_rooms' was executed across 13 cases (R01-R20), adding 'room_boundaries' to available_outputs in all instances. While 9 submissions (R01, R03, R06, R09, R10, R13, R14, R16, R18, R20) were accepted (publication_accepted), 4 (R02, R04, R09, R10) failed (publication_rejected). Each trace_rooms call consumed 1 work unit and reduced remaining_calls by 1. The addition of 'room_boundaries' enabled successful submissions for 'floor_slabs' (R01, R13, R18), 'door_positions' (R03, R12, R20), and 'walls_with_openings' (R06, R14), but missing dependencies like 'wall_solids' in R04 caused rejection. The hypothesis is that 'room_boundaries' and correct inputs (e.g., 'assembled_plan', 'east_metric') are prerequisites for successful submission, while repeated operations or missing outputs (e.g., 'wall_solids') lead to failure.

## FP07-008

The action `split_intersections` was executed across 10 cases, adding `split_axes` to available_outputs in each instance, consuming 1 remaining_call and 1 work_unit per call. Immediate effects included `processing_completed` in all 10 cases, with 7 submissions accepted (R01, R03, R06, R12, R18, R03, R12) and 3 rejected (R07, R15, R19) due to incomplete outputs. The hypothesis is that `split_axes` is a prerequisite for `door_positions` and `walls_with_openings`, but its absence in R07/R15/R19 led to publication rejection, while its presence in other cases allowed acceptance. Pre-call inventory included `assembled_plan`, `east_metric`, `source_sheets`, `wall_axes`, `west_metric`, and `split_axes` in 7/10 cases.

## FP07-009

The action 'extract_wall_axes' was executed across multiple cases (R01, R05, R07, R08, R11, R12, R15, R17, R19) with consistent pre-call inventory including 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric'. Each call added 'wall_axes' to available_outputs, consumed 1 work unit, and reduced remaining_calls by 1. All operations succeeded (processing_completed), but submissions for 'door_positions' and 'floor_slabs' were partially rejected, indicating unresolved acceptance criteria. The immediate effect confirmed 'wall_axes' as a critical intermediate output, though its direct dependency on other artifacts remains unverified. Hypothesis: 'wall_axes' is a required prerequisite for 'door_positions' and 'walls_with_openings', but acceptance of 'floor_slabs' depends on unresolved conditions.

## FP07-010

The action 'build_wall_footprints' was executed across 11 cases, each time adding 'wall_footprints' to the available_outputs. Each call consumed 1 work unit and 1 remaining_call, reducing work_units by 1 and remaining_calls by 1. All 11 executions resulted in 'processing_completed' with no failures. The output 'wall_footprints' was confirmed in all cases, with no conflicts or missing prerequisites. The immediate effect was the addition of 'wall_footprints' to the inventory, with no removals or voids. The action's success was validated by the 'processing_completed' status in all 11 instances, indicating no repeated operations or resource depletion issues.

## FP07-011

The action 'weld_endpoints' was executed across 12 cases (R01-R20), adding 'wall_network' to available_outputs in each. It consumed 1 work unit and 1 remaining call per invocation. While 7 publish submissions (R01, R03, R06, R12, R13, R18, R20) were accepted for 'door_positions', 'floor_slabs', or 'walls_with_openings', 3 (R02, R15, R19) failed due to missing required outputs like 'complete_model' or 'floor_slabs'. The 'wall_network' output is a confirmed prerequisite for 12 cases, but its sufficiency alone cannot guarantee submission acceptance. A hypothesis: 'wall_network' is a necessary but not sufficient condition for deliverable acceptance, requiring additional outputs like 'floor_slabs' or 'walls_with_openings' depending on the target.

## FP07-012

The action 'extrude_walls' was executed four times, each time producing 'wall_solids' and consuming 1 work unit and 1 remaining call. The immediate effect added 'wall_solids' to available_outputs in all cases, with no removals. Pre-call inventory included 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', and 'west_metric' across all instances. The action succeeded in all four cases, but submission outcomes varied: two publications were accepted (R06, R10), while two were rejected (R02, R15). The output 'wall_solids' is a required intermediate for 'walls_with_openings' and 'complete_model' but was not sufficient for final acceptance. The hypothesis is that 'door_positions' and 'floor_slabs' are missing in rejected cases, though this is unconfirmed by evidence.

## FP07-013

Execute 'cut_openings' with work_order_id 'floor-plan-FP07-training-R02' to add 'walls_with_openings' (processing_completed), reducing remaining_calls by 1 and work_units by 1. The action successfully integrates scheduled door openings into wall solids, confirmed by added output and no failure flags. Immediate effect: 'walls_with_openings' is now in available_outputs, with no removed items. Prerequisite: 'wall_solids' must exist in pre-call inventory (observed in all 5 cases). Testable hypothesis: If 'wall_solids' is present in pre-call inventory, 'cut_openings' will always succeed with 'walls_with_openings' as output.

## FP07-014

Calibrate the west fragment using the work_order_id 'floor-plan-FP07-training-R05' to produce 'west_metric', adding it to available_outputs while consuming 1 work unit and 1 remaining call. The action succeeded, but subsequent submissions for related deliverables ('door_positions', 'floor_slabs', 'walls_with_openings') were rejected due to unmet acceptance criteria, though the immediate processing of 'west_metric' was confirmed.
