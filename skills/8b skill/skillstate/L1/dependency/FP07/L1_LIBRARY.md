# L1 Skill Library

## FP07-001

resolve_door_positions failed due to missing prerequisites

Action: resolve_door_positions
Arguments: {"work_order_id":"floor-plan-FP07-training-R11"}
Immediate Effect: {
  "operation_status":"candidate_void",
  "state_diff":[
    {"path":"/candidate_voided","op":"changed","before":false,"after":true},
    {"path":"/remaining_calls","op":"delta","value":-1},
    {"path":"/work_units","op":"delta","value":-1},
    {"path":"/work_order_ended","op":"changed","before":false,"after":true}
  ]
}

Hypothesis: The failure occurred because required inputs for resolving door positions (e.g., wall_solids, door_schedules) were absent from the pre-call inventory. The available_outputs before the call included assembled_plan, east_metric, source_sheets, split_axes, wall_axes, wall_network, west_metric, but lacked the direct dependencies needed for door position calculation. The candidate_void status suggests the processing tool could not execute due to unmet requirements, not due to repeated operations or resource depletion.

## FP07-002

Analyze the failure of the trace_rooms operation, which resulted in a candidate_void status. The action 'trace_rooms' was executed with the work_order_id 'floor-plan-FP07-training-R05', but failed to produce the required output 'room_boundaries' due to missing prerequisites. The pre-call inventory included 'source_sheets', 'assembled_plan', 'split_axes', 'wall_axes', 'wall_network', 'east_metric', and 'west_metric', but lacked 'door_positions' or 'wall_solids' necessary for resolving openings. The immediate effect removed 'room_boundaries' (if temporarily created) and voided the candidate, reducing remaining_calls by 1 and work_units by 1. The hypothesis is that the absence of 'door_positions' or 'wall_solids' in the pre-call inventory directly caused the operation's failure, as these are prerequisites for accurately tracing rooms with openings.

## FP07-003

The action 'stitch_sheets' was executed with work_order_id 'floor-plan-FP07-training-R01', producing 'assembled_plan' and consuming 1 call and 1 work unit. This added 'assembled_plan' to available_outputs, reducing remaining_calls from 14 to 13 and work_units from 12 to 11. The operation_status was 'processing_completed', with no failures, and the output 'assembled_plan' became available for subsequent processing steps.

## FP07-004

The action 'resolve_door_positions' was executed with work_order_id 'floor-plan-FP07-training-R02', producing 'door_positions' as output. This added 'door_positions' to the available_outputs list, reducing remaining_calls by 1 and work_units by 1. The operation succeeded with a process_score of 0.625 and reward of 1, confirming the door positions in model coordinates.

## FP07-005

The action 'calibrate_east_sheet' was executed with work_order_id 'floor-plan-FP07-training-R05', adding 'east_metric' to available_outputs. This operation consumed 1 call and 1 work unit, transitioning the inventory from ['source_sheets'] to ['east_metric', 'source_sheets']. The processing completed successfully, with no output removals, and no prerequisites missing. The hypothesis is that the presence of 'source_sheets' in the pre-call inventory enabled the calibration, as evidenced by the added 'east_metric' and resource deductions. Processing status: processing_completed.

## FP07-006

The action 'build_floor_slabs' was executed across multiple work orders, successfully adding 'floor_slabs' to available_outputs in all cases. This operation consumed one call and one work unit, completing processing without failure. The immediate effect included the exact output 'floor_slabs' being added to the inventory, while no other outputs were removed or replaced. The operation's success was confirmed by the 'processing_completed' status, with no evidence of missing prerequisites or resource depletion. The addition of 'floor_slabs' aligns with the target of delivering floor slabs for every enclosed room, as required by the work orders.

## FP07-007

The action 'trace_rooms' was executed with work_order_id 'floor-plan-FP07-training-R01', producing 'room_boundaries' and consuming 1 work unit and 1 call. The immediate effect added 'room_boundaries' to available_outputs, reduced remaining_calls from 9 to 8, and decreased work_units from 7 to 6. The operation_status was 'processing_completed' with a process_score of 0.75 and reward of 1. This aligns with 13 instances across cases R01-R20, all adding 'room_boundaries' while decrementing resources, indicating consistent successful processing of room boundary identification across multiple work orders.

## FP07-008

