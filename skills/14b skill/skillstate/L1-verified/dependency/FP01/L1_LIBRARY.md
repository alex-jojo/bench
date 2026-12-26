# L1 Skill Library

## FP01-001

The action 'stitch_sheets' was executed across multiple work orders, requiring inputs 'east_metric' and 'west_metric' (both present in starting_stock) to produce 'assembled_plan'. Immediate effect: 'assembled_plan' was added to available_outputs, with work_units reduced by 1 and remaining_calls by 1. Submission outcomes varied: accepted when 'assembled_plan' and required outputs (e.g., 'floor_slabs', 'door_positions') were present (e.g., R01, R02), but rejected when required outputs were missing (e.g., R06, R07). Hypothesis: 'stitch_sheets' is a prerequisite for deliverables requiring 'assembled_plan', but acceptance depends on subsequent steps (e.g., 'trace_rooms', 'extrude_walls', 'cut_openings') to generate required outputs like 'floor_slabs' or 'walls_with_openings'.

## FP01-002

The action `resolve_door_positions` was executed with the argument `work_order_id` across multiple cases, consistently adding `door_positions` to the available outputs while consuming one remaining call and one work unit. Submissions via `publish` were conditionally accepted based on the `required_output` of the work order: successful when `door_positions` was the target (e.g., R01, R16) or when additional prerequisites like `walls_with_openings` and `floor_slabs` were present (R05, R09, R10, R18). Failures occurred when required outputs (e.g., `complete_model`, `floor_slabs`) were unmet despite `door_positions` being available (R03, R08, R15). The hypothesis is that `resolve_door_positions` is a prerequisite for deliverables requiring door coordinates but not sufficient for composite targets like `complete_model`, which demand additional processing steps.

## FP01-003

The action `calibrate_east_sheet` consistently produces `east_metric` when `source_sheets` are present, with `west_metric` present in 3/4 cases. Its success does not void candidates, and `east_metric` enables subsequent steps. Submission rejections for `door_positions`, `walls_with_openings`, and `complete_model` stem from incomplete deliverables, not processing failures. The one case where `west_metric` was absent yet `calibrate_east_sheet` succeeded suggests `west_metric` is not strictly required, though its presence correlates with success. Inventory changes confirm `east_metric` addition without removals, aligning with processing completion. Submission of `floor_slabs` (R02) was accepted, while others failed due to missing required outputs, not processing errors. No hidden causes or exceptions are inferred; uncertainties remain about `west_metric`'s necessity and unobserved cases.

## FP01-004

The action `build_floor_slabs` successfully produces `floor_slabs` when prerequisites like `room_boundaries`, `wall_network`, and `source_sheets` are present in the inventory. Immediate effects include adding `floor_slabs` to available outputs, reducing `remaining_calls` and `work_units` by 1. Submissions succeed only if the `required_output` matches the delivered artifact (e.g., `floor_slabs` for R02/R12/R20). Failures occur when required outputs like `walls_with_openings` are absent (R04/R08). Hypothesis: `build_floor_slabs` requires `room_boundaries` and `wall_network` to execute, and submission acceptance depends on the `required_output` aligning with the delivered `floor_slabs` or full `complete_model`.

## FP01-005

Identified room boundaries using trace_rooms action, which required assembled_plan, east_metric, source_sheets, split_axes, wall_axes, wall_network, and west_metric in inventory. Added room_boundaries to available_outputs, consuming 1 work unit and 1 remaining call. Processing completed successfully in all cases.

## FP01-006

The action `split_intersections` produces `split_axes` by splitting wall axes at crossings, consuming one remaining call and one work unit. This operation is prerequisite for subsequent steps like `resolve_door_positions` or `weld_endpoints`, but its immediate effect only adds `split_axes` to inventory. Submission success depends on the presence of the `required_output` (e.g., `door_positions`, `floor_slabs`, etc.) in the final inventory, not directly on `split_axes`. For example, cases with `door_positions` in inventory (R01, R16) achieved `publication_accepted`, while those missing it (R07, R13) failed. The hypothesis: `publication_accepted` occurs if and only if the `required_output` is confirmed in inventory before submission, independent of `split_axes`.

