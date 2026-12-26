# L1 Skill Library

## FP11-001

The action 'build_wall_footprints' produces 'wall_footprints', not 'walls_with_openings'. The failure stems from using an incorrect tool for the required deliverable, not missing prerequisites or repeated processing. The pre-call inventory contained all necessary inputs, but the action's output did not match the required_output, leading to irreversibility. Cross-feedback shows the same action successfully generates 'wall_footprints' without producing 'walls_with_openings', proving the tool's output is fixed. The voided status arises from mismatched deliverables, not input deficiencies. The required_output 'walls_with_openings' requires a different processing step, such as 'cut_openings' or 'resolve_door_positions'.

## FP11-002

The action 'resolve_door_positions' was attempted with the work_order_id 'floor-plan-FP11-training-R11', but failed with status 'candidate_void' due to missing prerequisites. The pre-call inventory included ['assembled_plan','east_metric','source_sheets','split_axes','wall_axes','wall_network','west_metric'], but required inputs for door position resolution (e.g., 'walls_with_openings' or 'room_boundaries') were absent. This voided the candidate, reducing remaining_calls by 1 and work_units by 1. The failure cannot be attributed to resource depletion or repeated processing, as the operation was not previously completed. A hypothesis: the absence of 'walls_with_openings' or 'room_boundaries' in the inventory directly caused the candidate_void status, as these are logical prerequisites for resolving door positions.

## FP11-003

The action 'stitch_sheets' requires 'source_sheets', 'east_metric', and 'west_metric' to produce 'assembled_plan' with 1 work unit and 1 call. It directly enables publication but does not address dependencies like 'door_positions' or 'floor_slabs'. The contradiction in one prediction stems from missing prerequisites for publication, not the action itself. The operation status is processing_completed with no errors, but publication_rejected occurs when required outputs are absent. The action's success is tied to available inputs, while publication failures reflect incomplete inventory for downstream deliverables.

## FP11-004

The action 'resolve_door_positions' was executed with work_order_id 'floor-plan-FP11-training-R02', adding 'door_positions' to available_outputs. This processing step consumed 1 call and 1 work unit, achieving 'processing_completed' status. The prerequisite inventory included 'assembled_plan', 'east_metric', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric'. The immediate effect introduced 'door_positions' while decrementing remaining_calls and work_units, aligning with successful door position calibration in model coordinates.

## FP11-005

calibrate_east_sheet with work_order_id floor-plan-FP11-training-R03

Immediate effect: processing_completed added east_metric to available_outputs. Remaining calls decreased by 1 (14→13), work units decreased by 1 (12→11). Pre-call inventory: source_sheets, west_metric. Post-call inventory: east_metric, source_sheets, west_metric. No removed outputs. Operation status: processing_completed. Resource costs: 1 call, 1 work unit. Output dependency: east_metric now available for subsequent processing steps.

## FP11-006

The action 'build_floor_slabs' was executed successfully in 7 out of 8 cases, adding 'floor_slabs' to available_outputs without resource conflicts. One contradiction occurred where the prediction 'candidate_void' failed despite expected 'processing_completed'. The operation consumed 1 call and 1 work unit, reducing remaining_calls and work_units accordingly. Pre-call inventories consistently included 'assembled_plan', 'east_metric', 'source_sheets', and other foundational outputs. The tool's success depends on the presence of these starting_stock items, with no explicit prerequisites defined. The single contradiction suggests potential uncertainty in predicting failure when prerequisites are met, but no hidden causes were identified. Publication remains pending until all required outputs are confirmed.

## FP11-007

The action 'trace_rooms' was executed with work_order_id arguments, adding 'room_boundaries' to available_outputs. This consumed 1 call and 1 work unit, marked as 'processing_completed'. It was applied across multiple cases (R01-R20), with mixed publication outcomes (accepted/rejected), but the core operation of identifying room boundaries via tracing was consistently completed, contributing to the final deliverables. One case showed an unexpected 'prediction':null, but no counterexamples were observed to challenge its necessity or sufficiency for the core operation's success. The tool's output remained reliably present in the inventory post-execution across all valid cases, confirming its role as a required prerequisite for subsequent deliverables like 'floor_slabs' and 'walls_with_openings' without dependency on other variables.

