# L1 Skill Library

## FP08-001

The action 'resolve_door_positions' with work_order_id 'floor-plan-FP08-training-R11' failed as 'candidate_void', voiding the door-position resolution candidate. Pre-call inventory included 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', and 'wall_solids' (8 outputs). The operation consumed 1 work_unit, reducing remaining calls to 10 and work_units to 8. The failure likely stems from missing inputs or repeated processing, as 'candidate_voided' was set to true. Immediate effect: 'work_order_ended' and 'candidate_voided' became true, with no new outputs added. Hypothesis: The void occurs when 'wall_axes' or 'split_axes' are incomplete, as these are prerequisites for resolving door positions in model coordinates.

## FP08-002

Trace rooms to identify enclosed spaces, but the action failed due to missing prerequisites.

Action: trace_rooms with work_order_id 'floor-plan-FP08-training-R06'. Immediate effect: candidate_voided = true, work_order_ended = true. Available outputs before action: ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network']. No new outputs added; existing outputs remain. Resource cost: work_units decreased by 1 (from 7 to 6), remaining_calls decreased by 1 (from 9 to 8). Failure reason: required output 'walls_with_openings' was missing from available_outputs before processing. Hypothesis: The absence of 'walls_with_openings' in pre-call inventory caused the candidate_void status, as this output is a direct prerequisite for trace_rooms to produce valid room boundaries.

## FP08-003

The action 'stitch_sheets' with work_order_id 'floor-plan-FP08-training-R06' produced 'assembled_plan', adding it to available_outputs while decrementing remaining_calls (14→13) and work_units (12→11). Pre-call inventory included 'source_sheets'; post-action inventory confirms 'assembled_plan' and 'source_sheets' are present. The operation status is 'processing_completed', with no removed outputs. A hypothesis: If 'assembled_plan' is validated by subsequent 'publish' submissions, the required_output 'walls_with_openings' will be achievable via 'cut_openings' and 'extrude_walls' dependencies.

## FP08-004

Resolve scheduled door positions in model coordinates using the resolve_door_positions tool, adding 'door_positions' to available_outputs and consuming 1 work unit and 1 remaining call. The action succeeded in 10 out of 12 cases, adding 'door_positions' to the inventory and reducing work_units and remaining_calls by 1 each time. The immediate effect was 'processing_completed' with 'door_positions' added, but submission acceptance varied by case. A testable hypothesis is: the presence of 'assembled_plan' and 'metric_mosaic' in the pre-call inventory, combined with the correct work_order_id, predicts successful resolution of door positions (success rate 83.3% in cases where 'door_positions' was added).

## FP08-005

Efficiently execute 'build_floor_slabs' to generate 'floor_slabs' using available resources, leveraging pre-existing outputs like 'assembled_plan' and 'metric_mosaic' while managing work units and calls. Success depends on correct prerequisites (e.g., 'split_axes', 'wall_axes') and aligning with submission requirements. A testable hypothesis: If 'floor_slabs' are added to available_outputs and 'complete_model' is validated, publication will succeed, as observed in R02, R12, R13, R16, and R20 cases where 'floor_slabs' were confirmed and 'complete_model' was accepted.

## FP08-006

The action 'calibrate_mosaic' was executed twice (cases R01 and R06) with work_order_id 'floor-plan-FP08-training-R01' and 'floor-plan-FP08-training-R06', respectively. Each call added 'metric_mosaic' to available_outputs, reduced remaining_calls by 1, and consumed 1 work_unit. The operation status was 'processing_completed' in both instances. Pre-call inventory included 'assembled_plan' and 'source_sheets' as starting_stock. The action's product 'metric_mosaic' depends on 'assembled_plan' and 'source_sheets' from starting_stock. No outputs were removed. A testable hypothesis: 'calibrate_mosaic' produces 'metric_mosaic' when starting_stock contains 'assembled_plan' and 'source_sheets', and work_units ≥ 12.

## FP08-007

