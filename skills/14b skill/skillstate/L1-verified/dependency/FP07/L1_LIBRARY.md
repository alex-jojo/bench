# L1 Skill Library

## FP07-001

The action `resolve_door_positions` was attempted with the required output `door_positions` but failed due to missing prerequisites. The immediate effect was `candidate_void`, ending the work order. The pre-call inventory included `assembled_plan`, `source_sheets`, `wall_axes`, `wall_network`, and `west_metric`, but lacked `walls_with_openings` (produced by `cut_openings`) or `door_positions` itself, which are likely prerequisites. The action consumed 1 work unit and 1 remaining call, leaving `work_units=6` and `remaining_calls=8`. No outputs were added; the void status indicates the operation could not proceed without required inputs like wall solids with openings or explicit door data.

## FP07-002

The action `trace_rooms` was attempted with work_order_id `floor-plan-FP07-training-R05`, but it resulted in `candidate_void` due to a prior irreversible failure or repeated operation. The pre-call inventory included `assembled_plan`, `east_metric`, `source_sheets`, `split_axes`, `wall_axes`, `wall_network`, and `west_metric`. The immediate effect voided the candidate, reduced `remaining_calls` by 1, consumed 1 work unit, and ended the work order. The required output `walls_with_openings` was not produced, and the action's failure likely stemmed from a missing prerequisite (e.g., unprocessed wall solids or room boundaries) or a rule violation (e.g., reusing a completed operation). The hypothesis: `trace_rooms` failed because its prerequisites (e.g., `room_boundaries` from prior steps) were incomplete or the operation was repeated, leading to `candidate_void` and terminating the order.

## FP07-003

The action `stitch_sheets` was executed with inputs `east_metric`, `source_sheets`, and `west_metric` (present in starting_stock). It added `assembled_plan` to available_outputs, consuming 1 work unit and 1 remaining call. Subsequent submissions (e.g., `publish`) succeeded only when the required_output (e.g., `floor_slabs`, `door_positions`) was fully produced, as seen in R01 (accepted) vs. others (rejected due to missing outputs like `walls_with_openings` or incomplete inventory). The hypothesis: `stitch_sheets` succeeds when its prerequisites are met, but deliverable acceptance depends on the full completion of the required_output and its dependencies.

## FP07-004

resolve_door_positions requires assembled_plan, east_metric, source_sheets, split_axes, wall_axes, and west_metric to produce door_positions. Processing consumes 1 work unit and 1 remaining call, adding door_positions to available_outputs. The operation succeeds when all required inputs are present in the last confirmed inventory, as evidenced by consistent processing_completion status across 10 cases. Submission acceptance depends on deliverable completeness, with publication_accepted when required_output matches available_outputs (e.g., door_positions for R03/R12/R20).

## FP07-005

```json
{
  "skill": "The action \"calibrate_east_sheet\" was executed with work_order_id \"floor-plan-FP07-training-R05\" (and variants). Prerequisites: \"source_sheets\" was present in available_outputs. Immediate effect: \"east_metric\" was added to available_outputs, consuming 1 remaining_call and 1 work_unit. Subsequent submissions (e.g., R15/R19) failed due to missing required outputs (\"floor_slabs\", \"complete_model\") despite \"east_metric\" being present. Processing completed successfully, but deliverable acceptance required additional steps (e.g., \"trace_rooms\", \"cut_openings\") not yet executed."
}
```

## FP07-006

The action `build_floor_slabs` produces `floor_slabs` when executed, requiring no direct prerequisites beyond the starting_stock (e.g., `assembled_plan`, `east_metric`, `room_boundaries`, etc.). It consumes 1 work unit and 1 remaining call. Immediate effect: `floor_slabs` is added to available_outputs. Submission success depends on the required_output: if `floor_slabs` is the target (as in R01, R13, R18), publication is accepted; if the target requires additional outputs like `walls_with_openings` (as in R04, R09), submission fails unless those are also present. Resource costs are consistent (−1 work unit, −1 call) across all cases.

## FP07-007

The action 'trace_rooms' adds 'room_boundaries' to available outputs, consuming 1 remaining call and 1 work unit. Immediate effect: 'room_boundaries' is added. Submission acceptance depends on additional prerequisites (e.g., 'walls_with_openings', 'door_positions') beyond 'room_boundaries'. Hypothesis: 'trace_rooms' succeeds if 'assembled_plan', 'wall_axes', and 'wall_network' are present; submission acceptance requires all required_output components (e.g., 'floor_slabs' for R01, 'complete_model' for R02) to be fully generated.

## FP07-008