The action 'split_intersections' was executed with work_order_id 'floor-plan-FP07-training-R01', producing 'split_axes' and consuming 1 call and 1 work unit. The pre-call inventory included ['assembled_plan', 'east_metric', 'source_sheets', 'wall_axes', 'west_metric'], and the post-call inventory added 'split_axes' while reducing remaining_calls to 11 and work_units to 9. All cases (R01-R19) show consistent processing_completed status with no irreversible failures, confirming the action's success in generating 'split_axes' as a valid output.

## FP07-009

The action 'extract_wall_axes' was executed across multiple work orders (R01-R19), adding 'wall_axes' to available_outputs in all cases. Arguments included work_order_ids like 'floor-plan-FP07-training-R01'. Immediate effect: 'wall_axes' was added, remaining_calls decreased by 1 (from 13 to 12), and work_units decreased by 1 (from 11 to 10). Hypothesis: The presence of 'source_sheets', 'east_metric', 'west_metric', and 'assembled_plan' in pre-call inventory (confirmed in 9/9 cases) predicts successful 'extract_wall_axes' processing, as all instances added 'wall_axes' without failure. Resource costs (1 call, 1 work unit) and output 'wall_axes' are consistent across all valid executions.

## FP07-010

The action 'build_wall_footprints' was executed with work_order_id 'floor-plan-FP07-training-R01', producing 'wall_footprints' (added to available_outputs). This operation consumed 1 work_unit and 1 remaining_call, reducing work_units from 8 to 7 and remaining_calls from 10 to 9. The pre-call inventory included ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric'], and the post-call inventory added 'wall_footprints'. The operation_status is 'processing_completed', with no removed outputs. Resource costs were applied, and the action is distinct from submission, which occurs via 'publish' after final outputs are confirmed.

## FP07-011

The action 'weld_endpoints' was executed across multiple work orders, successfully producing 'wall_network' in all cases. This operation consumed 1 work unit and reduced remaining calls by 1, adding 'wall_network' to the available_outputs while preserving prior assets like 'assembled_plan', 'east_metric', and 'west_metric'. The processing completed without failure, enabling subsequent steps reliant on wall network connectivity.

## FP07-012

extrude_walls with work_order_id floor-plan-FP07-training-R02/R06/R10/R15

Action: extrude_walls
Arguments: {"work_order_id": "floor-plan-FP07-training-R02"}
Immediate effect: processing_completed
Added: ["wall_solids"]
Removed: []
Resource changes: remaining_calls -1 (12→11), work_units -1 (10→9)
Pre-call inventory: assembled_plan, east_metric, source_sheets, split_axes, wall_axes, wall_footprints, wall_network, west_metric
Post-call inventory: added wall_solids
Operation status: processing_completed
Feedback: process_score 0.375, reward 1

Hypothesis: The extrusion of walls (extrude_walls) successfully generated wall_solids in all four cases, reducing remaining calls and work units by 1 each, with no failures recorded in the operation status. The pre-call inventory consistently included the required inputs across all work orders.

## FP07-013

cut_openings with work_order_id floor-plan-FP07-training-R02, floor-plan-FP07-training-R06, floor-plan-FP07-training-R10, floor-plan-FP07-training-R14, floor-plan-FP07-training-R16

Immediate effect: Added 'walls_with_openings' to available_outputs; remaining_calls decreased by 1 (from 14→13, 13→12, etc.), work_units decreased by 1 (from 12→11, 11→10, etc.). Pre-call inventory included 'assembled_plan', 'door_positions', 'east_metric', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', 'wall_solids', 'west_metric' (excluding 'walls_with_openings'). Processing status: processing_completed. Resource costs: 1 work unit consumed. No outputs removed or replaced. Submission status: publication_accepted for R06, R10, R14, R16; publication_rejected for R02. Hypothesis: 'cut_openings' succeeds when 'door_positions' and 'wall_solids' are present, with sufficient work_units and remaining_calls.

## FP07-014

The action 'calibrate_west_sheet' with work_order_id 'floor-plan-FP07-training-R05' executed successfully, adding 'west_metric' to available_outputs. This reduced remaining_calls by 1 (from 14 to 13) and work_units by 1 (from 12 to 11). The pre-call inventory included 'east_metric' and 'source_sheets', with no prior 'west_metric'. The operation status was 'processing_completed', and no errors or voids were recorded.
