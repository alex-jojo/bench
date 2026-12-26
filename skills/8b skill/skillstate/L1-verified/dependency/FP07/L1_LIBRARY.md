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

The failure of 'trace_rooms' in the initial case does not reliably stem from missing 'door_positions' or 'wall_solids,' as cross-feedback reveals counterexamples where the operation succeeded without these prerequisites. While the initial case lacked both, the absence of these items is not a guaranteed cause, as evidenced by successful executions in other instances. The hypothesis linking their absence to failure is contradicted by cases where 'trace_rooms' completed without them. Uncertainty remains about the true prerequisites or alternative causes, as the operation’s success or failure appears independent of these items in some scenarios. The skill highlights that the failure may involve unobserved factors, and the relationship between prerequisites and outcomes is inconsistent across examples. Further testing is needed to isolate definitive conditions for 'trace_rooms' success or failure.

## FP07-003

The action 'stitch_sheets' was executed with work_order_id 'floor-plan-FP07-training-R01', producing 'assembled_plan' and consuming 1 call and 1 work unit. This added 'assembled_plan' to available_outputs, reducing remaining_calls from 14 to 13 and work_units from 12 to 11. The operation_status was 'processing_completed', with no failures, and the output 'assembled_plan' became available for subsequent processing steps.

## FP07-004

The action 'resolve_door_positions' produces 'door_positions' only when 'wall_axes' or 'wall_solids' are present in starting_stock. Success requires these prerequisites, as evidenced by 9 consistent completions. The single counterexample failed due to missing 'wall_axes' and 'wall_solids', resulting in 'candidate_void'. Uncertainty remains about alternative inputs or missing dependencies in other cases.

## FP07-005

The action 'calibrate_east_sheet' was executed with work_order_id 'floor-plan-FP07-training-R05', adding 'east_metric' to available_outputs. This operation consumed 1 call and 1 work unit, transitioning the inventory from ['source_sheets'] to ['east_metric', 'source_sheets']. The processing completed successfully, with no output removals, and no prerequisites missing. The hypothesis is that the presence of 'source_sheets' in the pre-call inventory enabled the calibration, as evidenced by the added 'east_metric' and resource deductions. Processing status: processing_completed.

## FP07-006

The action 'build_floor_slabs' was executed across multiple work orders, successfully adding 'floor_slabs' to available_outputs in all cases. This operation consumed one call and one work unit, completing processing without failure. The immediate effect included the exact output 'floor_slabs' being added to the inventory, while no other outputs were removed or replaced. The operation's success was confirmed by the 'processing_completed' status, with no evidence of missing prerequisites or resource depletion. The addition of 'floor_slabs' aligns with the target of delivering floor slabs for every enclosed room, as required by the work orders.

## FP07-007

The action 'trace_rooms' produces 'room_boundaries' with consistent success across multiple work orders, except when starting_stock lacks critical dependencies. The counterexample where 'candidate_void' occurred likely stemmed from incomplete prerequisites, though the exact missing element remains uncertain. Pre-call conditions require 'assembled_plan' and 'wall_network' in starting_stock, with 'wall_axes' or 'wall_footprints' often present. The operation consumes 1 work unit and 1 call, reducing resources predictably. Publication acceptance depends on 'room_boundaries' being in available_outputs, but submission tool success is contingent on full deliverable readiness.

## FP07-008

The action 'split_intersections' requires 'wall_axes' as a prerequisite to produce 'split_axes', consuming 1 call and 1 work unit. Pre-call inventory must include 'wall_axes' and other listed outputs. Post-call inventory adds 'split_axes' while reducing remaining_calls and work_units. All 7 consistent cases show successful processing_completed status with no failures, confirming the action's validity. Uncertainty remains about indirect dependencies not observed in the provided examples.

## FP07-009

The action 'extract_wall_axes' was executed across multiple work orders (R01-R19), adding 'wall_axes' to available_outputs in all cases. Arguments included work_order_ids like 'floor-plan-FP07-training-R01'. Immediate effect: 'wall_axes' was added, remaining_calls decreased by 1 (from 13 to 12), and work_units decreased by 1 (from 11 to 10). Hypothesis: The presence of 'source_sheets', 'east_metric', 'west_metric', and 'assembled_plan' in pre-call inventory (confirmed in 9/9 cases) predicts successful 'extract_wall_axes' processing, as all instances added 'wall_axes' without failure. Resource costs (1 call, 1 work unit) and output 'wall_axes' are consistent across all valid executions.

## FP07-010

The action 'build_wall_footprints' consistently produces 'wall_footprints' when executed with a valid work_order_id, consuming 1 work_unit and 1 remaining_call. Pre-call inventories always include ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric'] or subsets thereof. The operation completes successfully ('processing_completed') with no output removals, indicating no direct dependencies beyond the listed starting_stock. Resource limits and call counts are strictly tracked, with work_units decreasing by 1 and remaining_calls by 1 per execution. No counterexamples or uncertainties exist in the cross-validation, confirming the action's deterministic behavior under the given conditions. Submission remains pending until all required outputs are confirmed, as specified by the submission_tool 'publish'.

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
