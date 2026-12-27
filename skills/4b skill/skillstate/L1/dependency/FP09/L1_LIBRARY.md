# L1 Skill Library

## FP09-001

The action 'build_wall_footprints' was called with work_order_id 'floor-plan-FP09-training-R10', but resulted in 'candidate_void' due to missing prerequisites. The pre-call inventory included 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric'. The operation consumed 1 work unit, reduced remaining_calls from 8 to 7, and marked the work_order as ended. The failure likely stems from unresolved dependencies (e.g., missing inputs or repeated operations) despite available outputs. A testable hypothesis: the absence of 'walls_with_openings' (required_output) or conflicting state diffs in 'available_outputs' precludes processing, as evidenced by the 'candidate_voided' flag and unchanged 'work_order_ended' status.

## FP09-002

Use stitch_sheets to combine east_metric, source_sheets, and west_metric into assembled_plan, reducing remaining_calls and work_units by 1 each, with processing_completed status across 9 cases. Immediate effect: added 'assembled_plan' to available_outputs, confirmed by 9 distinct case logs (R01-R19) showing consistent resource deltas. Failed submissions (R06, R07, R08, R17, R19) indicate publication_rejected for deliverables dependent on assembled_plan, but stitch_sheets itself succeeded in all 9 instances. Hypothesis: If east_metric, source_sheets, and west_metric are present in available_outputs, stitch_sheets will produce assembled_plan with 100% success rate (9/9) while consuming 1 work_unit and 1 remaining_call.

## FP09-003

The action 'resolve_door_positions' locates scheduled door openings in model coordinates, adding 'door_positions' to available_outputs. Each call consumes 1 work unit and 1 remaining_call, with 'door_positions' consistently added across 9 cases. Publication outcomes vary: 5 submissions accepted (R01, R12, R14, R16, R18) for door_positions or complete_model, while 4 failed (R03, R13, R08, R18) due to missing dependencies like 'walls_with_openings' or 'floor_slabs'. The action is a prerequisite for door-position deliverables but not sufficient for publication without concurrent processing of walls, floors, or other required outputs.

## FP09-004

The action 'calibrate_east_sheet' added 'east_metric' to available_outputs, reducing remaining_calls by 1 and work_units by 1. This processing completed successfully across four cases (R02, R07, R10, R19), with 'east_metric' now present in all post-action inventories. The immediate effect confirmed no missing prerequisites, as 'source_sheets' and 'west_metric' were already available in starting_stock. No outputs were removed, and the action's success was validated by the 'processing_completed' status in all four instances.

## FP09-005

The 'build_floor_slabs' action was executed across nine work orders, adding 'floor_slabs' to available_outputs in all cases. Resource costs were 1 work unit and 1 remaining call per invocation. Submissions for 'floor_slabs' succeeded in six cases (R02, R09, R11, R16, R18, R20) but failed in three (R04, R08, R15) due to missing dependencies or invalid states. The immediate effect included 'floor_slabs' in 8/9 cases, with work_units decreasing by 1 and remaining_calls dropping by 1 each time. A hypothesis: If 'floor_slabs' are in available_outputs and resources are sufficient, the 'build_floor_slabs' action will succeed, as evidenced by the 6/9 successful submissions where required outputs were confirmed.

## FP09-006

The 'trace_rooms' action successfully added 'room_boundaries' to the available_outputs across all 10 cases, reducing remaining_calls and work_units by 1 each time. Immediate effect: 'room_boundaries' was added to the inventory in every execution. Testable hypothesis: The presence of 'room_boundaries' and other required outputs (e.g., 'floor_slabs', 'walls_with_openings') predicts successful publication, as evidenced by 6/10 cases achieving 'publication_accepted' versus 4/10 with 'publication_rejected'.

## FP09-007

The action 'split_intersections' was called with work_order_id 'floor-plan-FP09-training-R01' (and others), adding 'split_axes' to available_outputs. This operation consumed 1 call and 1 work unit, reducing remaining_calls by 1 and work_units by 1. Prerequisites included existing outputs like 'assembled_plan', 'east_metric', 'source_sheets', and 'wall_axes' from starting_stock. The immediate effect was the addition of 'split_axes', which became a shared output for multiple work orders. Success metrics varied (e.g., publication_accepted for R01, R02, R12, R14; publication_rejected for R07, R08, R13, R15), but the split_intersections step itself consistently added 'split_axes' to the inventory. The action's success depended on pre-existing outputs and available resources, with no repeated operations or missing inputs in the recorded cases.

