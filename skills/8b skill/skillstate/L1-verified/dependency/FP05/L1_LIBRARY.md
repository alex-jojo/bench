# L1 Skill Library

## FP05-001

The 'trace_rooms' action was executed but resulted in a 'candidate_void' status, indicating failure to produce the required 'room_boundaries' output. The pre-call inventory included ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric'], which remained unchanged. The action consumed 1 call and 1 work unit, leaving 9 remaining calls and 7 work units. The failure suggests missing prerequisites or incorrect dependencies, as the operation did not generate the expected output for the 'walls_with_openings' deliverable.

## FP05-002

stitch_sheets with work_order_id floor-plan-FP05-training-R01

Immediate effect: processing_completed, added assembled_plan to available_outputs, remaining_calls decreased by 1 (to 12), work_units decreased by 1 (to 10). Pre-call inventory: east_metric, source_sheets, west_metric. Resource cost: 1 call, 1 work unit. Hypothesis: The action succeeded due to presence of east_metric, source_sheets, and west_metric in pre-call inventory, and no irreversible failures recorded.

## FP05-003

The action `resolve_door_positions` was executed across multiple work orders, adding the output `door_positions` to the available inventory. This operation consumed one call and one work unit, reducing remaining calls and work units by 1 in each case. The `door_positions` output was not present in the pre-call inventory for any of the cases (e.g., `R01`, `R03`, `R04`, etc.), but was successfully generated and added to `available_outputs` post-execution. The operation status was consistently `processing_completed`, with no failures recorded. The inventory before the call included items like `assembled_plan`, `east_metric`, `source_sheets`, and others, but `door_positions` was newly introduced as a result of this action.

## FP05-004

The action 'calibrate_east_sheet' was executed with work_order_id 'floor-plan-FP05-training-R05' (and others), producing 'east_metric' and consuming 1 call and 1 work unit. The inventory added 'east_metric' to available_outputs, reducing remaining_calls from 14 to 13 and work_units from 12 to 11. Prerequisites 'source_sheets' and 'west_metric' were confirmed in starting_stock. No failures recorded; processing_completed status indicates successful calibration of the east fragment.

## FP05-005

The action 'build_floor_slabs' with work_order_id 'floor-plan-FP05-training-R02' successfully added 'floor_slabs' to available_outputs, reducing remaining_calls by 1 and work_units by 1, with processing_completed status and no errors.

## FP05-006

The action 'trace_rooms' was executed with work_order_id 'floor-plan-FP05-training-R02', adding 'room_boundaries' to available_outputs. This consumed 1 call and 1 work unit, transitioning from 9 remaining_calls to 8 and 7 work_units to 6. The operation_status was 'processing_completed', confirmed across multiple cases (R02, R04, R08, R09, R12, R16, R18) where 'room_boundaries' was consistently added post-execution, with no prior inventory of this output. The prerequisite 'assembled_plan' was present in all pre-call inventories, enabling the action's success.

## FP05-007

The action 'split_intersections' was executed with work_order_id 'floor-plan-FP05-training-R01', producing 'split_axes' and consuming 1 call and 1 work unit. The immediate effect added 'split_axes' to available_outputs, reduced remaining_calls from 11 to 10, and decreased work_units from 9 to 8. This processing_completed status was observed across multiple cases, confirming the operation's success without prerequisite inference.

## FP05-008

extract_wall_axes executed across multiple work orders, adding 'wall_axes' to available_outputs and consuming 1 call and 1 work unit. The action succeeded in all cases, with 'wall_axes' becoming a confirmed output in the inventory post-processing.

## FP05-009

The action 'build_wall_footprints' was executed successfully in 10 out of 11 cases, adding 'wall_footprints' to available_outputs and consuming 1 work unit. It consistently transitioned the operation status to 'processing_completed' when called with a valid work_order_id. The pre-call inventory always included 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric', with 'wall_footprints' absent before the action. One case showed uncertainty where the prediction was null despite expecting 'processing_completed', leaving the exact prerequisites for successful execution partially unobserved. The action's output aligns with its purpose of constructing wall footprints in the floor-plan model, but the exact input dependencies remain unspecified in the evidence.

## FP05-010

The action 'weld_endpoints' was executed with work_order_id 'floor-plan-FP05-training-R01', producing 'wall_network' and consuming 1 work unit and 1 call. This added 'wall_network' to available_outputs, reducing remaining_calls from 10 to 9 and work_units from 8 to 7. The operation_status is processing_completed, with no failures or resource depletion. Pre-call inventory included ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'west_metric'], and the output 'wall_network' was successfully generated as a prerequisite for subsequent tasks like 'cut_openings' and 'resolve_door_positions'.

## FP05-011

extrude_walls with work_order_id floor-plan-FP05-training-R03

Immediate effect: Added 'wall_solids' to available_outputs, consumed 1 call and 1 work unit. Operation status: processing_completed. Pre-call inventory included 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', 'west_metric'. Hypothesis: The action succeeded because required inputs were present, producing 'wall_solids' as specified. No failures or voids recorded.

## FP05-012

cut_openings was executed with work_order_id 'floor-plan-FP05-training-R03', producing 'walls_with_openings' and consuming 1 call/work unit. The immediate effect added 'walls_with_openings' to available_outputs, reducing remaining_calls from 10 to 9 and work_units from 8 to 7. This action succeeded based on pre-existing inventory containing 'door_positions', 'wall_solids', and 'split_axes', which were required prerequisites. The hypothesis predicts processing completion when 'cut_openings' is applied to a state with these inputs, as observed in all 6 cases.

## FP05-013

The action 'calibrate_west_sheet' with work_order_id 'floor-plan-FP05-training-R01' successfully produced 'west_metric', adding it to available_outputs. This operation consumed 1 call and 1 work unit, reducing remaining_calls to 13 and work_units to 11. The state confirmed 'processing_completed' with no failures, and 'west_metric' became a confirmed inventory item for subsequent processing.
