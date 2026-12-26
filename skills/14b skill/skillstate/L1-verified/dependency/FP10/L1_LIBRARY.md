# L1 Skill Library

## FP10-001

The action 'build_wall_footprints' was attempted with a work_order_id of 'floor-plan-FP10-training-R08', but it resulted in a 'candidate_void' status due to missing prerequisites or a repeated operation. The immediate effect included voiding the candidate, ending the work order, and decrementing work_units and remaining_calls. The available_outputs before the call included 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', and 'wall_network', but none of these directly supported the 'build_wall_footprints' operation, which likely required intermediate outputs like 'wall_solids' or 'door_positions' that were absent. The hypothesis is that the action failed because it was executed without the necessary inputs (e.g., unprocessed wall data) or was a duplicate of a prior operation, leading to the void status and termination of the work order.

## FP10-002

The action **stitch_sheets** was executed with work_order_id **floor-plan-FP10-training-R08**, requiring **source_sheets** (present in starting_stock). It produced **assembled_plan**, added to available_outputs, consuming 1 work_unit and 1 remaining_call. Pre-call inventory: **source_sheets**. Post-call inventory: **assembled_plan, source_sheets**. Operation status: **processing_completed**. Required_output **walls_with_openings** remains pending. Submission via **publish** is conditional on all prerequisites (e.g., wall_solids, door_positions) being completed.

## FP10-003

The action **resolve_door_positions** was executed across multiple work orders, consistently adding **door_positions** to the inventory with a **processing_completed** status, consuming 1 work unit and 1 remaining call per execution. This action's immediate effect was to populate **door_positions** in available_outputs, but submission outcomes varied based on whether the required_output (e.g., `door_positions`, `walls_with_openings`, or `complete_model`) was fully met. For instance, **R01** succeeded because `door_positions` matched the required_output, while **R02** failed due to missing `walls_with_openings`. The hypothesis: *Submission acceptance depends on the presence of all required outputs (e.g., `walls_with_openings`, `floor_slabs`) in the inventory, not just `door_positions`.* Cases like **R10** and **R19** succeeded only after additional steps (e.g., `walls_with_openings`, `floor_slabs`) were completed, confirming that deliverable acceptance requires full alignment between the requested output and the confirmed inventory.

## FP10-004

The action `build_floor_slabs` was executed with the argument `work_order_id` set to the respective work order (e.g., `floor-plan-FP10-training-R02`). Prerequisites included the presence of `assembled_plan`, `metric_mosaic`, `room_boundaries`, `source_sheets`, `split_axes`, and `wall_axes` in the inventory, which were confirmed in the starting_stock or prior processing. The immediate effect added `floor_slabs` to the available outputs, consumed one remaining call, and reduced work_units by 1. However, submission via `publish` required additional outputs like `walls_with_openings` or `door_positions` depending on the target, which were missing in some cases (e.g., R02, R07, R13, R16, R17), leading to `publication_rejected`. Successful submissions (e.g., R03, R10, R11, R14, R19, R20) occurred only when all required outputs for the target (e.g., `floor_slabs` for R03/R11, `complete_model` for R10/R14/R19/R20) were present and matched the work_order's `required_output`.

## FP10-005

The `calibrate_mosaic` action was executed with argument `work_order_id` bound to `floor-plan-FP10-training-R01` and `floor-plan-FP10-training-R08`, requiring `assembled_plan` (present in starting_stock) as input. It added `metric_mosaic` to available_outputs, consumed 1 work unit, and reduced remaining_calls by 1. The operation succeeded in both cases, confirmed by `processing_completed` status. No outputs were removed. Submission in R01 later accepted `door_positions` after additional steps, but this action's immediate effect was independent of deliverable acceptance. Hypothesis: `assembled_plan` in pre-call inventory predicts `processing_completed` for `calibrate_mosaic`, as it is a direct prerequisite.

## FP10-006

The action 'trace_rooms' was executed with the work_order_id parameter, adding 'room_boundaries' to available outputs. This consumed 1 work unit and 1 remaining call. Processing completed successfully in all cases, but submission acceptance varied. The immediate effect included adding 'room_boundaries' and decrementing resources. A hypothesis: 'trace_rooms' requires 'assembled_plan' and 'wall_axes' in inventory, and submission of 'walls_with_openings' depends on 'walls_with_openings' being present, which was absent in cases with rejected submissions.

