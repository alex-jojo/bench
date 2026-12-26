# L1 Skill Library

## FP05-001

The action 'trace_rooms' was executed with work_order_id 'floor-plan-FP05-training-R10', but it resulted in 'candidate_void' because the required output 'walls_with_openings' was absent from the available_outputs. The immediate effect removed 'assembled_plan', 'split_axes', 'wall_axes', 'wall_network' from available_outputs (though this may reflect state tracking rather than direct removal) and marked the work order as ended. The failure stemmed from missing prerequisite inputs (walls_with_openings not in available_outputs) and depleted work_units (from 8 to 7). The hypothesis is that the absence of 'walls_with_openings' in the pre-call inventory (confirmed by available_outputs) directly caused the 'candidate_void' status, as the action required this output to proceed.

## FP05-002

The action `stitch_sheets` with arguments `{"work_order_id": "floor-plan-FP05-training-..."}` produces `assembled_plan` in available_outputs, consuming 1 work unit and 1 remaining call. Immediate effect: `assembled_plan` is added, `work_units` decreases by 1, and `remaining_calls` decreases by 1. Prerequisites: `east_metric`, `source_sheets`, and `west_metric` must be present in available_outputs (confirmed in all cases). Submission success depends on the required_output (e.g., `door_positions`, `floor_slabs`, etc.) being present in the inventory at publication. Failed submissions (e.g., R05, R07) occurred when required_output was absent despite `assembled_plan`. Resource costs: 1 work unit and 1 call per call. Hypothesis: `stitch_sheets` succeeds if `east_metric`, `source_sheets`, and `west_metric` are present; publication succeeds only if the required_output (e.g., `door_positions`) is fully generated and confirmed in available_outputs before calling `publish`.

## FP05-003

The action `resolve_door_positions` successfully generated the `door_positions` output in all cases, consuming 1 call and 1 work unit each time. This output was added to the inventory, enabling submissions where `door_positions` was the required deliverable (e.g., R01, R11). However, submissions for broader deliverables like `complete_model` (R03, R08) or `walls_with_openings` (R04) failed due to missing required outputs (e.g., `walls_with_openings`, `floor_slabs`). The hypothesis is: **`resolve_door_positions` succeeds if `assembled_plan`, `wall_axes`, and `split_axes` are present, but submission acceptance depends on additional required outputs (e.g., `walls_with_openings` or `floor_slabs`) being completed.**

## FP05-004

The action `calibrate_east_sheet` was executed with the prerequisite that `source_sheets` was present in the inventory. It successfully produced `east_metric`, adding it to the available outputs. Resource costs included a decrease of 1 in remaining calls and 1 work unit. Subsequent submission attempts failed due to missing required outputs (e.g., `door_positions`, `floor_slabs`, `walls_with_openings`, `complete_model`), but this action itself was valid and completed processing. The hypothesis is that `calibrate_east_sheet` succeeds when `source_sheets` is available, yielding `east_metric` without requiring `west_metric` or other dependencies.

## FP05-005

The action `build_floor_slabs` successfully generates `floor_slabs` when called, adding it to `available_outputs` and consuming one work unit and call. Immediate effects include inventory updates (e.g., `floor_slabs` added) and resource deductions (e.g., `work_units` reduced by 1). Submission success depends on the `required_output` matching the inventory: `floor_slabs` alone suffices for room floor deliverables (e.g., R02, R12, R18), but `complete_model` (R08, R09, R16) requires additional outputs like `walls_with_openings` and `wall_solids`, which were absent in some cases (e.g., R08, R04). Prerequisites for submission include verifying `required_output` alignment with `available_outputs`, while `build_floor_slabs` itself only requires prior existence of `room_boundaries` and `wall_network` (shared in starting_stock). Failed submissions (e.g., R04, R08) highlight the need to ensure all deliverable components are present before invoking `publish`.

## FP05-006

The action `trace_rooms` successfully generates `room_boundaries` by analyzing enclosed spaces, adding this output to the inventory and consuming 1 work unit and 1 remaining call. This operation is prerequisite for deliverables requiring room data (e.g., `floor_slabs`). Submissions succeed only when the required output (e.g., `floor_slabs`, `complete_model`) is confirmed in the inventory. For example, in **R02**, `floor_slabs` were present, enabling acceptance, while in **R04**, missing `walls_with_openings` caused rejection. Hypothesis: Submission acceptance depends on the presence of the exact `required_output` in the inventory, not just intermediate outputs like `room_boundaries`.

## FP05-007

