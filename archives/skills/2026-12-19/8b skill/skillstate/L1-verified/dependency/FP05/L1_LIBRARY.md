# L1 Skill Library

## FP05-001

The action 'trace_rooms' was executed with work_order_id 'floor-plan-FP05-training-R10', resulting in a 'candidate_void' status. The pre-call inventory included ['assembled_plan','east_metric','source_sheets','split_axes','wall_axes','wall_network','west_metric'], but post-action, these outputs were removed. The operation consumed 1 work unit and reduced remaining calls by 1. The failure suggests missing prerequisites for room boundary identification, as 'walls_with_openings' (required_output) was not produced. The inventory loss and irreversible failure indicate the processing could not complete without additional inputs or corrected dependencies.

## FP05-002

The action `stitch_sheets` with work_order_id `floor-plan-FP05-training-R01` successfully produced `assembled_plan`, adding it to available_outputs. This consumed 1 call and 1 work unit, reducing remaining_calls to 12 and work_units to 10. Prerequisites included `east_metric`, `source_sheets`, and `west_metric` from starting_stock. The operation status is `processing_completed`, with no failures or voided candidates. The output `assembled_plan` is now confirmed in inventory, enabling subsequent steps like door-position resolution or wall-model refinement.

## FP05-003

The action 'resolve_door_positions' was executed with work_order_id 'floor-plan-FP05-training-R01', adding 'door_positions' to available_outputs. This consumed 1 call and 1 work unit, reducing remaining_calls from 9 to 8 and work_units from 7 to 6. The operation succeeded (processing_completed) as prerequisites like 'assembled_plan', 'east_metric', and 'source_sheets' were confirmed in the pre-call inventory. The hypothesis is that the presence of these inputs and correct tool usage ensures successful door position resolution, as evidenced by the added output and resource deductions across all 9 cases.

## FP05-004

calibrate_east_sheet with work_order_id floor-plan-FP05-training-R05 processed successfully, adding east_metric to available_outputs while consuming 1 call and 1 work unit. The operation status is processing_completed, with no immediate failure or voiding of the candidate. The action's effect is confirmed by the delta in remaining_calls and work_units, and the addition of east_metric to the inventory. The publication_rejected status in subsequent steps relates to submission, not this calibration step itself.

## FP05-005

The action 'build_floor_slabs' was executed with work_order_id 'floor-plan-FP05-training-R02', adding 'floor_slabs' to available_outputs. This reduced remaining_calls by 1 and work_units by 1. The operation succeeded, confirming 'floor_slabs' as a valid output. Prerequisites included existing outputs like 'assembled_plan' and 'east_metric', while 'wall_solids' and 'walls_with_openings' were absent but not required for this step. The hypothesis is that the presence of 'assembled_plan', 'east_metric', and 'room_boundaries' in the pre-call inventory, combined with the correct work_order_id, predicts successful processing completion.

## FP05-006

trace_rooms executed successfully, adding room_boundaries to available_outputs. Action: trace_rooms with work_order_id 'floor-plan-FP05-training-R02'. Immediate effect: added 'room_boundaries', removed none. Pre-call inventory lacked 'room_boundaries'; post-call inventory includes it. Resource costs: work_units -1, remaining_calls -1. Hypothesis: Presence of wall_network, wall_axes, and assembled_plan enabled successful room boundary extraction. Prerequisites met as evidenced by processing_completed status and absence of irreversible_failure.

## FP05-007

The action 'split_intersections' was executed with work_order_id 'floor-plan-FP05-training-R01', producing 'split_axes' and consuming 1 call and 1 work unit. The immediate effect added 'split_axes' to available_outputs, reducing remaining_calls to 10 and work_units to 8. This operation succeeded without prerequisites, as 'wall_axes' was already present in the inventory.

## FP05-008

The action 'extract_wall_axes' was executed on work_order_id 'floor-plan-FP05-training-R01', producing 'wall_axes' and consuming 1 remaining call and 1 work unit. This operation added 'wall_axes' to available_outputs, with no outputs removed or replaced. The status is processing_completed, confirming successful extraction of wall axes across the plan.

## FP05-009

The action 'build_wall_footprints' was executed with work_order_id 'floor-plan-FP05-training-R02', adding 'wall_footprints' to available_outputs. This consumed 1 call and 1 work unit, reducing remaining_calls from 10 to 9 and work_units from 8 to 7. The operation succeeded due to pre-existing inputs like 'assembled_plan', 'east_metric', and 'west_metric' in the inventory, fulfilling the tool's requirement to construct wall footprints without prerequisites. Hypothesis: The presence of assembled_plan and metric sheets in the inventory enabled successful wall footprint generation, as evidenced by the added output and resource deltas.

## FP05-010

The action 'weld_endpoints' was executed successfully, producing 'wall_network' and consuming 1 work unit and 1 call. The operation completed without failure, adding 'wall_network' to available_outputs while reducing remaining_calls and work_units as expected. All examples show consistent inventory changes and processing outcomes, with no counterexamples. The action's prerequisites (presumably 'split_axes' and 'wall_axes') were present in the inventory across all cases, though not explicitly stated in the tool's description. Uncertainty remains about direct dependencies not observed in the provided evidence.

## FP05-011

The action **extrude_walls** requires **wall_footprints**, **wall_axes**, and **wall_network** to produce **wall_solids**, consuming 1 work unit and 1 call. It succeeds as **processing_completed** when these inputs are present. The pre-call inventory must include these artifacts, and the operation status transitions to **processing_completed** with **wall_solids** added. Uncertainty remains about indirect dependencies not observed in the examples.

## FP05-012

The action 'cut_openings' was executed with work_order_id 'floor-plan-FP05-training-R03', adding 'walls_with_openings' to available_outputs. This consumed 1 call and 1 work unit, resulting in processing_completed status. The prerequisite 'wall_solids' and 'door_positions' were present in the pre-call inventory, enabling the successful creation of 'walls_with_openings'. Hypothesis: The presence of 'wall_solids' and 'door_positions' in the pre-call inventory (confirmed in all cases) predicts the successful addition of 'walls_with_openings' via 'cut_openings' processing.

## FP05-013

The action 'calibrate_west_sheet' was executed with work_order_id 'floor-plan-FP05-training-R01', producing 'west_metric' and consuming 1 call and 1 work unit. The pre-call inventory included 'east_metric' and 'source_sheets'; post-call, 'west_metric' was added to available_outputs. No prerequisites were missing, and the operation succeeded without failure. The hypothesis is that the west fragment's calibration completed successfully, enabling downstream processing reliant on 'west_metric'.
