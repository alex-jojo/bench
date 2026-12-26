# L1 Skill Library

## FP04-001

resolve_door_positions failed due to missing prerequisites. The action attempted to locate door openings but failed, resulting in a candidate_void status. The required input 'door_positions' was not generated, and the inventory lacked the necessary dependencies to complete the operation. The pre-call inventory included 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', and 'wall_network', but none of these directly supported the 'resolve_door_positions' tool's requirements. The failure suggests a missing prerequisite, such as unprocessed wall data or unaligned axes, which would prevent accurate door positioning. The voided candidate indicates the operation cannot proceed without resolving these gaps.

## FP04-002

The action 'stitch_sheets' with argument binding 'work_order_id': 'floor-plan-FP04-training-R08' successfully produced 'assembled_plan' by registering the two drawing fragments in a common frame. This operation consumed 1 call and 1 work unit, reducing remaining_calls from 14 to 13 and work_units from 12 to 11. The immediate effect added 'assembled_plan' to available_outputs while retaining 'source_sheets', confirming processing_completed status with no failures or voids. The hypothesis is that the presence of 'source_sheets' in the pre-call inventory and valid work_order_id enabled the successful execution of the stitching operation.

## FP04-003

The action 'resolve_door_positions' requires 'assembled_plan' and 'wall_network' in pre-call inventory to succeed. The counterexample shows failure when these prerequisites are absent, confirming their necessity. The original hypothesis was partially correct but omitted that these items are strictly required. The action adds 'door_positions' and consumes 1 work unit and call, with 'processing_completed' status when prerequisites are met. Uncertainty remains about whether additional inputs might be sufficient in some cases, but the evidence confirms these two outputs are essential.

## FP04-004

The action 'build_floor_slabs' was executed with work_order_id 'floor-plan-FP04-training-R02', adding 'floor_slabs' to available_outputs. The operation_status is processing_completed, with 'floor_slabs' newly added and no removals. Pre-call inventory included ['assembled_plan', 'metric_mosaic', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', 'wall_solids'], and post-call inventory includes 'floor_slabs' alongside existing outputs. Resource costs: 1 call and 1 work unit consumed.

## FP04-005

The action 'calibrate_mosaic' with work_order_id 'floor-plan-FP04-training-R01' produces 'metric_mosaic' by calibrating the assembled drawing. This operation requires 'assembled_plan' and 'source_sheets' from starting_stock, consumes 1 work unit and 1 call, and adds 'metric_mosaic' to available_outputs. The pre-call inventory contains these prerequisites, enabling successful processing. The operation's status is 'processing_completed' with no failures or voids. The first in_bucket entry shows an uncertain prediction (null) but matches the expected outcome, while the second entry confirms the prediction aligns with the expected status. No counterexamples exist, and resource limits are not exceeded. The output remains available for subsequent steps or submission via the 'publish' tool. Uncertainty persists about the exact dependency mechanism for the first entry's prediction, but the operation's validity is confirmed by the consistent inventory and resource tracking.

## FP04-006

The action 'trace_rooms' was executed with work_order_id 'floor-plan-FP04-training-R01', producing 'room_boundaries' and consuming 1 call and 1 work unit. This added 'room_boundaries' to available_outputs, reducing remaining_calls by 1 and work_units by 1, with no failures or voids recorded.

## FP04-007

split_intersections was executed with work_order_id 'floor-plan-FP04-training-R01', producing 'split_axes'. The action consumed 1 call and 1 work unit, adding 'split_axes' to available_outputs while maintaining 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'wall_axes'. No prerequisites were explicitly validated, but 'wall_axes' existed in the pre-call inventory. The operation succeeded with 'processing_completed' status, enabling subsequent processing steps like door positioning and wall openings.

## FP04-008

The action 'extract_wall_axes' was executed across multiple work orders (R01, R03, R08, R09, R17), adding 'wall_axes' to available_outputs in all cases. This processing reduced remaining_calls by 1 and work_units by 1 per call, with no failures recorded. The output 'wall_axes' became a shared dependency for subsequent tasks like 'cut_openings' and 'resolve_door_positions', though publication outcomes varied by work order.

## FP04-009

The action 'build_wall_footprints' was executed successfully, adding 'wall_footprints' to the inventory. This operation consumed 1 call and 1 work unit, reducing remaining_calls from 12 to 11 and work_units from 10 to 9. The inventory now includes 'wall_footprints' alongside existing outputs like 'assembled_plan', 'metric_mosaic', and 'wall_network', supporting subsequent wall-related processing. All pre-call conditions were met, with no contradictions or uncertainties in the evidence. The action's prerequisite inputs were present in the starting_stock, and the operation completed as expected without voiding the candidate. No counterexamples were observed, leaving no unobserved cases open.

## FP04-010

The action 'weld_endpoints' requires the inventory ['assembled_plan','metric_mosaic','source_sheets','split_axes','wall_axes'] and consumes 1 work_unit/1 remaining_call to produce 'wall_network'. This effect is consistent across all 12 cases with identical resource deductions, though submission outcomes (publication_accepted/publication_rejected) vary independently. The pre-call inventory remains unchanged, indicating no direct dependency on the input items beyond their presence. The action's success depends solely on resource availability and correct tool invocation, with no observed dependency on specific output order or intermediate processing steps.

## FP04-011

The action 'extrude_walls' produces 'wall_solids' and consumes 1 work unit, executed successfully with work_order_id 'floor-plan-FP04-training-R02'. It requires no explicit prerequisites, as the operation completes in all observed cases regardless of inventory variations. The output 'wall_solids' is consistently added to available_outputs, while work_units and remaining_calls decrease by 1. Uncertainty remains about indirect dependencies, as no failed attempts or conflicting inventory states were recorded.

## FP04-012

The action 'cut_openings' was executed with work_order_id 'floor-plan-FP04-training-R04', producing 'walls_with_openings' and consuming 1 work unit. This operation added 'walls_with_openings' to available_outputs, reduced remaining_calls by 1, and decreased work_units by 1, with no errors recorded. The action's success is confirmed by the consistent addition of 'walls_with_openings' across multiple cases, indicating the required prerequisite outputs (e.g., 'door_positions', 'wall_solids') were already present in the inventory.
