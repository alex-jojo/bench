# L1 Skill Library

## FP03-001

The action 'resolve_door_positions' was executed with work_order_id 'floor-plan-FP03-training-R10', but resulted in a 'candidate_void' status. The pre-call inventory included 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric', but lacked 'floor_slabs' (the required_output). The action consumed 1 work unit and 1 call, ending the work_order_ended flag. The failure suggests missing prerequisites for generating 'floor_slabs', as the tool 'resolve_door_positions' produces 'door_positions', not the required output. The voided candidate indicates the operation could not fulfill the deliverable's requirements.

## FP03-002

stitch_sheets was executed with work_order_id: floor-plan-FP03-training-R01, producing assembled_plan. This action consumed 1 call and 1 work unit, adding 'assembled_plan' to available_outputs while preserving 'east_metric', 'source_sheets', and 'west_metric'. The operation_status is processing_completed, with no removed outputs. Subsequent submissions for other work orders (R06, R07, R13, R17, R19) faced publication_rejected due to missing prerequisites like door_positions or walls_with_openings, but R01 and R03 achieved publication_accepted with task_success.

## FP03-003

resolve_door_positions was executed across multiple work orders, adding 'door_positions' to available_outputs while consuming 1 call and 1 work unit. The action succeeded in all cases, with consistent resource deductions and output additions, indicating reliable processing of door positions based on pre-existing plan data.

## FP03-004

Calibrate the east fragment to produce east_metric, reducing remaining calls and work units by 1 each.

## FP03-005

The action 'build_floor_slabs' successfully generated 'floor_slabs' across multiple work orders, consuming 1 work unit and 1 call, while maintaining inventory consistency. The operation status was 'processing_completed' in all cases, with 'floor_slabs' added to available_outputs and resource counts adjusted accordingly.

## FP03-006

The action 'trace_rooms' was executed across multiple work orders (R01-R20), producing the output 'room_boundaries' which was added to available_outputs. This operation consumed 1 work unit and 1 remaining call, with a processing status of 'processing_completed'. The output 'room_boundaries' became a prerequisite for subsequent steps like 'cut_openings' and 'resolve_door_positions', enabling downstream processing. The action's success was evidenced by its inclusion in 11 cases, with varying starting stocks but consistent post-processing inventory updates. The immediate effect was the addition of 'room_boundaries' to the available_outputs list, critical for completing deliverables like 'floor_slabs' and 'complete_model'.

## FP03-007

The action 'split_intersections' was executed with work_order_id 'floor-plan-FP03-training-R01', adding 'split_axes' to available_outputs. This consumed 1 call and 1 work unit, reducing remaining_calls from 11 to 10 and work_units from 9 to 8. The operation succeeded (processing_completed), confirming 'split_axes' as a valid output. Pre-call inventory included ['assembled_plan','east_metric','source_sheets','wall_axes','west_metric'], post-call inventory added 'split_axes'.

## FP03-008

The action 'extract_wall_axes' was executed with work_order_id 'floor-plan-FP03-training-R01', adding 'wall_axes' to available_outputs. This reduced remaining_calls by 1 (to 11) and work_units by 1 (to 9). The operation status is processing_completed, with no failures or resource depletion. The inventory now includes 'wall_axes' alongside existing outputs like 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric'. This step is prerequisite for subsequent operations like 'resolve_door_positions' or 'cut_openings', but no submission occurred yet.

## FP03-009

The action 'build_wall_footprints' was executed with work_order_id 'floor-plan-FP03-training-R02', adding 'wall_footprints' to available_outputs. This consumed 1 remaining_call and 1 work_unit, transitioning the operation_status to 'processing_completed'. Pre-call inventory included 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric', with no prior 'wall_footprints'. The operation succeeded without irreversible failure, aligning with the recorded state_diff and feedback metrics.

## FP03-010

The action 'weld_endpoints' was executed with work_order_id 'floor-plan-FP03-training-R01', producing 'wall_network' and consuming 1 call and 1 work unit. This added 'wall_network' to available_outputs, reducing remaining_calls from 10 to 9 and work_units from 8 to 7. The operation succeeded without irreversible failure, aligning with consistent outcomes across 12 cases where 'weld_endpoints' generated 'wall_network' from shared pre-call inventories containing 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', and 'west_metric'.

## FP03-011

Extrude walls to generate full-height wall solids.

**Action**: `extrude_walls` with `work_order_id`="floor-plan-FP03-training-R02".
**Immediate Effect**: Added `wall_solids` to available_outputs; remaining_calls decreased by 1 (12→11), work_units decreased by 1 (10→9). Pre-call inventory included `assembled_plan`, `east_metric`, `wall_footprints`, `wall_network`, and `west_metric`. This processing succeeded due to the presence of required wall footprints and network, aligning with the shared starting_stock across cases. Hypothesis: The operation status `processing_completed` is predicted when `wall_footprints` and `wall_network` are present, as observed in 5/7 cases. Resource costs (1 work unit) and call count reduction confirm the action's execution without prerequisites missing.

## FP03-012

The action 'cut_openings' was executed with work_order_id 'floor-plan-FP03-training-R02', producing 'walls_with_openings' and consuming 1 work unit and 1 call. This operation successfully added 'walls_with_openings' to available_outputs, reducing remaining_calls from 9 to 8 and work_units from 7 to 6. The processing status was 'processing_completed', confirming the wall openings were scheduled and executed as required for deliverables like 'walls_with_openings' and 'complete_model'.

## FP03-013

calibrate_west_sheet was executed with work_order_id: floor-plan-FP03-training-R01. The action added 'west_metric' to available_outputs, consumed 1 remaining_call and 1 work_unit. Pre-call inventory included ['east_metric', 'source_sheets'], post-call inventory includes ['east_metric', 'source_sheets', 'west_metric']. Operation status: processing_completed. No failures or voids recorded.
