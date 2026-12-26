# L1 Skill Library

## FP06-001

The action 'trace_rooms' requires 'walls_with_openings' to be explicitly in the starting_stock for execution. However, counterexamples show success when 'walls_with_openings' was present in starting_stock, contradicting the necessity claim. The failure in the in_bucket case aligns with the claim, but the presence of counterexamples introduces uncertainty about whether 'walls_with_openings' must be in starting_stock or if it can be generated via prior steps. The required_output 'walls_with_openings' must be explicitly in the starting_stock for 'trace_rooms' to proceed, per the rules, but the contradiction with counterexamples leaves unresolved whether it is strictly necessary or if generation via prior processing is permissible. The hypothesis is partially supported by the failure case but contradicted by counterexamples where 'walls_with_openings' was present in starting_stock. Uncertainty remains about the exact dependency.

## FP06-002

The action 'stitch_sheets' successfully combined the two drawing fragments into an assembled plan using the available 'source_sheets' from starting_stock. This operation consumed 1 work unit and 1 remaining call, adding 'assembled_plan' to the inventory while retaining 'source_sheets'. The success depends on the presence of source_sheets and the absence of conflicting outputs. A testable hypothesis: if 'source_sheets' are present and no other outputs conflict, 'stitch_sheets' will produce 'assembled_plan' with 100% success rate.

## FP06-003

The action 'resolve_door_positions' was executed across 11 cases, adding 'door_positions' to available_outputs in all instances. Each call consumed 1 work unit and 1 remaining call, with 6 cases succeeding in publication (R01, R05, R10, R11, R14, R16) and 5 failing (R03, R04, R09, R15, R17). The key prerequisite was the presence of 'assembled_plan' and 'metric_mosaic' in pre-call inventories, with 'door_positions' directly enabling 6 successful submissions. The hypothesis is that 'door_positions' and 'assembled_plan' are necessary for publication acceptance, but resource depletion (work_units) and missing intermediate outputs (e.g., 'wall_solids') independently caused rejections in other cases.

## FP06-004

The action 'build_floor_slabs' was executed across multiple work orders (R02, R04, R09, R10, R12, R14, R16, R20), adding 'floor_slabs' to available_outputs in each case. Processing status was 'processing_completed' for all, consuming 1 work unit and 1 remaining_call per invocation. Submissions for 'floor_slabs' (R02, R12) and 'complete_model' (R10, R14, R16, R20) were accepted, while 'walls_with_openings' (R04) and 'complete_model' (R09) were rejected. The key output 'floor_slabs' was consistently added, confirming its availability for downstream tasks like 'stitch_sheets' and 'publish'.

## FP06-005

Calibrate the assembled drawing using the work order ID 'floor-plan-FP06-training-R01' and 'floor-plan-FP06-training-R08', producing 'metric_mosaic' in both cases. The action added 'metric_mosaic' to available_outputs, reduced remaining_calls by 1 and work_units by 1 in each case, with processing_completed status. No outputs removed or replaced. The operation succeeded in both cases, with no prerequisites missing or repeated operations detected. The immediate effect was the addition of 'metric_mosaic' to the inventory, confirming the calibration of the assembled drawing.

## FP06-006

The trace_rooms action was executed to generate room_boundaries, adding it to available_outputs. This operation consumed 1 work_unit and reduced remaining_calls by 1. While some submissions (e.g., R02, R10, R12, R14, R16, R20) were accepted (publication_accepted), others (R04, R09, R19) failed (publication_rejected). The immediate effect confirmed room_boundaries as a new output, with no removed items. The action's success depends on pre-existing outputs like assembled_plan and metric_mosaic, and its product is a prerequisite for deliverables like floor_slabs and complete_model.

## FP06-007

