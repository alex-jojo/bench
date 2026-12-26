# L1 Skill Library

## FP09-001

The failure of 'build_wall_footprints' in work_order_id 'floor-plan-FP09-training-R10' stems from missing prerequisites, specifically 'walls_with_openings', which is required for downstream tasks like 'cut_openings' or 'publish'. The pre-call inventory lacked 'walls_with_openings', directly causing the 'candidate_void' status. While the hypothesis initially considered 'door_positions' as a potential missing dependency, counterexamples show 'door_positions' was present in some cases, refuting that claim. The presence of 'wall_solids' from 'extrude_walls' suggests wall solids were already processed, but the critical missing item remains 'walls_with_openings'. Repeated execution of 'build_wall_footprints' is less likely, as counterexamples show the action completed when 'walls_with_openings' was absent, confirming the dependency gap as the root cause.

## FP09-002

stitch_sheets with work_order_id floor-plan-FP09-training-R01, R02, R06, R07, R08, R10, R11, R17, R19

Immediate effect: assembled_plan added to available_outputs (now contains assembled_plan, east_metric, source_sheets, west_metric), remaining_calls decreased by 1 (from 13 to 12), work_units decreased by 1 (from 11 to 10). Processing status: processing_completed. No outputs removed. Resource costs: 1 call, 1 work unit. This action successfully merged drawing fragments into an assembled_plan, enabling downstream deliverables like door_positions and floor_slabs, though publication outcomes varied across cases.

## FP09-003

The action 'resolve_door_positions' was executed with work_order_id 'floor-plan-FP09-training-R01', adding 'door_positions' to available_outputs. Pre-call inventory included 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric'. The operation consumed 1 work unit and 1 call, reducing remaining_calls from 9 to 8 and work_units from 7 to 6. Hypothesis: The presence of 'assembled_plan' and metric sheets ('east_metric', 'west_metric') enabled successful door position resolution, as evidenced by the added 'door_positions' output and confirmed processing status.

## FP09-004

The action 'calibrate_east_sheet' with work_order_id 'floor-plan-FP09-training-R02' successfully produced 'east_metric', adding it to available_outputs. This operation consumed 1 call and 1 work unit, reducing remaining_calls to 13 and work_units to 11. The pre-call inventory ['source_sheets', 'west_metric'] became ['east_metric', 'source_sheets', 'west_metric'] after processing. No failures or voids occurred, and the operation status is confirmed as 'processing_completed'.

## FP09-005

The action 'build_floor_slabs' reliably produces 'floor_slabs' consuming 1 work unit per call when 'source_sheets', 'east_metric', and 'west_metric' are present in starting_stock. While 7/9 executions completed successfully, 2 cases showed uncertainty due to incomplete inventory tracking, leaving input dependencies partially unresolved. The tool consistently adds 'floor_slabs' to available_outputs, but its exact prerequisites remain ambiguous due to inconsistent inventory reporting across work orders. The output is reliably generated when the required base materials are confirmed, though the precise input requirements are not fully documented in the evidence.

## FP09-006

The action 'trace_rooms' requires the current work_order_id and available resources (1 call, 1 work unit) to produce 'room_boundaries' with status 'processing_completed'. The operation succeeds when 'room_boundaries' is added to available_outputs without resource depletion. The contradiction in one case (prediction 'publication_rejected' vs expected 'processing_completed') suggests potential resource conflicts, but no definitive cause is observed. Pre-call conditions are confirmed by remaining calls/work units and the work_order_id. Submission via 'publish' depends on separate deliverable validation.

## FP09-007

The action 'split_intersections' was executed with work_order_id 'floor-plan-FP09-training-R01', adding 'split_axes' to available_outputs. This consumed 1 call and 1 work unit, reducing remaining_calls to 10 and work_units to 8. The operation completed successfully, with no outputs removed. The inventory now includes 'split_axes', confirming the action's effect on the shared state. All 10 consistent predictions align with 'processing_completed' expected status, while one uncertain case shows null prediction against 'processing_completed' expectation. The action's prerequisite is the presence of 'wall_axes' in available_outputs, which is consistently present across all in_bucket examples.

## FP09-008

The action 'extract_wall_axes' was executed across multiple work orders (R01-R19), adding 'wall_axes' to available_outputs in all cases. This processing consumed 1 call and 1 work unit, reducing remaining_calls by 1 and work_units by 1. The operation_status was 'processing_completed' with no irreversible failures, confirming 'wall_axes' as a valid output across all instances. Immediate effect: added 'wall_axes' to available_outputs, removed none, with confirmed inventory snapshots before and after the operation.

## FP09-009

The action 'build_wall_footprints' was executed with work_order_id 'floor-plan-FP09-training-R03', adding 'wall_footprints' to available_outputs. This consumed 1 call and 1 work unit, reducing remaining_calls from 12 to 11 and work_units from 10 to 9. The pre-call inventory included 'assembled_plan', 'door_positions', 'east_metric', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric'. The operation_status is processing_completed, confirming the successful creation of wall footprints. Hypothesis: The presence of required inputs and sufficient resources ensures successful execution of the action, as evidenced by the added output and resource delta.

## FP09-010

The action 'weld_endpoints' was executed with work_order_id 'floor-plan-FP09-training-R01', producing 'wall_network'. This added 'wall_network' to available_outputs, reducing remaining_calls by 1 and work_units by 1. The operation_status was 'processing_completed', confirming successful execution without irreversible failure. The inventory now includes 'wall_network', while 'door_positions', 'floor_slabs', and 'walls_with_openings' were submitted but faced publication acceptance variability. Resource costs were applied, and the action's output is a prerequisite for subsequent deliverables like 'complete_model' and 'walls_with_openings'.

## FP09-011

The action 'extrude_walls' was executed with work_order_id 'floor-plan-FP09-training-R03', producing 'wall_solids' and consuming 1 work unit and 1 call. The immediate effect added 'wall_solids' to the available_outputs, reducing remaining_calls to 10 and work_units to 8. The hypothesis is that the operation succeeded due to pre-call inventory containing 'wall_network' and other required dependencies, as evidenced by the 'processing_completed' status and the addition of 'wall_solids' to the inventory.

## FP09-012

The action 'cut_openings' requires 'door_positions' and 'wall_solids' as prerequisites. When these are present, it produces 'walls_with_openings' and consumes 1 work unit. Success depends on both inputs being available; missing either leads to failed predictions. The operation's completion is confirmed by 'walls_with_openings' in available_outputs, but inconsistent predictions (e.g., 'publication_accepted') suggest uncertainty in post-processing outcomes. Prerequisites are necessary but not sufficient, as some cases with all inputs still show contradictions, leaving post-creation validation uncertain.

## FP09-013

The action 'calibrate_west_sheet' with work_order_id 'floor-plan-FP09-training-R01' executed successfully, producing 'west_metric'. This added 'west_metric' to available_outputs, consumed 1 remaining_call and 1 work_unit. Pre-call inventory included 'east_metric' and 'source_sheets'; post-call inventory includes 'west_metric' alongside these. Operation status: processing_completed. No outputs removed, no failures recorded.
