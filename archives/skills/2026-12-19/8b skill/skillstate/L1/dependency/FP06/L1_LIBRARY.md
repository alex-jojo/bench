# L1 Skill Library

## FP06-001

trace_rooms failed due to missing prerequisites, voiding the candidate and ending the work order. The action consumed one call and one work unit, reducing remaining calls from 9 to 8 and work units from 7 to 6. The required output 'walls_with_openings' was not produced, and all available outputs were removed from the inventory. The failure suggests unmet dependencies despite having 'wall_network' and other intermediate products. Hypothesis: The 'trace_rooms' operation required additional inputs not present in the pre-call inventory, such as 'room_boundaries' or 'door_positions', which were absent despite being listed in starting_stock or prior processing outputs.

## FP06-002

The action 'stitch_sheets' was executed with work_order_id 'floor-plan-FP06-training-R08', producing 'assembled_plan' and consuming 1 call and 1 work unit. The inventory added 'assembled_plan' to available_outputs, replacing the pre-call state of ['source_sheets'] with ['assembled_plan', 'source_sheets']. Processing status: processing_completed. No failures or voids recorded. The required_output 'walls_with_openings' remains unmet, pending subsequent operations.

## FP06-003

resolve_door_positions was executed across multiple work orders (R01-R17), adding 'door_positions' to available_outputs in all cases. The action consumed 1 call and 1 work unit, consistently producing the required output for subsequent publishing steps. While 6/11 publications succeeded, 5 failed due to missing prerequisites like 'walls_with_openings' or 'floor_slabs', highlighting dependency gaps in parallel workflows.

## FP06-004

The action 'build_floor_slabs' was executed across multiple work orders (R02, R04, R09, R10, R12, R14, R16, R20), adding 'floor_slabs' to available_outputs in all cases. This required 1 work unit and consumed 1 remaining call per invocation. Pre-call inventory consistently included 'assembled_plan', 'metric_mosaic', and other foundational outputs, with 'floor_slabs' absent before processing. The operation succeeded in all instances, enabling subsequent publication of floor slabs (R02, R12) or complete models (R10, R14, R16, R20).

## FP06-005

The action 'calibrate_mosaic' with argument binding {"work_order_id": "floor-plan-FP06-training-R01"} resulted in the processing_completed status. The immediate effect added 'metric_mosaic' to available_outputs, decreased remaining_calls by 1, and reduced work_units by 1. This outcome aligns with the hypothesis that calibrating the assembled_plan produced the metric_mosaic output, as evidenced by the pre-call inventory containing 'assembled_plan' and the post-action state including 'metric_mosaic'.

## FP06-006

trace_rooms was executed with work_order_id: floor-plan-FP06-training-R02, adding 'room_boundaries' to available_outputs. This operation consumed 1 call and 1 work unit, reducing remaining_calls from 10 to 9 and work_units from 8 to 7. The action successfully produced 'room_boundaries' as a prerequisite for subsequent deliverables like floor_slabs and complete_model, while maintaining the inventory state of other outputs like assembled_plan, metric_mosaic, and wall_network.

## FP06-007

The action 'split_intersections' was executed with work_order_id 'floor-plan-FP06-training-R01', producing 'split_axes' and consuming 1 call and 1 work unit. The immediate effect added 'split_axes' to available_outputs, reducing remaining_calls to 11 and work_units to 9. This outcome is consistent across multiple cases (R01-R11), where 'split_intersections' successfully generated 'split_axes' as a required intermediate output for subsequent processing steps like wall network formation and door position resolution. The hypothesis is that 'split_intersections' completes successfully when 'wall_axes' exists in the inventory, which it does pre-call, and no prerequisites are missing.

## FP06-008

The action 'extract_wall_axes' was executed with work_order_id 'floor-plan-FP06-training-R01', producing 'wall_axes' and consuming 1 call and 1 work unit. The immediate effect added 'wall_axes' to available_outputs, reducing remaining_calls from 13 to 12 and work_units from 11 to 10. This operation succeeded across multiple cases (R01-R05), confirming 'wall_axes' as a valid output without prerequisites or failures. The pre-call inventory ['assembled_plan', 'metric_mosaic', 'source_sheets'] directly enabled this processing, with no missing dependencies or repeated operations. The hypothesis is that 'extract_wall_axes' requires only the initial stock and no additional artifacts, as all cases showed consistent success with the same inputs.

## FP06-009

The action 'build_wall_footprints' was executed across multiple work orders (R02-R20), adding 'wall_footprints' to available_outputs. Each call consumed 1 work unit and 1 remaining call, reducing resources accordingly. The immediate effect was the addition of 'wall_footprints' without removals, confirming successful processing. This step is critical for subsequent tasks like 'cut_openings' and 'publish', but submission requires all deliverables (e.g., 'floor_slabs', 'walls_with_openings') to be in inventory. Resource costs and output changes are tracked per work order, with no irreversible failures observed.

## FP06-010

The action 'weld_endpoints' with work_order_id 'floor-plan-FP06-training-R01' successfully joined coincident endpoints into a wall network, producing 'wall_network'. This operation consumed 1 call and 1 work unit, adding 'wall_network' to available_outputs while maintaining the inventory of other outputs like 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', and 'wall_axes'. The operation status is 'processing_completed', and no errors were recorded.

## FP06-011

The action 'extrude_walls' was executed across multiple work orders (R03, R05, R11, R13, R15, R16, R17, R18, R19, R20), producing 'wall_solids' in all cases. This added 'wall_solids' to the available_outputs list, reducing remaining_calls by 1 and work_units by 1 per case. The operation succeeded (processing_completed) in all instances, but publication outcomes varied (accepted/rejected) based on downstream requirements. The prerequisite 'wall_solids' is now confirmed in the inventory, enabling subsequent steps like 'cut_openings' or 'build_floor_slabs' where needed.

## FP06-012

The action 'cut_openings' was executed with work_order_id 'floor-plan-FP06-training-R03', producing 'walls_with_openings' by cutting scheduled openings in wall solids. This operation consumed 1 work unit and 1 call, adding 'walls_with_openings' to available_outputs while preserving prior outputs like 'assembled_plan', 'door_positions', and 'wall_solids'. The pre-call inventory included these assets, enabling the successful processing step without prerequisite failures.