The 'split_intersections' tool reliably generates 'split_axes' as a prerequisite, enabling downstream steps like 'weld_endpoints' and 'cut_openings'. However, one in_bucket prediction incorrectly labeled a processing outcome as 'candidate_void' instead of 'processing_completed', suggesting a potential inconsistency. 'Split_axes' is confirmed as a necessary prerequisite for downstream processing, but its absence in one case (e.g., 'walls_with_openings') may reflect incomplete dependencies rather than a failure. Inventory changes align with expected outcomes, and no counterexamples invalidate the rule. Uncertainty remains about the exact cause of the single contradiction, but no other anomalies are observed. The tool's primary role as a prerequisite is validated, though its reliability in all cases requires further verification.

## FP06-008

The action 'extract_wall_axes' was executed with the work_order_id 'floor-plan-FP06-training-R01' (and similar IDs for other cases), adding 'wall_axes' to the available_outputs. This operation consumed 1 work_unit and reduced remaining_calls by 1, confirming 'processing_completed' status. 'wall_axes' is now part of the inventory, enabling subsequent processing steps like 'resolve_door_positions' or 'split_intersections'. The action's success depends on the presence of 'assembled_plan' and 'source_sheets' in the pre-call inventory, which are confirmed in all cases. No failures were recorded, but the required output 'door_positions' remains unconfirmed until 'resolve_door_positions' is called.

## FP06-009

The action 'build_wall_footprints' was executed across 14 cases, adding 'wall_footprints' to the available_outputs in each instance. Each call consumed 1 remaining_call and 1 work_unit, with no failures. The immediate effect was the addition of 'wall_footprints' (present in 14 cases) and the reduction of remaining_calls (from 14 to 10 in 14 cases) and work_units (from 12 to 11 in 14 cases). The operation status was consistently 'processing_completed' across all cases, confirming the successful execution of the action with no missing prerequisites or resource depletion. A testable hypothesis is that the presence of 'wall_axes' and 'source_sheets' in the starting_stock (shared across 14 cases) enabled the action's completion, as these are the only inputs explicitly cited in the starting_stock for all cases.

## FP06-010

The 'weld_endpoints' action added 'wall_network' to available_outputs across 12 work orders, consuming 1 work unit and 1 remaining call per invocation. Immediate effects included 9 successful processing completions (all adding 'wall_network') and 3 submission rejections for 'complete_model' despite available outputs. Key prerequisites were pre-existing 'wall_axes' and 'split_axes' in all 12 cases, with 'assembled_plan' and 'metric_mosaic' consistently present. The action's success relied on prior availability of 'wall_axes' (count 12) and 'split_axes' (count 12), while 'door_positions' and 'floor_slabs' were intermittently present. A testable hypothesis: the addition of 'wall_network' enables 'complete_model' submissions when 'walls_with_openings' and 'room_boundaries' are available, but repeated 'weld_endpoints' calls without new inputs risk resource depletion.

## FP06-011

The action 'extrude_walls' adds 'wall_solids' to available_outputs, consuming 1 call and 1 work unit. Success in 'publish' depends on all required_outputs (e.g., 'assembled_plan', 'metric_mosaic', 'wall_axes') being present and work_units ≥7. Failed cases lacked prerequisites like 'door_positions' or 'floor_slabs', or had insufficient work_units. Predictions were contradicted when required_outputs were missing or work_units fell below 7. One case (in_bucket[2]) had an uncertain prediction due to incomplete inventory. The hypothesis holds: if 'wall_solids' and all required_outputs are present with ≥7 work_units, 'publish' succeeds; otherwise, it fails. However, unobserved cases may vary due to hidden dependencies.

## FP06-012

The action 'cut_openings' reliably adds 'walls_with_openings' to the inventory (confirmed in 11/11 cases) but its presence is neither sufficient nor necessary for publication acceptance. In 6/11 cases, 'walls_with_openings' was a prerequisite for publication, while in 5/11 cases, its addition was uncorrelated with publication outcomes. The remaining uncertainty lies in unidentified factors beyond 'walls_with_openings' that influence publication acceptance. The action's success (processing_completed) is consistently validated, but publication depends on unobserved conditions. No counterexamples exist, and all 11 cases show 'walls_with_openings' as a confirmed output without failure, though its role in publication remains ambiguous due to insufficient evidence.
