# L1 Skill Library

## FP09-001

build_wall_footprints failed due to missing prerequisites

Action: build_wall_footprints
Arguments: {"work_order_id":"floor-plan-FP09-training-R10"}
Immediate Effect: operation_status: candidate_void; removed outputs: walls_with_openings (not produced); remaining_calls: 7; work_units: 5; work_order_ended: true

Pre-call Inventory: assembled_plan, east_metric, source_sheets, split_axes, wall_axes, wall_network, west_metric

Hypothesis: The failure occurred because required input 'wall_solids' was absent, as 'walls_with_openings' could not be generated without it. The pre-call inventory lacked wall_solids, which is a prerequisite for this operation.

## FP09-002

The action 'stitch_sheets' was executed, producing 'assembled_plan' by merging the east and west metric sheets. This operation consumed 1 call and 1 work unit, reducing remaining calls from 13 to 12 and work units from 11 to 10. The inventory now includes 'assembled_plan', with all prior outputs ('east_metric', 'source_sheets', 'west_metric') retained. The operation succeeded (processing_completed) but did not trigger publication, as submission tools were not fully satisfied for all work orders. Prerequisites 'source_sheets', 'east_metric', and 'west_metric' were confirmed present in the pre-call inventory.

## FP09-003

resolve_door_positions was executed across multiple work orders, adding 'door_positions' to available_outputs. The action consumed 1 call and 1 work unit, reducing remaining_calls by 1 and work_units by 1. All instances showed 'processing_completed' status, with no failures recorded. The output 'door_positions' became available in all cases, enabling subsequent publication attempts for deliverables like 'complete_model' and 'walls_with_openings'.

## FP09-004

calibrate_east_sheet was executed with work_order_id: floor-plan-FP09-training-R02, floor-plan-FP09-training-R07, floor-plan-FP09-training-R10, floor-plan-FP09-training-R19. The action added 'east_metric' to available_outputs, consumed 1 call and 1 work unit. Pre-call inventory included 'source_sheets' (always present) and 'west_metric' (present in 3/4 cases). The operation status was processing_completed across all cases, with no failures recorded. Hypothesis: The action succeeded due to presence of 'source_sheets' and 'west_metric' (where applicable), and absence of conflicting outputs. Immediate effect: 'east_metric' added, remaining_calls reduced by 1, work_units reduced by 1.

## FP09-005

The action 'build_floor_slabs' was executed with work_order_id 'floor-plan-FP09-training-R02', adding 'floor_slabs' to available_outputs while consuming 1 work_unit and 1 remaining_call. This operation succeeded in all cases where 'floor_slabs' was not already present in the inventory, as evidenced by the pre-call absence of 'floor_slabs' in available_outputs and its post-call addition. The immediate effect includes the exact output 'floor_slabs' being added, with no removals, and resource deltas of -1 work_units and -1 remaining_calls. Prerequisites included the absence of 'floor_slabs' and the presence of starting_stock items like 'assembled_plan', 'east_metric', and 'west_metric'.

## FP09-006

The action 'trace_rooms' was executed with work_order_id 'floor-plan-FP09-training-R02', producing 'room_boundaries' as output. The pre-call inventory included ['assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric'], and the post-call inventory added 'room_boundaries'. This operation consumed 1 call and 1 work unit, resulting in a processing_completed status. The immediate effect confirms 'room_boundaries' as a new available output, critical for subsequent tasks like floor slab generation or wall opening processing.

## FP09-007

The action 'split_intersections' executed with work_order_id 'floor-plan-FP09-training-R01' produced 'split_axes', adding it to available_outputs while consuming 1 call and 1 work unit. This operation succeeded (processing_completed) but does not directly contribute to final deliverables. Pre-call conditions required 'wall_axes' in inventory, which was present. Uncertainty remains about indirect dependencies and whether 'split_intersections' is strictly necessary for subsequent steps like 'resolve_door_positions' or 'build_floor_slabs'. No counterexamples exist, leaving some unobserved cases unresolved.