The action `split_intersections` was executed with the argument `work_order_id` bound to the respective work order. It required `wall_axes` as an input and produced `split_axes`, which was added to the inventory. Resource costs included a reduction of 1 work unit and 1 remaining call. The operation status was `processing_completed` in all cases. Submissions for `door_positions`, `floor_slabs`, and `walls_with_openings` were accepted only when the required output (e.g., `door_positions`) was present in the inventory; otherwise, they were rejected. The hypothesis is that `split_intersections` succeeds if `wall_axes` is available, and submissions succeed only if the required_output (e.g., `door_positions`) is confirmed in the inventory before calling `publish`.

## FP05-008

The action `extract_wall_axes` consistently adds `wall_axes` to inventory while consuming 1 work unit and 1 call per execution. Its success depends only on available inputs (e.g., `assembled_plan`, `source_sheets`, `east_metric`, `west_metric`) being present in starting_stock or confirmed inventory. Submission via `publish` requires additional outputs like `door_positions` (for door tables) or `floor_slabs` (for room floors) to be confirmed in inventory before the requested deliverable can be accepted. Cases where `publish` failed (e.g., R05, R07) lacked these required outputs despite `extract_wall_axes` completing successfully. Resource limits (work_units, remaining_calls) and unmet prerequisites (e.g., missing `door_positions`) directly caused publication rejections, not the `extract_wall_axes` operation itself.

## FP05-009

The action `build_wall_footprints` successfully produced `wall_footprints` by processing inputs from the inventory, which included `assembled_plan`, `east_metric`, `source_sheets`, `split_axes`, `wall_axes`, `wall_network`, and `west_metric`. This operation consumed one work unit and one remaining call, adding `wall_footprints` to the available outputs. The prerequisite was the absence of `wall_footprints` in the pre-call inventory, confirmed across all cases. Immediate effects included inventory updates (`wall_footprints` added) and resource deductions (`remaining_calls` and `work_units` reduced by 1). Subsequent submissions (e.g., `publish`) depended on additional artifacts like `floor_slabs` or `walls_with_openings`, which were handled separately. The hypothesis: if the inventory contains the required starting_stock and lacks `wall_footprints`, `build_wall_footprints` will complete successfully, adding the output and reducing resources.

## FP05-010

The action `weld_endpoints` was executed with the following prerequisites and effects: **Prerequisites** required `assembled_plan`, `east_metric`, `source_sheets`, `split_axes`, `wall_axes`, and `west_metric` in the pre-call inventory. **Immediate Effect**: Added `wall_network` to available outputs, consumed 1 work unit, and reduced remaining calls by 1 (`operation_status`: `processing_completed`). Submissions using `publish` succeeded only when required outputs (e.g., `door_positions`, `floor_slabs`, `walls_with_openings`) were confirmed in inventory. **Hypothesis**: The presence of `split_axes` and `wall_axes` in the pre-call inventory predicts successful `weld_endpoints` execution, while missing required outputs (e.g., `door_positions`) during submission predicts `publication_rejected`.

## FP05-011

```json
{
  "skill": "The action 'extrude_walls' successfully produces 'wall_solids' when 'wall_axes' and related metrics (e.g., 'assembled_plan', 'east_metric', 'west_metric') are present in the inventory. This operation consumes 1 work unit and 1 remaining call. For submission, 'publish' succeeds only if the required_output (e.g., 'complete_model' or 'walls_with_openings') is fully prepared: 'complete_model' needs 'floor_slabs' and 'walls_with_openings', while 'walls_with_openings' requires 'cut_openings' to complete walls. Prerequisites for 'extrude_walls' include 'wall_axes' and 'split_axes'; missing 'walls_with_openings' or 'floor_slabs' during submission causes 'publication_rejected'."
}
```

## FP05-012

The action `cut_openings` successfully produced `walls_with_openings` in all cases, consuming 1 work unit and 1 remaining call. Submission via `publish` succeeded only when the required_output (`complete_model` or `walls_with_openings`) was fully satisfied by the inventory. For example, in **R03**, submission failed despite `walls_with_openings` because `floor_slabs` and `room_boundaries` were missing from the required `complete_model`. In contrast, **R06** and **R14** succeeded for `walls_with_openings` as their required_output was met. The hypothesis: *Submission of `complete_model` requires both `walls_with_openings` and `floor_slabs`/`room_boundaries` to be present in the inventory.*

## FP05-013

Calibrate the west fragment to produce west_metric, requiring east_metric and source_sheets as prerequisites. The action adds west_metric to available_outputs, consumes 1 work unit, and reduces remaining_calls by 1. Submission success depends on required_output presence (e.g., door_positions for R01 vs. floor_slabs/walls_with_openings for R07/R17).
