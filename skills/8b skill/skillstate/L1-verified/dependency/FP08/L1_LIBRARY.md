# L1 Skill Library

## FP08-001

Analyze the failure of 'resolve_door_positions' due to missing prerequisites. The action failed with 'candidate_void' status, indicating unresolved dependencies. The available_outputs before the call included 'wall_solids' and 'wall_network', but the required input 'walls_with_openings' (produced by 'cut_openings') was absent. This absence prevented the tool from locating door positions in model coordinates. The operation consumed 1 work unit and reduced remaining calls by 1, but the deliverable 'door_positions' was not generated. The failure suggests a missing prerequisite: 'cut_openings' must precede 'resolve_door_positions' to produce the necessary openings data for door positioning. Hypothesis: The action failed because 'walls_with_openings' was not present in the inventory, which is a direct prerequisite for resolving door positions in model coordinates.

## FP08-002

{"action": "trace_rooms", "arguments": {"work_order_id": "floor-plan-FP08-training-R06"}, "immediate_effect": {"operation_status": "candidate_void", "state_diff": [{"path": "/candidate_voided", "op": "changed", "before": false, "after": true}, {"path": "/remaining_calls", "op": "delta", "value": -1}, {"path": "/work_order_ended", "op": "changed", "before": false, "after": true}, {"path": "/work_units", "op": "delta", "value": -1}], "available_outputs": ["assembled_plan", "metric_mosaic", "source_sheets", "split_axes", "wall_axes", "wall_network"]}, "hypothesis": "The trace_rooms operation failed due to missing prerequisites in the pre-call inventory (e.g., room_boundaries or wall_network), leading to candidate_void status with 1 remaining call and 6 work units. The voided state removes all outputs from the inventory, including assembled_plan and metric_mosaic, as they were dependent on successful processing."}

## FP08-003

The action 'stitch_sheets' was executed with work_order_id 'floor-plan-FP08-training-R06', producing 'assembled_plan' by merging drawing fragments. This added 'assembled_plan' to available_outputs, consumed 1 call and 1 work unit, reducing remaining_calls to 13 and work_units to 11. The operation succeeded due to the presence of 'source_sheets' in the pre-call inventory, fulfilling the prerequisite for assembling the plan. Hypothesis: The action completed successfully because the required input 'source_sheets' was confirmed, and no prior processing conflicts existed in the inventory.

## FP08-004

The action 'resolve_door_positions' was executed with work_order_id 'floor-plan-FP08-training-R01', successfully generating 'door_positions' in model coordinates. This operation consumed 1 work unit and 1 call, reducing remaining_calls from 8 to 7 and work_units from 6 to 5. The output 'door_positions' was added to available_outputs, while no outputs were removed. The action's success is evidenced by the processing_completed status and the presence of required inputs like 'assembled_plan' and 'wall_axes' in the pre-call inventory. Hypothesis: The availability of 'assembled_plan' and 'wall_axes' in the inventory, combined with sufficient work units and calls, predicts the successful execution of 'resolve_door_positions' with the addition of 'door_positions'.

## FP08-005

The action 'build_floor_slabs' was executed with work_order_id 'floor-plan-FP08-training-R02', adding 'floor_slabs' to available_outputs. This completed processing, reducing remaining_calls by 1 and work_units by 1. The pre-call inventory included 'assembled_plan', 'metric_mosaic', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', and 'wall_network'. The operation succeeded, confirming 'floor_slabs' as a valid output. Hypothesis: The presence of required inputs and correct workflow steps predicts successful processing completion, as evidenced by the added 'floor_slabs' and resource deductions.

## FP08-006

The action 'calibrate_mosaic' with argument bindings {'work_order_id': 'floor-plan-FP08-training-R01'} processed successfully, adding 'metric_mosaic' to available_outputs. The pre-call inventory included ['assembled_plan', 'source_sheets'], and the operation consumed 1 call and 1 work unit, reducing remaining_calls to 13 and work_units to 11. The output 'metric_mosaic' is now confirmed, with no removals or failures recorded. This aligns with the processing_completed status and the observed state_diff, preserving prerequisites and intermediate outputs for subsequent steps.

