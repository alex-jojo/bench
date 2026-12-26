# L1 Skill Library

## FP06-001

trace_rooms with work_order_id floor-plan-FP06-training-R08 resulted in candidate_void status. The action removed available_outputs ['assembled_plan','metric_mosaic','source_sheets','split_axes','wall_axes','wall_network'], ended the work_order_ended flag, and voided the candidate_voided flag. Resource costs decreased by 1 work_unit and 1 remaining_call. The operation failed without explicit prerequisite failure, leaving the required_output 'walls_with_openings' unproduced.

## FP06-002

stitch_sheets was executed with work_order_id 'floor-plan-FP06-training-R08'. The action successfully produced 'assembled_plan' by registering the two drawing fragments in a common frame. This added 'assembled_plan' to the available_outputs, consumed 1 call and 1 work unit. The pre-call inventory contained 'source_sheets' (starting_stock), which was retained. The operation_status is processing_completed with no failures. The required_output 'walls_with_openings' remains unmet, requiring subsequent processing. Inventory changes: added 'assembled_plan', removed none. Resource costs: 1 call, 1 work unit.

## FP06-003

resolve_door_positions was executed across multiple work orders (R01-R17), adding 'door_positions' to available_outputs in all cases. The action consumed 1 work unit and 1 call, reducing remaining_calls and work_units by 1. Pre-call inventory included 'assembled_plan', 'metric_mosaic', 'source_sheets', and other intermediate outputs like 'split_axes' or 'wall_network' depending on the work_order. The operation_status was 'processing_completed' in all instances, with no failures recorded. The output 'door_positions' became available in all affected work orders, enabling subsequent publication steps for deliverables like 'complete_model' or 'walls_with_openings'.

## FP06-004

The action 'build_floor_slabs' was executed across multiple work orders (e.g., 'floor-plan-FP06-training-R02', 'floor-plan-FP06-training-R12'), producing 'floor_slabs' and adding it to available_outputs. This operation consumed 1 work unit and reduced remaining_calls by 1, with processing status 'processing_completed' in all cases. The output 'floor_slabs' became available in 8/8 cases, enabling subsequent publication in 5/8 work orders (e.g., R02, R12) with 'publication_accepted', while 3 cases (R04, R09, R20) had mixed outcomes. The inventory now includes 'floor_slabs' alongside existing outputs like 'assembled_plan', 'metric_mosaic', and 'walls_with_openings', supporting deliverables such as 'complete_model' and 'floor_slabs'.

## FP06-005

The action 'calibrate_mosaic' with argument binding {"work_order_id": "floor-plan-FP06-training-R01"} processed successfully, adding 'metric_mosaic' to available_outputs. Pre-call inventory included 'assembled_plan' and 'source_sheets'; post-call inventory includes 'assembled_plan', 'metric_mosaic', and 'source_sheets'. Resource costs: -1 call, -1 work unit. Hypothesis: The calibration operation succeeded due to the presence of 'assembled_plan' and sufficient work units, producing 'metric_mosaic' as expected.

## FP06-006

trace_rooms

## FP06-007

The action 'split_intersections' was executed with work_order_id 'floor-plan-FP06-training-R01', producing 'split_axes' and consuming 1 call and 1 work unit. This operation added 'split_axes' to the available_outputs, which previously included 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'wall_axes'. The processing completed successfully, with no irreversible failures, and the inventory now includes the newly added output. The action's effect aligns with the prerequisite inventory and resource availability, as evidenced by the state_diff and observations.

## FP06-008

extract_wall_axes was executed with work_order_id: floor-plan-FP06-training-R01. The action added 'wall_axes' to available_outputs, consumed 1 work unit and 1 call. Feedback showed process_score: 0.333 and reward: 1. Pre-call inventory included ['assembled_plan','metric_mosaic','source_sheets'], post-call inventory added 'wall_axes'. This operation succeeded without prerequisites or failures, aligning with 4/5 cases showing identical state_diff patterns. The hypothesis is that wall axes extraction depends on assembled_plan and metric_mosaic, with no missing inputs detected in pre-call inventory.

## FP06-009

The action 'build_wall_footprints' was executed across multiple work orders (R02-R20), adding 'wall_footprints' to the available_outputs in all cases. This operation consumed 1 work unit and 1 call, reducing remaining resources accordingly. The output 'wall_footprints' became a prerequisite for subsequent tasks like extruding walls or cutting openings, as evidenced by its presence in post-action inventories. All instances showed 'processing_completed' status with no irreversible failures, confirming its reliability as a foundational step in the workflow.

## FP06-010

weld_endpoints with arguments {"work_order_id":"floor-plan-FP06-training-R01"} produced "wall_network" (added to available_outputs), consumed 1 work unit and 1 call. Pre-call inventory included assembled_plan, metric_mosaic, source_sheets, split_axes, wall_axes. Hypothesis: Presence of wall_axes and split_axes in available_outputs, combined with sufficient work_units (≥10) and remaining_calls (≥11) predicts successful processing of weld_endpoints to generate wall_network.

## FP06-011

The action 'extrude_walls' was executed, producing 'wall_solids' and reducing work units and remaining calls. This output became a prerequisite for subsequent steps like 'cut_openings' and 'publish', though publication outcomes varied. The hypothesis is that 'wall_solids' presence enables 'walls_with_openings' and 'complete_model' delivery, but missing dependencies or resource constraints in some cases led to publication rejections.

## FP06-012

The action 'cut_openings' with work_order_id 'floor-plan-FP06-training-R03' successfully produced 'walls_with_openings', adding it to available_outputs. This operation consumed 1 work unit and 1 call, reducing remaining_calls from 8 to 7 and work_units from 6 to 5. The output 'walls_with_openings' is now confirmed in the inventory, fulfilling prerequisites for subsequent steps like wall openings validation or model completion.
