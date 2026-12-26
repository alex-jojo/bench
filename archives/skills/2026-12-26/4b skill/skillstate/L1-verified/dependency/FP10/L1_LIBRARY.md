# L1 Skill Library

## FP10-001

The action 'build_wall_footprints' with work_order_id 'floor-plan-FP10-training-R08' failed as a 'candidate_void' due to missing input 'walls_with_openings'. Pre-call inventory included 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', and 'wall_network', but 'walls_with_openings' was absent. This voided the operation, reducing work_units by 1 (to 6) and remaining_calls by 1 (to 8). The required output 'walls_with_openings' is missing, preventing the processing of wall footprints. Hypothesis: If 'walls_with_openings' is present in the inventory, the operation would succeed, otherwise it remains void.

## FP10-002

The action 'stitch_sheets' was executed with work_order_id 'floor-plan-FP10-training-R08', producing 'assembled_plan' and reducing remaining_calls (14→13) and work_units (12→11). The pre-call inventory included 'source_sheets' from starting_stock, and the post-action inventory added 'assembled_plan' to available_outputs. This operation successfully merged the east and west fragments into a unified plan, confirming no missing prerequisites or repeated processing. The immediate effect aligns with the target 'Deliver the walls with all scheduled openings cut.' A testable hypothesis: if 'assembled_plan' is present in available_outputs, the subsequent 'publish' tool will accept the deliverable.

## FP10-003

The resolve_door_positions action was executed nine times across different work orders (R01-R19), each time adding the output 'door_positions' to available_outputs and consuming one work unit and one remaining call. The action succeeded in producing 'door_positions' in all cases, but submission of the deliverable 'complete_model' was accepted in four cases (R01, R10, R18, R19) and rejected in five (R02, R04, R09, R16, R17). The immediate effect of the action was consistent: 'door_positions' was added to the inventory, and work units/remaining calls were decremented. The prerequisite for successful submission appears to depend on the presence of 'door_positions' and other outputs like 'walls_with_openings' or 'complete_model', but the final acceptance is determined by the submission tool's validation of the deliverable's completeness.

## FP10-004

The 'build_floor_slabs' action was executed across 12 cases, adding 'floor_slabs' to available_outputs in all instances, reducing remaining_calls and work_units by 1 each time. While 6 publish attempts for 'complete_model' succeeded (R03, R10, R11, R14, R19, R20), 6 others failed (R02, R07, R16, R17, R13, R17), indicating inconsistent acceptance of deliverables. The action's immediate effect was consistent output addition but variable final submission outcomes, requiring further validation of prerequisites for successful publication.

## FP10-005

The action `calibrate_mosaic` was executed twice (in cases R01 and R08) with the same argument binding `work_order_id` for respective work orders. It added the output `metric_mosaic` to the available_outputs list, reducing remaining_calls by 1 and work_units by 1 in both instances. In case R01, the publish action succeeded, confirming the deliverable `door_positions` was accepted, while case R08’s publish status remains unresolved. The pre-call inventory included `assembled_plan` and `source_sheets`, with `metric_mosaic` becoming a new candidate after calibration. The operation status was `processing_completed` in both cases, and no outputs were removed. A testable hypothesis: if `metric_mosaic` is present in the inventory, the `publish` tool will accept the `door_positions` deliverable in R01, but further evidence is needed for R08.

## FP10-006

The action 'trace_rooms' consistently adds 'room_boundaries' to the inventory across 13 cases, consuming 1 work unit and 1 call per execution. While 8 cases resulted in successful processing ('processing_completed'), 1 case was voided ('candidate_void') and 4 remained unconfirmed. 'Room_boundaries' is a necessary prerequisite for 'build_floor_slabs' and 'cut_openings', but submission rejections (8 instances) were attributed to missing dependencies or validation failures, not missing inventory items. The action's output ('room_boundaries') was reliably added in all executed cases, though one contradiction and four unknowns suggest unresolved edge cases. No counterexamples were observed, leaving unobserved cases open to uncertainty.

## FP10-007

