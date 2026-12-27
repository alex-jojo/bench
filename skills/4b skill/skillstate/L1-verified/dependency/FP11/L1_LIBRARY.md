# L1 Skill Library

## FP11-001

The action 'build_wall_footprints' failed due to missing prerequisites, specifically 'walls_with_openings', despite available outputs. Cross-feedback confirms this failure in multiple instances, with 'candidate_void' status tied to unresolved dependencies. However, one uncertain case suggests the skill does not explicitly state 'walls_with_openings' as a prerequisite, creating ambiguity. Testable conditions: If 'walls_with_openings' is confirmed, 'build_wall_footprints' may resolve. The failure is directly linked to missing input, but the skill's rules do not explicitly enforce this dependency, leaving uncertainty about required inputs. Pre-call inventory lacked 'walls_with_openings', leading to 'candidate_void' and work_order_ended: true. The action's success hinges on confirming 'walls_with_openings' as a necessary input, though the skill's documentation does not explicitly state this requirement.

## FP11-002

The action 'resolve_door_positions' was called with work_order_id 'floor-plan-FP11-training-R11', but resulted in 'candidate_void' due to missing prerequisites. The pre-call inventory included 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric', but 'floor_slabs' (required_output) was not confirmed. The operation consumed 1 work unit and 1 remaining call, ending the work order. The voided candidate indicates unresolved dependencies, though the exact cause (missing input, repeated operation, or resource depletion) is not explicitly recorded in the evidence. The submission tool 'publish' remains untriggered until all artifacts for 'floor_slabs' are confirmed.

## FP11-003

The 'stitch_sheets' action successfully merged east_metric, source_sheets, and west_metric into 'assembled_plan', confirming the unified plan. This operation consumed 1 work_unit and 1 call, aligning with starting_stock inputs. Seven in_bucket predictions matched 'processing_completed', while one showed a null prediction (possibly an unexplained failure). The output 'assembled_plan' is critical for downstream tasks, and no resource limits were exceeded. The only uncertainty stems from the missing prediction in one case, where the action still completed successfully. Prerequisites (east_metric, source_sheets, west_metric) were present and sufficient. No contradictions or counterexamples were observed. The action’s success hinges on the availability of the three fragments, which were confirmed in the inventory before processing.

## FP11-004

The action 'resolve_door_positions' was executed with work_order_id 'floor-plan-FP11-training-R02' (case R02), adding 'door_positions' to available_outputs while consuming 1 call and 1 work unit. Immediate effects included delta changes to remaining_calls (-1) and work_units (-1). Subsequent submissions for 'door_positions' (R03) succeeded (publication_accepted), while others (R02, R04, R09) failed (publication_rejected). Key prerequisites: 'assembled_plan', 'east_metric', and 'source_sheets' were present pre-call. Hypothesis: 'door_positions' addition depends on 'assembled_plan' and 'source_sheets' availability, with submission success tied to matching required_output and inventory completeness.

## FP11-005

Calibrate east sheet to generate east_metric, consuming 1 call and 1 work unit. Action: calibrate_east_sheet with work_order_id 'floor-plan-FP11-training-R03', 'R07', 'R08', 'R19'. Immediate effect: 'east_metric' added to available_outputs, remaining_calls reduced by 1 (13), work_units reduced by 1 (11). All four cases show processing_completed with no failures. Hypothesis: Calibrating east sheet adds 'east_metric' and consumes resources when starting_stock includes 'source_sheets' and 'west_metric' (present in 3/4 cases).

## FP11-006

The 'build_floor_slabs' action reliably produces 'floor_slabs' when executed with the required starting_stock (e.g., east_metric, source_sheets), consuming 1 work_unit and 1 remaining_call per call. All eight cases confirmed 'processing_completed' with 'floor_slabs' in available_outputs, though two (R04, R09) showed conflicting predictions ('candidate_void' vs. 'processing_completed'). The required_output 'floor_slabs' is consistently added to post-action inventories, with no repeated processing or missing inputs detected. Hidden dependencies or exceptions are absent, and resource tracking (work_units, remaining_calls) aligns with expected values. The action’s success depends on available starting_stock and proper resource management, with no unresolved uncertainties in the recorded evidence. One case (R04) contradicts the expected outcome, but the actual result was validated. The action’s output is reliably added, and no hidden prerequisites or exceptions were observed.

## FP11-007

The action 'trace_rooms' was executed across 12 cases, each adding 'room_boundaries' to available_outputs while consuming 1 call and 1 work unit. All 12 instances resulted in 'processing_completed' with no failures, confirming 'room_boundaries' as a new output in every case. The inventory now includes 'room_boundaries' alongside existing outputs like 'assembled_plan', 'east_metric', and 'wall_network', with remaining_calls reduced by 1 and work_units decreased by 1 in each execution. No prerequisites were missing, as all starting_stock components were present.

