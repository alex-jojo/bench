# L1 Skill Library

## FP12-001

The action 'build_wall_footprints' with work_order_id 'floor-plan-FP12-training-R06' failed as 'candidate_void' due to missing prerequisites. Pre-call inventory included 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', and 'wall_network'. The failure status indicates unresolved dependencies, likely missing input 'walls_with_openings' required for subsequent processing. Immediate effect: candidate_voided=True, remaining_calls=8, work_units=6. Hypothesis: The absence of 'walls_with_openings' in available_outputs (required for 'cut_openings') precludes valid processing, confirming that the candidate_void status is tied to unmet input requirements rather than resource depletion or repeated operations.

## FP12-002

The action 'resolve_door_positions' failed with 'candidate_void' due to missing prerequisites, despite available outputs. The required input 'walls_with_openings' (produced by 'cut_openings') was absent from the inventory, even though 'wall_solids', 'wall_axes', and 'split_axes' were present. This voided the candidate, ending the work order. The immediate effect: 'candidate_voided' became true, 'work_order_ended' was set, and 'work_units' decreased by 1. The required output 'door_positions' was not generated, leaving 'walls_with_openings' as an unresolved dependency. Hypothesis: The failure stems from the absence of 'walls_with_openings', which is a prerequisite for 'resolve_door_positions', even though the action's tool does not explicitly list inputs.

## FP12-003

The action 'stitch_sheets' with work_order_id 'floor-plan-FP12-training-R06' successfully combined source_sheets into assembled_plan, adding it to available_outputs. This used 1 work_unit and 1 remaining_call, leaving 11 work_units and 13 calls. The operation succeeded, confirming no missing prerequisites (source_sheets were present in starting_stock). The output 'assembled_plan' is now confirmed, while 'source_sheets' remains in inventory. This aligns with the target to 'Deliver the walls with all scheduled openings cut' through assembled_plan creation.

## FP12-004

The action 'resolve_door_positions' was executed 13 times across 13 cases, each time adding 'door_positions' to the available_outputs and consuming 1 work_unit and 1 remaining_call. The immediate effect of the action was successful in 10 cases (R01, R05, R10, R12, R13, R18, R19, R20) where 'door_positions' was added, while 3 cases (R02, R04, R09) failed submission. The pre-call inventory required 'assembled_plan' and 'source_sheets' as starting_stock, with 'door_positions' being a required_output in 7 cases. The action's success depended on the presence of 'wall_axes' and 'split_axes' in 11 cases, and the availability of 12 work_units in all cases. The hypothesis is that the addition of 'door_positions' is validated by the presence of 'assembled_plan' and 'source_sheets' in the pre-call inventory, with 12 work_units available for processing.

## FP12-005

The action 'build_floor_slabs' was executed across 8 cases (R02, R03, R09, R10, R12, R14, R15, R17) to generate 'floor_slabs', which were added to available_outputs in all instances. The operation consumed 1 work unit and 1 remaining call per execution. However, submissions for 'floor_slabs' (R03, R15) and 'complete_model' (R09, R10, R12, R17) were accepted (R03: 1.0 reward, R15: 1.0 reward) or rejected (R09: 0.6 reward, R17: 0.777 reward), depending on whether required outputs like 'walls_with_openings' or 'door_positions' were present. The success of publication hinges on the completeness of associated outputs, as evidenced by R02 (rejected) and R14 (rejected) lacking required dependencies. A testable hypothesis: 'floor_slabs' submission succeeds only when 'walls_with_openings' and 'door_positions' are confirmed in available_outputs.

## FP12-006

Calibrate the assembled drawing (metric_mosaic) using work_order_id 'floor-plan-FP12-training-R01' with starting_stock ['assembled_plan', 'source_sheets']. This action consumes 1 call and 1 work unit, producing 'metric_mosaic' (added). The operation_status is 'processing_completed' with no failures. Immediate effect: 'metric_mosaic' is added to available_outputs, remaining_calls drops from 14→13, work_units from 12→11. No outputs removed. Prerequisites: 'assembled_plan' and 'source_sheets' are present. Testable hypothesis: The presence of 'assembled_plan' and 'source_sheets' in pre-call inventory, combined with the specified work_order_id, predicts 'processing_completed' status for 'calibrate_mosaic'.