The action 'split_intersections' was executed across 9 cases, adding 'split_axes' to available_outputs in each, reducing remaining_calls by 1 and work_units by 1 per call. While 3 publish attempts (R01, R03, R06) succeeded for 'door_positions', 'floor_slabs', and 'floor_slabs' respectively, 6 others failed (R02, R07, R09, R16, R17) due to missing dependencies like 'walls_with_openings' or 'complete_model'. The immediate effect confirmed 'split_axes' as a shared output, but publication outcomes varied based on required outputs. A hypothesis: 'split_axes' enables wall network processing, but missing 'walls_with_openings' or 'complete_model' dependencies cause publication rejections.

## FP10-008

The action 'extract_wall_axes' was executed across five cases (R01, R06, R08, R09, R16) with work_order_id 'floor-plan-FP10-training-RXX', adding 'wall_axes' to available_outputs in each. Each call consumed 1 remaining_call and 1 work_unit, reducing totals by 1. The output 'wall_axes' was confirmed in all post-action states, with no failures. Immediate effects included 'wall_axes' addition and resource decrement, but submission outcomes (e.g., publication_rejected for R06/R09) reflect later acceptance decisions, not the processing step itself.

## FP10-009

build_wall_footprints","counts":{"consistent":6,"contradicted":1,"unknown":6},"in_bucket":[{"state":{"opening":{"initial":{"title":"Wall model","target":"Deliver the walls with all scheduled openings cut.","required_output":"walls_with_openings","starting_stock":"The supplied drawing contains assembled_plan, metric_mosaic, source_sheets.","resources":{"release_candidates":1,"base_worksheets":1,"work_units":12},"remaining_calls":14,"submission_tool":"publish","work_order_id":"<current>"}},

## FP10-010

The action 'weld_endpoints' with work_order_id 'floor-plan-FP10-training-R01' added 'wall_network' to available_outputs, decrementing remaining_calls by 1 (from 11 to 10) and work_units by 1 (from 9 to 8). This operation succeeded in all 12 cases where 'assembled_plan', 'metric_mosaic', and 'source_sheets' were present in the pre-call inventory, confirming that the wall network formation depends on these foundational outputs. The hypothesis is that 'wall_network' will consistently be added when 'assembled_plan' and 'metric_mosaic' are confirmed in the inventory, with no resource depletion issues in cases where starting_stock includes 'source_sheets' and 'split_axes'.

## FP10-011

The action 'extrude_walls' was executed across 12 work orders (R02, R04, R05, R10, R12, R13, R14, R15, R17, R18, R19, R20), each time producing 'wall_solids' as a new output. This action added 'wall_solids' to the available_outputs list in all cases, reduced remaining_calls by 1, and consumed 1 work_unit. The immediate effect was the addition of 'wall_solids' (present in 12/12 cases) and a consistent decrement in work_units (from 6→5, 8→7, 10→9, etc.). The success of this operation depended on the pre-call presence of 'assembled_plan', 'metric_mosaic', and 'wall_axes' in all 12 cases. A testable hypothesis is that the presence of these three outputs in the pre-call inventory is a necessary prerequisite for 'extrude_walls' to generate 'wall_solids' without failure.

## FP10-012

The action 'cut_openings' with work_order_id 'floor-plan-FP10-training-R04' added 'walls_with_openings' to available_outputs, reducing remaining_calls by 1 (from 9 to 8) and work_units by 1 (from 7 to 6). This processing succeeded, confirming 'walls_with_openings' as a new output. The operation status was 'processing_completed', with no removals or failures. The action aligns with the required_output 'walls_with_openings' for the 'Deliver the walls with all scheduled openings cut' target, leveraging starting_stock outputs like 'assembled_plan' and 'door_positions'. The only contradiction is the last in_bucket entry, where 'publication_accepted' was predicted instead of 'processing_completed', suggesting a possible misclassification. All other instances confirm the action's success, with 'walls_with_openings' consistently added and resources correctly adjusted. Required inputs like 'door_positions' and 'assembled_plan' were present in the inventory, ensuring the action's validity. Uncertainty remains about the last entry's status, but the majority of evidence supports the action's correct execution.