## FP11-008

The action 'split_intersections' reliably adds 'split_axes' to available_outputs across 11 executions, reducing remaining_calls and work_units by 1 per call. Nine cases show consistent 'processing_completed' outcomes, while one case incorrectly predicted 'candidate_void' (contradicted) and another had an unexplained null prediction (unknown). The action’s output 'split_axes' is confirmed in all but one instance, with no missing prerequisites or inventory changes. Resource decrements align with the single-use rule, but the one failed prediction suggests a potential edge case. No other outputs are added or removed. The general rule holds, but the inconsistent prediction remains uncertain due to the single conflicting case.

## FP11-009

The action 'extract_wall_axes' with argument binding 'work_order_id' from 'opening.initial.work_order_id' added 'wall_axes' to available_outputs, decreased remaining_calls by 1 and work_units by 1. This processing_completed status confirms the operation succeeded, with no failures or replacements. The immediate effect includes 'wall_axes' in available_outputs, and resource costs of 1 work unit and 1 call. A testable hypothesis: pre-call inventory with 'source_sheets' and 'west_metric' enables this action, and the addition of 'wall_axes' confirms the operation's success under these conditions.

## FP11-010

The action 'build_wall_footprints' was executed across six distinct work orders (FP11-R02, R05, R10, R14, R16, R18) with consistent parameters. Each invocation added 'wall_footprints' to the available_outputs, reducing remaining_calls by 1 and work_units by 1 per call. The operation status was 'processing_completed' in all cases, with no failures or replacements. The pre-call inventory included 'assembled_plan', 'east_metric', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', and 'wall_network' across all cases, while 'floor_slabs' and 'wall_solids' were present in some but not all. The immediate effect was the addition of 'wall_footprints' to the output set, with no conflicts or missing prerequisites identified in the confirmed inventory.

## FP11-011

The action 'weld_endpoints' succeeds when 'assembled_plan', 'east_metric', and 'source_sheets' are present in the inventory. It consistently adds 'wall_network' to available_outputs, reducing work_units and remaining_calls by 1 per call. Two cases showed 'candidate_void' instead of 'processing_completed', but the expected outcome was correct, suggesting possible environmental factors. The action's success relies on prerequisite outputs, with no missing inputs in successful cases. A testable hypothesis: if 'assembled_plan', 'east_metric', and 'source_sheets' are present, 'weld_endpoints' will complete without failure, as evidenced by 11 successful executions across 13 cases. Missing inventory items are considered unknown, not failures. Resource limits and repeated processing are checked before attributing failures.

## FP11-012

The action 'extrude_walls' produces 'wall_solids' when 'assembled_plan' and 'east_metric' are present in starting_stock, provided work_units ≥12. Three out of six calls confirmed success, while one prediction ('candidate_void') contradicted the actual outcome ('processing_completed'). The tool requires 'assembled_plan' and 'east_metric' as necessary inputs, though other outputs like 'floor_slabs' are present but not required. Work_units decrease by 1 per call, and 'wall_solids' is added in all valid cases. A missing inventory item is considered unknown, not a failure. The hypothesis holds: the combination of 'assembled_plan', 'east_metric', and sufficient work_units ensures 'extrude_walls' succeeds, with one exception where the prediction was incorrect but the action still completed successfully.

## FP11-013

The action 'cut_openings' was executed across six cases, adding 'walls_with_openings' to available_outputs in all instances. Each call consumed 1 work unit and 1 remaining_call, reducing resources by 1 each time. While four cases achieved publication acceptance for 'walls_with_openings' (R05, R10, R14, R16), one case (R02) failed publication due to missing prerequisites. The consistent addition of 'walls_with_openings' confirms the action's success in producing the required output, though submission acceptance depends on additional factors beyond the immediate processing effect. A hypothesis: If 'walls_with_openings' is present in available_outputs and the required_output matches, publication is likely accepted, but missing dependencies (e.g., 'floor_slabs' in R02) may cause rejection.

## FP11-014

The action 'calibrate_west_sheet' with work_order_id 'floor-plan-FP11-training-R01' added 'west_metric' to available_outputs, reducing remaining_calls (14→13) and work_units (12→11). This processing completed successfully in four parallel cases, producing 'west_metric' in all instances. However, submission for 'floor_slabs' (R01) was accepted, while 'door_positions' (R06) and 'walls_with_openings' (R17) were rejected due to unmet dependencies. The key prerequisite is 'source_sheets' from starting_stock, with 'east_metric' as a shared input across all cases.