## FP09-008

The action 'extract_wall_axes' was executed 10 times across multiple work orders (R01-R19), each time adding 'wall_axes' to the available_outputs inventory. Each call consumed 1 remaining_call and 1 work_unit, reducing remaining_calls from 14 to 11 and work_units from 12 to 10. The operation status was 'processing_completed' in all cases, with 'wall_axes' consistently added to the output list. Immediate effects included 10 additions of 'wall_axes' and 10 decrements of remaining_calls/work_units. Subsequent submissions for 'door_positions' and 'floor_slabs' succeeded in some cases (R01, R02, R11, R12) but failed in others (R06, R07, R08, R17, R19) due to missing dependencies or incomplete processing. A hypothesis is that 'wall_axes' is a prerequisite for 'resolve_door_positions' and 'extrude_walls', but its absence in some cases indicates unresolved dependencies in the workflow.

## FP09-009

build_wall_footprints was executed across 8 cases, adding 'wall_footprints' to available_outputs in all instances. Each call consumed 1 remaining_call and 1 work_unit, with 5 cases (R05, R09, R14, R16, R18) achieving publication_accepted for their required_output, while 3 cases (R03, R04, R15) failed publication due to incomplete dependencies. The action's success correlated with the presence of 'wall_footprints' in pre-call inventories and consistent resource availability (work_units ≥ 10). A testable hypothesis: if 'wall_footprints' is in available_outputs and work_units ≥ 10, 'build_wall_footprints' will succeed with publication_accepted.

## FP09-010

The action 'weld_endpoints' was applied across 11 cases, adding 'wall_network' to available_outputs in each instance. Each call consumed 1 work unit and reduced remaining_calls by 1. The operation status was 'processing_completed' in all cases, with no failures. 'wall_network' became a confirmed output in all 11 cases, enabling subsequent steps like 'publish' for 'door_positions' and 'floor_slabs'. However, some 'publish' submissions (e.g., R08, R13) were rejected due to missing dependencies, indicating that 'wall_network' alone was insufficient for final acceptance. The immediate effect was consistent addition of 'wall_network' with no conflicting outputs, though final deliverables required additional processing.

## FP09-011

extrude_walls with work_order_id 'floor-plan-FP09-training-R03' added 'wall_solids', decreased remaining_calls and work_units by 1, processing status: processing_completed. Immediate effect: 'wall_solids' confirmed in available_outputs, remaining_calls: 10, work_units: 8. Submission outcomes: publish rejected in R03, accepted in R05/R09/R14/R16/R18 for required outputs.

## FP09-012

The action 'cut_openings' was executed six times across different work orders (R03, R05, R09, R14, R16, R18) with the argument 'work_order_id' set to specific floor-plan IDs. Each call added 'walls_with_openings' to the available_outputs, reducing remaining_calls by 1 and work_units by 1 per execution. Processing completed successfully in all cases, with no failures. The output 'walls_with_openings' was confirmed in all six instances, while other outputs like 'assembled_plan', 'door_positions', and 'east_metric' were already present. Publication status varied: one submission was rejected (R03), but five others were accepted. The immediate effect was the addition of 'walls_with_openings' and resource depletion, with no conflicting outputs or voided candidates. This suggests the action's success depends on pre-existing 'wall_solids' and 'split_axes' from starting_stock, but missing 'wall_axes' in some cases may have allowed processing without direct dependency.

## FP09-013

The action 'calibrate_west_sheet' with work_order_id 'floor-plan-FP09-training-R01' added 'west_metric' to available_outputs, consuming 1 call and 1 work_unit. This processing was successful across 4 parallel cases (R01, R06, R10, R17), each starting with 'east_metric' and 'source_sheets' from starting_stock. The immediate effect confirmed 'west_metric' as a new output in all 4 instances, with remaining_calls and work_units reduced by 1 in each. The calibration's success (processing_completed) enabled downstream steps like 'resolve_door_positions' and 'build_floor_slabs' but failed to meet submission criteria in 2 cases (R06, R17), where required outputs like 'floor_slabs' or 'walls_with_openings' were unconfirmed. The hypothesis is that 'west_metric' is a prerequisite for 'stitch_sheets' but not for 'resolve_door_positions', as evidenced by the divergent submission outcomes.
