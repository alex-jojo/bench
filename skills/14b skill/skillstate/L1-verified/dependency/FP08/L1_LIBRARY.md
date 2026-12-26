# L1 Skill Library

## FP08-001

The action 'resolve_door_positions' failed due to missing prerequisite 'walls_with_openings' in available_outputs. Immediate effect: candidate_voided=true, work_order_ended=true, work_units=8, remaining_calls=10. Required input 'walls_with_openings' (produced by 'cut_openings') was absent, preventing door position calibration. Submission not attempted; deliverable 'door_positions' remains unmet.

## FP08-002

The action `trace_rooms` with work_order_id `floor-plan-FP08-training-R06` failed with status **candidate_void**, likely due to missing prerequisites like `wall_solids` or `door_positions` (not in available_outputs). Immediate effects: `candidate_voided` and `work_order_ended` flags set to true; `work_units` (7 → 6), `remaining_calls` (9 → 8) decremented. Available_outputs were erased post-action. Submission via `publish` was not triggered, as the required_output `walls_with_openings` was unmet. Hypothesis: The void status resulted from incomplete wall construction (e.g., `extrude_walls` or `cut_openings` not executed) or unresolved door positioning (e.g., `resolve_door_positions` missing). Pre-call inventory lacked `wall_solids` (needed for room tracing) and `door_positions` (required for openings). Resource costs: 1 work unit, 1 call consumed.

## FP08-003

The action `stitch_sheets` was executed with the argument `work_order_id` bound to `floor-plan-FP08-training-R06`. It succeeded (`processing_completed`), adding `assembled_plan` to the inventory. Pre-call inventory included `source_sheets` (from starting_stock). Resource costs: 1 call, 1 work unit. Immediate effect: `assembled_plan` added, `source_sheets` retained. No outputs removed. Submission tool `publish` remains pending for the required output `walls_with_openings`, which is not yet present. Hypothesis: If `source_sheets` are available, `stitch_sheets` completes, producing `assembled_plan` and consuming 1 work unit. The deliverable `walls_with_openings` requires subsequent operations (e.g., `cut_openings`).

## FP08-004

The action `resolve_door_positions` with argument `work_order_id` successfully added `door_positions` to the inventory, consuming 1 remaining call and 1 work unit each time. This operation completed without failure, provided the pre-call inventory included `assembled_plan`, `wall_network`, and other foundational outputs. Subsequent submissions (e.g., `publish`) accepted or rejected based on whether required deliverables like `walls_with_openings` or `complete_model` were fully realized. The hypothesis: `resolve_door_positions` succeeds when `assembled_plan` and `wall_network` are present, and the work_order_id matches an active task; submission acceptance depends on the completeness of the target deliverable (e.g., `walls_with_openings` requires `wall_solids` and `door_positions`).

## FP08-005

The action `build_floor_slabs` successfully generated `floor_slabs` by consuming one work unit and one remaining call, adding `floor_slabs` to the inventory. This required prerequisites like `assembled_plan`, `metric_mosaic`, and `room_boundaries` (common in starting_stock). Immediate effects included inventory updates and resource deductions. Submission outcomes varied: acceptance required full deliverables (e.g., `walls_with_openings` or `complete_model`), which were absent in some cases (e.g., R04, R09). Hypothesis: `build_floor_slabs` is necessary but insufficient for publication; deliverable acceptance depends on subsequent steps (e.g., `cut_openings`, `extrude_walls`) to complete required outputs.

## FP08-006

```json
{
  "skill": "The action \"calibrate_mosaic\" successfully generated \"metric_mosaic\" from \"assembled_plan\" (present in starting_stock). This required 1 work unit and 1 remaining call, confirmed in both R01 (door-position table) and R06 (wall model) cases. The output \"metric_mosaic\" was added to available_outputs in both, but submission in R01 was accepted only after additional steps (door_positions, room_boundaries, etc.) were completed. The hypothesis: \"calibrate_mosaic\" succeeds when \"assembled_plan\" is present and no prior processing conflicts, as evidenced by the consistent addition of \"metric_mosaic\" and resource deductions across cases."
}
```

## FP08-007

trace_rooms

Action: trace_rooms with arguments {"work_order_id": "floor-plan-FP08-training-R01"}.

Immediate effect: Added "room_boundaries" to available_outputs, consumed 1 remaining_call, and 1 work_unit.

Prerequisites: Requires assembled_plan and wall_network in available_outputs (confirmed in all cases). Missing inputs (e.g., wall_solids in R01) or incomplete processing (e.g., missing walls_with_openings in R03) may prevent deliverable acceptance.

