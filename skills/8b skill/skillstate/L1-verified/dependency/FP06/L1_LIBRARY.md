# L1 Skill Library

## FP06-001

trace_rooms failed due to unlisted dependencies or tool-specific errors, not missing prerequisites, as counterexamples show 'walls_with_openings' was present in pre-call inventories yet the operation still failed. The failure contradicts claims of missing inputs, as available_outputs lacked 'walls_with_openings' in some cases but included it in others, indicating inconsistent or unobserved requirements. Hypothesis: The failure stems from unlisted dependencies or tool malfunction, not absent inputs, as prerequisites were sometimes available but the operation still failed.

## FP06-002

The action 'stitch_sheets' was executed with work_order_id 'floor-plan-FP06-training-R08', producing 'assembled_plan' and consuming 1 call and 1 work unit. The inventory added 'assembled_plan' to available_outputs, replacing the pre-call state of ['source_sheets'] with ['assembled_plan', 'source_sheets']. Processing status: processing_completed. No failures or voids recorded. The required_output 'walls_with_openings' remains unmet, pending subsequent operations.

## FP06-003

resolve_door_positions was executed across multiple work orders (R01-R17), adding 'door_positions' to available_outputs in all cases. The action consumed 1 call and 1 work unit, consistently producing the required output for subsequent publishing steps. While 6/11 publications succeeded, 5 failed due to missing prerequisites like 'walls_with_openings' or 'floor_slabs', highlighting dependency gaps in parallel workflows.

## FP06-004

The action 'build_floor_slabs' was executed across multiple work orders (R02, R04, R09, R10, R12, R14, R16, R20), adding 'floor_slabs' to available_outputs in all cases. This required 1 work unit and consumed 1 remaining call per invocation. Pre-call inventory consistently included 'assembled_plan', 'metric_mosaic', and other foundational outputs, with 'floor_slabs' absent before processing. The operation succeeded in all instances, enabling subsequent publication of floor slabs (R02, R12) or complete models (R10, R14, R16, R20).

## FP06-005

The action 'calibrate_mosaic' with argument binding {"work_order_id": "floor-plan-FP06-training-R01"} resulted in the processing_completed status. The immediate effect added 'metric_mosaic' to available_outputs, decreased remaining_calls by 1, and reduced work_units by 1. This outcome aligns with the hypothesis that calibrating the assembled_plan produced the metric_mosaic output, as evidenced by the pre-call inventory containing 'assembled_plan' and the post-action state including 'metric_mosaic'.

## FP06-006

trace_rooms requires 'assembled_plan' and 'wall_network' in starting_stock to produce 'room_boundaries'. The operation succeeds when these prerequisites are present, consuming 1 call and 1 work unit. Failure (candidate_void) occurs if critical inputs like 'wall_footprints' or 'wall_solids' are missing, preventing proper room boundary identification. 'room_boundaries' is a prerequisite for 'floor_slabs' and 'complete_model', but its absence does not inherently invalidate prior steps. The exact minimal input set remains uncertain, but 'assembled_plan' and 'wall_network' are consistently present in successful cases.

## FP06-007

The action 'split_intersections' was executed with work_order_id 'floor-plan-FP06-training-R01', producing 'split_axes' and consuming 1 call and 1 work unit. The immediate effect added 'split_axes' to available_outputs, reducing remaining_calls to 11 and work_units to 9. This outcome is consistent across multiple cases (R01-R11), where 'split_intersections' successfully generated 'split_axes' as a required intermediate output for subsequent processing steps like wall network formation and door position resolution. The hypothesis is that 'split_intersections' completes successfully when 'wall_axes' exists in the inventory, which it does pre-call, and no prerequisites are missing.

## FP06-008

The action 'extract_wall_axes' was executed with work_order_id 'floor-plan-FP06-training-R01', producing 'wall_axes' and consuming 1 call and 1 work unit. The immediate effect added 'wall_axes' to available_outputs, reducing remaining_calls from 13 to 12 and work_units from 11 to 10. This operation succeeded across multiple cases (R01-R05), confirming 'wall_axes' as a valid output without prerequisites or failures. The pre-call inventory ['assembled_plan', 'metric_mosaic', 'source_sheets'] directly enabled this processing, with no missing dependencies or repeated operations. The hypothesis is that 'extract_wall_axes' requires only the initial stock and no additional artifacts, as all cases showed consistent success with the same inputs.

## FP06-009

The action 'build_wall_footprints' consistently produces 'wall_footprints' with 1 work unit cost across multiple work orders, adding it to available_outputs without removals. It requires starting_stock containing 'assembled_plan', 'metric_mosaic', and 'source_sheets' (or variants with 'split_axes'/'wall_axes'). The action's success depends on these inputs being present, but no strict prerequisite order is enforced. Submission requires additional outputs like 'floor_slabs' and 'walls_with_openings' to be in inventory. Resource tracking shows predictable consumption (1 work unit, 1 remaining call), with no irreversible failures. The action's output is a prerequisite for tasks like 'cut_openings' but not directly for 'publish'. Uncertainty remains about dependencies between 'wall_footprints' and other deliverables, and whether all required outputs are tracked in inventory before submission.

## FP06-010

The action 'weld_endpoints' successfully produced 'wall_network' by joining coincident endpoints, consuming 1 call and 1 work unit. This operation was consistent across multiple invocations, adding 'wall_network' to available_outputs while maintaining other outputs like 'assembled_plan' and 'split_axes'. However, one prediction incorrectly stated 'publication_rejected' when the expected status was 'processing_completed', indicating a potential mismatch in prerequisites or inventory state. Uncertainty remains about why this discrepancy occurred, as no inventory changes or resource limits were explicitly recorded. The operation's success depends on pre-existing 'wall_axes' or 'split_axes' in the inventory, which were consistently present across valid cases.

## FP06-011

The action 'extrude_walls' was executed across multiple work orders (R03, R05, R11, R13, R15, R16, R17, R18, R19, R20), producing 'wall_solids' in all cases. This added 'wall_solids' to the available_outputs list, reducing remaining_calls by 1 and work_units by 1 per case. The operation succeeded (processing_completed) in all instances, but publication outcomes varied (accepted/rejected) based on downstream requirements. The prerequisite 'wall_solids' is now confirmed in the inventory, enabling subsequent steps like 'cut_openings' or 'build_floor_slabs' where needed.

## FP06-012

The action 'cut_openings' was executed with work_order_id 'floor-plan-FP06-training-R03', producing 'walls_with_openings' by cutting scheduled openings in wall solids. This operation consumed 1 work unit and 1 call, adding 'walls_with_openings' to available_outputs while preserving prior outputs like 'assembled_plan', 'door_positions', and 'wall_solids'. The pre-call inventory included these assets, enabling the successful processing step without prerequisite failures.
