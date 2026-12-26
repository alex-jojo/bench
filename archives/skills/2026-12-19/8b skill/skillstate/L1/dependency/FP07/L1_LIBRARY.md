# L1 Skill Library

## FP07-001

resolve_door_positions failed due to missing prerequisite 'door_positions'. Action 'resolve_door_positions' with work_order_id 'floor-plan-FP07-training-R11' produced 'candidate_void' status. Pre-call inventory included ['assembled_plan','east_metric','source_sheets','split_axes','wall_axes','wall_network','west_metric'] but lacked 'door_positions' input. This voided the candidate, reducing remaining_calls by 1 and work_units by 1. The required_output 'door_positions' was not generated from available_outputs, which did not contain the necessary dependencies for this processing step.

## FP07-002

trace_rooms failed due to missing prerequisites. The action 'trace_rooms' resulted in a 'candidate_void' status, indicating the required inputs were absent. The pre-call inventory included ['assembled_plan','east_metric','source_sheets','split_axes','wall_axes','wall_network','west_metric'], but 'room_boundaries' (a prerequisite for 'walls_with_openings') was missing. This voided the candidate, reducing remaining_calls by 1 and work_units by 1. The operation could not proceed without the necessary outputs to identify room boundaries for accurate opening placement.

## FP07-003

The action 'stitch_sheets' was executed with work_order_id 'floor-plan-FP07-training-R01', producing 'assembled_plan' and consuming 1 call and 1 work unit. The pre-call inventory included 'east_metric', 'source_sheets', and 'west_metric', which enabled successful processing. The immediate effect added 'assembled_plan' to available_outputs, reducing remaining_calls to 13 and work_units to 11. Publication of 'floor_slabs' was accepted, while other targets like 'door_positions' and 'walls_with_openings' faced rejections due to missing dependencies such as 'room_boundaries' or 'wall_solids'. The hypothesis is that 'assembled_plan' alone sufficed for 'floor_slabs' acceptance, but other deliverables required additional outputs not yet available.

## FP07-004

resolve_door_positions

## FP07-005

calibrate_east_sheet with work_order_id: floor-plan-FP07-training-R05, floor-plan-FP07-training-R11, floor-plan-FP07-training-R15, floor-plan-FP07-training-R19

Immediate effect: Added 'east_metric' to available_outputs; remaining_calls decreased by 1 (from 14 to 13), work_units decreased by 1 (from 12 to 11). Pre-call inventory included 'source_sheets' (always present) and 'west_metric' (present in R11/R15/R19 but not R05). Processing completed without failure, producing 'east_metric' as required for all four work orders. Hypothesis: The presence of 'source_sheets' and successful calibration of east fragment (via calibrate_east_sheet) enabled 'east_metric' creation, satisfying prerequisites for subsequent operations like stitch_sheets or resolve_door_positions.

## FP07-006

The action 'build_floor_slabs' was executed successfully across multiple work orders (R01, R04, R09, R10, R13, R16, R18), adding the output 'floor_slabs' to available_outputs in each case. This operation consumed 1 work unit and reduced remaining calls by 1, with no failures recorded. The immediate effect included the exact output 'floor_slabs' being added, while no outputs were removed or replaced. Processing completed without irreversible failure, and the prerequisite inventory (e.g., 'assembled_plan', 'east_metric', 'west_metric') was confirmed as present in all pre-call states.

## FP07-007

The action 'trace_rooms' was executed with work_order_id 'floor-plan-FP07-training-R01', producing 'room_boundaries' and consuming 1 call and 1 work unit. The immediate effect added 'room_boundaries' to available_outputs, reducing remaining_calls from 9 to 8 and work_units from 7 to 6. This aligns with consistent outcomes across cases where 'trace_rooms' generated 'room_boundaries' as a required prerequisite for subsequent operations like 'build_floor_slabs' and 'resolve_door_positions'.

## FP07-008

split_intersections was executed across multiple work orders, producing 'split_axes' and consuming 1 call/work unit. The action added 'split_axes' to available_outputs across all cases, reducing remaining_calls and work_units by 1. Processing completed successfully with no failures, preserving prerequisite inventory and enabling subsequent operations like door position resolution and wall model completion.

## FP07-009

extract_wall_axes with work_order_id floor-plan-FP07-training-R01, floor-plan-FP07-training-R05, floor-plan-FP07-training-R07, floor-plan-FP07-training-R08, floor-plan-FP07-training-R11, floor-plan-FP07-training-R12, floor-plan-FP07-training-R15, floor-plan-FP07-training-R17, floor-plan-FP07-training-R19

Immediate effect: operation_status=processing_completed, added=["wall_axes"], removed=[], delta_remaining_calls=-1, delta_work_units=-1

Pre-call inventory: available_outputs=["assembled_plan","east_metric","source_sheets","west_metric"]

Hypothesis: The extraction of wall axes succeeded across all work orders due to shared starting_stock containing source_sheets and metric sheets, with no missing prerequisites or resource depletion detected in pre-call inventory.

## FP07-010

The action 'build_wall_footprints' was executed with work_order_id 'floor-plan-FP07-training-R01', resulting in the addition of 'wall_footprints' to available_outputs. This operation consumed 1 call and 1 work unit, achieving 'processing_completed' status. The inventory now includes 'wall_footprints', while other outputs like 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric' remain unchanged. No errors or voids were recorded, and the work_order_ended status remains false.

## FP07-011

The action 'weld_endpoints' was executed with work_order_id 'floor-plan-FP07-training-R01', producing 'wall_network' and consuming 1 call and 1 work unit. Immediate effect: 'wall_network' added to available_outputs, remaining_calls reduced from 11 to 10, work_units from 9 to 8. Prerequisites included 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'west_metric'. Hypothesis: Presence of wall axes and assembled plan enabled successful endpoint welding, predicting processing_completion based on shared inventory and tool compatibility.

## FP07-012

extrude_walls was executed with work_order_id 'floor-plan-FP07-training-R02'. The action added 'wall_solids' to available_outputs, consumed 1 work unit, and reduced remaining_calls by 1. Pre-call inventory included 'assembled_plan', 'wall_axes', 'wall_network', and 'west_metric' (among others), satisfying the tool's implicit prerequisite of wall axes and footprints. The operation succeeded without irreversible failure, producing the required wall solids for subsequent openings processing.

## FP07-013

The action 'cut_openings' was executed with work_order_id 'floor-plan-FP07-training-R02', producing 'walls_with_openings' and consuming 1 work unit and 1 call. The pre-call inventory included 'assembled_plan', 'door_positions', 'east_metric', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', 'wall_solids', and 'west_metric'. The operation succeeded, adding 'walls_with_openings' to available_outputs, reducing remaining_calls from 9 to 8 and work_units from 7 to 6. Hypothesis: The action succeeded because the required inputs were present in the pre-call inventory, and no irreversible failures occurred, as evidenced by the 'processing_completed' status and the addition of the output.

## FP07-014

The action 'calibrate_west_sheet' with work_order_id 'floor-plan-FP07-training-R05' successfully produced 'west_metric', reducing remaining_calls by 1 and work_units by 1. The pre-call inventory included 'east_metric' and 'source_sheets', and the post-call inventory added 'west_metric' without errors. This aligns with the observed processing_completed status and confirms the calibrator's output as a valid prerequisite for subsequent operations.