Hypothesis: trace_rooms succeeds when assembled_plan and wall_network are present, but deliverable acceptance depends on additional processing (e.g., cut_openings, build_floor_slabs) and complete_output alignment with required_output.

## FP08-008

The action **split_intersections** was executed with the argument `work_order_id` bound to the respective work order IDs (e.g., `floor-plan-FP08-training-R01`). The immediate effect was **processing_completed**, adding `split_axes` to `available_outputs`, while decrementing `work_units` and `remaining_calls` by 1. Submissions succeeded (e.g., R01, R02, R05) only when the required output (e.g., `door_positions`, `floor_slabs`, `walls_with_openings`) was confirmed in `available_outputs` at submission. Rejected submissions (e.g., R07, R08) lacked the required output, indicating that **publication acceptance depends on the presence of the required output in the confirmed inventory at submission time**. Resource costs were consistent: 1 `work_unit` and 1 `remaining_call` consumed per action. The hypothesis is: *A submission succeeds if and only if the required output is explicitly present in the last confirmed `available_outputs` before invoking the submission tool.*

## FP08-009

```json
{
  "action": "extract_wall_axes",
  "prerequisites": {
    "available_outputs": ["assembled_plan", "metric_mosaic", "source_sheets"],
    "resources": {"work_units": 12, "remaining_calls": 14}
  },
  "immediate_effect": {
    "added": ["wall_axes"],
    "resource_costs": {"work_units": -1, "remaining_calls": -1},
    "operation_status": "processing_completed"
  },
  "submission_outcomes": {
    "R01": "publication_accepted",
    "R02": "publication_accepted",
    "R17": "publication_rejected",
    "R18": "publication_rejected"
  },
  "hypothesis": "The 'extract_wall_axes' action succeeds when starting_stock includes assembled_plan and source_sheets, but submission acceptance depends on additional outputs like door_positions (R01) or floor_slabs (R02) being present. Rejected submissions (R17/R18) likely lacked required artifacts like walls_with_openings or complete_model." 
}
```

## FP08-010

The action **build_wall_footprints** was executed across 12 cases, requiring inputs like **assembled_plan**, **metric_mosaic**, and **source_sheets** (present in starting_stock). It added **wall_footprints** to available_outputs, costing 1 work unit and 1 remaining call per execution. Submissions (via **publish**) succeeded only when required outputs (e.g., **door_positions**, **floor_slabs**, **walls_with_openings**) were fully present. For example, R01/R02/R05/R12/R13 submissions succeeded, while others failed due to missing dependencies like **room_boundaries** or **wall_solids**. The hypothesis: **build_wall_footprints** completes if **assembled_plan** and **wall_axes** are present, but submission acceptance depends on the specific **required_output** being fully generated (e.g., **floor_slabs** requires **room_boundaries**, **walls_with_openings** requires **wall_solids**).

## FP08-011

The action `weld_endpoints` succeeds when its direct prerequisites (`assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, `wall_axes`) are present in inventory, consuming 1 work unit and 1 call. Its output (`wall_network`) enables downstream operations like `cut_openings` or `build_floor_slabs`, but submission of deliverables (e.g., `door_positions`, `walls_with_openings`) requires these downstream outputs to be completed first. The hypothesis holds consistently across examples, though one unobserved case remains uncertain. Resource costs and execution order align with rules, and no contradictions exist in the inventory changes or operation statuses. Publication depends on confirmed downstream artifacts, not directly on `weld_endpoints` itself.

## FP08-012

The action `extrude_walls` was executed with the argument `work_order_id` bound to the respective work order. It successfully produced `wall_solids` by processing existing wall networks/footprints and axes, consuming 1 work unit and 1 remaining call. The operation status was `processing_completed` in all cases, with `wall_solids` added to `available_outputs`. Submission (via `publish`) was deferred until deliverables like `walls_with_openings` or `complete_model` were fully realized. Prerequisites included `wall_network`, `wall_axes`, and `assembled_plan` in the pre-call inventory; absence of these would have voided the candidate. Resource costs (work_units, remaining_calls) were consistently reduced by 1, and no input conflicts or failures were recorded.

## FP08-013

The action 'cut_openings' successfully produced 'walls_with_openings' by processing 'wall_solids' and 'door_positions' as prerequisites. This added 'walls_with_openings' to the inventory, consuming 1 work unit and 1 remaining call. Submission via 'publish' was accepted when 'walls_with_openings' matched the required_output (e.g., R05, R14, R19), but rejected when additional outputs like 'floor_slabs' were missing (e.g., R03). The hypothesis is that 'cut_openings' requires 'wall_solids' and 'door_positions' to succeed, and submission depends on the required_output being fully met by the inventory.
