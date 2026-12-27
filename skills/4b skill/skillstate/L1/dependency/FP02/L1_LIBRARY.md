# L1 Skill Library

## FP02-001

The action 'stitch_sheets' was executed with work_order_id 'floor-plan-FP02-training-R10', producing 'assembled_plan' and reducing remaining_calls from 14 to 13 and work_units from 12 to 11. Pre-call inventory included 'source_sheets'; post-action inventory added 'assembled_plan'. The operation succeeded (processing_completed), with no output removals. A hypothesis: the 'assembled_plan' is a prerequisite for subsequent steps requiring unified drawing fragments, but its absence alone does not trigger failure. The observed scope depends on whether 'assembled_plan' meets the 'walls_with_openings' requirement, which remains unresolved by the current evidence.

## FP02-002

The action 'resolve_door_positions' was executed for work_order_id 'floor-plan-FP02-training-R01' to 'floor-plan-FP02-training-R20', adding 'door_positions' to available_outputs in all 14 cases. Each call consumed 1 work_unit and 1 remaining_call, with 'door_positions' consistently produced across cases. Pre-call inventory included 'assembled_plan', 'metric_mosaic', and 'source_sheets' as starting_stock, while 'wall_axes' and 'wall_network' were present in all cases. The immediate effect was successful processing (processing_completed) with no failures, confirming 'door_positions' as a valid output. Hypothesis: The presence of 'assembled_plan' and 'metric_mosaic' in pre-call inventory enabled the resolution of door positions, aligning with the required output for all cases.

## FP02-003

The action 'build_floor_slabs' was executed, adding 'floor_slabs' to the available_outputs. This output is required for deliverables like 'floor_slabs' (R05, R11, R20) and 'complete_model' (R09, R12, R17). The action succeeded in 6/8 cases, producing 'floor_slabs' as a confirmed output. However, publication was rejected in R03/R04 due to missing dependencies (e.g., 'walls_with_openings'), while accepted in R05/R09/R11/R12/R17/R20 where 'floor_slabs' was fully validated. The immediate effect: 'floor_slabs' added to inventory (count: 3/8 cases), remaining_calls decreased by 1 (from 14→13 in R20), and work_units reduced by 1 (from 12→11 in R20).

## FP02-004

calibrate_mosaic was called twice (R01 and R10), adding "metric_mosaic" to available_outputs in both cases. Each call consumed 1 work_unit and 1 remaining_call. R01's submission was accepted (publication_accepted) with all required outputs confirmed, while R10's submission was rejected (publication_rejected) due to missing "walls_with_openings". The pre-call inventory for R01 included "assembled_plan" and "source_sheets", and for R10 included "assembled_plan" and "source_sheets". The action's immediate effect was processing_completed for both, with "metric_mosaic" added to available_outputs in both cases.

## FP02-005

The action 'trace_rooms' was executed across multiple work orders (R02, R03, R04, R05, R09, R11, R12, R16, R17, R19) to identify room boundaries. Each invocation added 'room_boundaries' to available_outputs, consuming 1 work unit and 1 remaining call per execution. While some submissions (e.g., R05, R09, R11, R12, R17) succeeded in publishing deliverables like 'floor_slabs' or 'complete_model', others failed due to missing prerequisites (e.g., R02, R03, R04, R16, R19). The final accepted submissions (R05, R09, R11, R12, R17) confirmed 'room_boundaries' as a critical intermediate output for spatial modeling, though its direct dependency on 'assembled_plan' and 'wall_axes' remains unresolved.

## FP02-006

The action 'split_intersections' was executed across 9 cases (R01-R16) with work_order_ids ranging from 'floor-plan-FP02-training-R01' to 'floor-plan-FP02-training-R16'. Each call added 'split_axes' to available_outputs, reduced work_units by 1, and decreased remaining_calls by 1. Immediate effects included 'processing_completed' for all 9 instances. Publication outcomes varied: 3 targets (R01, R06, R11) achieved 'publication_accepted' for door_positions, floor_slabs, and complete_model, while 6 others (R02, R03, R07, R08, R10, R16) received 'publication_rejected' for floor_slabs, walls_with_openings, and complete_model. The pre-call inventory included 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'wall_axes' in all 9 cases. A testable hypothesis: if 'split_axes' is present in available_outputs and work_units ≥ 1, 'split_intersections' will succeed, but publication acceptance depends on required_output alignment with available_outputs.