## FP08-007

The action 'trace_rooms' was executed across multiple work orders, adding 'room_boundaries' to available_outputs in all cases. It consumed 1 work unit and 1 call per invocation, with no removals. Pre-call inventory included 'assembled_plan', 'metric_mosaic', and other foundational outputs, enabling successful processing. The hypothesis is that the presence of wall axes and network data (split_axes, wall_network) and sufficient work units (≥7) predicts 'processing_completed' status, as observed in 10/13 cases. Publication outcomes varied, but the action's completion was consistent with available resources and prerequisites.

## FP08-008

The action 'split_intersections' was executed across multiple work orders (R01-R18), adding 'split_axes' to available_outputs while consuming 1 call and 1 work unit. Pre-call inventory included 'wall_axes' in all cases, confirming its use as a prerequisite. The operation succeeded in all instances where 'wall_axes' was present, aligning with the hypothesis that 'split_intersections' requires 'wall_axes' and is predicted to succeed when this input exists. Immediate effect: 'split_axes' added, 'wall_axes' retained, resource costs applied.

## FP08-009

Extract wall axes from the plan to establish structural alignment, consuming 1 call and 1 work unit, adding 'wall_axes' to available outputs while maintaining other inventory integrity. This action is prerequisite for subsequent wall processing and opening localization tasks, evidenced by consistent execution across multiple work orders with identical resource impact and output generation patterns observed in all case outcomes. The operation's success is corroborated by the universal addition of 'wall_axes' and decrement of work units and calls in all instances, indicating no prerequisite conflicts or resource depletion anomalies across the observed scope. The hypothesis is that the presence of 'assembled_plan', 'metric_mosaic', and 'source_sheets' in the pre-call inventory enabled the successful execution of this operation without requiring additional inputs or encountering irreversible failures, as evidenced by the consistent processing_completed status and identical state changes across all cases.

## FP08-010

The action 'build_wall_footprints' was executed with work_order_id 'floor-plan-FP08-training-R01' (and others), adding 'wall_footprints' to available_outputs. This operation consumed 1 call and 1 work unit, reducing remaining_calls from 10 to 9 and work_units from 8 to 7. The processing completed successfully, with no irreversible failures, and 'wall_footprints' became a confirmed output in the inventory. The prerequisite inventory included 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', and 'wall_network', which were present before the call. The action's product 'wall_footprints' was not previously in the inventory, and no prior operations had produced it. The operation status is 'processing_completed', and the output is now available for subsequent steps.

## FP08-011

weld_endpoints was executed, producing 'wall_network' and consuming 1 call and 1 work unit. The action added 'wall_network' to available_outputs, reducing remaining_calls by 1 and work_units by 1. This processing step was successfully completed across all cases (R01-R18), with consistent state_diff showing 'wall_network' as a new available output. The operation_status remained 'processing_completed' with no irreversible failures, confirming the prerequisite for subsequent steps like cutting openings or publishing deliverables.

## FP08-012

The action 'extrude_walls' was executed, producing 'wall_solids' and consuming 1 work unit and 1 call. This added 'wall_solids' to the available_outputs, reducing remaining_calls from 14 to 13 and work_units from 12 to 11 across multiple work orders. The operation_status is 'processing_completed' with no failures, though publication outcomes varied (some accepted, others rejected) depending on the required_output and inventory completeness.

## FP08-013

The action 'cut_openings' was executed with work_order_id 'floor-plan-FP08-training-R03', adding 'walls_with_openings' to available_outputs. This reduced remaining_calls by 1 and work_units by 1. The operation succeeded (processing_completed) across multiple cases (R03, R05, R10, R13, R14, R16, R19, R20), consistently producing 'walls_with_openings' when inputs like 'door_positions' and 'wall_solids' were present. Failed attempts (R15) showed lower process scores but still added 'walls_with_openings', indicating the operation's dependency on prior steps like 'resolve_door_positions' and 'extrude_walls'.