## FP09-008

extract_wall_axes was executed across multiple work orders, adding 'wall_axes' to available_outputs while consuming 1 call and 1 work unit. The action succeeded in all cases where 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric' were present in starting_stock, aligning with the observed processing_completed status. The hypothesis is that the presence of these inputs (confirmed in pre-call inventory) directly enabled the successful extraction of wall axes, as evidenced by the consistent state_diff and operation_status across all cases.

## FP09-009

The action 'build_wall_footprints' requires 'wall_axes' and 'wall_network' in the pre-call inventory, as these are consistently present in successful executions. However, 'door_positions' is not a guaranteed prerequisite, as it is absent in some cases. The counterexample shows failure when 'wall_axes' and 'wall_network' are present but other elements like 'split_axes' are missing, indicating incomplete dependencies. The hypothesis that 'wall_footprints' depends on 'wall_axes', 'wall_network', and 'door_positions' is partially supported but uncertain due to inconsistent inventory states. Processing succeeds when foundational wall data ('wall_axes', 'wall_network') is available, but exact prerequisites remain unclear due to varying starting_stock configurations.

## FP09-010

weld_endpoints was executed with work_order_id 'floor-plan-FP09-training-R01', consuming 1 call and 1 work unit. The action added 'wall_network' to available_outputs, joining coincident endpoints into a wall network. Pre-call inventory included ['assembled_plan','east_metric','source_sheets','split_axes','wall_axes','west_metric'], post-call inventory includes the added 'wall_network'. This processing completed successfully without irreversible failure, maintaining the work_order_ended status as false. The tool's execution was consistent across 9 cases but showed uncertainty in 2 instances where predictions were null. The exact status names are 'processing_completed' and 'work_order_ended' as false. Direct dependencies remain uncertain due to missing inventory changes in some cases. The required_output 'wall_network' was produced without explicit input dependencies specified in the tool's description, leaving its prerequisites unobserved. Publication acceptance depends on submission_tool 'publish' and requested product alignment, which are separate from the welding operation's outcome.

## FP09-011

The action `extrude_walls` was executed across multiple work orders (e.g., `floor-plan-FP09-training-R03`, `floor-plan-FP09-training-R05`), producing the output `wall_solids` and consuming 1 work unit and 1 call. This operation added `wall_solids` to the available_outputs list in all cases, confirming its successful completion. The pre-call inventory included dependencies like `assembled_plan`, `wall_network`, and `door_positions`, which validated the feasibility of the operation. The hypothesis is that the presence of these prerequisites and the correct argument bindings (`work_order_id`) predict the `processing_completed` status, as observed in all instances.

## FP09-012

cut_openings was executed with work_order_id 'floor-plan-FP09-training-R03', adding 'walls_with_openings' to available_outputs. This action consumed 1 call and 1 work unit, reducing remaining_calls from 10 to 9 and work_units from 8 to 7. The operation succeeded (processing_completed) as required inputs like 'door_positions' and 'wall_solids' were present in the pre-call inventory. Hypothesis: The presence of 'door_positions' and 'wall_solids' in the inventory before the call predicts successful processing, as evidenced by the addition of 'walls_with_openings' and the recorded operation status.

## FP09-013

The action 'calibrate_west_sheet' was executed successfully in multiple work orders (R01, R06, R10, R17), adding 'west_metric' to the available_outputs. This operation consumed 1 call and 1 work unit, reducing remaining_calls from 14 to 13 and work_units from 12 to 11. The prerequisite 'east_metric' and 'source_sheets' were confirmed in the pre-call inventory. The immediate effect includes the addition of 'west_metric' and resource depletion, with no failures recorded. A testable hypothesis: the action's success depends on the presence of 'east_metric' and 'source_sheets' in the inventory, and sufficient work units, as evidenced by the consistent resource deltas and output addition across all cases.