## FP12-007

The 'trace_rooms' action was successfully executed across multiple work orders (R01, R02, R03, R07, R08, R09, R10, R12, R14, R15, R17), adding 'room_boundaries' to available_outputs in each case. This operation consumed 1 work unit and 1 remaining call per execution, with no conflicts or failures. While some subsequent publish attempts failed (e.g., R02, R07, R08, R09, R14, R17), the trace_rooms processing itself was consistently confirmed as 'processing_completed' with no inventory conflicts. The immediate effect was the addition of 'room_boundaries' to the available_outputs set in all 11 cases, indicating successful room boundary identification across different work orders.

## FP12-008

The action 'split_intersections' was executed across 9 cases, adding 'split_axes' to available_outputs in each. Each call consumed 1 work_unit and 1 remaining_call, reducing work_units from 12 to 5 and remaining_calls from 14 to 6. The prerequisite 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'wall_axes' were present in all pre-call inventories. Immediate effect: 'split_axes' added (9 instances), work_units decreased by 7, and remaining_calls decreased by 8. A testable hypothesis: If 'assembled_plan' and 'wall_axes' are in available_outputs, 'split_intersections' will add 'split_axes' and decrement resources as observed.

## FP12-009

extract_wall_axes

## FP12-010

The action 'build_wall_footprints' was executed across multiple cases (R02, R04, R08, R10, R12, R13, R14, R16, R17, R18, R20), each time adding 'wall_footprints' to the available_outputs. Each call consumed 1 work unit and 1 remaining_call, with processing status 'processing_completed' in all instances. The immediate effect confirmed 'wall_footprints' as a new output, while 'wall_network' and other existing outputs remained. Subsequent publish attempts varied in outcome, but the core action successfully generated the required wall footprints across all cases.

## FP12-011

The action 'weld_endpoints' with work_order_id 'floor-plan-FP12-training-R01' successfully added 'wall_network' to available_outputs. This processing reduced remaining_calls by 1 (from 14 to 13) and work_units by 1 (from 12 to 11). The operation status was 'processing_completed', confirming no failures. The 'wall_network' output is now confirmed in the inventory, supporting subsequent tasks requiring wall connectivity. A testable hypothesis: if 'wall_network' is present in available_outputs and remaining_calls ≥ 1, 'weld_endpoints' will complete without error, as evidenced by 12 successful executions across 12 work orders.

## FP12-012

The action 'extrude_walls' was executed 12 times across 12 cases, each producing 'wall_solids' (added to available_outputs) with 1 work_unit and 1 remaining_call cost. While 8 publications were accepted (e.g., R05, R10, R12, R13, R18, R19, R20) for deliverables like 'walls_with_openings' and 'complete_model', 4 submissions failed (R02, R04, R14, R17) due to missing prerequisites or conflicts. The critical output 'wall_solids' was consistently added, but its absence in R16 and R17 (where 'floor_slabs' was missing) likely caused publication rejections. A hypothesis: successful publications require 'wall_solids' and 'door_positions' to be present, while repeated 'extrude_walls' calls (12 times) suggest 'wall_solids' is a foundational prerequisite for subsequent steps.

## FP12-013

The 'cut_openings' action was executed across multiple cases (R04, R05, R10, R12, R13, R16, R18, R19, R20) to cut scheduled openings in wall solids, adding 'walls_with_openings' to available outputs. Processing was successfully completed in all cases, but submissions for 'complete_model' (R04, R10, R12, R19, R20) were partially accepted (R10, R12, R19, R20) or rejected (R04), while 'walls_with_openings' (R05, R13, R18) and 'floor_slabs' (R16) submissions were accepted. The action's success depends on pre-existing outputs like 'wall_solids' and 'room_boundaries', with varying resource costs (work_units: 8-10, remaining_calls: 9-11). A hypothesis: if 'walls_with_openings' and 'room_boundaries' are present, 'complete_model' submissions are more likely to succeed, but 'floor_slabs' require additional outputs like 'floor_slabs' in starting_stock.
