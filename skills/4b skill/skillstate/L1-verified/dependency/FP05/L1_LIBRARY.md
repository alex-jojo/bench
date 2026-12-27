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

The action 'split_intersections' consistently adds 'split_axes' to the inventory when executed, consuming 1 work unit per call and producing no voided candidates. Across 12 instances, it reliably generates 'split_axes' alongside existing outputs like 'assembled_plan', 'east_metric', and 'west_metric', with no conflicts or exceptions. The tool's output is directly tied to its execution, and the inventory remains valid after each call. While two entries in 'in_bucket' are marked as 'unknown', no counterexamples exist, and all 12 calls align with the expected 'processing_completed' status. The only uncertainty lies in the exact prerequisites for 'split_intersections' in cases where starting_stock varies, but the tool's behavior remains consistent. The final deliverable requires confirming 'split_axes' as a necessary artifact for subsequent steps.

## FP05-008

Extract wall axes to generate wall_axes output, consuming 1 call and 1 work unit, adding 'wall_axes' to available_outputs across 10 cases. Pre-call inventory included 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric' in all instances. Immediate effect: 'wall_axes' added to available_outputs in every execution. No failures recorded; all operations completed. Hypothesis: 'wall_axes' is a prerequisite for wall modeling tasks, but its presence alone does not guarantee submission success, as evidenced by mixed publication outcomes (accepted/rejected) in parallel work orders.

## FP05-009

The action 'build_wall_footprints' reliably produces 'wall_footprints' in 10/11 cases, adding it to available_outputs with 'processing_completed' status. However, 3 instances show conflicting predictions ('candidate_void' vs. expected 'processing_completed'), suggesting uncertainty in acceptance criteria. The 'wall_footprints' artifact is consistently present in 10 cases, but 1 case (R03) voids the candidate without clear justification. Resource constraints (work_units: 8→11, remaining_calls: 10→13) and inventory changes (e.g., 'split_axes' added in R04) indicate dynamic dependencies. The 'candidate_void' outcomes may stem from unmet submission criteria (e.g., missing 'door_positions' in R03), but no explicit rules govern this. Direct dependencies on 'assembled_plan' and 'source_sheets' are confirmed, but the exact conditions for 'candidate_void' remain unresolved. The process is valid when 'wall_footprints' are added, but submission acceptance varies independently.

## FP05-010

The action 'weld_endpoints' consistently produces 'wall_network' when executed with sufficient work_units, aligning with 13 successful executions across 13 cases. A testable hypothesis: if 'wall_network' is not in available_outputs and work_units ≥1, 'weld_endpoints' will succeed. One case shows 'prediction': null (possibly an unobserved exception), but 12/13 cases confirm the hypothesis. The action reliably consumes 1 work_unit and adds 'wall_network' to available_outputs, with no failures in the recorded instances. Resource limits and repeated processing are not implicated in the 13 successful executions. The hypothesis remains valid except for the single unresolved case where prediction was null, which could indicate an unobserved condition or system constraint not captured in the evidence.

## FP05-011

The action 'extrude_walls' with work_order_id 'floor-plan-FP05-training-R03' successfully generated 'wall_solids' (added to available_outputs), consuming 1 work_unit and 1 remaining_call. This operation was repeated across 6 cases (R03, R06, R09, R14, R16, R20), each adding 'wall_solids' to the inventory. While some submissions (e.g., R03) failed publication, the core processing of extruding walls remained valid, producing consistent outputs. The immediate effect was confirmed by state_diff showing 'wall_solids' added across all 6 instances, with work_units decreasing by 1 each time.

## FP05-012

The 'cut_openings' action successfully generates 'walls_with_openings' when 'assembled_plan' and 'wall_axes' are present, reducing remaining_calls and work_units by 1 per execution. Four submissions accepted 'walls_with_openings' as deliverable, but one failed due to missing 'door_positions' (hypothetical dependency). The action’s success depends on pre-existing 'assembled_plan' and 'wall_axes', with 'walls_with_openings' being a required intermediate for 'publish'. A contradiction exists in the third in_bucket prediction, where 'publication_rejected' was expected but 'processing_completed' occurred, suggesting 'door_positions' is a necessary prerequisite for 'publish' acceptance. Remaining uncertainty: whether 'door_positions' is a required input or merely a coincidental factor in submission outcomes.

## FP05-013

The action 'calibrate_west_sheet' with work_order_id 'floor-plan-FP05-training-R01' added 'west_metric' to available_outputs, consuming 1 work unit and reducing remaining_calls by 1. This processing is valid when starting_stock includes 'east_metric' and 'source_sheets', as confirmed in cases R01, R07, and R17. The immediate effect is processing_completed with no failures, but submission outcomes vary (accepted/rejected) based on required outputs. The hypothesis is that the presence of 'east_metric' and 'source_sheets' in pre-call inventory ensures the action's success, though publication acceptance depends on downstream processing.