The action `split_intersections` requires `wall_axes` and starting_stock containing `assembled_plan`, `east_metric`, `source_sheets`, and `west_metric` to produce `split_axes` (added to available_outputs). Immediate effect: processing completes, `split_axes` is added, `remaining_calls` and `work_units` decrease by 1. Publication acceptance depends on the required_output (e.g., `door_positions`, `floor_slabs`) being present in the inventory before submission. Hypothesis: `split_intersections` succeeds if `wall_axes` is present; publication is accepted only if the required_output is confirmed in available_outputs, as seen in cases R01, R03, R06, R12, R18 (accepted) vs. R07, R15, R19 (rejected due to missing required_output).

## FP07-009

The action `extract_wall_axes` was executed across multiple work orders, producing `wall_axes` and consuming 1 work unit and 1 remaining call. This processing was successful in all cases, adding `wall_axes` to the inventory. However, submission outcomes varied: acceptance required the presence of `floor_slabs` (R01, R12) or `door_positions` (R12), while rejections occurred when required outputs like `floor_slabs` (R08, R15) or `walls_with_openings` (R17) were absent. The hypothesis is that `extract_wall_axes` succeeds when `assembled_plan`, `east_metric`, and `source_sheets` are present, but submission depends on downstream outputs like `floor_slabs` or `door_positions` being completed, which were missing in cases with rejected submissions.

## FP07-010

The action 'build_wall_footprints' successfully generates 'wall_footprints' when executed with pre-call inventory containing assembled_plan, east_metric, source_sheets, split_axes, wall_axes, wall_network, and west_metric. This adds 'wall_footprints' to available_outputs, consumes 1 remaining_call and 1 work_unit, and completes processing without failure. The operation status is 'processing_completed' across all cases, with no evidence of missing inputs or resource depletion. Submission via 'publish' is deferred until deliverable-specific prerequisites (e.g., floor_slabs, door_positions) are met. Hypothesis: 'wall_footprints' is reliably produced when the required input set is fully present, and its addition enables subsequent steps like floor slab generation or door positioning.

## FP07-011

The `weld_endpoints` action successfully generates `wall_network` by joining coincident wall endpoints, adding it to available_outputs while consuming 1 work unit and 1 remaining call. This step is critical for subsequent operations like `extrude_walls` or `cut_openings`, which depend on a connected wall network. Submissions succeed only when all required outputs (e.g., `floor_slabs`, `walls_with_openings`, `door_positions`) are confirmed in available_outputs. For example, R01's `publish` succeeded because `floor_slabs` was present, while R02's `publish` failed due to missing `walls_with_openings`. A testable hypothesis: `weld_endpoints` completes only if `wall_axes` and `split_axes` are in inventory, and submissions for `complete_model` require both `floor_slabs` and `walls_with_openings` to be present.

## FP07-012

The extrude_walls action requires wall_axes and wall_network as prerequisites, which are consistently present in the inventory before execution. It successfully produces wall_solids without resource conflicts, but submission of complete_model fails due to missing floor_slabs and door_positions. These dependencies are not generated by extrude_walls, indicating separate prerequisites for final delivery. The one unknown case may involve incomplete processing of floor_slabs or door_positions, which are required for acceptance but not guaranteed by extrude_walls alone. The action’s immediate effect is reliable when inputs are confirmed, but submission outcomes depend on unaddressed downstream steps.

## FP07-013

The action 'cut_openings' generates 'walls_with_openings' when executed, adding it to available_outputs while consuming one work unit and remaining call. Submission acceptance depends on whether the required_output matches the inventory state: cases requiring 'walls_with_openings' (e.g., R06, R14) achieved 'publication_accepted', while cases needing 'complete_model' (e.g., R02, R10, R16) were rejected unless 'floor_slabs' and other components were present. Prerequisites include prior completion of 'wall_solids' and 'door_positions', with no direct dependency on 'walls_with_openings' itself. Resource costs decrease work_units and remaining_calls by 1 per execution. Submission outcomes hinge on alignment between required_output and inventory, not the action’s immediate effect alone. One uncertain case exists where 'cut_openings' was executed but prediction was null, leaving unobserved status unresolved.

## FP07-014

The action `calibrate_west_sheet` was executed successfully in multiple cases (R05, R07, R08, R17), adding `west_metric` to the inventory while decrementing `remaining_calls` and `work_units` by 1. However, subsequent `publish` attempts failed due to missing required outputs (e.g., `door_positions`, `floor_slabs`, `walls_with_openings`) despite the presence of `assembled_plan`, `east_metric`, `source_sheets`, and `wall_axes`. The prerequisites for `calibrate_west_sheet` included `east_metric` (in R07–R17) or `source_sheets` (in R05), with no direct dependency on the target deliverable. Resource costs were minimal (1 call, 1 work unit). Submission failures stemmed from incomplete inventory for the requested deliverables, not from the calibration step itself.
