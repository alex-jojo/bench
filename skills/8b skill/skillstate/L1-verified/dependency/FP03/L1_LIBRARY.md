# L1 Skill Library

## FP03-001

The failure of 'resolve_door_positions' in the initial case was not due to missing 'wall_solids' or 'room_boundaries' as previously hypothesized. Cross-feedback reveals multiple counterexamples where the action succeeded with those prerequisites present, contradicting the claim of missing inputs. The pre-call inventory in the initial case lacked 'room_boundaries' and 'wall_solids', but subsequent examples show these items were available, invalidating the prerequisite failure hypothesis. The exact cause of the initial failure remains uncertain, as no other conditions are consistently tied to the 'candidate_void' status. The action's outcome depends on the presence of 'room_boundaries' or 'wall_solids', but their absence in the initial case was an exception, not a rule. Direct dependencies remain unobserved beyond these inputs.

## FP03-002

The action 'stitch_sheets' requires 'source_sheets', 'east_metric', and 'west_metric' in inventory to produce 'assembled_plan'. Pre-call conditions: inventory must include these three items. The operation succeeds (processing_completed) but publication outcomes depend on downstream validation not addressed here. Hypothesis: 'assembled_plan' is a necessary prerequisite, but its presence alone does not guarantee publication acceptance. Uncertainty remains about downstream dependencies for publication acceptance.

## FP03-003

The action 'resolve_door_positions' was executed successfully, adding 'door_positions' to the inventory. This processing_completed operation consumed 1 call and 1 work unit, transitioning the inventory by introducing 'door_positions' without removing any items. The operation succeeded without irreversible failure, maintaining candidate_voided as false. The action's prerequisite was the presence of 'assembled_plan', 'wall_axes', and 'split_axes' in the inventory, which were confirmed in the pre-processing state. The exact status name is 'processing_completed', and the required_output 'door_positions' was generated. Uncertainty remains about whether 'walls_with_openings' or 'wall_solids' were directly required, as they were not explicitly listed in the tool's dependencies. The submission tool 'publish' remains available for final delivery once all artifacts are in place.

## FP03-004

calibrate_east_sheet with work_order_id floor-plan-FP03-training-R03 added east_metric to available_outputs, consumed 1 call and 1 work unit. Pre-call inventory lacked east_metric; post-call inventory includes east_metric. Hypothesis: The east_metric output was successfully generated from the initial source_sheets and west_metric inputs, fulfilling the calibrate_east_sheet processing requirement without prerequisites missing or resource depletion.

## FP03-005

The action 'build_floor_slabs' consistently adds 'floor_slabs' to available_outputs across all cases, consuming 1 call and 1 work unit. However, publication success varies: 5/8 cases accept 'floor_slabs' delivery while 3/8 fail, indicating 'floor_slabs' alone is insufficient for final deliverables. Hypothesis: 'floor_slabs' requires pre-existing 'room_boundaries' and 'wall_network' in inventory to succeed, but publication acceptance depends on additional outputs like 'walls_with_openings' or 'door_positions' being present in the pre-call inventory.

## FP03-006

The action 'trace_rooms' produces 'room_boundaries' without prerequisites, consuming 1 call and 1 work unit. All instances show 'processing_completed' status with 'room_boundaries' added to available_outputs. One case shows null prediction but expected 'processing_completed', indicating uncertainty. No counterexamples exist, confirming consistent success. The operation requires no specific inputs beyond existing inventory, relying on available_outputs to trigger execution. Testable pre-call conditions: 'room_boundaries' absent, sufficient work_units and remaining_calls. Status names: processing_completed. Uncertainty remains about indirect dependencies in the null prediction case.

## FP03-007

The action 'split_intersections' was executed, adding 'split_axes' to available_outputs with 'processing_completed' status. This consumed 1 call and 1 work unit, reducing remaining_calls from 11 to 10 and work_units from 9 to 8. The inventory now includes 'split_axes' alongside existing outputs like 'assembled_plan', 'east_metric', 'wall_axes', and 'west_metric', supporting subsequent processing steps for wall networks and door positions.

## FP03-008

The action 'extract_wall_axes' was executed across multiple work orders (R01, R03, R06, R07, R08, R10, R11, R17, R19) with respective work_order_ids. It added 'wall_axes' to the available_outputs, reducing remaining_calls by 1 and work_units by 1 per call. The operation_status was 'processing_completed' in all cases, with no failures recorded. The inventory now includes 'wall_axes' alongside existing outputs like 'assembled_plan', 'east_metric', and 'west_metric'. Resource costs were applied consistently, and no prerequisites were missing, though submission outcomes varied (publication_accepted/rejected) in later steps.

## FP03-009

Building wall footprints to complete the floor-plan model by adding 'wall_footprints' to available_outputs, consuming 1 call and 1 work unit across multiple work orders with consistent processing success. The action succeeds when 'wall_network' and 'assembled_plan' are present in starting_stock, and fails when these prerequisites are missing or when 'split_axes' is absent. Processing is voided if 'wall_network' is not available, leading to uncertain outcomes when starting_stock lacks critical elements like 'room_boundaries' or 'source_sheets'.

## FP03-010

The action 'weld_endpoints' was executed with work_order_id 'floor-plan-FP03-training-R01', producing 'wall_network' and consuming 1 call and 1 work unit. The immediate effect added 'wall_network' to available_outputs, reduced remaining_calls from 10 to 9, and work_units from 8 to 7. This operation succeeded without irreversible failure, maintaining the inventory state for subsequent processing steps.

## FP03-011

extrude_walls with work_order_id floor-plan-FP03-training-R02

Immediate effect: processing_completed added wall_solids to available_outputs, remaining_calls decreased by 1 (12→11), work_units decreased by 1 (10→9). Pre-call inventory included assembled_plan, east_metric, source_sheets, split_axes, wall_axes, wall_footprints, wall_network, west_metric. Post-call inventory adds wall_solids. Operation status confirms successful processing without irreversible failure. This action directly contributes to walls_with_openings and complete_model deliverables by generating wall solids before openings are cut and floors are built.

## FP03-012

cut_openings was executed with work_order_id 'floor-plan-FP03-training-R02', adding 'walls_with_openings' to available_outputs while consuming 1 call and 1 work unit. This action succeeded in processing, confirmed by the delta changes in remaining_calls (-1) and work_units (-1), with no failures recorded in the operation status.

## FP03-013

Calibrate the west fragment to produce west_metric, reducing remaining calls and work units by 1 each, with no output removals. The action 'calibrate_west_sheet' with work_order_id 'floor-plan-FP03-training-R01' completes processing, adding 'west_metric' to available_outputs while maintaining the inventory of 'east_metric' and 'source_sheets'.
