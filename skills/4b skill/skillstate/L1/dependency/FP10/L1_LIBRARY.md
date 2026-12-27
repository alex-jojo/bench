# L1 Skill Library

## FP10-001

The action 'build_wall_footprints' with work_order_id 'floor-plan-FP10-training-R08' failed as a 'candidate_void' due to missing prerequisites. Pre-call inventory included 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', and 'wall_network'. The operation voided, reducing remaining_calls by 1 (from 9 to 8) and work_units by 1 (from 7 to 6). The required output 'walls_with_openings' was not produced, and no outputs were added/removed. The failure likely stems from unmet dependencies, as the operation's status was voided despite available starting_stock. Hypothesis: Missing inputs or repeated operations invalidated the processing, though the exact cause remains unresolved.

## FP10-002

The action 'stitch_sheets' was executed with work_order_id 'floor-plan-FP10-training-R08', producing 'assembled_plan' and reducing remaining_calls (14→13) and work_units (12→11). Pre-call inventory included 'source_sheets'; post-action inventory adds 'assembled_plan' to available_outputs. The operation succeeded (processing_completed), with no output removals. Prerequisite 'source_sheets' was confirmed, and 'assembled_plan' is now a confirmed output. Hypothesis: If 'assembled_plan' is present and 'source_sheets' remain, 'publish' will accept the deliverable, as both required outputs are met.

## FP10-003

The action 'resolve_door_positions' was executed across 9 cases, adding 'door_positions' to available_outputs in all instances. Each call consumed 1 work_unit and reduced remaining_calls by 1. While 5 cases (R01, R10, R18, R19, R17) achieved publication_accepted, 4 (R02, R04, R09, R16) faced publication_rejected. The output 'door_positions' was consistently confirmed in available_outputs post-processing, with no removals. Resource tracking shows work_units decreased from 12 to 7 across cases, and remaining_calls dropped from 14 to 8. The skill involves resolving door positions in model coordinates, with success dependent on prior outputs like 'assembled_plan' and 'wall_axes' being present in the inventory.

## FP10-004

The 'build_floor_slabs' action was executed across 12 cases (R02-R20), each adding 'floor_slabs' to available_outputs (delta +1 per call) while reducing remaining_calls by 1 and work_units by 1. Immediate effects confirmed 'floor_slabs' as a confirmed output in 12 instances, with 6 cases (R03, R10, R11, R14, R19, R20) achieving publication_accepted for 'floor_slabs' (required_output) via 'publish', while 6 cases (R02, R07, R09, R16, R17, R19) failed publication_rejected due to missing dependencies or invalid submissions. The action's success relied on pre-call inventory containing 'assembled_plan', 'metric_mosaic', and 'source_sheets', with 'floor_slabs' directly enabling 6 successful submissions.

## FP10-005

Calibrate the assembled drawing (calibrate_mosaic) using work_order_id 'floor-plan-FP10-training-R01' to produce 'metric_mosaic'. The action added 'metric_mosaic' to available_outputs, consumed 1 work_unit and 1 remaining_call. The operation succeeded (processing_completed) with no output removals. The work_order ended successfully (publication_accepted) after publishing 'door_positions' in case R01, confirming 'metric_mosaic' as a valid intermediate output for the deliverable. Pre-call inventory included 'assembled_plan' and 'source_sheets', with 'metric_mosaic' now confirmed in the available_outputs set.

## FP10-006

The action 'trace_rooms' was executed 13 times, each time adding 'room_boundaries' to the available_outputs and consuming 1 work unit. The operation status was consistently 'processing_completed' with no failures. However, submissions for 'complete_model' (R04, R09, R14, R17) were rejected (publication_rejected) due to missing prerequisites, while submissions for 'floor_slabs' (R03, R11) and 'walls_with_openings' (R12) were accepted (publication_accepted). The key output 'room_boundaries' is now confirmed in the inventory, but its indirect dependencies (e.g., 'wall_axes', 'split_axes') remain unverified as prerequisites for later steps.

## FP10-007

