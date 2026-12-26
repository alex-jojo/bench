# L1 Skill Library

## FP02-001

The action 'stitch_sheets' was executed with work_order_id 'floor-plan-FP02-training-R10', producing 'assembled_plan' and consuming 1 call and 1 work unit. The pre-call inventory contained ['source_sheets'], and the post-call inventory added 'assembled_plan' while retaining 'source_sheets'. Processing completed successfully without voiding the candidate, leaving remaining_calls at 13 and work_units at 11. The operation's status is 'processing_completed', with no failures or resource depletion detected.

## FP02-002

The action 'resolve_door_positions' was executed, adding 'door_positions' to available_outputs across multiple work orders. This processing step successfully located scheduled openings in model coordinates, consuming 1 call and 1 work unit. The operation status was 'processing_completed' in all cases, with no irreversible failures, though publication outcomes varied. The key immediate effect was the addition of 'door_positions' to the inventory, enabling subsequent deliverables like 'complete_model' and 'walls_with_openings' in eligible work orders.

## FP02-003

The action 'build_floor_slabs' was executed with work_order_id 'floor-plan-FP02-training-R05', adding 'floor_slabs' to available_outputs. This operation consumed 1 work unit and 1 call, reducing remaining_calls from 12 to 11 and work_units from 10 to 9. The hypothesis is that the presence of required inputs ('assembled_plan', 'metric_mosaic', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network') and valid work_order_id enabled successful processing, as evidenced by the added 'floor_slabs' and resource deltas in the state_diff.

## FP02-004

calibrate_mosaic with work_order_id floor-plan-FP02-training-R01

Immediate effect: Added metric_mosaic to available_outputs, consumed 1 call and 1 work unit. Pre-call inventory: assembled_plan, source_sheets. Post-call inventory: assembled_plan, metric_mosaic, source_sheets. Processing succeeded for R01 (publication_accepted) but failed for R10 (publication_rejected). Hypothesis: The presence of assembled_plan and source_sheets in pre-call inventory enables metric_mosaic creation, but missing door_positions or wall_axes in R10's inventory caused rejection. Processing status depends on complete starting_stock and correct tool application.

## FP02-005

trace_rooms was executed with work_order_id 'floor-plan-FP02-training-R05', producing 'room_boundaries' and consuming 1 call and 1 work unit. The action successfully added 'room_boundaries' to available_outputs, which was later used in submission for 'floor_slabs' (accepted) and 'complete_model' (accepted).

## FP02-006

The action 'split_intersections' was executed with work_order_id 'floor-plan-FP02-training-R01', adding 'split_axes' to available_outputs. This processing step consumed 1 call and 1 work unit, reducing remaining_calls from 12 to 11 and work_units from 10 to 9. The operation_status is 'processing_completed', confirming successful splitting of axes at crossings. This output is critical for resolving door positions and advancing wall modeling tasks, as evidenced by its inclusion in subsequent publish attempts for 'door_positions' and 'walls_with_openings'.

## FP02-007

extract_wall_axes was executed with work_order_id 'floor-plan-FP02-training-R01'. The action added 'wall_axes' to available_outputs, consumed 1 call and 1 work unit. Pre-call inventory included ['assembled_plan','metric_mosaic','source_sheets'], post-call inventory includes ['assembled_plan','metric_mosaic','source_sheets','wall_axes']. The operation_status is processing_completed with no removed outputs. This aligns with 5 cases showing consistent state_diff patterns and feedback rewards across multiple work orders.

## FP02-008

The action 'build_wall_footprints' was executed with work_order_id 'floor-plan-FP02-training-R02', adding 'wall_footprints' to available_outputs. This operation consumed 1 call and 1 work unit, reducing remaining_calls from 12 to 11 and work_units from 10 to 9. The immediate effect confirmed 'processing_completed' status, with no failures or resource depletion, while preserving prerequisite outputs like 'assembled_plan', 'metric_mosaic', and 'wall_network' from the pre-call inventory.

## FP02-009

The 'weld_endpoints' action successfully generated the 'wall_network' output, consuming 1 work unit and 1 call, while maintaining consistency across multiple work orders. This operation joined coincident endpoints into a wall network, a critical prerequisite for subsequent wall-related tasks.

## FP02-010

The action 'extrude_walls' was executed across multiple work orders (e.g., floor-plan-FP02-training-R02, R06, R08, etc.), producing the output 'wall_solids' in all cases. The immediate effect added 'wall_solids' to available_outputs, reduced remaining_calls by 1, and consumed 1 work unit. All instances showed 'processing_completed' status, with no failures or voids, confirming the tool's successful execution across diverse contexts. The inventory now includes 'wall_solids' alongside existing outputs like 'assembled_plan', 'metric_mosaic', and 'split_axes', supporting subsequent tasks like 'cut_openings' or 'publish'.

## FP02-011

The action 'cut_openings' was executed with work_order_id 'floor-plan-FP02-training-R02' (and others), producing 'walls_with_openings' and reducing remaining_calls by 1 and work_units by 1. This operation completed successfully, adding 'walls_with_openings' to available_outputs while maintaining the integrity of prior processing steps. The action's effect was consistent across cases, with no irreversible failures reported.
