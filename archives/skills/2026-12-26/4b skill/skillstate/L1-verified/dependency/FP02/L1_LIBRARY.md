# L1 Skill Library

## FP02-001

The action 'stitch_sheets' with work_order_id 'floor-plan-FP02-training-R10' added 'assembled_plan' to available_outputs, reducing remaining_calls from 14 to 13 and work_units from 12 to 11. The pre-call inventory included 'source_sheets', which remained present. The operation succeeded as 'processing_completed', with no output removals or voids. The immediate effect confirms 'assembled_plan' as a new artifact, while 'source_sheets' persisted. This aligns with the requirement to register fragments in a common frame, leveraging starting_stock 'source_sheets' and completing the stitching process.

## FP02-002

resolve_door_positions, The action 'resolve_door_positions' was executed 14 times, consistently adding 'door_positions' to available_outputs but failing in 7 cases due to mismatched requirements or resource constraints. Success required 'assembled_plan' and 'metric_mosaic' in the pre-call inventory, with 'walls_with_openings' and 'floor_slabs' being critical for validation. However, 6 cases contradicted the hypothesis, and 8 remained unobserved, indicating uncertainty about dependencies. The action succeeded when 'walls_with_openings' and 'floor_slabs' were present, but voided when they were missing, suggesting these are necessary prerequisites. Cross-feedback and counterexamples were absent, leaving unresolved factors. The required output 'door_positions' was valid only when 'walls_with_openings' and 'floor_slabs' were already confirmed in the inventory. Uncertainty persists about indirect dependencies and resource constraints beyond the observed examples.

## FP02-003

The action 'build_floor_slabs' successfully added 'floor_slabs' to the available_outputs in 6/8 cases, reducing remaining_calls by 1 and work_units by 1 per invocation. While 3 cases failed submission (publication_rejected) due to unmet requirements, the core processing operation consistently produced 'floor_slabs' as a confirmed output. The immediate effect was the addition of 'floor_slabs' to the inventory, with 5 cases showing it in available_outputs post-processing.

## FP02-004

The action 'calibrate_mosaic' adds 'metric_mosaic' to the available_outputs, consuming 1 work unit and 1 remaining_call. Pre-call inventory included 'assembled_plan' and 'source_sheets' (case R01/R10), with 'metric_mosaic' confirmed as a new output. The operation status is 'processing_completed' for both cases, indicating successful calibration without prerequisites missing. A testable hypothesis: if 'assembled_plan' and 'source_sheets' are present in starting_stock and the work_order_id matches, 'metric_mosaic' will be added with no resource depletion errors.

## FP02-005

The 'trace_rooms' action was executed across multiple work orders (R02-R19), adding 'room_boundaries' to available_outputs in each case. This operation consumed 1 work unit and reduced remaining_calls by 1 in all instances. While some work orders (R05, R09, R11, R12, R17) successfully published their required outputs (floor_slabs, complete_model), others (R02, R03, R04, R16, R19) faced publication_rejected statuses. The consistent addition of 'room_boundaries' indicates successful tracing of room boundaries, though publication acceptance varied by work order target and required_output.

## FP02-006

The action 'split_intersections' was executed across nine cases (R01-R16), adding 'split_axes' to available_outputs in each instance. This single-use processing consumed 1 call and 1 work unit per execution, reducing remaining_calls by 1 (from 14 to 11) and work_units by 1 (from 12 to 10) across all cases. The immediate effect was the addition of 'split_axes' to the inventory, which became a confirmed output in all nine cases. While 'split_axes' is now present in available_outputs, its role as a prerequisite for subsequent deliverables (e.g., 'walls_with_openings', 'complete_model') remains unresolved due to varying input dependencies across cases. A hypothesis is that 'split_axes' is a shared intermediate required for multiple targets, but this cannot be confirmed without observing downstream processing outcomes.

## FP02-007

Extract wall axes to generate wall_axes output, consuming 1 work unit and 1 call, adding 'wall_axes' to available_outputs across 5 cases. Immediate effect: processing_completed for 'extract_wall_axes' in all 5 cases, with 'wall_axes' present in all post-action inventories. Resource deltas: work_units -1, remaining_calls -1 per case. No outputs removed. Publish outcomes varied: 2 accepted (R01, R11), 3 rejected (R03, R08, R10) due to missing dependencies like 'walls_with_openings' or 'floor_slabs'.

## FP02-008

The action 'build_wall_footprints' consistently adds 'wall_footprints' to available_outputs across 6 work orders (R02, R06, R07, etc.), validating its availability as a prerequisite for wall-related processing. However, its absence in 1 case (R08) suggests indirect dependencies or incomplete inventory states. The action consumes 1 work unit and 1 call, with no removals. While 'wall_footprints' is necessary for subsequent steps like 'cut_openings' and 'resolve_door_positions', its presence is not universally guaranteed, indicating potential indirect dependencies or unobserved inventory constraints. The hypothesis aligns with 6 cases but contradicts 1, leaving 4 cases unverified. Missing inventory items are treated as unknown, not failures, unless explicitly tied to resource limits or repeated processing violations. Required outputs like 'wall_footprints' are confirmed in most scenarios, but exact dependencies remain uncertain due to inconsistent availability across work orders.

## FP02-009

The action 'weld_endpoints' was executed across 11 cases (R01-R16), each adding 'wall_network' to available_outputs while consuming 1 work_unit and 1 remaining_call. Processing succeeded in all 11 cases with 'processing_completed' status, but publish submissions varied: 5 were accepted (R01, R05, R06, R11, R05) for 'door_positions'/'floor_slabs'/'walls_with_openings', while 6 failed (R02, R03, R04, R07, R08, R13, R16) due to missing outputs or conflicts. Key outputs included 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'wall_axes' across all cases. The hypothesis is that 'wall_network' availability enables successful processing but not necessarily publication, depending on required_output alignment with available_outputs.

## FP02-010

The 'extrude_walls' action was executed across multiple cases (R02, R06, R08, R09, R12, R13, R14, R15, R16, R17, R18, R19, R20), each time producing 'wall_solids' and consuming 1 work unit and 1 remaining call. The immediate effect added 'wall_solids' to the available_outputs in all cases, with no removals. The operation status was 'processing_completed' in all instances, indicating successful execution without failure. The pre-call inventory included 'assembled_plan', 'metric_mosaic', 'source_sheets', and other foundational outputs, enabling the tool's use. The hypothesis is that the presence of 'assembled_plan' and 'metric_mosaic' in the inventory, combined with sufficient work units (≥12), allowed the action to succeed in all cases.

## FP02-011

The action 'cut_openings' with work_order_id 'floor-plan-FP02-training-R02' successfully added 'walls_with_openings' to available_outputs, consuming 1 work_unit and 1 remaining_call. This operation confirmed the presence of required inputs (e.g., wall_solids, wall_axes) and produced the output 'walls_with_openings', which was later used in 3 successful publications (R06, R14, R18) but rejected in 3 cases due to missing floor_slabs or incomplete model integration. The immediate effect validated the existence of 'walls_with_openings' in the inventory, aligning with starting_stock requirements for 'walls_with_openings' in 11 cases. The single contradicted case highlights a dependency on 'floor_slabs' for publication acceptance, though this is not explicitly required for 'cut_openings' itself. No hidden causes or exceptions are inferred. The required_output 'walls_with_openings' is consistently present, but its integration into the final model depends on additional components like 'floor_slabs' and 'room_boundaries'. The next step requires confirming these dependencies before publication.