## FP02-007

The action 'extract_wall_axes' was executed in five distinct work orders (R01, R03, R08, R10, R11), adding 'wall_axes' to available_outputs in each case. Immediate effects included a 1-unit work_unit and 1-call decrement, with no output removal. Two publications (R01, R11) succeeded for 'door_positions' and 'floor_slabs', while three others (R03, R08, R10) failed due to missing dependencies. The 'wall_axes' output is a shared prerequisite for all cases, but its absence in R03/R10 precludes 'walls_with_openings' completion. A hypothesis: 'wall_axes' availability is critical for 'walls_with_openings' success, but repeated calls (R01/R03/R08/R10) suggest it is not a strict prerequisite for 'door_positions' or 'floor_slabs'.

## FP02-008

The action 'build_wall_footprints' was executed with work_order_id 'floor-plan-FP02-training-R02', adding 'wall_footprints' to available_outputs. This consumed 1 call and 1 work unit, reducing remaining_calls from 12 to 11 and work_units from 10 to 9. The operation status was 'processing_completed', confirming the successful generation of wall footprints as a new output. The inventory now includes 'wall_footprints' alongside existing outputs like 'assembled_plan', 'metric_mosaic', and 'wall_axes', with no conflicts or missing prerequisites identified in the pre-call state.

## FP02-009

The action 'weld_endpoints' was executed 11 times across 11 cases, each time adding 'wall_network' to available_outputs while consuming 1 call and 1 work unit. The operation status was 'processing_completed' in all instances, with 'wall_network' becoming a confirmed output in every case. The pre-call inventory included 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', and 'wall_axes' in all 11 cases. The immediate effect was the addition of 'wall_network' and a 1-unit decrement in remaining_calls and work_units across all executions. A hypothesis: 'wall_network' is a required intermediate output for subsequent 'publish' actions targeting 'complete_model' or 'floor_slabs' in cases where 'wall_axes' and 'split_axes' are present.

## FP02-010

The action 'extrude_walls' was executed 13 times across 13 cases, each producing 'wall_solids' (added to available_outputs) and consuming 1 work_unit/remaining_call. Immediate effects included successful processing (processing_completed) with no failures, but subsequent publish actions for 'floor_slabs' (R02, R15) and 'complete_model' (R08, R16) were rejected (publication_rejected), while others like 'walls_with_openings' (R06, R14, R18) and 'complete_model' (R09, R17, R20) were accepted (publication_accepted). Key prerequisites included pre-existing outputs like 'assembled_plan', 'metric_mosaic', and 'wall_axes', with 'wall_solids' enabling further steps like 'cut_openings' and 'resolve_door_positions'. Resource costs: 13 work_units used, 13 remaining_calls reduced. The critical output 'wall_solids' was added in all 13 cases, but its absence in some publish attempts (R13, R19) led to task failures.

## FP02-011

The action 'cut_openings' was executed across multiple work orders (R02, R06, R08, R09, R12, R14, R15, R16, R17, R18, R20), each with the same work_order_id parameter. The operation added 'walls_with_openings' to available_outputs in all cases, consuming 1 work unit and 1 remaining call per execution. While 8/11 cases resulted in 'processing_completed' with successful output addition, 3 cases (R02, R15, R16) failed publication acceptance due to missing prerequisites (e.g., 'floor_slabs' missing in R02, 'complete_model' incomplete in R15). The final inventory included 'walls_with_openings' alongside other outputs like 'assembled_plan', 'door_positions', and 'metric_mosaic', with work_units reduced to 7 and remaining_calls at 8. The key prerequisite for submission was the presence of 'walls_with_openings' and aligned outputs, which were confirmed in 8/11 cases.