The trace_rooms action successfully added 'room_boundaries' to the available_outputs in all 13 cases, consuming 1 work_unit and 1 remaining_call per invocation. The immediate effect was consistent processing_completion across all steps, with no failures or replacements. The key prerequisite was the presence of 'assembled_plan' and 'metric_mosaic' in the pre-call inventory, which enabled the room boundary extraction. A testable hypothesis: if 'assembled_plan' and 'metric_mosaic' are present in the available_outputs and work_units ≥1, the trace_rooms action will add 'room_boundaries' and reduce remaining_calls by 1, with no failure.

## FP08-008

The action 'split_intersections' was executed across 9 cases (R01-R18), adding 'split_axes' to available_outputs in each instance. This processing consumed 1 work unit and reduced remaining_calls by 1 per call. Immediate effects included 'split_axes' addition, with work_units decreasing from 12 to 11 in all cases. While 3 publish submissions were accepted (R01, R02, R05), 4 were rejected (R07, R08, R09, R17/R18), indicating inconsistent acceptance criteria. The core processing success added 'split_axes' to the inventory, but publication outcomes remained unresolved due to missing acceptance requirements.

## FP08-009

The 'extract_wall_axes' action is single-use, preventing re-execution. The third in_bucket incorrectly predicted 'candidate_void' when the action was valid, but the rule prohibits re-running completed operations. The fifth execution is invalid as 'wall_axes' already exists. The third entry's 'candidate_void' reflects a failed repeat, violating the single-use constraint. The revised rule confirms the action is single-use, and subsequent attempts are voided. Counts: consistent=3, contradicted=2, unknown=0. The third in_bucket's prediction is correct as a repeat attempt, not a missing input. The action's output ('wall_axes') was already in inventory, making the fifth execution invalid. Uncertainty remains about the third entry's cause but aligns with the single-use rule.

## FP08-010

The action 'build_wall_footprints' was executed across 12 cases, each time adding 'wall_footprints' to the available_outputs while consuming 1 work_unit and 1 remaining_call. The operation status was consistently 'processing_completed' in all 12 instances, with no failures. The output 'wall_footprints' was confirmed in all cases, and its addition was recorded in the state_diff for each case. Submission outcomes varied (accepted/rejected), but the immediate effect of the action was reliably adding 'wall_footprints' and reducing resources. The skill lies in executing this single-action processing reliably across multiple work orders with consistent resource tracking.

## FP08-011

The action 'weld_endpoints' was executed across 12 cases, adding 'wall_network' to available_outputs in each, reducing remaining_calls by 1 and work_units by 1 per call. All 12 instances resulted in 'processing_completed' with no failures, confirming 'wall_network' as a new output. The prerequisite inventory included 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'split_axes' in all cases, with 'wall_axes' present in 12 instances. No outputs were removed, and the action's effect was consistent across all cases.

## FP08-012

The action 'extrude_walls' reliably produces 'wall_solids' when executed, but predictions of 'candidate_void' in some cases contradict the expected 'processing_completed' status. The operation consumes 1 work unit and reduces remaining_calls by 1 in all cases, with 'wall_solids' consistently added to available_outputs. However, four instances show conflicting predictions (candidate_void vs. processing_completed), suggesting potential errors in the prediction logic. Starting_stock includes required inputs (e.g., assembled_plan, metric_mosaic, wall_axes) for all cases, but the tool's success depends on valid resource states. The core effect is confirmed: 'extrude_walls' generates 'wall_solids' as a confirmed output when executed with available resources. Uncertainty remains about why predictions failed in four cases, though no hidden causes are inferred. The required_output 'wall_solids' is present in all executed cases, aligning with the tool's description. The submission tool ('publish') accepts 'wall_solids' as a valid artifact for deliverables like 'complete_model' or 'walls_with_openings' when properly integrated into the inventory. The key uncertainty is whether the prediction system correctly identifies valid operations in all scenarios.

## FP08-013

The action 'cut_openings' with work_order_id 'floor-plan-FP08-training-R03' successfully added 'walls_with_openings' to available_outputs, consuming 1 work unit and 1 remaining call. This output is a required intermediate step for submissions targeting 'walls_with_openings' (e.g., R05, R10, R13, R14, R16, R19, R20), though publication acceptance varied due to missing prerequisites (e.g., 'floor_slabs' in R15) or conflicting requirements. The immediate effect confirms 'walls_with_openings' as a valid candidate, but submission success depends on full inventory alignment with required_output specifications.
