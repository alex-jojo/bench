# L1 Skill Library

## FP02-001

The action `stitch_sheets` with argument `work_order_id=floor-plan-FP02-training-R10` successfully produced `assembled_plan`, adding it to the inventory. This consumed 1 work unit and 1 remaining call. The pre-call inventory included `source_sheets`, which was a prerequisite. Submission later failed (`publication_rejected`) because the required output `walls_with_openings` was absent, despite `assembled_plan` being present. The hypothesis: `stitch_sheets` succeeded due to `source_sheets` being available, but submission failed because `walls_with_openings` (dependent on later steps like `cut_openings`) was not yet generated.

## FP02-002

The action `resolve_door_positions` successfully generated the `door_positions` output in all cases, adding it to the available inventory and consuming one call and one work unit. This output is a prerequisite for deliverables requiring door-coordinate data (e.g., `complete_model`). However, submission acceptance depends on additional required outputs (e.g., `floor_slabs`, `walls_with_openings`) being present. For example, in **R01**, `door_positions` alone sufficed for acceptance, but in **R02**, missing `floor_slabs` caused rejection despite `door_positions` being available. The hypothesis: `resolve_door_positions` succeeds if `door_positions` is added to inventory, but submission requires all `required_output` artifacts (e.g., `floor_slabs` for R02) to be confirmed in inventory before calling `publish`.

## FP02-003

The action `build_floor_slabs` was executed successfully across multiple cases, adding `floor_slabs` to the inventory while consuming 1 work unit and 1 remaining call. Submissions using `publish` succeeded only when the required output (`floor_slabs` or `complete_model`) was fully met. Failures occurred in cases where required outputs like `walls_with_openings` were absent, despite `floor_slabs` being present. The hypothesis: `build_floor_slabs` succeeds if prerequisites (e.g., `room_boundaries`, `assembled_plan`) are met, but submission acceptance depends on the full delivery of the target output (e.g., `complete_model` requiring both `floor_slabs` and `walls_with_openings`).

## FP02-004

The action `calibrate_mosaic` successfully produced `metric_mosaic` by leveraging `assembled_plan` (a prerequisite from starting_stock) and `source_sheets`. This added `metric_mosaic` to available_outputs, costing 1 work unit and 1 remaining call. In **R01**, subsequent publication of `door_positions` succeeded, but in **R10**, publication of `walls_with_openings` failed due to missing `walls_with_openings` in inventory. The hypothesis: `calibrate_mosaic` requires `assembled_plan` and succeeds if present, but deliverable acceptance depends on additional steps (e.g., `resolve_door_positions` for R01, `cut_openings` for R10).

## FP02-005

The action **trace_rooms** consistently adds **room_boundaries** to inventory, consuming 1 work unit and 1 remaining call. Submission via **publish** succeeds only when **required_output** (e.g., `floor_slabs`, `walls_with_openings`, or `complete_model`) is confirmed alongside `room_boundaries`. Failures occur when required_output is missing (e.g., `walls_with_openings` absent in R02) or resources are exhausted. Uncertainty remains about whether intermediate steps like `cut_openings` or `extrude_walls` are implicitly required for `complete_model` submissions, as their presence is not explicitly tied to success in the examples. Direct dependencies between `room_boundaries` and required_output are confirmed, but indirect prerequisites remain unverified.

## FP02-006

The action 'split_intersections' successfully produces 'split_axes' when 'wall_axes' is present in the inventory, consuming 1 remaining_call and 1 work_unit. This processing is prerequisite for deliverables requiring 'split_axes' (e.g., door-position tables, wall models). Submission acceptance depends on the required_output (e.g., 'door_positions', 'floor_slabs', 'walls_with_openings') being confirmed in available_outputs. Cases with missing required_output (e.g., R02, R03, R07, R08, R10, R16) resulted in publication_rejected, while cases where required_output was present (e.g., R01, R11) achieved publication_accepted. The hypothesis: 'split_intersections' must precede operations requiring 'split_axes', and submission requires the exact required_output to be in available_outputs with no missing prerequisites.

## FP02-007

The action `extract_wall_axes` was executed with the argument `work_order_id` bound to the respective work order. It succeeded when the starting_stock included `assembled_plan`, `metric_mosaic`, and `source_sheets`, adding `wall_axes` to available_outputs while consuming 1 call and 1 work unit. Submissions failed unless the required_output (e.g., `door_positions`, `walls_with_openings`) was explicitly produced and matched the deliverable. The hypothesis is that `extract_wall_axes` requires `assembled_plan` and `source_sheets` in starting_stock to succeed, but subsequent deliverables depend on downstream processing (e.g., `cut_openings`, `build_floor_slabs`). Resource depletion (work_units) and missing intermediate outputs (e.g., `door_positions` for `walls_with_openings`) caused publication rejections.

## FP02-008

The action `build_wall_footprints` was executed with the argument `work_order_id` set to the respective work order. It successfully completed processing, adding `wall_footprints` to the available outputs while decrementing `remaining_calls` and `work_units` by 1. Prerequisites included the presence of `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network` in the inventory. Immediate effect: `wall_footprints` was added. Submission acceptance depended on the required_output (e.g., `walls_with_openings` or `complete_model`) being present in the inventory. Hypothesis: Processing succeeds if prerequisites are met, and submission is accepted only when the required_output is confirmed in the inventory.

## FP02-009

The action 'weld_endpoints' successfully generated 'wall_network' by joining coincident endpoints into a wall network. This required 'wall_axes' (and optionally 'split_axes' in some contexts) as inputs. The immediate effect added 'wall_network' to available_outputs, consumed 1 work unit, and reduced remaining_calls by 1. Submissions failed in most cases due to missing required outputs like 'floor_slabs' or 'walls_with_openings', not because of 'wall_network' itself. The hypothesis is that 'weld_endpoints' succeeds if 'wall_axes' is present, but deliverable acceptance depends on additional prerequisites (e.g., 'room_boundaries' for floor slabs, 'door_positions' for door tables). Processing_completed status was confirmed across 11 cases, but publication outcomes varied based on incomplete inventory for target deliverables.

## FP02-010

The action `extrude_walls` consistently generates `wall_solids` across 12 examples, confirming it as a prerequisite for wall-related deliverables like `walls_with_openings` and `complete_model`. However, submission success depends on downstream operations (`cut_openings`, `trace_rooms`, or `build_floor_slabs`) completing without resource depletion. One uncertain case involves a null prediction for `door_positions`, suggesting incomplete prerequisites. Submission requires all required outputs (`walls_with_openings` or `complete_model`) to be confirmed in `available_outputs`, but dependencies like `floor_slabs` or `door_positions` may remain unobserved in some cases. The rule holds, but unobserved inventory gaps (e.g., missing `door_positions`) leave submission outcomes uncertain without full validation.

## FP02-011

The action **cut_openings** requires **wall_solids** (from *extrude_walls*) as input, adding **walls_with_openings** to inventory while consuming 1 work unit and 1 call. Publication success depends on the target required_output: accepted if targeting **walls_with_openings** (e.g., R06, R14), but rejected for **complete_model** or **floor_slabs** unless **floor_slabs** and **room_boundaries** are present (e.g., R02, R08). Missing **wall_solids** or incomplete inventory (e.g., absent **floor_slabs**) triggers rejection. Prerequisites are necessary for publication but not for processing. The action does not remove inventory items. One case shows conflicting prediction vs. expected outcome (publication_accepted vs. processing_completed), and one unknown case (null prediction). Uncertainty remains about direct dependencies when outcomes are tied or unobserved.
