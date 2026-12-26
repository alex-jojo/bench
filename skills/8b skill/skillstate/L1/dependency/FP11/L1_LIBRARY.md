# L1 Skill Library

## FP11-001

The action 'build_wall_footprints' was executed with the available_outputs ['assembled_plan','east_metric','source_sheets','split_axes','wall_axes','wall_network','west_metric'], but resulted in a 'candidate_void' status. This voided the operation, consuming 1 work unit and 1 remaining call. The required_output 'walls_with_openings' was not generated, and no outputs were added/removed from the inventory. The failure suggests missing prerequisites or repeated processing, as the operation_status indicates irreversibility. The pre-call inventory included all necessary inputs, but the action failed to produce the expected output, leaving the work_order_ended and candidate_voided flags set.

## FP11-002

The action 'resolve_door_positions' was attempted with the work_order_id 'floor-plan-FP11-training-R11', but failed with status 'candidate_void' due to missing prerequisites. The pre-call inventory included ['assembled_plan','east_metric','source_sheets','split_axes','wall_axes','wall_network','west_metric'], but required inputs for door position resolution (e.g., 'walls_with_openings' or 'room_boundaries') were absent. This voided the candidate, reducing remaining_calls by 1 and work_units by 1. The failure cannot be attributed to resource depletion or repeated processing, as the operation was not previously completed. A hypothesis: the absence of 'walls_with_openings' or 'room_boundaries' in the inventory directly caused the candidate_void status, as these are logical prerequisites for resolving door positions.

## FP11-003

The action 'stitch_sheets' was executed with work_order_id 'floor-plan-FP11-training-R01', producing 'assembled_plan' and consuming 1 call and 1 work unit. The inventory now includes 'assembled_plan', while 'east_metric', 'source_sheets', and 'west_metric' remain. The operation status is processing_completed, with no errors recorded. This action directly enabled subsequent publication attempts for deliverables requiring the assembled plan, though some submissions were rejected due to missing dependencies like 'door_positions' or 'floor_slabs'.

## FP11-004

The action 'resolve_door_positions' was executed with work_order_id 'floor-plan-FP11-training-R02', adding 'door_positions' to available_outputs. This processing step consumed 1 call and 1 work unit, achieving 'processing_completed' status. The prerequisite inventory included 'assembled_plan', 'east_metric', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric'. The immediate effect introduced 'door_positions' while decrementing remaining_calls and work_units, aligning with successful door position calibration in model coordinates.

## FP11-005

calibrate_east_sheet with work_order_id floor-plan-FP11-training-R03

Immediate effect: processing_completed added east_metric to available_outputs. Remaining calls decreased by 1 (14→13), work units decreased by 1 (12→11). Pre-call inventory: source_sheets, west_metric. Post-call inventory: east_metric, source_sheets, west_metric. No removed outputs. Operation status: processing_completed. Resource costs: 1 call, 1 work unit. Output dependency: east_metric now available for subsequent processing steps.

## FP11-006

The action 'build_floor_slabs' was executed with work_order_id 'floor-plan-FP11-training-R01', successfully adding 'floor_slabs' to available_outputs. This operation consumed 1 call and 1 work unit, reducing remaining_calls from 8 to 7 and work_units from 6 to 5. The pre-call inventory included 'assembled_plan', 'east_metric', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric'. The operation status is 'processing_completed' with a process_score of 0.875, indicating successful slab construction without prerequisites or resource conflicts.

## FP11-007

The action 'trace_rooms' was executed with work_order_id arguments, adding 'room_boundaries' to available_outputs. This consumed 1 call and 1 work unit, marked as 'processing_completed'. It was applied across multiple cases (R01-R20), with mixed publication outcomes (accepted/rejected), but the core operation of identifying room boundaries via tracing was consistently completed, contributing to the final deliverables.

## FP11-008

The action 'split_intersections' was executed across multiple work orders, adding 'split_axes' to available outputs. It consumed 1 call and 1 work unit, reducing remaining calls and work units by 1 in all cases. The operation status was 'processing_completed' with no failures recorded.

## FP11-009

The action 'extract_wall_axes' was executed with work_order_id 'floor-plan-FP11-training-R01' (and similar IDs across cases), adding 'wall_axes' to available_outputs. Immediate effect: 'wall_axes' is added, remaining_calls and work_units each decrease by 1. Pre-call inventory included 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric'. Hypothesis: The presence of these starting stock items and valid work_order_id ensures successful extraction of wall axes, as evidenced by consistent processing_completed status across 9 cases.

## FP11-010

The action 'build_wall_footprints' was executed across multiple work orders (R02, R05, R10, R14, R16, R18), adding 'wall_footprints' to available_outputs. Each call consumed 1 work unit and 1 call, reducing remaining_calls and work_units accordingly. The operation_status was 'processing_completed' in all cases, with no failures recorded. The immediate effect included the addition of 'wall_footprints' and removal of no outputs, while maintaining the required inventory for subsequent steps like 'cut_openings' and 'publish'. The hypothesis is that the presence of starting_stock (e.g., 'assembled_plan', 'wall_axes', 'wall_network') and consistent resource allocation enabled the action's success across all instances.

## FP11-011

The action 'weld_endpoints' was executed across multiple work orders (e.g., floor-plan-FP11-training-R01, R02, etc.), adding 'wall_network' to available_outputs in all cases. This operation consumed 1 call and 1 work unit, reducing remaining_calls by 1 and work_units by 1. The pre-call inventory consistently included ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'west_metric'], with no 'wall_network' present. The action succeeded (processing_completed) in all instances, though publication outcomes varied (accepted/rejected) based on downstream requirements. The hypothesis is that 'wall_network' enables subsequent operations like 'cut_openings' or 'resolve_door_positions', but its presence alone does not guarantee deliverable acceptance, as seen in rejected publications for 'complete_model' and 'walls_with_openings'.

## FP11-012

Extrude walls to generate full-height wall solids, adding 'wall_solids' to available_outputs. This action consumes 1 call and 1 work unit, reducing remaining_calls and work_units by 1. The operation status is 'processing_completed', confirming successful generation of wall_solids without prior existence in the inventory. The prerequisite 'wall_axes' or 'wall_footprints' must have been present in the pre-call inventory to enable this processing step.

## FP11-013

cut_openings was executed with work_order_id 'floor-plan-FP11-training-R02'. The action added 'walls_with_openings' to available_outputs, consumed 1 work_unit, and reduced remaining_calls by 1. Pre-call inventory included 'door_positions', 'east_metric', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', 'wall_solids', and 'west_metric'. The operation_status is processing_completed with process_score 0.75 and reward 1. This aligns with cases where 'walls_with_openings' was successfully generated from existing wall_solids and door_positions, fulfilling the target to deliver walls with scheduled openings cut.

## FP11-014

Calibrate the west fragment to generate west_metric, consuming 1 call and 1 work unit. The action 'calibrate_west_sheet' was executed with work_order_id 'floor-plan-FP11-training-R01', adding 'west_metric' to available_outputs. Pre-call inventory included ['east_metric', 'source_sheets'], post-call inventory includes ['east_metric', 'source_sheets', 'west_metric']. Resource costs: remaining_calls decreased by 1, work_units decreased by 1. No failures recorded.
