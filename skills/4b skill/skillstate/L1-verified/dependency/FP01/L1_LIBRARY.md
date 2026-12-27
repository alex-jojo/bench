# L1 Skill Library

## FP01-001

The action 'stitch_sheets' was executed across 9 cases, adding 'assembled_plan' to available_outputs in each instance. Each call reduced remaining_calls by 1 and work_units by 1, with no failures. The consistent effect aligns with the tool's description of registering fragments in a common frame. Pre-call inventory included 'east_metric', 'source_sheets', and 'west_metric' in all cases, confirming the required inputs. The hypothesis is that 'stitch_sheets' successfully merges fragments into 'assembled_plan' when these three metrics are present, with no missing prerequisites.

## FP01-002

The resolve_door_positions action was executed across multiple work orders (R01, R03, R04, R05, R08, R09, R10, R14, R15, R16, R18), adding the output 'door_positions' to available_outputs in each case. Each call consumed 1 call and 1 work unit, with processing_completed status. However, submissions for 'complete_model' (R03, R04, R08) and 'floor_slabs' (R15) were rejected due to missing dependencies, while 'walls_with_openings' (R05, R14, R18) and 'door_positions' (R01, R16) were accepted. The action's success relied on pre-existing outputs like 'assembled_plan', 'east_metric', and 'source_sheets', but final acceptance hinged on additional processing steps like 'walls_with_openings' and 'complete_model'.

## FP01-003

The action 'calibrate_east_sheet' was executed with work_order_id 'floor-plan-FP01-training-R02' (case R02), adding 'east_metric' to available_outputs and reducing remaining_calls (14→13) and work_units (12→11). This processing completed successfully, confirming 'east_metric' as a new output. Other cases (R07, R11, R19) also used this action, but only R02's processing was confirmed as completed. The immediate effect includes 'east_metric' in available_outputs, with no removed outputs. Resource costs (1 call, 1 work unit) were applied, and no prerequisites were missing, as 'source_sheets' and 'west_metric' were present in pre-call inventory.

## FP01-004

The 'build_floor_slabs' action consistently produces 'floor_slabs' using starting_stock resources (east_metric, source_sheets, west_metric) and consumes 1 call/work_unit each. Four submissions (R02, R09, R10, R12) accepted 'floor_slabs' as valid output, while three (R04, R08, R20) had conflicting outcomes: R04/R08 failed (publication_rejected), R20 succeeded (publication_accepted). The action’s output is confirmed valid in all cases, but submission acceptance depends on unobserved factors (e.g., other required outputs like 'walls_with_openings' or 'complete_model'). The skill aligns with the tool’s description, but the inconsistent submission outcomes suggest unresolved dependencies. No voids or conflicts in the action’s execution, but uncertainty remains about why some submissions failed despite successful processing. The required_output 'floor_slabs' is present in all confirmed inventories, but final acceptance requires additional validation steps not captured here.

## FP01-005

The 'trace_rooms' action consistently adds 'room_boundaries' to available_outputs across all seven cases, despite variable predictions (some marked as 'candidate_void'). In three cases, the prediction mismatched the actual outcome ('processing_completed'), yet 'room_boundaries' was confirmed in all post-execution states. The action's output is reliably generated when executed, aligning with required outputs like 'floor_slabs' and 'complete_model' in multiple work orders. However, the prediction accuracy varies, suggesting uncertainty in assessing whether 'trace_rooms' is necessary, sufficient, or merely present in the examples. The action's success depends on available inputs (e.g., 'source_sheets', 'wall_axes'), but missing dependencies (e.g., in R04) do not prevent output generation. The 'room_boundaries' addition is confirmed, but the prediction mechanism remains uncertain due to inconsistent outcomes. The required_output 'room_boundaries' is always present post-execution, but the action's validity as a prerequisite for other tasks (e.g., 'build_floor_slabs') is unverified. The status 'processing_completed' is consistently reported, though 'candidate_void' predictions sometimes conflict with actual results. The inventory changes (added 'room_boundaries') are reliable, but the underlying conditions for the action's execution remain partially unresolved.

## FP01-006