## FP01-007

The action `extract_wall_axes` was executed with the argument `work_order_id` set to the respective work order. This operation successfully added `wall_axes` to the available outputs, consuming one work unit and one remaining call. Prerequisites included the presence of `assembled_plan`, `east_metric`, `source_sheets`, and `west_metric` in the inventory. The immediate effect was the addition of `wall_axes`, with no outputs removed. Resource costs were reduced by one work unit and one remaining call. Submission via `publish` later varied in acceptance, but the extraction itself was confirmed as `processing_completed` across all cases.

## FP01-008

The action **build_wall_footprints** was executed with inputs from the starting_stock (assembled_plan, wall_axes, etc.), producing **wall_footprints** and consuming 1 work unit and 1 remaining call. Submissions via **publish** succeeded when the required_output (e.g., walls_with_openings) was fully realized with all dependencies (e.g., door_positions, wall_solids) present, but failed when prerequisites like floor_slabs or door_positions were missing. Immediate effects included adding **wall_footprints** to available_outputs and decrementing resources. Hypothesis: **publish** acceptance depends on the presence of all required_output components in the inventory at submission, with **build_wall_footprints** being a prerequisite for walls_with_openings but not for door_positions or floor_slabs.

## FP01-009

The action `weld_endpoints` successfully joined wall axes into a network (`wall_network`), consuming 1 work unit and 1 remaining call. **Prerequisites**: `wall_axes` and `split_axes` (present in all cases). **Immediate effect**: Added `wall_network` to available outputs. **Resource costs**: `work_units` decreased by 1, `remaining_calls` decreased by 1. **Hypothesis**: When `wall_axes` and `split_axes` are confirmed in inventory, `weld_endpoints` completes, producing `wall_network` and reducing resources. Submissions later depend on additional outputs like `door_positions` or `floor_slabs`, which are handled separately.

## FP01-010

The action `extrude_walls` generates `wall_solids` by consuming one work unit and reducing remaining calls by one. This processing is prerequisites for deliverables requiring walls (e.g., `walls_with_openings` or `complete_model`), but submission acceptance depends on additional outputs like `door_positions` or `floor_slabs`. Immediate effects include adding `wall_solids` to inventory, while failures in submission (e.g., R03, R15) often stem from missing required outputs or incomplete prerequisites. A testable hypothesis: `extrude_walls` is necessary but not sufficient for publication acceptance, as deliverables like `walls_with_openings` require subsequent steps (e.g., `cut_openings`) or co-dependent outputs (e.g., `floor_slabs` for `complete_model`).

## FP01-011

The action `cut_openings` successfully produces `walls_with_openings` when required_output is `walls_with_openings` and prerequisites like `wall_solids` and `door_positions` are present. Submission acceptance depends on whether all required_output components (e.g., `floor_slabs` for `complete_model`) are confirmed in available_outputs. Immediate effect: `walls_with_openings` added, remaining_calls and work_units reduced by 1. Hypothesis: `publication_accepted` occurs only when the deliverable’s full inventory (e.g., `complete_model` includes `floor_slabs`, `walls_with_openings`) is confirmed, otherwise `publication_rejected`.

## FP01-012

The action `calibrate_west_sheet` successfully produces `west_metric` when `east_metric` and `source_sheets` are present in the inventory, consuming 1 work unit and 1 remaining call. Immediate effect: `west_metric` is added to available outputs. Submission outcomes depend on the required output: `door_positions` (R01) is accepted if present, while `floor_slabs` (R06) and `walls_with_openings` (R11, R17) are rejected due to missing required outputs (`floor_slabs` ungenerated, `walls_with_openings` ungenerated). Hypothesis: Processing succeeds with valid inputs, but publication requires the exact `required_output` to be confirmed in inventory before submission.
