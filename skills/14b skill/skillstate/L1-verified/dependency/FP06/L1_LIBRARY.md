# L1 Skill Library

## FP06-001

The action **trace_rooms** failed with status **candidate_void**, voiding the work order. Prerequisites likely included **wall_network** (present) and **room_boundaries** (missing). The operation consumed 1 work unit and 1 remaining call, ending the order. Inventory before: [assembled_plan, metric_mosaic, source_sheets, split_axes, wall_axes, wall_network]. No outputs were added; **room_boundaries** was not produced. The failure stemmed from missing inputs required for room boundary identification, despite available wall network data. Submission was not attempted due to incomplete processing.

## FP06-002

The action **stitch_sheets** was executed with the argument `work_order_id: floor-plan-FP06-training-R08`, requiring the prerequisite `source_sheets` in the pre-call inventory. The immediate effect added `assembled_plan` to available outputs, consumed 1 work unit, and reduced remaining calls by 1. Processing completed successfully, with no outputs removed or replaced. The submission tool `publish` remains active for the required output `walls_with_openings`, which has not yet been produced. Resource costs: 1 work unit and 1 call used. No failures or voids occurred.

## FP06-003

The action `resolve_door_positions` was executed with the argument `work_order_id` set to the respective work order (e.g., `floor-plan-FP06-training-R01`). This operation successfully added `door_positions` to the available outputs, consuming 1 remaining call and 1 work unit. The prerequisite inventory included `assembled_plan`, `metric_mosaic`, and `source_sheets` (from starting_stock), along with other intermediate outputs like `split_axes`, `wall_axes`, and `wall_network`. The immediate effect was confirmed as `processing_completed`, with no outputs removed. Subsequent submissions varied in acceptance, but this action’s direct outcome was consistent across all cases. A testable hypothesis: When `assembled_plan` and `source_sheets` are present, `resolve_door_positions` produces `door_positions` and reduces remaining calls/work units by 1.

## FP06-004

The action 'build_floor_slabs' successfully generates 'floor_slabs' in all cases, adding it to available_outputs while consuming 1 work unit and 1 remaining call. Submissions via 'publish' depend on the required_output: accepted when 'floor_slabs' matches the target (e.g., R02, R12) but rejected when other outputs like 'walls_with_openings' are required (e.g., R04, R09). Hypothesis: 'publish' succeeds only if the required_output is present in available_outputs, independent of other generated artifacts.

## FP06-005

```json
{
  "skill": "The action **calibrate_mosaic** was executed with the required input **assembled_plan** (from starting_stock) and **source_sheets** (from starting_stock). It produced **metric_mosaic**, which was added to available_outputs. The operation consumed 1 work unit and 1 remaining call. In case R01, the subsequent **publish** action succeeded because **door_positions** (from resolve_door_positions) and other prerequisites were present in the inventory. In R08, the deliverable **walls_with_openings** was not yet submitted, leaving the publication status unresolved. The hypothesis is: **calibrate_mosaic** requires **assembled_plan** and **source_sheets** to produce **metric_mosaic**, which is necessary for deliverables requiring calibrated metrics."
}
```

## FP06-006

The action 'trace_rooms' was executed with consistent prerequisites and effects across multiple cases. It required inputs like 'assembled_plan', 'wall_axes', and 'split_axes' (common in starting_stock or available_outputs) and produced 'room_boundaries' upon completion. Each call consumed 1 work unit and 1 remaining call, with operation status 'processing_completed'. Subsequent submissions (e.g., 'publish') depended on additional outputs like 'floor_slabs' or 'walls_with_openings', which were not universally present. The immediate effect added 'room_boundaries' to available_outputs, while resource counts (work_units, remaining_calls) decreased by 1. No failures were recorded for 'trace_rooms', but submission outcomes varied based on required_output completeness.

## FP06-007

The action 'split_intersections' was executed with the prerequisite inventory containing 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'wall_axes'. It added 'split_axes' to available outputs, consuming 1 work unit and 1 remaining call. Processing completed successfully in all cases, but submission outcomes varied: 'publication_accepted' for deliverables like 'walls_with_openings' when required outputs were met, and 'publication_rejected' otherwise. The hypothesis is that 'split_intersections' requires 'wall_axes' as input and produces 'split_axes' upon success, with submission acceptance dependent on downstream processing completeness (e.g., 'door_positions', 'floor_slabs', or 'walls_with_openings') being fully realized in the inventory.

## FP06-008

The action `extract_wall_axes` was executed with the work_order_id parameter, producing the output `wall_axes` and consuming one call and one work unit. This action is a prerequisite for deliverables requiring wall axes data, such as door positioning (R01) or wall network construction (R03). The immediate effect added `wall_axes` to the inventory, enabling subsequent operations like `split_intersections` or `weld_endpoints`. However, submission failures (e.g., R03) indicate that `extract_wall_axes` alone is insufficient for deliverables requiring additional outputs like `floor_slabs` or `walls_with_openings`. The hypothesis is that `extract_wall_axes` succeeds when `assembled_plan` and `metric_mosaic` are present, but deliverable acceptance depends on completing all required outputs (e.g., `door_positions`, `floor_slabs`, `walls_with_openings`) in the inventory.

## FP06-009

The action `build_wall_footprints` was executed across multiple work orders, consistently producing `wall_footprints` and consuming one work unit and one remaining call. Immediate effect: `wall_footprints` added to inventory. Prerequisites: Availability of `assembled_plan`, `metric_mosaic`, `source_sheets`, and `wall_axes` (varied by case). Submissions succeeded only when required outputs (`floor_slabs`, `walls_with_openings`, `complete_model`) were fully met, with `wall_footprints` contributing to `complete_model` and `walls_with_openings` but not alone. Resource costs: -1 work unit, -1 remaining call per call. Submission acceptance depended on full inventory of required outputs, not just `wall_footprints`.

## FP06-010

The action `weld_endpoints` requires `wall_axes` in the available_outputs to produce `wall_network`. It consumes 1 remaining_call and 1 work_unit. Immediate effect: `wall_network` is added to available_outputs. Hypothesis: `weld_endpoints` succeeds only if `wall_axes` is present in the inventory, and the operation status is `processing_completed` when prerequisites are met.

## FP06-011

The action **extrude_walls** was executed with the argument `work_order_id` bound to the respective work order (e.g., `floor-plan-FP06-training-R03`). This processing step successfully generated the output **wall_solids**, adding it to the inventory. The immediate effect included: **added** `wall_solids`, **decremented** `work_units` by 1, and **decremented** `remaining_calls` by 1. Operation status was **processing_completed** in all cases. No inputs were removed; prerequisites (e.g., `wall_network`, `wall_axes`) were present in the pre-call inventory. Resource costs were consistent: 1 work unit and 1 call consumed per execution. Submissions (via `publish`) later depended on additional outputs like `walls_with_openings` or `floor_slabs`, which were not yet available at this stage. A testable hypothesis: `extrude_walls` succeeds only when `wall_network` and `wall_axes` are confirmed in the inventory, and it directly enables subsequent steps like `cut_openings` or `publish` for deliverables requiring `walls_with_openings`.

## FP06-012

The action `cut_openings` succeeds when `wall_solids` and `door_positions` are present, producing `walls_with_openings` and consuming 1 call and work unit. Submission acceptance depends on the required output: `publication_accepted` if `walls_with_openings` is the target, but `publication_rejected` for `complete_model` without `floor_slabs` and `room_boundaries`. Prerequisites are `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`), which must be confirmed in inventory before execution. The required_output determines whether additional outputs like `floor_slabs` are implicitly needed for deliverables beyond `walls_with_openings`.
