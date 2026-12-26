# L1 Skill Library

## FP02-001

The action 'stitch_sheets' was executed with work_order_id 'floor-plan-FP02-training-R10', producing the output 'assembled_plan' and consuming 1 call and 1 work unit. The pre-call inventory included 'source_sheets', and the operation succeeded, adding 'assembled_plan' to available_outputs. The publish submission later failed (publication_rejected), but this is a separate step. Hypothesis: The presence of 'source_sheets' in the pre-call inventory enabled the successful stitching, leading to 'assembled_plan' as a required intermediate for subsequent processing.

## FP02-002

The action 'resolve_door_positions' was executed, adding 'door_positions' to available_outputs. It consumed 1 call and 1 work unit, transitioning the state from 'processing_completed' to 'processing_completed' with no removed outputs. The pre-call inventory included 'assembled_plan', 'metric_mosaic', 'source_sheets', and other dependencies, enabling the successful generation of 'door_positions' without prerequisite failures. Hypothesis: The presence of 'assembled_plan' and 'metric_mosaic' in the pre-call inventory, combined with sufficient work units and calls, predicted the operation's success.

## FP02-003

build_floor_slabs with work_order_id 'floor-plan-FP02-training-R05' successfully added 'floor_slabs' to available_outputs, reducing work_units by 1 and remaining_calls by 1. The pre-call inventory included 'assembled_plan', 'metric_mosaic', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and the action's success was confirmed by the post-call inventory containing 'floor_slabs'.

## FP02-004

calibrate_mosaic was executed with work_order_id floor-plan-FP02-training-R01, producing metric_mosaic. The action succeeded, adding metric_mosaic to available_outputs while consuming 1 call and 1 work unit. Pre-call inventory included assembled_plan and source_sheets, which satisfied the action's prerequisites. The hypothesis is that the presence of assembled_plan and source_sheets enabled successful calibration, as evidenced by the processing_completed status and metric_mosaic's addition to the inventory.

## FP02-005

Identify room boundaries and generate room_boundaries output

## FP02-006

split_intersections was executed with work_order_id 'floor-plan-FP02-training-R01', producing 'split_axes' and consuming 1 call/work unit. The action succeeded due to pre-existing inputs ['assembled_plan','metric_mosaic','source_sheets','wall_axes'], adding 'split_axes' to available_outputs while maintaining required outputs for other work orders. Hypothesis: The operation completed successfully because all prerequisite outputs were confirmed in the inventory before the call, as evidenced by the added 'split_axes' and reduced resource counts in the state_diff.

## FP02-007

extract_wall_axes with work_order_id floor-plan-FP02-training-R01, floor-plan-FP02-training-R03, floor-plan-FP02-training-R08, floor-plan-FP02-training-R10, floor-plan-FP02-training-R11

Immediate effect: Added output 'wall_axes' to available_outputs; remaining_calls decreased by 1 (from 14 to 13), work_units decreased by 1 (from 12 to 11). Operation status: processing_completed. Pre-call inventory included 'assembled_plan', 'metric_mosaic', 'source_sheets'; post-call inventory includes 'wall_axes' in all cases. No removed outputs. Processing succeeded in all member cases.

## FP02-008

The action 'build_wall_footprints' was executed with work_order_id 'floor-plan-FP02-training-R02', adding 'wall_footprints' to available_outputs. This consumed 1 remaining_call and 1 work_unit, reducing totals to 11 and 9 respectively. Pre-call inventory included ['assembled_plan','metric_mosaic','source_sheets','split_axes','wall_axes','wall_network'], with no prior 'wall_footprints'. The operation succeeded (processing_completed) without irreversible failure, aligning with 7/11 cases where this action added 'wall_footprints' under similar resource deltas.

## FP02-009

The action 'weld_endpoints' was executed across multiple work orders, successfully producing the 'wall_network' output in all cases. This operation consumed one call and one work unit, adding 'wall_network' to the available_outputs list. However, subsequent publication attempts for deliverables like 'door_positions', 'floor_slabs', and 'complete_model' yielded mixed results: some were accepted (e.g., R01, R05, R11) while others were rejected (e.g., R02, R03, R07). The immediate effect was the consistent creation of 'wall_network', but final deliverable acceptance depended on additional steps not captured in this action.

## FP02-010

The action 'extrude_walls' was executed across multiple work orders (R02, R06, R08, R12, R14, R16, R17, R18, R20), producing the output 'wall_solids' in each case. This operation consumed one work unit and one call, adding 'wall_solids' to the available_outputs list while reducing remaining_calls and work_units. The action succeeded in all instances, with no irreversible failures recorded, confirming its validity as a completed processing step.

## FP02-011

The action 'cut_openings' was executed with work_order_id 'floor-plan-FP02-training-R02' (and others), producing 'walls_with_openings' and consuming 1 call and 1 work unit. This added 'walls_with_openings' to available_outputs, completing processing for wall openings. The operation succeeded across multiple cases, though publication outcomes varied (accepted/rejected) depending on target deliverables. Pre-call inventory included 'wall_solids', 'door_positions', and other foundational outputs. The action's effect was confirmed in all cases without irreversible failure.
