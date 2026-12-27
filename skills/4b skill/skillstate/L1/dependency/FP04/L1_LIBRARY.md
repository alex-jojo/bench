# L1 Skill Library

## FP04-001

Resolve door positions in the wall model, but the action failed due to missing prerequisites.

**Action**: `resolve_door_positions` with `work_order_id` "floor-plan-FP04-training-R08".

**Immediate effect**: Operation status is `candidate_void` (voided). Pre-call inventory included `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network`, but required inputs like `wall_solids` (needed for door positioning) were missing. The action failed because `wall_solids` and `wall_axes` were not confirmed in the inventory, preventing the resolution of door positions. No outputs were added, removed, or replaced. The work order ended with `candidate_voided`: true, consuming 1 work unit and 1 remaining call.

## FP04-002

The action 'stitch_sheets' was executed, producing 'assembled_plan' and adding it to available_outputs. Remaining_calls and work_units each decreased by 1. Pre-action inventory included 'source_sheets'; post-action, 'assembled_plan' and 'source_sheets' are available. Processing succeeded (processing_completed), with no output removals. The required output 'walls_with_openings' remains unmet, but 'assembled_plan' is now a confirmed artifact. Next steps depend on whether 'walls_with_openings' is resolved before submission.

## FP04-003

Resolve scheduled door positions in model coordinates using 'resolve_door_positions' with work_order_id 'floor-plan-FP04-training-R01' (case R01), adding 'door_positions' to available_outputs and consuming 1 work unit. This action succeeded in 10/12 cases, with 2 publish submissions rejected (R02, R04) due to missing dependencies. The immediate effect is 'door_positions' added to available_outputs across all cases, with work_units reduced by 1 and remaining_calls decreased by 1 in each. Hypothesis: 'door_positions' is a prerequisite for 'walls_with_openings' (R02, R05, R14, R19, R20) but not for 'complete_model' (R04, R09, R10, R12, R16, R19).

## FP04-004

The action 'build_floor_slabs' was executed across 8 cases, adding 'floor_slabs' to available_outputs in all instances. Each call consumed 1 work unit and reduced remaining_calls by 1. Immediate effects included adding 'floor_slabs' (present in 8/8 cases) and decreasing work_units (from 12→11 in R16, 10→9 in R11, etc.). Submissions for 'floor_slabs' (R03, R11) succeeded (publication_accepted), while 'complete_model' (R09, R17) and 'walls_with_openings' (R02, R17) submissions were rejected (publication_rejected). The output 'floor_slabs' became a confirmed artifact in all 8 cases, with no missing prerequisites in the pre-call inventory.

## FP04-005

The action 'calibrate_mosaic' was executed with work_order_id 'floor-plan-FP04-training-R01', producing 'metric_mosaic' and consuming 1 call/work unit. The pre-call inventory included 'assembled_plan' and 'source_sheets', with 12 work units and 14 remaining calls. The operation succeeded, adding 'metric_mosaic' to available_outputs and reducing work_units to 11 and remaining_calls to 13. This aligns with the shared prerequisite of 'assembled_plan' in both cases R01 and R08, confirming the tool's validity when 'source_sheets' are present. A testable hypothesis: if 'assembled_plan' and 'source_sheets' are in the inventory, 'calibrate_mosaic' will add 'metric_mosaic' with 1 call/work unit cost, provided no prior 'metric_mosaic' exists.

## FP04-006

The 'trace_rooms' action was executed across 14 cases, adding 'room_boundaries' to available_outputs in each instance. Processing consumed 1 work unit and 1 remaining call per case, with all operations marked as 'processing_completed'. Submissions for 'door_positions' (R01, R13) and 'complete_model' (R04, R09, R10, R12, R18) varied in acceptance: 3 submissions were 'publication_accepted' (R01, R14, R11), 4 were 'publication_rejected' (R02, R04, R09, R15), and 1 was 'publication_rejected' (R18). The consistent addition of 'room_boundaries' across all cases confirms its generation as a direct output of the 'trace_rooms' processing, despite differing submission outcomes for deliverables requiring it.

