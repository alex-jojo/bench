# L1 Skill Library

## FP11-001

analyze_tool_failure_reasons_for_wall_modeling_workflow

## FP11-002

The action 'resolve_door_positions' was executed with work_order_id 'floor-plan-FP11-training-R11', resulting in a 'candidate_void' status. The pre-call inventory included 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric'. The operation consumed 1 remaining call and 1 work unit, ending the work order with irreversible failure. The immediate effect voids the candidate, removes 'resolve_door_positions' from available_outputs, and confirms task failure without producing 'door_positions'.

## FP11-003

The action 'stitch_sheets' was executed with work_order_id 'floor-plan-FP11-training-R01', producing 'assembled_plan' and consuming 1 call and 1 work unit. The pre-call inventory included 'east_metric', 'source_sheets', and 'west_metric', and the post-call inventory added 'assembled_plan'. This operation is critical for merging drawing fragments into a unified plan, enabling subsequent publishing steps for deliverables like 'floor_slabs' and 'door_positions'.

## FP11-004

resolve_door_positions was executed with work_order_id 'floor-plan-FP11-training-R02', adding 'door_positions' to available_outputs. This consumed 1 call and 1 work unit, reducing remaining_calls from 10 to 9 and work_units from 8 to 7. The operation completed successfully without errors, confirming 'door_positions' as a valid output. This action was replicated across multiple cases (R02, R03, R04, etc.) with consistent results, indicating it is a prerequisite for subsequent publication steps.

## FP11-005

The action 'calibrate_east_sheet' with work_order_id 'floor-plan-FP11-training-R03' successfully added 'east_metric' to available_outputs, consuming 1 call and 1 work unit. Pre-call inventory included 'source_sheets' and 'west_metric'; post-call inventory now includes 'east_metric', 'source_sheets', and 'west_metric'. The operation_status is 'processing_completed' with no irreversible failure. This aligns with the hypothesis that calibrating the east fragment (using starting_stock 'source_sheets', 'west_metric') produces 'east_metric' as a direct output, consistent across all four cases. Resource deltas (work_units: -1, remaining_calls: -1) confirm the action's execution without prerequisite conflicts or repeated processing.

## FP11-006

The action 'build_floor_slabs' was executed with work_order_id 'floor-plan-FP11-training-R01', adding 'floor_slabs' to available_outputs. This operation consumed 1 call and 1 work unit, reducing remaining_calls from 8 to 7 and work_units from 6 to 5. The immediate effect confirmed 'processing_completed' status, with no failures or resource depletion. The hypothesis is that the pre-call inventory (assembled_plan, east_metric, room_boundaries, source_sheets, split_axes, wall_axes, wall_network, west_metric) enabled successful slab construction, as evidenced by the added 'floor_slabs' output and unchanged candidate_voided status.

## FP11-007

Trace rooms to identify boundaries using work_order_id 'floor-plan-FP11-training-R01', adding 'room_boundaries' to available_outputs, consuming 1 call and 1 work unit. All 11 successful executions show consistent processing_completed status with no inventory changes beyond adding 'room_boundaries'. The single unknown case lacks a prediction but matches expected outcomes. No prerequisites are explicitly required as inputs are always present in starting_stock. The tool's output is directly tied to the action without dependent processing steps. No counterexamples or resource constraints are observed across all instances.

## FP11-008

The action 'split_intersections' reliably produces 'split_axes' when executed with the inventory containing 'assembled_plan', 'east_metric', 'source_sheets', 'wall_axes', and 'west_metric'. It consumes 1 work unit and 1 call, reducing remaining resources. The operation consistently succeeds (processing_completed) across multiple work orders, with no failures recorded. However, three cases show uncertain predictions (null) despite meeting the same inventory conditions, indicating potential unknown dependencies or variable success factors in those instances. The required outputs and resource limits are critical pre-call conditions, while 'candidate_void' status remains unobserved in this dataset.

## FP11-009

The action 'extract_wall_axes' consistently produces 'wall_axes' with 'processing_completed' status across multiple work orders, requiring no specific prerequisites beyond available inputs. The operation consumes 1 call and 1 work unit, adding 'wall_axes' to available_outputs without removals. No failures or errors were recorded, and the output became a confirmed inventory item in all cases. The single 'unknown' case lacks contrasting examples, leaving uncertainty about edge conditions, but no contradictions exist. The action's success depends on the presence of required inputs (e.g., source_sheets, metric sheets) in the inventory at execution time.

## FP11-010

build_wall_footprints requires 'assembled_plan', 'wall_axes', and 'source_sheets' in starting_stock to succeed. Its execution adds 'wall_footprints' to available_outputs, consuming 1 work unit and 1 call. Success depends on complete inventory; missing elements trigger 'candidate_void' failure. The tool is consistent in most cases but contradicted in one where starting_stock lacked critical components, leading to voided processing. Pre-call inventory must include all prerequisite outputs for reliable execution. Uncertainty remains about exact dependencies beyond listed inputs.

## FP11-011

The action 'weld_endpoints' reliably produces 'wall_network' when executed with prerequisite outputs like 'split_axes' and 'wall_axes' present in available_outputs. It consumes 1 work unit and 1 call, reducing remaining_calls and work_units. Success depends on these inputs, though one case shows a null prediction, creating uncertainty. Subsequent tasks like 'cut_openings' and 'resolve_door_positions' depend on 'wall_network' being present. No counterexamples challenge this pattern, but the null prediction case remains unresolved, leaving its outcome uncertain. Submission requires 'wall_network' to be fully prepared.

## FP11-012

The action 'extrude_walls' was executed, producing 'wall_solids' and reducing work units and remaining calls by 1 in all cases. The immediate effect added 'wall_solids' to available_outputs, confirming successful processing. Hypothesis: The presence of required pre-conditions (e.g., wall_network) enabled the action's completion, as evidenced by consistent 'processing_completed' status and resource deductions across all six cases.

## FP11-013

cut_openings was executed with work_order_id "floor-plan-FP11-training-R02", adding "walls_with_openings" to available_outputs. This consumed 1 call and 1 work unit, reducing remaining_calls from 9 to 8 and work_units from 7 to 6. The operation completed successfully (processing_completed) with no failures, based on the last confirmed inventory containing assembled_plan, door_positions, east_metric, room_boundaries, source_sheets, split_axes, wall_axes, wall_footprints, wall_network, wall_solids, and west_metric before the action.

## FP11-014

calibrate_west_sheet with work_order_id floor-plan-FP11-training-R01

Immediate effect: processing_completed, added west_metric. Pre-call inventory: east_metric, source_sheets. Post-call inventory: east_metric, source_sheets, west_metric. Resource costs: 1 call, 1 work unit. Hypothesis: Calibration succeeded due to presence of source_sheets and east_metric, producing west_metric as required. No prerequisites missing, no failures recorded.
