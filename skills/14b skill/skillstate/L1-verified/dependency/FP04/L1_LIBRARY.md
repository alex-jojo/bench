# L1 Skill Library

## FP04-001

The action `resolve_door_positions` with argument `work_order_id: floor-plan-FP04-training-R08` failed due to **candidate_void**, terminating the work order. Immediate effects: `candidate_voided` and `work_order_ended` became true; `remaining_calls` decreased by 1 (from 9 to 8), and `work_units` decreased by 1 (from 7 to 6). Pre-call inventory included `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network`, but post-call, `available_outputs` were marked as missing. The required output `walls_with_openings` was never produced, as `resolve_door_positions` depends on unmet prerequisites (e.g., `wall_solids` or `door_positions` not present in the inventory). Submission via `publish` was blocked, and the task failed without achieving the goal. Hypothesis: The operation voided because `resolve_door_positions` required unfulfilled inputs (e.g., `wall_solids` from `extrude_walls` or `door_positions` from prior steps), which were absent in the last confirmed inventory.

## FP04-002

The action `stitch_sheets` was executed with `work_order_id` set to `floor-plan-FP04-training-R08`. Immediate effect: `assembled_plan` was added to `available_outputs`, `remaining_calls` decreased by 1, and `work_units` decreased by 1. Pre-call inventory included `source_sheets` (confirmed by `starting_stock`). The operation status was `processing_completed`, indicating success. No outputs were removed. Resource costs: 1 work unit and 1 call consumed. Hypothesis: The presence of `source_sheets` in the pre-call inventory (as required by `starting_stock`) enabled `stitch_sheets` to produce `assembled_plan` without failure, aligning with the observed `processing_completed` status.

## FP04-003

The action `resolve_door_positions` was executed with the argument `work_order_id` bound to the respective work order. It completed processing, adding `door_positions` to the available outputs. Immediate effect: `door_positions` was added to inventory, `work_units` and `remaining_calls` decreased by 1. Publication acceptance depends on the presence of the `required_output` in the inventory (e.g., `door_positions` for R01, `walls_with_openings` for R02/R05/R14/R19/R20, or `floor_slabs` for R15). Cases where the required_output was absent (e.g., R02 pre-`walls_with_openings`, R09 pre-`complete_model`) resulted in rejected submissions. Hypothesis: Publication success requires the exact `required_output` specified in the work order to be present in the final inventory, independent of intermediate outputs like `door_positions`.

## FP04-004

The action **build_floor_slabs** requires starting_stock containing `assembled_plan`, `metric_mosaic`, and `source_sheets` (or additional items like `split_axes`, `wall_axes`, etc., depending on the case). It adds `floor_slabs` to available_outputs, consumes 1 call and 1 work unit. Submission via **publish** succeeds only when `floor_slabs` (for required_output `floor_slabs`) or `floor_slabs` + `walls_with_openings` (for `complete_model`) are present. Cases where `walls_with_openings` was missing led to **publication_rejected**, while full inventory triggered **publication_accepted**. Hypothesis: `build_floor_slabs` completes successfully with minimal prerequisites, but deliverable acceptance depends on all required outputs being confirmed in inventory.

## FP04-005

```json
{
  "action": "calibrate_mosaic",
  "arguments": { "work_order_id": "floor-plan-FP04-training-R01" },
  "immediate_effect": {
    "operation_status": "processing_completed",
    "added": ["metric_mosaic"],
    "removed": [],
    "resource_costs": { "work_units": -1, "remaining_calls": -1 }
  },
  "prerequisites": ["assembled_plan"],
  "submission": {
    "tool": "publish",
    "target": "door_positions",
    "status": "publication_accepted",
    "inventory_before": ["assembled_plan", "door_positions", "metric_mosaic", "room_boundaries", "source_sheets", "split_axes", "wall_axes", "wall_network"],
    "inventory_after": { "work_order_ended": true }
  },
  "hypothesis": "The presence of assembled_plan in starting_stock enables calibrate_mosaic to produce metric_mosaic, which is required for publication. Submission succeeds when door_positions (from resolve_door_positions) and other derived outputs are confirmed in inventory."
}
```

## FP04-006

The action 'trace_rooms' was executed with the argument binding 'work_order_id' set to the respective work order. It added 'room_boundaries' to the available outputs, consuming one remaining call and one work unit. No failures were recorded for the processing step. The submission outcomes varied based on the required_output and available artifacts, but the 'trace_rooms' operation itself completed successfully in all cases where 'assembled_plan' was present in the starting_stock. The hypothesis is that 'trace_rooms' requires 'assembled_plan' to produce 'room_boundaries', and its success is independent of subsequent submission steps.