The action 'split_intersections' was executed across 9 cases, each time adding 'split_axes' to available_outputs while consuming 1 call and 1 work unit. All 9 calls resulted in 'processing_completed' with no failures, confirming the tool's consistent success in splitting axes. The pre-call inventory included 'assembled_plan', 'metric_mosaic', and 'source_sheets' across all cases, with 'wall_axes' present in 9/9 instances. The immediate effect was the addition of 'split_axes' to the output set, reducing remaining_calls by 1 (from 14 to 11) and work_units by 1 (from 12 to 11) in each case. A testable hypothesis: if 'split_axes' is absent from available_outputs, the 'split_intersections' action would fail due to missing input, but with 'wall_axes' present, the tool reliably produces 'split_axes' as a new output.

## FP10-008

Extract wall axes to generate wall_axes output, adding it to available_outputs and decrementing remaining_calls and work_units by 1 each time. The action was performed across 5 cases (R01, R06, R08, R09, R16) with consistent success (processing_completed), producing wall_axes in all instances. Pre-call inventory included assembled_plan, metric_mosaic, and source_sheets. Immediate effect: wall_axes added, remaining_calls: 12→13→11→13→12, work_units: 12→11→10→11→12. Submissions varied (publication_accepted/rejected), but processing succeeded without voiding candidates. Hypothesis: presence of starting_stock and valid work_order_id ensures processing_completed for extract_wall_axes.

## FP10-009

The action 'build_wall_footprints' was successfully executed across multiple work orders (R02, R04, R05, R10, R12, R14, R16, R17, R18, R19, R20), adding 'wall_footprints' to available_outputs in each case. This operation consumed 1 work unit and 1 remaining call per invocation, with 11 successful completions (processing_completed) and 2 failed submissions (publication_rejected). The key prerequisite was the presence of 'assembled_plan' and 'metric_mosaic' from starting_stock, which were confirmed in all cases. The immediate effect was the addition of 'wall_footprints' to the inventory, enabling downstream processing like 'cut_openings' and 'resolve_door_positions'. The success rate (11/13 cases) indicates reliable execution, though some submissions failed due to missing dependencies like 'walls_with_openings' (case R02) or 'floor_slabs' (case R15). The critical path relies on 'wall_footprints' for 'walls_with_openings' and 'complete_model' deliverables.

## FP10-010

The action 'weld_endpoints' was executed 12 times across 12 cases, adding 'wall_network' to the available_outputs in each instance. This operation consumed 1 work_unit and reduced remaining_calls by 1 per call. The immediate effect was the addition of 'wall_network' (confirmed in all 12 cases) and a consistent decrement of work_units (from 12 to 7) and remaining_calls (from 14 to 8). However, only 3 of the 12 publish attempts were accepted (R01, R03, R11) for deliverables requiring 'door_positions', 'floor_slabs', or 'complete_model', while 9 were rejected due to missing prerequisites or incomplete processing. The skill involves using 'weld_endpoints' to create the wall network as a prerequisite for successful publication of room-specific deliverables.

## FP10-011

The action 'extrude_walls' successfully generated 'wall_solids' in multiple cases (R05, R10, R12, R14, R18, R19, R20), adding it to available_outputs while consuming 1 work unit and 1 remaining call. However, submissions for 'walls_with_openings' (R02, R04, R13, R15, R17) failed due to missing prerequisites like 'doors_with_openings' or resource depletion, while others (R14, R18, R19, R20) succeeded after proper input alignment. The critical prerequisite is 'assembled_plan' from starting_stock, with 'wall_axes' and 'split_axes' as indirect dependencies. Success depends on prior 'door_positions' and 'room_boundaries' availability, and resource counts must remain above 1 for work_units and remaining_calls.

## FP10-012

cut_openings with work_order_id 'floor-plan-FP10-training-R04' added 'walls_with_openings' to available_outputs, reducing remaining_calls by 1 (from 9→8) and work_units by 1 (from 7→6). This processing completed successfully, aligning with 8/8 cases where 'walls_with_openings' was added post-action. The hypothesis is that the presence of 'walls_with_openings' in available_outputs (confirmed in 8/8 cases) enables subsequent submission steps, though 2/8 cases failed publication (R04) due to incomplete deliverables, suggesting 'walls_with_openings' alone is insufficient for final acceptance.