## FP10-007

The action `split_intersections` was executed with the argument `work_order_id` set to the respective work order (e.g., `floor-plan-FP10-training-R01`). It successfully produced the output `split_axes` in all cases where the prerequisite inputs (`assembled_plan`, `metric_mosaic`, `source_sheets`, `wall_axes`) were confirmed in the available_outputs. This consumed 1 work unit and 1 remaining call, resulting in `processing_completed` status. The hypothesis is that `split_intersections` succeeds when `wall_axes` is present and no prior completion of the same operation exists, adding `split_axes` to the inventory while decrementing resources.

## FP10-008

The action `extract_wall_axes` was executed with the required inputs (`assembled_plan`, `metric_mosaic`, `source_sheets`) from the starting_stock, producing `wall_axes` in the available_outputs. This processing consumed 1 work unit and 1 remaining call. The immediate effect added `wall_axes` to inventory, confirming prerequisites were met. A hypothesis: the presence of `assembled_plan`, `metric_mosaic`, and `source_sheets` in the pre-call inventory enabled `extract_wall_axes` to succeed, as these inputs are explicitly required for wall axis extraction. Resource costs (work_units: -1, remaining_calls: -1) align with the operation's single-use nature. No submission was attempted here; this step precedes deliverable acceptance.

## FP10-009

The action 'build_wall_footprints' was executed with the prerequisite that 'wall_axes' and 'wall_network' were present in the inventory. The immediate effect was adding 'wall_footprints' to the available outputs, consuming 1 work unit and reducing remaining calls by 1. Submission via 'publish' required additional outputs like 'walls_with_openings' or 'complete_model' to be present for acceptance, which varied across cases. Resource costs were consistently 1 work unit and 1 remaining call per execution.

## FP10-010

The action `weld_endpoints` successfully generates `wall_network` when executed with the required inputs: `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes` in `available_outputs`. This processing consumes one `remaining_call` and one `work_unit`, adding `wall_network` to the inventory. Subsequent submission via `publish` depends on the presence of the `required_output` (e.g., `door_positions`, `floor_slabs`, `walls_with_openings`, or `complete_model`) in the final inventory. Cases where the required output was confirmed (e.g., R01, R03, R11) achieved `publication_accepted`, while others failed due to missing outputs (e.g., R02, R04, R06). The hypothesis: `weld_endpoints` succeeds if all prerequisite inputs are present, but `publish` requires the specific `required_output` to be in `available_outputs` for acceptance.

## FP10-011

The action `extrude_walls` successfully generated `wall_solids` by processing `wall_axes` and `wall_network` (confirmed in all 12 cases). Immediate effect: added `wall_solids` to inventory, consumed 1 work unit, and reduced remaining calls by 1. Prerequisites included `wall_axes`, `wall_network`, and `assembled_plan` (shared in 100% of cases). Submission outcomes varied: accepted only when `walls_with_openings` (from `cut_openings`) and `door_positions` (from `resolve_door_positions`) were present (e.g., R05, R10, R14). Rejected submissions (e.g., R02, R13) lacked required outputs like `walls_with_openings`. Hypothesis: `extrude_walls` succeeds with `wall_axes`/`wall_network`, but deliverable acceptance depends on downstream operations (`cut_openings`, `resolve_door_positions`) completing first.

## FP10-012

The action `cut_openings` successfully added `walls_with_openings` to the inventory, requiring `wall_solids` and `door_positions` as prerequisites. Resource costs decreased by 1 work unit and 1 remaining call. Submissions for `complete_model` succeeded only when `floor_slabs` was also present, while `walls_with_openings`-only targets accepted `walls_with_openings` alone. Immediate_effect: `operation_status` = `processing_completed`, `added` = [`walls_with_openings`]. Hypothesis: `cut_openings` depends on `wall_solids` and `door_positions`; `publish` for `complete_model` requires both `floor_slabs` and `walls_with_openings`.