## FP04-007

The action `split_intersections` successfully produces `split_axes` when `wall_axes` is present in the inventory, consuming one call and one work unit. This is confirmed across all cases (R01–R18), where `split_axes` is added to `available_outputs` and `remaining_calls`/`work_units` decrease by 1. However, submissions fail (`publication_rejected`) in cases where required outputs like `door_positions` or `walls_with_openings` are absent, despite `split_axes` being present. The hypothesis is: `split_intersections` succeeds if `wall_axes` is available, but deliverables require additional steps (e.g., `resolve_door_positions` for `door_positions`, `cut_openings` for `walls_with_openings`) not executed in these cases. Inventory counts show `wall_axes` is always present, while `split_axes` is added post-processing. Resource costs are consistent: 1 call and 1 work unit per `split_intersections` call.

## FP04-008

The action `extract_wall_axes` successfully produced `wall_axes` by extracting wall axes across the plan, consuming 1 work unit and 1 remaining call. This operation was confirmed in all cases where `assembled_plan`, `metric_mosaic`, and `source_sheets` were present in the starting_stock. The immediate effect added `wall_axes` to the inventory, enabling subsequent steps like `resolve_door_positions` or `extrude_walls`. However, submission outcomes varied: `publish` succeeded for `door_positions` (R01) and `floor_slabs` (R03) due to full inventory, but failed for `complete_model` (R09) and `walls_with_openings` (R17) due to missing required outputs (`door_positions` or `walls_with_openings`). The hypothesis is that `extract_wall_axes` succeeds when `assembled_plan` is available, but deliverable acceptance depends on the presence of the exact `required_output` (e.g., `door_positions`, `floor_slabs`) in the final inventory.

## FP04-009

The action `build_wall_footprints` consistently added `wall_footprints` to the inventory across all cases, consuming one call and one work unit. Immediate effects included decrementing `remaining_calls` and `work_units` by 1. Submission outcomes varied: `publish` succeeded only when all required deliverables (e.g., `walls_with_openings`, `floor_slabs`, `door_positions`) were present in the inventory (e.g., R10, R12, R16, R19). Failures occurred when prerequisites like `walls_with_openings` or `door_positions` were missing (e.g., R02, R06, R07). The hypothesis is that `build_wall_footprints` is a prerequisite for wall-related deliverables, but submission requires additional completed outputs (e.g., `cut_openings`, `trace_rooms`) to satisfy the `required_output` condition.

## FP04-010

The action `weld_endpoints` with argument `work_order_id` successfully joins wall axes into a network (`wall_network`), consuming 1 remaining call and 1 work unit. This processing completed in all cases, adding `wall_network` to available_outputs when inputs like `wall_axes` and `split_axes` were present. Resource costs were consistent: `-1` remaining_calls and `-1` work_units. The operation is a prerequisite for subsequent steps like `cut_openings` or `trace_rooms`, but its success does not guarantee deliverable acceptance (e.g., `publish` may still fail if `walls_with_openings` or `floor_slabs` are missing).

## FP04-011

The action `extrude_walls` with argument `work_order_id` produces `wall_solids`, adding it to available_outputs. This requires `wall_axes` (present in all cases) and consumes 1 work unit and 1 remaining call. Immediate effect: `processing_completed` with `wall_solids` added. Submission (`publish`) requires all required_output artifacts (e.g., `walls_with_openings`, `floor_slabs`). Cases where these were present before submission (e.g., R10, R12, R14, R19, R20) achieved `publication_accepted`; others failed due to missing artifacts. Hypothesis: `publication_accepted` depends on all required_output artifacts being present in available_outputs before `publish` is called.

## FP04-012

The action `cut_openings` successfully produces `walls_with_openings`, adding it to the inventory and consuming one work unit and one remaining call. For submission, when the required output is `complete_model`, both `floor_slabs` and `walls_with_openings` must be present (as seen in cases R10, R12, R16), while `walls_with_openings` alone suffices for its target (cases R05, R14, R19, R20). The rejection in R04 likely stems from missing `floor_slabs` despite `walls_with_openings` being present, highlighting that `complete_model` requires additional components. Immediate effect: `walls_with_openings` is added; submission acceptance depends on the required output and full inventory of its prerequisites.
