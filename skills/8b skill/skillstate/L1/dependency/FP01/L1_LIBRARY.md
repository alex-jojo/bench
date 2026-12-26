# L1 Skill Library

## FP01-001

The action 'stitch_sheets' was executed with work_order_id 'floor-plan-FP01-training-R01' (and others), producing 'assembled_plan' by merging east and west metric sheets. This added 'assembled_plan' to available_outputs, reducing remaining_calls by 1 and work_units by 1. The operation succeeded (processing_completed) across multiple cases, relying on pre-existing 'east_metric', 'source_sheets', and 'west_metric' in starting_stock. No prerequisites were missing, and the output was valid for submission in later steps.

## FP01-002

The action 'resolve_door_positions' successfully generated the 'door_positions' output, adding it to available_outputs across multiple work orders (R01, R03, R04, R05, R08, R09, R10, R14, R16, R18). This consumed 1 call and 1 work unit per invocation, with processing status 'processing_completed' in all cases. The output was retained in the inventory post-action, enabling downstream tasks like wall openings and model completion, though publication acceptance varied by work order.

## FP01-003

The action 'calibrate_east_sheet' was executed with work_order_id 'floor-plan-FP01-training-R02', producing 'east_metric'. The pre-call inventory included ['source_sheets', 'west_metric'], and the operation added 'east_metric' to available_outputs. This consumed 1 work unit and 1 remaining call. The processing completed successfully without failure, as evidenced by the 'processing_completed' status and the absence of irreversible failure. The output 'east_metric' became available, fulfilling a prerequisite for subsequent tasks like 'stitch_sheets' or 'calibrate_mosaic', though its direct use in publication was not confirmed in this step.

## FP01-004

The action 'build_floor_slabs' was executed across multiple work orders, adding 'floor_slabs' to available_outputs in all cases. It consumed 1 call and 1 work unit, reducing remaining_calls and work_units accordingly. Publication outcomes varied: 4 work orders accepted the deliverable ('publication_accepted'), while 2 rejected it ('publication_rejected'). The hypothesis is that successful publication required 'floor_slabs' plus other prerequisites like 'room_boundaries' and 'wall_network' in the inventory, while missing dependencies or incorrect processing order caused rejections. Pre-call inventory differences, such as presence of 'door_positions' or 'wall_solids', may have influenced outcomes.

## FP01-005

The action 'trace_rooms' was executed, adding 'room_boundaries' to available_outputs. It consumed 1 call and 1 work unit, resulting in processing_completed status. The pre-call inventory included 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric', with 'room_boundaries' newly introduced. This output is critical for subsequent steps like 'build_floor_slabs' and 'resolve_door_positions', but publication status remains pending until all dependencies are resolved.

## FP01-006

The action 'split_intersections' was executed with work_order_id 'floor-plan-FP01-training-R01' (and others), producing 'split_axes' and consuming 1 call/work unit. The pre-call inventory included ['assembled_plan', 'east_metric', 'source_sheets', 'wall_axes', 'west_metric'], which remained unchanged except for the addition of 'split_axes'. The operation status was 'processing_completed', with no failures. This step is critical for enabling subsequent operations like door positioning and wall modeling, as 'split_axes' is a prerequisite for resolving door positions and completing the model.

## FP01-007

The action 'extract_wall_axes' was executed across multiple work orders (R01-R19), adding 'wall_axes' to available_outputs while consuming 1 call and 1 work unit. Pre-call inventory included 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric'. Hypothesis: Processing 'extract_wall_axes' reliably generates 'wall_axes' when these inputs are present, as evidenced by consistent state_diff additions and resource deductions across all cases.

## FP01-008

The action 'build_wall_footprints' was executed with work_order_id 'floor-plan-FP01-training-R03', adding 'wall_footprints' to available_outputs. This operation consumed 1 work unit and 1 call, reducing remaining_calls to 12 and work_units to 10. The immediate effect confirmed 'processing_completed' with no removed outputs, while maintaining existing inventory items like 'assembled_plan', 'east_metric', and 'west_metric'. The action's success was reflected in a process_score of 0.25 and a reward of 1, indicating valid processing without prerequisite failures or resource depletion.

## FP01-009

The action 'weld_endpoints' was executed across multiple work orders (R01-R20), successfully joining coincident endpoints into a wall network. It consumed 1 call and 1 work unit, adding 'wall_network' to available_outputs in all cases. This output became a prerequisite for subsequent operations like cutting openings and publishing, though publication outcomes varied (accepted/rejected). The pre-call inventory consistently included 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', and 'west_metric', with 'wall_network' being newly added post-processing. Resource counts decreased predictably, and no irreversible failures occurred.

## FP01-010

The action 'extrude_walls' was executed with work_order_id 'floor-plan-FP01-training-R03', producing 'wall_solids' and reducing remaining_calls by 1 and work_units by 1. The immediate effect added 'wall_solids' to available_outputs, confirming processing_completed status with no failures. Pre-call inventory included 'assembled_plan', 'east_metric', 'wall_axes', 'west_metric', and other dependencies, enabling the operation without prerequisites or conflicts.

## FP01-011

cut_openings was executed successfully across multiple work orders, adding 'walls_with_openings' to available_outputs. The action consumed 1 call and 1 work unit, with all cases showing 'processing_completed' status. The output 'walls_with_openings' became available in all instances, enabling subsequent publication acceptance for deliverables requiring walls with openings. Pre-call inventory included 'door_positions' and 'wall_solids', which were prerequisites for this operation.

## FP01-012

The action 'calibrate_west_sheet' was executed with no arguments. It added 'west_metric' to available_outputs, reduced remaining_calls by 1 (from 14 to 13), and decreased work_units by 1 (from 12 to 11). The operation completed successfully without failures or voids, preserving prior outputs like 'east_metric' and 'source_sheets'.