## FP11-008

The action 'split_intersections' requires 'wall_axes' in available_outputs to execute successfully. It consumes 1 call and 1 work unit, producing 'split_axes'. The operation status is 'processing_completed' when 'wall_axes' is present, otherwise 'candidate_void'. The tool's success depends on 'wall_axes' being available, with no other prerequisites observed. The single contradiction likely stems from missing 'wall_axes' in the input inventory.

## FP11-009

The action 'extract_wall_axes' was executed with work_order_id 'floor-plan-FP11-training-R01' (and similar IDs across cases), adding 'wall_axes' to available_outputs. Immediate effect: 'wall_axes' is added, remaining_calls and work_units each decrease by 1. Pre-call inventory included 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric'. Hypothesis: The presence of these starting stock items and valid work_order_id ensures successful extraction of wall axes, as evidenced by consistent processing_completed status across 9 cases.

## FP11-010

The action 'build_wall_footprints' requires the presence of 'assembled_plan', 'wall_axes', and 'wall_network' in starting_stock to produce 'wall_footprints' with 'processing_completed' status. The counterexample shows failure when these prerequisites are missing, despite sufficient resources. The hypothesis is that these elements form a necessary condition, while work_units and release_candidates are sufficient but not required. The action consumes 1 work unit and 1 call, reducing remaining_calls and work_units. Success depends on prerequisite availability, not resource quantity alone. Uncertainty remains about alternative dependencies not observed in the examples.

## FP11-011

The action 'weld_endpoints' was executed across multiple work orders (e.g., floor-plan-FP11-training-R01, R02, etc.), adding 'wall_network' to available_outputs in all cases. This operation consumed 1 call and 1 work unit, reducing remaining_calls by 1 and work_units by 1. The pre-call inventory consistently included ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'west_metric'], with no 'wall_network' present. The action succeeded (processing_completed) in all instances, though publication outcomes varied (accepted/rejected) based on downstream requirements. The hypothesis is that 'wall_network' enables subsequent operations like 'cut_openings' or 'resolve_door_positions', but its presence alone does not guarantee deliverable acceptance, as seen in rejected publications for 'complete_model' and 'walls_with_openings'.

## FP11-012

Extrude walls to generate full-height wall solids, adding 'wall_solids' to available_outputs. This action consumes 1 call and 1 work unit, reducing remaining_calls and work_units by 1. The operation status is 'processing_completed', confirming successful generation of wall_solids without prior existence in the inventory. The prerequisite 'wall_axes' or 'wall_footprints' must have been present in the pre-call inventory to enable this processing step.

## FP11-013

cut_openings was executed with work_order_id 'floor-plan-FP11-training-R02'. The action added 'walls_with_openings' to available_outputs, consumed 1 work_unit, and reduced remaining_calls by 1. Pre-call inventory included 'door_positions', 'east_metric', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', 'wall_solids', and 'west_metric'. The operation_status is processing_completed with process_score 0.75 and reward 1. This aligns with cases where 'walls_with_openings' was successfully generated from existing wall_solids and door_positions, fulfilling the target to deliver walls with scheduled openings cut.

## FP11-014

Calibrate the west fragment to generate west_metric, consuming 1 call and 1 work unit. The action 'calibrate_west_sheet' was executed with work_order_id 'floor-plan-FP11-training-R01', adding 'west_metric' to available_outputs. Pre-call inventory included ['east_metric', 'source_sheets'], post-call inventory includes ['east_metric', 'source_sheets', 'west_metric']. Resource costs: remaining_calls decreased by 1, work_units decreased by 1. No failures recorded.