The action 'split_intersections' was executed with work_order_id 'floor-plan-FP01-training-R01', adding 'split_axes' to available_outputs. This operation consumed 1 work unit and 1 remaining call, confirming the creation of 'split_axes' across 12 cases. The immediate effect included the addition of 'split_axes' to the inventory, reducing work_units from 9 to 8 and remaining_calls from 11 to 10 in each case. All 12 instances of 'split_intersections' resulted in 'processing_completed' with no failures, indicating successful splitting of axes at crossings. The output 'split_axes' is now confirmed in the inventory for all cases, enabling subsequent processing steps like 'weld_endpoints' and 'extrude_walls' that depend on intersecting wall networks.

## FP01-007

extract_wall_axes”, 

## FP01-008

The action 'build_wall_footprints' requires 'wall_axes' as a critical prerequisite, but its success depends on the presence of other outputs like 'assembled_plan' and 'split_axes'. In seven cases, it added 'wall_footprints' and triggered 'processing_completed', but submissions varied: three succeeded for 'walls_with_openings', while others failed for 'complete_model' or 'floor_slabs' due to missing dependencies (e.g., 'room_boundaries' or 'source_sheets'). The key uncertainty lies in whether 'wall_axes' is strictly necessary or if other outputs (like 'wall_network') could suffice. Some cases rejected 'complete_model' despite 'wall_axes', suggesting conflicting requirements. The action’s success hinges on aligning pre-existing outputs with the deliverable’s criteria, but unresolved dependencies (e.g., 'source_sheets') leave outcomes uncertain. Only 'wall_axes' is consistently required, while other elements are present or absent depending on workflow context.

## FP01-009

The action 'weld_endpoints' consistently produces 'wall_network' when 'wall_axes' and 'split_axes' are present in available_outputs, consuming 1 work_unit and 1 remaining_call per execution. Ten out of 12 executions confirmed 'processing_completed' with no output removal, while one case showed 'candidate_void' (uncertain cause) and another had a null prediction (possibly due to missing input validation). The action's success depends on pre-existing 'wall_axes' and 'split_axes', which are always available in the inventory. The 'wall_network' is duplicated across cases, indicating it is a cumulative output. No counterexamples exist, but one execution failed to predict 'processing_completed' (unknown reason). Required inputs are sufficiently present, and outputs are properly tracked. The action's reliability is confirmed except for the one ambiguous case.

## FP01-010

The action 'extrude_walls' consistently produces 'wall_solids' (added to available_outputs) but is not sufficient for submission acceptance. Submissions for 'complete_model' and 'walls_with_openings' varied: three were accepted (R05, R09, R10, R14, R18) while two were rejected (R03, R15). The key prerequisite is 'wall_solids' being present for subsequent steps like 'cut_openings' and 'resolve_door_positions', but other outputs (e.g., 'room_boundaries', 'floor_slabs') are also required for acceptance. Some cases lacked required outputs despite 'wall_solids' being present, indicating 'wall_solids' is necessary but not sufficient. The 'extrude_walls' action is single-use and must be executed when 'wall_solids' is needed, but submission success depends on additional outputs being available in the inventory. No counterexamples were observed, leaving unobserved cases open.

## FP01-011

cut_openings successfully added 'walls_with_openings' to available_outputs, reducing remaining_calls by 1 and work_units by 1. The action's immediate effect was confirmed in 6 cases, with 4 submissions accepted (R05, R09, R10, R14, R18) and 1 rejected (R03), indicating that 'walls_with_openings' is a required output for 'walls_with_openings' targets but not sufficient for 'complete_model' targets. The contradiction in R03 suggests 'walls_with_openings' alone is insufficient for 'complete_model' targets, leaving uncertainty about direct dependencies when these outputs are missing. No counterexamples were observed, so unobserved cases remain unresolved.

## FP01-012

The action 'calibrate_west_sheet' added 'west_metric' to available_outputs, reducing remaining_calls and work_units by 1 each. This operation succeeded in all four cases (R01, R06, R11, R17), but only R01's publication was accepted (task_success: true), while others (R06, R11, R17) failed publication (task_success: false). The 'west_metric' output is a shared prerequisite for deliverables like 'door_positions' and 'floor_slabs', but its presence alone does not guarantee acceptance of the required_output. The immediate effect confirms 'west_metric' is now available, but publication outcomes depend on unobserved acceptance criteria.
