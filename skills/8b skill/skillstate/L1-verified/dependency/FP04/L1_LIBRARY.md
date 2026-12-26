# L1 Skill Library

## FP04-001

resolve_door_positions failed due to missing prerequisite 'door_positions'. The action was called with work_order_id 'floor-plan-FP04-training-R08' but resulted in 'candidate_void' status. Pre-call inventory included 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', and 'wall_network', but 'door_positions' was absent. This absence invalidated the operation, as 'resolve_door_positions' requires 'door_positions' as input. The action consumed 1 call and 1 work unit, reducing remaining_calls to 8 and work_units to 6. The hypothesis is that 'door_positions' was never generated, making this action impossible to complete successfully.

## FP04-002

The action 'stitch_sheets' was executed with work_order_id 'floor-plan-FP04-training-R08', producing 'assembled_plan' by merging drawing fragments. This added 'assembled_plan' to available_outputs, consumed 1 call and 1 work unit, and left 'source_sheets' intact. The operation succeeded (processing_completed) with no prerequisites missing, relying on starting_stock 'source_sheets' and confirmed inventory. Hypothesis: The presence of 'source_sheets' and valid tool execution enabled 'assembled_plan' creation, predicted by pre-call inventory and tool specifications.

## FP04-003

The action 'resolve_door_positions' reliably produces 'door_positions' when executed with valid prerequisites like 'assembled_plan', 'metric_mosaic', and 'wall_axes'. However, publication outcomes depend on additional factors beyond its output. A counterexample shows failure when 'door_positions' was not added (candidate_void), indicating missing dependencies or validation failures downstream. The action itself completes processing successfully in most cases, but publication acceptance requires unobserved conditions not tied to its direct outputs. Pre-call conditions must include the required outputs, but publication success remains uncertain due to external validation steps.

## FP04-004

The action 'build_floor_slabs' consistently produces 'floor_slabs' as a confirmed output, consuming 1 work unit and 1 call, with 'processing_completed' status across all valid cases. The inventory reliably includes 'floor_slabs' post-execution when starting_stock contains required dependencies like 'assembled_plan' and 'metric_mosaic', though resource limits and call counts vary by context. No failures or voided candidates were recorded, indicating successful execution under observed conditions. The single null prediction case remains unexplained but does not contradict the established pattern of successful processing_completion.

## FP04-005

Calibrate the assembled drawing to produce metric_mosaic, adding it to available_outputs while consuming 1 call and 1 work unit. The action successfully completes processing with no failures, preserving prior outputs like assembled_plan and source_sheets.

## FP04-006

trace_rooms with work_order_id floor-plan-FP04-training-R01, added room_boundaries, consumed 1 work unit and 1 call, processing status: processing_completed

## FP04-007

The action 'split_intersections' was executed across multiple work orders (R01-R18), adding 'split_axes' to available_outputs in all cases. It consumed 1 call and 1 work unit, reducing remaining_calls by 1 and work_units by 1. The operation status was 'processing_completed' in all instances, with no failures recorded. The pre-call inventory included 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'wall_axes' across all cases. Hypothesis: The presence of 'wall_axes' in the pre-call inventory enabled successful execution of 'split_intersections', as all cases with this input achieved 'processing_completed' without resource depletion or prerequisite failures.

## FP04-008

The action **extract_wall_axes** was executed, producing **wall_axes** and adding it to available_outputs. This operation consumed 1 call and 1 work unit, reducing remaining_calls from 13 to 12 and work_units from 11 to 10. The pre-call inventory included **assembled_plan**, **metric_mosaic**, and **source_sheets**, with **wall_axes** newly introduced. Processing succeeded without irreversible failure, aligning with the observed **processing_completed** status across all cases. The output **wall_axes** became a candidate for subsequent operations like **cut_openings** or **resolve_door_positions**, though its direct use in deliverables like **door_positions** or **walls_with_openings** requires additional steps. The hypothesis is that **wall_axes** enables accurate wall network construction, but its presence alone does not guarantee successful publication, as seen in the mixed publication outcomes for related work orders.

## FP04-009

The action 'build_wall_footprints' successfully added 'wall_footprints' to the available outputs across multiple work orders, consuming 1 call and 1 work unit. The operation status was 'processing_completed' in all cases, with no failures recorded. The hypothesis is that the presence of prerequisite outputs like 'wall_axes' and 'assembled_plan' in the pre-call inventory, combined with sufficient remaining calls and work units, enabled the reliable production of 'wall_footprints' without voiding the candidate. This aligns with the observed pattern of consistent resource deduction and output addition.

## FP04-010

The action 'weld_endpoints' reliably produces 'wall_network' across multiple work orders, consuming 1 call and 1 work unit per invocation. It consistently adds 'wall_network' to available_outputs while reducing remaining_calls and work_units, with 'processing_completed' status in all cases. Publication outcomes vary based on target deliverables, but the operation's execution and inventory impact are predictable. Two instances remain uncertain due to missing data, though no counterexamples exist to contradict its consistent behavior.

## FP04-011

The action 'extrude_walls' was executed across multiple work orders, producing 'wall_solids' by consuming 1 work unit and 1 call. It added 'wall_solids' to available_outputs in all cases, with pre-call inventories containing items like 'assembled_plan', 'metric_mosaic', and 'wall_network'. The operation succeeded (processing_completed) in all instances, though publication outcomes varied. Hypothesis: The presence of 'assembled_plan', 'metric_mosaic', and 'wall_network' in pre-call inventory, along with sufficient work units and calls, predicts successful 'extrude_walls' processing, yielding 'wall_solids' and reducing resources by 1 work unit and 1 call.

## FP04-012

cut_openings with work_order_id floor-plan-FP04-training-R04

Immediate effect: Processing completed, adding 'walls_with_openings' to available_outputs. Remaining calls decreased by 1 (from 11 to 10), work_units decreased by 1 (from 9 to 8). Prerequisites included 'wall_solids' and 'door_positions' from pre-call inventory. Hypothesis: The action succeeded because required inputs were present, aligning with the observed addition of 'walls_with_openings' and resource deductions.
