# L1 Skill Library

## FP12-001

Identify prerequisite failure in wall model processing: The 'build_wall_footprints' action failed with 'candidate_void' due to missing 'wall_axes' (required for resolving door positions). Pre-call inventory included 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', and 'wall_network' (6 outputs). The failure was confirmed by the 'candidate_voided' flag, with 1 remaining call and 1 work unit consumed. The required output 'walls_with_openings' could not be generated without 'wall_axes', which was absent in the pre-call inventory. This aligns with the case 'R06' where 'wall_axes' is a critical input for 'resolve_door_positions' (step/6).

## FP12-002

The action 'resolve_door_positions' failed with 'candidate_void' due to missing input 'walls_with_openings' in the pre-call inventory. The required output 'walls_with_openings' was not present in the available_outputs before the call, which included ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network']. The failure status was recorded with work_units reduced by 1 (from 9 to 8) and remaining_calls decreased by 1 (from 11 to 10). The hypothesis is that the absence of 'walls_with_openings' in the pre-call inventory directly caused the candidate_void, as the action depends on this output to proceed.

## FP12-003

stitch_sheets (floor-plan-FP12-training-R06) added assembled_plan to available_outputs, reducing remaining_calls to 13 and work_units to 11. The action succeeded with no failures, as confirmed by the processing_completed status. The inventory now includes assembled_plan and source_sheets, with no removed outputs. The next step requires verifying if walls_with_openings meets submission criteria using the publish tool.

## FP12-004

The action 'resolve_door_positions' was executed 13 times across 13 cases, each binding to a unique work_order_id. It added 'door_positions' to available_outputs, consuming 1 work unit and 1 remaining_call per invocation. The operation status was 'processing_completed' in all cases, with 'door_positions' consistently present in available_outputs. Resource costs were 1 work unit per call, and remaining_calls decreased by 1 each time. While some submissions (e.g., R01, R05, R10, R13, R18, R19, R20) were accepted, others (e.g., R02, R04, R09, R16, R17) were rejected, indicating variability in final acceptance despite consistent processing success.

## FP12-005

The action 'build_floor_slabs' successfully added 'floor_slabs' to the available_outputs in 6 out of 8 cases (R03, R10, R12, R15, R09, R14), but submission was rejected in 4 cases (R02, R09, R14, R17) due to unmet dependencies like missing 'walls_with_openings' or incomplete 'complete_model' requirements. The pre-call inventory consistently included 'assembled_plan', 'metric_mosaic', and 'source_sheets', while 'floor_slabs' was added in all cases. The immediate effect was 'processing_completed' for the build_floor_slabs action, but publication status varied, indicating that while 'floor_slabs' was a confirmed output, other deliverables (e.g., 'walls_with_openings') were required for acceptance. A hypothesis is that the absence of 'walls_with_openings' in R02 and R14 caused submission rejections, despite 'floor_slabs' being present.

## FP12-006

Calibrate the assembled drawing to produce metric_mosaic, reducing remaining calls and work units by 1 each. The action 'calibrate_mosaic' with work_order_id 'floor-plan-FP12-training-R01' added 'metric_mosaic' to available_outputs, confirming its presence in the inventory. This operation succeeded without failure, maintaining the pre-call state of 'assembled_plan' and 'source_sheets' while consuming one work unit and one call. The immediate effect validates 'metric_mosaic' as a confirmed output, with no removals or voids recorded. A testable hypothesis: the calibration succeeded because the required starting_stock ('assembled_plan', 'source_sheets') and resources (work_units=12, calls=14) were available, aligning with the observed processing_completed status.

## FP12-007

The 'trace_rooms' action reliably adds 'room_boundaries' to available_outputs but fails to guarantee 'publication_rejected' or 'processing_completed' outcomes. Success in publishing 'door_positions' or 'floor_slabs' depends on concurrent completion of 'walls_with_openings' and resource availability (work_units/remaining_calls). A hypothesis: 'complete_model' submission requires 'room_boundaries' and 'walls_with_openings' to be finalized before submission, with work_units and remaining_calls acting as limiting factors. However, 7/11 cases contradict this, suggesting other dependencies (e.g., 'split_axes' or 'wall_network') may also influence outcomes. Uncertainty remains about direct dependencies when only one outcome group exists. No counterexamples were observed in cross_feedback, but 1 case remains unverified. Required outputs ('room_boundaries', 'walls_with_openings') are present in 10/11 cases, but resource constraints and missing prerequisites (e.g., 'door_positions') may void candidates. Publication acceptance hinges on both product completeness and resource availability.