## FP04-007

The action 'split_intersections' was executed across 9 cases, adding 'split_axes' to available_outputs in all instances. Each call consumed 1 remaining_call and 1 work_unit, with processing status 'processing_completed'. The output 'split_axes' was confirmed in all 9 cases, while 'wall_axes' and other base outputs remained present. Subsequent publish attempts for 'door_positions' (R01, R06) and 'floor_slabs' (R03) succeeded, but 'walls_with_openings' (R02) and 'complete_model' (R09) failed publication. The immediate effect was consistent addition of 'split_axes' with no conflicts, though later acceptance of deliverables varied.

## FP04-008

The action 'extract_wall_axes' was executed with work_order_id 'floor-plan-FP04-training-R01', adding 'wall_axes' to available_outputs. This consumed 1 call and 1 work unit, reducing remaining_calls to 12 and work_units to 10. The output 'wall_axes' is a prerequisite for resolving door positions and constructing walls, as evidenced by its addition across 5 cases. A testable hypothesis: the presence of 'wall_axes' in the inventory (confirmed in 5 cases) is necessary for subsequent processing steps like 'resolve_door_positions' and 'cut_openings', as these tasks depend on wall axes data for spatial alignment. The immediate effect is confirmed by the addition of 'wall_axes' in all 5 cases, with no failures or resource depletion.

## FP04-009

The action 'build_wall_footprints' was executed across 10 cases, adding 'wall_footprints' to available_outputs in each, reducing remaining_calls by 1 and work_units by 1 per invocation. All 10 calls succeeded with no failures, but submission outcomes varied: 4 submissions were rejected (R02, R06, R13, R17) and 6 accepted (R10, R12, R16, R19). The immediate effect was consistent addition of 'wall_footprints' with no output removals, while resources decreased predictably. Prerequisites were met via starting_stock containing 'assembled_plan', 'metric_mosaic', and 'wall_axes' across all cases.

## FP04-010

The action 'weld_endpoints' with work_order_id 'floor-plan-FP04-training-R01' added 'wall_network' to available_outputs, reducing remaining_calls by 1 (from 11 to 10) and work_units by 1 (from 9 to 8). This operation succeeded in all 12 cases, confirming 'wall_network' as a new output. The hypothesis is that the presence of 'wall_network' in available_outputs (count 12) directly results from the 'weld_endpoints' action with the specified work_order_id, given the consistent addition across all cases and no prior occurrence of 'wall_network' in starting_stock.

## FP04-011

The action 'extrude_walls' was executed 13 times across 13 cases, each time producing 'wall_solids' and consuming 1 work unit and 1 remaining call. The immediate effect was 'processing_completed' with 'wall_solids' added to available_outputs in all cases. Pre-call inventory included 'assembled_plan', 'metric_mosaic', 'source_sheets', and other foundational outputs from starting_stock. The action's success depended on these prerequisites, and its output was confirmed in 13 distinct case contexts. No repeated operations were detected, and all executions were valid.

## FP04-012

The action 'cut_openings' was executed with work_order_id 'floor-plan-FP04-training-R04' (case R04), adding 'walls_with_openings' to available_outputs. This operation consumed 1 work unit and 1 remaining call, confirming successful processing. The immediate effect was 'processing_completed' with 'walls_with_openings' added, aligning with the required_output 'walls_with_openings' for this work order. The hypothesis is that the presence of 'wall_solids' and 'split_axes' in the pre-call inventory (confirmed in 8/8 cases) enables the successful execution of 'cut_openings' without missing prerequisites. Testable condition: if 'wall_solids' and 'split_axes' are present, 'cut_openings' will add 'walls_with_openings' to available_outputs.
