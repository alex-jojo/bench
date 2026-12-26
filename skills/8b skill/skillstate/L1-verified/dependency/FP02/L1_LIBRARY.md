# L1 Skill Library

## FP02-001

The action 'stitch_sheets' was executed with work_order_id 'floor-plan-FP02-training-R10', producing 'assembled_plan' and consuming 1 call and 1 work unit. The pre-call inventory contained ['source_sheets'], and the post-call inventory added 'assembled_plan' while retaining 'source_sheets'. Processing completed successfully without voiding the candidate, leaving remaining_calls at 13 and work_units at 11. The operation's status is 'processing_completed', with no failures or resource depletion detected.

## FP02-002

The action 'resolve_door_positions' was executed, adding 'door_positions' to available_outputs across multiple work orders. This processing step successfully located scheduled openings in model coordinates, consuming 1 call and 1 work unit. The operation status was 'processing_completed' in all cases, with no irreversible failures, though publication outcomes varied. The key immediate effect was the addition of 'door_positions' to the inventory, enabling subsequent deliverables like 'complete_model' and 'walls_with_openings' in eligible work orders.

## FP02-003

The action 'build_floor_slabs' requires the work_order_id and the presence of 'assembled_plan', 'metric_mosaic', 'source_sheets', and other intermediate outputs like 'split_axes', 'wall_axes', or 'wall_network' to produce 'floor_slabs'. It consumes 1 work unit and 1 call, reducing remaining_calls and work_units accordingly. The operation consistently completes with 'processing_completed' status, adding 'floor_slabs' to available_outputs. Uncertainty remains about exact input dependencies, as some cases lack explicit mention of all required inputs, but the action still succeeds. The hypothesis is validated by repeated successful execution across multiple scenarios with consistent resource deltas and output generation.

## FP02-004

calibrate_mosaic with work_order_id floor-plan-FP02-training-R01

Immediate effect: Added metric_mosaic to available_outputs, consumed 1 call and 1 work unit. Pre-call inventory: assembled_plan, source_sheets. Post-call inventory: assembled_plan, metric_mosaic, source_sheets. Processing succeeded for R01 (publication_accepted) but failed for R10 (publication_rejected). Hypothesis: The presence of assembled_plan and source_sheets in pre-call inventory enables metric_mosaic creation, but missing door_positions or wall_axes in R10's inventory caused rejection. Processing status depends on complete starting_stock and correct tool application.

## FP02-005

trace_rooms produces room_boundaries when executed, consuming 1 call and 1 work unit. It consistently adds room_boundaries to available_outputs across all instances, which are later used in submissions for floor_slabs and complete_model. The action's success depends solely on being called with the current work_order_id, with no required inputs specified in the tools. The eighth entry contradicts itself by predicting candidate_void while expecting processing_completed, creating uncertainty about error handling. No other prerequisites or exceptions are evident in the provided data.

## FP02-006

The action 'split_intersections' was executed with work_order_id 'floor-plan-FP02-training-R01', adding 'split_axes' to available_outputs. This processing step consumed 1 call and 1 work unit, reducing remaining_calls from 12 to 11 and work_units from 10 to 9. The operation_status is 'processing_completed', confirming successful splitting of axes at crossings. This output is critical for resolving door positions and advancing wall modeling tasks, as evidenced by its inclusion in subsequent publish attempts for 'door_positions' and 'walls_with_openings'.

## FP02-007

extract_wall_axes was executed with work_order_id 'floor-plan-FP02-training-R01'. The action added 'wall_axes' to available_outputs, consumed 1 call and 1 work unit. Pre-call inventory included ['assembled_plan','metric_mosaic','source_sheets'], post-call inventory includes ['assembled_plan','metric_mosaic','source_sheets','wall_axes']. The operation_status is processing_completed with no removed outputs. This aligns with 5 cases showing consistent state_diff patterns and feedback rewards across multiple work orders.

## FP02-008

The action 'build_wall_footprints' produces 'wall_footprints' when executed with a valid work_order_id, consuming 1 call and 1 work unit. It requires the presence of prerequisite outputs like 'assembled_plan', 'metric_mosaic', and 'wall_axes' in the inventory. The operation consistently results in 'processing_completed' status, except one case where the prediction was null despite expected success. This uncertainty may stem from unobserved inventory changes or missing prerequisites not explicitly listed in the starting_stock. The action does not directly contribute to any deliverable but enables subsequent processing steps requiring wall footprints as input.

## FP02-009

The 'weld_endpoints' action reliably generates 'wall_network' by joining coincident endpoints, consuming 1 work unit and 1 call. It serves as a prerequisite for wall-related tasks across 8 consistent work orders. One case contradicted expected 'processing_completed' status, while two others showed uncertainty. The action requires 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', and 'wall_axes' in starting_stock. Resource consumption (work units/calls) decreases post-execution. Some entries show null predictions or 'candidate_void' status without clear cause, indicating potential dependencies or constraints not fully observed. The operation maintains consistency across multiple work orders but exhibits variability in edge cases.

## FP02-010

The action 'extrude_walls' was executed across multiple work orders (e.g., floor-plan-FP02-training-R02, R06, R08, etc.), producing the output 'wall_solids' in all cases. The immediate effect added 'wall_solids' to available_outputs, reduced remaining_calls by 1, and consumed 1 work unit. All instances showed 'processing_completed' status, with no failures or voids, confirming the tool's successful execution across diverse contexts. The inventory now includes 'wall_solids' alongside existing outputs like 'assembled_plan', 'metric_mosaic', and 'split_axes', supporting subsequent tasks like 'cut_openings' or 'publish'.

## FP02-011

The action 'cut_openings' consistently produces 'walls_with_openings' by consuming 1 work unit and 1 remaining call, adding the output to available_outputs without altering other inventory items. It requires 'door_positions' and 'wall_solids' as prerequisites, with no reported failures across 10 cases. The operation status remains 'processing_completed' in all instances, though one entry incorrectly predicted 'publication_accepted'. No counterexamples exist, leaving uncertainty about edge cases where 'floor_slabs' or 'room_boundaries' might influence outcomes indirectly. Pre-call conditions depend on the presence of 'door_positions' and 'wall_solids' in available_outputs, with resource limits strictly enforced. The action's effect is deterministic when inputs are met, but its interaction with 'floor_slabs' or 'room_boundaries' remains unobserved. The skill is validated by consistent resource consumption and output generation across all cases. The 'publication_accepted' discrepancy suggests a potential tool misclassification or data inconsistency, but it does not invalidate the core behavior of 'cut_openings'.
