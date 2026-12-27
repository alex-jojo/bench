# L1 Skill Library

## FP05-001

The action 'trace_rooms' failed with 'candidate_void' due to missing prerequisite 'walls_with_openings' in the pre-call inventory. Available outputs included 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric', but 'walls_with_openings' was absent. This voided the candidate, reducing work_units from 8 to 7 and remaining_calls from 10 to 9. The failure stems from the absence of the required output, not resource depletion or repeated operations. Hypothesis: If 'walls_with_openings' were present in the pre-call inventory, 'trace_rooms' would not void the candidate.

## FP05-002

The action 'stitch_sheets' was executed eight times across eight work orders (R01-R19), each time adding 'assembled_plan' to available_outputs while reducing work_units by 1 and remaining_calls by 1. The immediate effect was 'processing_completed' for all calls, with 'assembled_plan' consistently appearing in the output list. The initial inventory included 'east_metric', 'source_sheets', and 'west_metric' before each call, and the action succeeded without failure. A hypothesis is that 'stitch_sheets' is a prerequisite for assembling the plan, and its success depends on the presence of the three metric sheets as inputs.

## FP05-003

The 'resolve_door_positions' action successfully added 'door_positions' to available_outputs across 9 cases, each consuming 1 work unit and reducing remaining_calls by 1. However, submission of the required_output 'door_positions' was accepted in 5 cases (R01, R06, R09, R11, R14, R16) but rejected in 4 cases (R03, R04, R08, R14) due to unresolved dependencies like missing 'walls_with_openings' or 'complete_model' artifacts. The action's success depends on prior steps like 'stitch_sheets' and 'extrude_walls' being completed, as 'door_positions' was only added after these were present in the inventory.

## FP05-004

The action 'calibrate_east_sheet' was executed four times across distinct work orders (R05, R13, R17, R19), each producing 'east_metric' and consuming 1 remaining call and 1 work unit. The immediate effect added 'east_metric' to available_outputs in all cases, with no failures. Pre-call inventory included 'source_sheets' and 'west_metric' in three cases, and 'source_sheets' alone in one. Processing succeeded in all instances, but submission of required outputs ('door_positions', 'floor_slabs', 'walls_with_openings', 'complete_model') was rejected in each case due to unmet acceptance criteria. The consistent output 'east_metric' confirms the action's successful execution across varying starting stocks.

## FP05-005

The action 'build_floor_slabs' successfully added 'floor_slabs' to the available_outputs in 6 out of 7 cases (R02, R04, R08, R09, R12, R16, R18), with processing_completed status. However, submission to 'publish' resulted in 4 publication_accepted (R02, R09, R12, R16, R18) and 3 publication_rejected (R04, R08, R16), indicating that while 'floor_slabs' was generated, submission success depends on additional dependencies not fully resolved in the evidence. The required_output 'floor_slabs' is confirmed in the inventory for all cases, but submission acceptance varies.

## FP05-006

The 'trace_rooms' action was executed seven times across different work orders (R02, R04, R08, R09, R12, R16, R18), each time adding 'room_boundaries' to available_outputs. The action consumed 1 work unit and 1 remaining call per execution. Four submissions (R02, R09, R12, R16, R18) were accepted (publication_accepted) for 'floor_slabs' or 'complete_model', while R04 and R08 were rejected (publication_rejected) due to missing outputs. The key prerequisite was 'assembled_plan' in starting_stock, with 'room_boundaries' directly enabling subsequent wall and floor slab processing.

## FP05-007

The action 'split_intersections' was executed across 12 cases, adding 'split_axes' to the available_outputs in each instance. This processing consumed 1 work unit and reduced remaining_calls by 1 per call, with no outputs removed. All 12 calls resulted in 'processing_completed' status, confirming 'split_axes' as a new artifact. Resource usage aligns with the required 1 work unit per operation, and the inventory now includes 'split_axes' alongside existing outputs like 'assembled_plan', 'east_metric', 'source_sheets', 'wall_axes', and 'west_metric'. The immediate effect is the addition of 'split_axes' to the confirmed inventory, with no voided candidates.

## FP05-008

Extract wall axes to generate wall_axes output, consuming 1 call and 1 work unit, adding 'wall_axes' to available_outputs across 10 cases. Pre-call inventory included 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric' in all instances. Immediate effect: 'wall_axes' added to available_outputs in every execution. No failures recorded; all operations completed. Hypothesis: 'wall_axes' is a prerequisite for wall modeling tasks, but its presence alone does not guarantee submission success, as evidenced by mixed publication outcomes (accepted/rejected) in parallel work orders.

## FP05-009

The action 'build_wall_footprints' was executed 11 times across distinct work orders (R02-R20), each time adding 'wall_footprints' to the available_outputs inventory and consuming 1 remaining_call and 1 work_unit. The immediate effect was 'processing_completed' for all calls, with 'wall_footprints' consistently present in the confirmed inventory. Subsequent publish submissions showed mixed outcomes: 7 accepted (R02, R06, R12, R14, R16, R18, R20) and 4 rejected (R03, R08, R15, R17), reflecting varying acceptance criteria for deliverables. The process completed without voiding candidates, with 'wall_footprints' as a recurring artifact in 10 of 11 cases.

## FP05-010

The action 'weld_endpoints' was executed 13 times across 13 cases, each producing 'wall_network' and consuming 1 work unit. It successfully added 'wall_network' to available_outputs in all 13 instances, reducing work_units by 1 each time. The immediate effect was confirmed addition of 'wall_network' (present in 13/13 cases) with no failures. A testable hypothesis: if 'wall_network' is not in available_outputs and work_units ≥1, 'weld_endpoints' will succeed, aligning with 13 successful executions across 13 cases.

## FP05-011

The action 'extrude_walls' with work_order_id 'floor-plan-FP05-training-R03' successfully generated 'wall_solids' (added to available_outputs), consuming 1 work_unit and 1 remaining_call. This operation was repeated across 6 cases (R03, R06, R09, R14, R16, R20), each adding 'wall_solids' to the inventory. While some submissions (e.g., R03) failed publication, the core processing of extruding walls remained valid, producing consistent outputs. The immediate effect was confirmed by state_diff showing 'wall_solids' added across all 6 instances, with work_units decreasing by 1 each time.

## FP05-012

The 'cut_openings' action was executed six times across different work orders (R03, R06, R09, R14, R16, R20), each time adding 'walls_with_openings' to available_outputs while reducing remaining_calls by 1 and work_units by 1. Four submissions (R06, R09, R14, R16) accepted 'walls_with_openings' as deliverable, while one (R03) was rejected. The action's success depends on pre-existing 'assembled_plan' and 'wall_axes' in the inventory, with 'walls_with_openings' being a required intermediate output for subsequent 'publish' submissions. A hypothesis: if 'walls_with_openings' is present and remaining_calls ≥ 1, 'publish' will succeed, except when 'door_positions' are missing.

## FP05-013

The action 'calibrate_west_sheet' with work_order_id 'floor-plan-FP05-training-R01' added 'west_metric' to available_outputs, consuming 1 work unit and reducing remaining_calls by 1. This processing is valid when starting_stock includes 'east_metric' and 'source_sheets', as confirmed in cases R01, R07, and R17. The immediate effect is processing_completed with no failures, but submission outcomes vary (accepted/rejected) based on required outputs. The hypothesis is that the presence of 'east_metric' and 'source_sheets' in pre-call inventory ensures the action's success, though publication acceptance depends on downstream processing.