## FP12-008

split_intersections was called across 9 cases, adding 'split_axes' to available_outputs in each, consuming 1 call and 1 work unit per invocation. The action succeeded in all instances, with 'split_axes' becoming a confirmed output. Prerequisites included 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'wall_axes' from starting_stock. Immediate effect: 9 additions of 'split_axes', 9 decrements of remaining_calls and work_units. No failures recorded for this action. Hypothesis: 'split_axes' enables subsequent wall processing steps, but its absence would prevent operations like 'cut_openings' or 'resolve_door_positions' from progressing.

## FP12-009

Extract wall axes across the plan, adding 'wall_axes' to available_outputs and decrementing remaining_calls and work_units by 1 per case. The action succeeded in all 5 cases (R01, R03, R06, R09, R11), producing 'wall_axes' in each. Pre-call inventory included 'assembled_plan', 'metric_mosaic', and 'source_sheets' across all cases. Immediate effect: 'wall_axes' added (confirmed in all 5 cases), remaining_calls reduced from 14→12 (case R01), 14→13 (R03), 14→11 (R06), 14→13 (R09), 14→13 (R11), and work_units reduced from 12→11 (R01), 12→11 (R03), 12→10 (R06), 12→11 (R09), 12→11 (R11). Publication of 'complete_model' failed (rejected) in case R09, but this action's success is confirmed by processing_completed status in all cases. Hypothesis: 'wall_axes' is a prerequisite for 'door_positions' (R01) and 'walls_with_openings' (R06/R11), but not for 'complete_model' (R09).

## FP12-010

The action 'build_wall_footprints' was executed 11 times across 11 distinct work orders (R02-R20), each time adding 'wall_footprints' to available_outputs. Each call consumed 1 remaining_call and 1 work_unit, reducing totals by 1 each time. The immediate effect was successful processing (processing_completed) with 'wall_footprints' added to the inventory. Subsequent publish attempts showed mixed outcomes (accepted/rejected) but the core action's effect was consistent: 'wall_footprints' became a confirmed output in all 11 cases. The action's product is 'wall_footprints', which is now present in all 11 work orders' available_outputs.

## FP12-011

The action 'weld_endpoints' was executed 12 times across 12 cases, adding 'wall_network' to available_outputs in each. Processing succeeded with 'processing_completed' status, reducing remaining_calls by 1 and work_units by 1 per call. However, submissions for 'complete_model' (R09, R17) and 'door_positions' (R02, R07, R14) were rejected (publication_rejected) due to missing outputs, while 'floor_slabs' (R03, R15) and 'complete_model' (R10) were accepted (publication_accepted). The critical prerequisite is 'wall_network' addition, but final submission depends on other required outputs like 'walls_with_openings' and 'door_positions' being present and correctly configured.

## FP12-012

The 'extrude_walls' action successfully generated 'wall_solids' in 10 cases (consistent with predictions), but failed in 2 cases (candidate_void) due to missing prerequisites. Key contradictions arose when 'complete_model' and 'walls_with_openings' required inputs like 'wall_footprints' and 'wall_network' that were absent in the starting stock. The action's success relied on pre-existing outputs like 'assembled_plan' and 'metric_mosaic', but final validation required additional steps. Two voided candidates failed because required outputs (e.g., 'wall_network') were missing, while others completed without failure. Uncertainties remain about dependencies beyond the observed examples. The correct action is 'extrude_walls' with 'wall_solids' added, but two cases were voided due to unresolved prerequisites. Final submission depends on resolving these gaps. The output is 'wall_solids' in 12 cases, with 2 voids due to missing inputs. The work order ends with 'publish' only when all deliverables are confirmed. The JSON reflects 10 consistent, 2 contradicted cases, with no unknowns.

## FP12-013

The action 'cut_openings' was executed with work_order_id 'floor-plan-FP12-training-R04', adding 'walls_with_openings' to the available_outputs. This processing consumed 1 work unit and 1 remaining_call, reducing work_units from 9 to 8 and remaining_calls from 11 to 10. The operation status was 'processing_completed', confirming the successful creation of walls_with_openings. Subsequent submissions for 'walls_with_openings' varied in acceptance, but the immediate effect was the addition of this output to the inventory, which is a required intermediate step for deliverables like 'complete_model' and 'walls_with_openings'.
