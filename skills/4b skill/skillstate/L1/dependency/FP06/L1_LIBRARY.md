# L1 Skill Library

## FP06-001

The action 'trace_rooms' with work_order_id 'floor-plan-FP06-training-R08' failed as a 'candidate_void', voiding the candidate due to missing prerequisites. Pre-call inventory included available_outputs: ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network'], with 7 work_units and 9 remaining_calls. The action consumed 1 work_unit, reducing remaining_calls to 8. The required output 'walls_with_openings' was not present in the confirmed inventory, leading to irreversible failure. No outputs were added or removed; the void status reflects unresolved dependencies on missing inputs, not depleted resources or repeated operations. The immediate effect is a voided candidate, with the work_order_ended set to true.

## FP06-002

The action 'stitch_sheets' was executed with work_order_id 'floor-plan-FP06-training-R08', producing 'assembled_plan' by merging drawing fragments. This added 'assembled_plan' to available_outputs, reduced remaining_calls by 1 (from 14→13), and consumed 1 work_unit (from 12→11). The operation succeeded (processing_completed), confirming 'assembled_plan' as a new artifact. Prerequisites included 'source_sheets' from starting_stock, and no missing inputs were detected. Next steps require verifying if 'assembled_plan' meets deliverable requirements for 'walls_with_openings'.

## FP06-003

The action 'resolve_door_positions' was executed 11 times across 11 cases, each adding 'door_positions' to available_outputs while consuming 1 work_unit and 1 remaining_call. Immediate effects included consistent addition of 'door_positions' (present in 11/11 cases) and partial submission acceptance (6/11 cases). Key outcomes: 6 submissions were accepted (R01, R05, R10, R11, R14, R16) when required outputs like 'walls_with_openings' or 'complete_model' were confirmed, while 5 failed (R03, R04, R09, R17) due to missing dependencies or conflicting states. Hypothesis: Submission acceptance depends on concurrent presence of 'door_positions' and required outputs (e.g., 'walls_with_openings' for R04/R05) in the confirmed inventory.

## FP06-004

The action 'build_floor_slabs' was executed across eight cases (R02, R04, R09, R10, R12, R14, R16, R20), adding 'floor_slabs' to the available_outputs in each instance. The operation status was 'processing_completed' in all cases, with work_units decreasing by 1 and remaining_calls reducing by 1 per execution. The required output 'floor_slabs' was confirmed in cases R02, R12, and R20, while other cases targeted 'complete_model' or 'walls_with_openings'. Immediate effects included the addition of 'floor_slabs' and a 1-unit reduction in work_units, with no removed outputs. The action’s success relied on pre-call inventory containing 'assembled_plan', 'metric_mosaic', and 'source_sheets' as starting_stock. A testable hypothesis: if 'floor_slabs' are absent from available_outputs, the 'build_floor_slabs' action was not executed or failed due to missing inputs.

## FP06-005

The action `calibrate_mosaic` was executed twice (for work orders `floor-plan-FP06-training-R01` and `floor-plan-FP06-training-R08`), adding `metric_mosaic` to available_outputs in both cases. Each call consumed 1 work unit and 1 remaining_call. The first call (R01) led to `publish` acceptance, confirming `door_positions` as the deliverable. The second call (R08) added `metric_mosaic` to the inventory, with no subsequent submission. Key pre-call inventory: `assembled_plan`, `source_sheets` (shared across both cases). The immediate effect was `processing_completed` for both, with no output removals. A testable hypothesis: `metric_mosaic` is a prerequisite for `publish` in R01, but its presence alone does not guarantee acceptance without `door_positions`.

## FP06-006

The trace_rooms tool was executed across multiple work orders (R02, R04, R09, R10, R12, R14, R16, R19, R20) to generate room_boundaries, consuming 1 work unit per call and adding "room_boundaries" to available_outputs in each case. Immediate effects included successful processing (operation_status: processing_completed) with no failures, though submissions for required_outputs like floor_slabs and complete_model varied in acceptance (publication_accepted vs. publication_rejected). The tool's consistent output of room_boundaries across 9 cases confirms its role in defining room boundaries, but missing prerequisites like wall_solids or door_positions in some cases may have limited downstream completions.

## FP06-007

The action 'split_intersections' was executed across nine cases (R01-R11), each adding 'split_axes' to available_outputs while reducing remaining_calls by 1 and work_units by 1. The operation status was 'processing_completed' in all instances, with 'split_axes' becoming a confirmed output in all nine cases. Immediate effects included the addition of 'split_axes' and a 1-unit decrement in work_units and remaining_calls. No outputs were removed, and no failures were recorded. The action's success was confirmed by the addition of 'split_axes' to the inventory in all cases, with no conflicting prerequisites identified.

## FP06-008

The action 'extract_wall_axes' with work_order_id 'floor-plan-FP06-training-R01' produces 'wall_axes', adding it to available_outputs. This consumes 1 call and 1 work unit, marking the operation as 'processing_completed'. The prerequisite is the specified work_order_id, and the output 'wall_axes' is confirmed in the inventory after execution. No failures or resource depletion occurred in this step.

## FP06-009

The action 'build_wall_footprints' was successfully executed across multiple cases, adding 'wall_footprints' to the available_outputs and decrementing remaining_calls and work_units by 1 each time. The immediate effect was the addition of 'wall_footprints' (present in 14 cases) with no removals, confirming the processing completed without failure. The prerequisite 'wall_footprints' is now confirmed in the inventory, enabling subsequent steps requiring this output. The hypothesis is that 'wall_footprints' being present in the inventory is a necessary condition for tasks like 'cut_openings' or 'extrude_walls', but further validation is needed for downstream processing.

## FP06-010

weld_endpoints produces wall_network, consuming 1 work unit and 1 remaining call, adding 'wall_network' to available_outputs across 12 cases with consistent pre-call inventory of 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'wall_axes'. The operation status is processing_completed in all cases, with no conflicts or missing prerequisites identified in the confirmed inventory. Hypothesis: Presence of 'wall_axes' and 'split_axes' in pre-call inventory enables successful welding of endpoints to generate 'wall_network' as a candidate output.

## FP06-011

The action 'extrude_walls' with work_order_id 'floor-plan-FP06-training-R03' added 'wall_solids' to available_outputs, reducing work_units by 1 (from 8 to 7) and remaining_calls by 1 (from 10 to 9). This operation succeeded in 10/12 cases, but submission of 'complete_model' failed in 3 cases due to missing 'door_positions' or 'floor_slabs'. The hypothesis is that 'wall_solids' and 'walls_with_openings' are prerequisites for 'complete_model', but 'door_positions' and 'floor_slabs' must also be confirmed before submission. The immediate effect was 'processing_completed' with 'wall_solids' added, but 'publication_rejected' occurred in cases lacking required outputs.

## FP06-012

The action 'cut_openings' with work_order_id 'floor-plan-FP06-training-R03' successfully added 'walls_with_openings' to the available_outputs, consuming 1 call and 1 work unit. This operation was repeated across 11 cases (R03, R05, R10, R11, R14, R15, R16, R17, R18, R19, R20), each time producing 'walls_with_openings' and reducing remaining_calls and work_units by 1. The immediate effect confirms processing_completed for all instances, with no failures or missing prerequisites identified in the pre-call inventory.
