# L1 Skill Library

## FP01-001

The action 'stitch_sheets' was executed with work_order_id 'floor-plan-FP01-training-R01', producing 'assembled_plan' by combining 'east_metric', 'source_sheets', and 'west_metric'. This operation consumed 1 call and 1 work unit, reducing remaining_calls to 12 and work_units to 10. The hypothesis is that the availability of the three metric sheets enabled successful registration of fragments, as evidenced by the added 'assembled_plan' in the inventory. Publication acceptance for 'door_positions' and 'floor_slabs' in other cases suggests this step was a prerequisite for downstream deliverables.

## FP01-002

The action 'resolve_door_positions' was executed with work_order_id 'floor-plan-FP01-training-R01', successfully producing 'door_positions' and reducing remaining_calls by 1 and work_units by 1. This operation added 'door_positions' to available_outputs, confirming its completion without failure. The inventory now includes 'door_positions', while resources are depleted accordingly, aligning with the processing rules.

## FP01-003

Calibrate the east fragment to produce east_metric, consuming 1 call and 1 work unit. The action added 'east_metric' to available_outputs, reducing remaining_calls to 13 and work_units to 11. This processing step was successfully completed without failure, with no outputs removed or replaced.

## FP01-004

The action 'build_floor_slabs' was executed across multiple work orders (R02, R04, R08, R09, R10, R12, R20), adding 'floor_slabs' to available_outputs in all cases. Each call consumed 1 work unit and 1 remaining call, reducing work_units and remaining_calls by 1. Immediate effects included 'processing_completed' status with 'floor_slabs' added to inventory. Publication outcomes varied: R02, R12, R20 were accepted (publication_accepted), while R04, R08 were rejected (publication_rejected), and R09, R10 were accepted. The action's prerequisite 'floor_slabs' was consistently produced, but publication success depended on additional outputs like 'walls_with_openings' or 'complete_model' being present in the inventory.

## FP01-005

The action 'trace_rooms' was executed with work_order_id 'floor-plan-FP01-training-R02', producing 'room_boundaries' and consuming 1 call and 1 work unit. This added 'room_boundaries' to available_outputs, enabling subsequent deliverables like 'floor_slabs' (published successfully) while maintaining resource counts (work_units: 6, remaining_calls: 8). The hypothesis is that 'room_boundaries' in available_outputs, combined with valid work_order_id, ensures processing completion, as evidenced by 7/7 cases showing 'processing_completed' status before publication attempts.

## FP01-006

The action 'split_intersections' was executed with work_order_id 'floor-plan-FP01-training-R01', producing 'split_axes' and consuming 1 call and 1 work unit. The pre-call inventory included ['assembled_plan', 'east_metric', 'source_sheets', 'wall_axes', 'west_metric'], and the post-call inventory added 'split_axes'. This aligns with the tool's output and resource cost rules. Hypothesis: The presence of 'wall_axes' and sufficient work units (9 → 8) enabled successful processing, as observed in 12 cases with identical pre-call states.

## FP01-007

The action 'extract_wall_axes' was executed with work_order_id 'floor-plan-FP01-training-R01', adding 'wall_axes' to available_outputs. This operation consumed 1 call and 1 work unit, reducing remaining_calls from 12 to 11 and work_units from 10 to 9. The inventory now includes 'wall_axes', with no failures recorded. The prerequisite outputs 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric' were present, enabling successful processing. The operation_status is 'processing_completed', and no subsequent submissions were triggered for this step.

## FP01-008

The action 'build_wall_footprints' was executed across multiple work orders (R03, R05, R09, R13, R14, R15, R18), each time producing 'wall_footprints' and consuming 1 call and 1 work unit. It added 'wall_footprints' to available_outputs, reducing remaining_calls and work_units by 1 in each case. The operation status was 'processing_completed' in all instances, with no failures recorded. The action's effect was consistent across cases, though publication outcomes varied (accepted/rejected) depending on the target deliverable. The pre-call inventory included shared outputs like 'assembled_plan', 'wall_axes', and 'west_metric', with 'wall_footprints' being a newly added artifact in each execution.

## FP01-009

The action 'weld_endpoints' was executed with work_order_id 'floor-plan-FP01-training-R01' (and others), producing 'wall_network' and consuming 1 work unit and 1 call. This added 'wall_network' to available_outputs, which previously included ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'west_metric']. The operation succeeded (processing_completed) across all cases, with no failures or resource depletion noted. The prerequisite inventory was fully confirmed, and the output 'wall_network' is now available for subsequent processing or submission.

## FP01-010

The action 'extrude_walls' was executed with work_order_id 'floor-plan-FP01-training-R03', producing 'wall_solids' and consuming 1 call and 1 work unit. This operation added 'wall_solids' to available_outputs, reducing remaining_calls from 12 to 11 and work_units from 10 to 9. The processing completed successfully without irreversible failure, aligning with consistent outcomes across multiple cases where 'extrude_walls' generated the same output and resource adjustments.

## FP01-011

The action 'cut_openings' was executed with work_order_id 'floor-plan-FP01-training-R03', producing 'walls_with_openings'. This added the output to available_outputs, reduced remaining_calls by 1, and consumed 1 work unit. The operation succeeded (processing_completed), confirming the walls with openings are ready for subsequent steps like submission. The inventory now includes 'walls_with_openings' as a confirmed output, critical for completing the 'complete_model' deliverable.

## FP01-012

The action 'calibrate_west_sheet' was executed with work_order_id 'floor-plan-FP01-training-R01', producing 'west_metric' and consuming 1 work unit and 1 call. The pre-call inventory included 'east_metric' and 'source_sheets'; post-call, 'west_metric' was added to available_outputs. This operation succeeded without voiding the candidate, maintaining resource counts at 11 work units and 13 remaining calls. The output 'west_metric' is now available for subsequent processing steps.
