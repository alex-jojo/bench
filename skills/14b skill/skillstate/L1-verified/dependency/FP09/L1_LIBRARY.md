# L1 Skill Library

## FP09-001

The action `build_wall_footprints` was attempted with work_order_id `floor-plan-FP09-training-R10`, but it resulted in `candidate_void` due to missing prerequisites or a repeated operation. The pre-call inventory included `assembled_plan`, `east_metric`, `source_sheets`, `split_axes`, `wall_axes`, `wall_network`, and `west_metric`, but `wall_footprints` was absent, indicating the required input for this step was not available. This voided the candidate, consumed one call, reduced remaining_calls by 1, and ended the work order. The immediate effect added `candidate_voided` to the state and decremented `work_units` by 1, but no outputs were added or removed. The failure suggests the operation was either redundant or lacked necessary dependencies, such as unprocessed wall axes or network data.

## FP09-002

The action 'stitch_sheets' was executed with the work_order_id parameter, requiring 'east_metric', 'source_sheets', and 'west_metric' in the pre-call inventory. It successfully produced 'assembled_plan' as an added output, consuming 1 work unit and 1 remaining call. All cases confirmed processing completion without failure, validating the tool's dependency on the three input metrics and its role in assembling the plan.

## FP09-003

resolve_door_positions was executed successfully across multiple cases, adding 'door_positions' to available_outputs. Prerequisites included 'assembled_plan', 'east_metric', 'source_sheets', and 'split_axes' in the inventory. Immediate effect: 'door_positions' added, remaining_calls decreased by 1, work_units decreased by 1. Submission via 'publish' varied: accepted when 'door_positions' matched the required_output (e.g., R01, R12), but rejected when incomplete (e.g., R03, R08). Processing succeeded due to valid inputs, but deliverable acceptance depended on full inventory alignment with the target.

## FP09-004

The action `calibrate_east_sheet` succeeds when `source_sheets` is present in the inventory, adding `east_metric` while consuming 1 work unit and 1 call. Success is consistent across examples with `source_sheets` (even when `west_metric` is absent), suggesting it is the sole required input. The tool's unspecified prerequisites are inferred from shared inputs in the examples. Resource depletion and inventory updates are tracked, but other prerequisites remain unconfirmed due to limited data. Processing completes (`processing_completed`) regardless of `starting_stock` variations, as long as `source_sheets` is available.

## FP09-005

The action `build_floor_slabs` reliably adds `floor_slabs` to inventory, consuming 1 work unit and 1 call. Submission success depends on fulfilling all required outputs: `floor_slabs` is necessary but insufficient for `complete_model` (e.g., R09, R16), which also requires `walls_with_openings`. For `floor_slabs`-only targets (e.g., R02, R11), submission succeeds if `floor_slabs` is present and no other required outputs are missing. Hypothesis: **Submission acceptance depends on the full fulfillment of required_output, with `floor_slabs` being a necessary but not always sufficient condition**. Consistent cases (6) support this, while 3 unknowns leave uncertainty about unobserved dependencies.

## FP09-006

The action `trace_rooms` with argument bindings `{"work_order_id": "floor-plan-FP09-training-XXX"}` produces `room_boundaries` by analyzing enclosed rooms. This adds `room_boundaries` to available_outputs, consumes 1 work unit, and reduces remaining_calls by 1. Immediate effect: `room_boundaries` is added. Submission requires `floor_slabs` (for R02/R11/R20), `walls_with_openings` (for R04/R14), or `complete_model` (for R03/R08/R09/R16). Submissions succeed only if all required outputs (e.g., `floor_slabs`, `walls_with_openings`, `door_positions`) are present in available_outputs; otherwise, they are rejected. Resource costs: work_units -=1, remaining_calls -=1. Prerequisite: `assembled_plan`, `east_metric`, `source_sheets`, `split_axes`, `wall_axes`, `wall_network`, `west_metric` must be in available_outputs. Missing required outputs (e.g., `walls_with_openings` in R03) or incomplete inventory leads to publication_rejected.

## FP09-007

The action `split_intersections` was executed with the work_order_id as the argument. It successfully produced the output `split_axes`, which was added to the available_outputs. The operation consumed one remaining_call and one work_unit, with the status `processing_completed`. The prerequisite inventory included `wall_axes`, `assembled_plan`, `east_metric`, `source_sheets`, and `west_metric`. The hypothesis is that `split_intersections` requires `wall_axes` to succeed, and its completion enables subsequent steps like `resolve_door_positions` or `weld_endpoints`. Submissions relying on `split_axes` were conditionally accepted, depending on whether downstream outputs like `door_positions` or `walls_with_openings` were fully realized.

## FP09-008

The action `extract_wall_axes` requires the starting_stock to include `assembled_plan`, `east_metric`, `source_sheets`, and `west_metric` (as seen in cases R01-R02, R06-R07, R10-R11, R12-R17, R19). It produces `wall_axes` by extracting wall axes across the plan, consuming 1 remaining_call and 1 work_unit. Immediate effect: `wall_axes` is added to available_outputs. Submission success (e.g., R01, R02, R11, R12) depends on additional prerequisites like `door_positions` or `floor_slabs` being present, which are not directly produced by this action. Failed submissions (e.g., R06, R07, R08, R17, R19) indicate missing required outputs like `floor_slabs` or `walls_with_openings`. Hypothesis: `extract_wall_axes` succeeds if `assembled_plan`, `east_metric`, `source_sheets`, and `west_metric` are present, but deliverable acceptance requires downstream outputs like `door_positions` or `floor_slabs` (via `resolve_door_positions` or `build_floor_slabs`) to be confirmed in inventory.

## FP09-009

The action `build_wall_footprints` was executed successfully across all cases, requiring prerequisites such as `assembled_plan`, `east_metric`, `source_sheets`, `split_axes`, `wall_axes`, `wall_network`, and `west_metric` (with optional `room_boundaries` or `door_positions` depending on the work order target). It added `wall_footprints` to the inventory, decrementing `remaining_calls` and `work_units` by 1. Immediate effect: `wall_footprints` was added, and operation status was `processing_completed`. Submission via `publish` succeeded only when `walls_with_openings` (via `extrude_walls` + `cut_openings`) or `complete_model` (including `floor_slabs`) were also present, as seen in cases R05, R09, R14, R16, and R18. Failed submissions (e.g., R03, R04, R15) lacked required outputs like `walls_with_openings` or `floor_slabs`. Hypothesis: `build_wall_footprints` succeeds with the listed prerequisites and adds `wall_footprints`, but submission depends on subsequent steps (e.g., `extrude_walls`, `cut_openings`, `build_floor_slabs`) to fulfill the `required_output` (e.g., `walls_with_openings` or `complete_model`).

## FP09-010

The `weld_endpoints` action was executed with the work_order_id parameter, successfully producing the `wall_network` output. This required the presence of `split_axes` and `wall_axes` in the available_outputs. The operation consumed one remaining_call and one work_unit, adding `wall_network` to the inventory. Submissions using `publish` occurred later, but the immediate effect of this action was processing completion with no failures. The hypothesis is that `weld_endpoints` succeeds when `split_axes` and `wall_axes` are present, as observed in all cases where it was called with those prerequisites met.

## FP09-011

The action `extrude_walls` successfully generated `wall_solids` in all cases, adding it to available_outputs while consuming 1 work unit and 1 remaining call. Prerequisites included `wall_network` and `wall_axes` (present in starting_stock or earlier processing). Immediate effects: `wall_solids` added, `work_units` reduced by 1, `remaining_calls` reduced by 1. Submissions failed in R03 due to missing `walls_with_openings` (produced by `cut_openings`), while R05/R14 succeeded after `cut_openings` completed. Hypothesis: `extrude_walls` is necessary but not sufficient for acceptance; `walls_with_openings` must also be present for publication. Resource costs were consistent (1 work unit, 1 call) across all cases.

## FP09-012

The action `cut_openings` successfully produced `walls_with_openings` by consuming `wall_solids` and `door_positions` as prerequisites, costing 1 work unit and 1 remaining call. This output was confirmed in all cases (R03, R05, R09, R14, R16, R18) where `wall_solids` and `door_positions` were present in the pre-call inventory. Submissions succeeded when `walls_with_openings` matched the `required_output` (e.g., R05, R14 for `walls_with_openings`; R09, R16, R18 for `complete_model` with `floor_slabs` also present). However, R03 failed submission due to missing `floor_slabs` despite `walls_with_openings`, highlighting that `required_output` completeness depends on all deliverable components being confirmed. Resource costs were consistent: -1 work unit and -1 remaining call per execution. No inventory conflicts or repeated operations were recorded.

## FP09-013

The action **calibrate_west_sheet** was executed with the argument `work_order_id` bound to distinct values across cases (e.g., `floor-plan-FP09-training-R01`). It **added** `west_metric` to `available_outputs`, **depleting** 1 work unit and 1 remaining call in all cases. Processing succeeded (`processing_completed`) because `source_sheets` (and `east_metric` in some cases) were present in the pre-call inventory. However, submissions failed (`publication_rejected`) in cases where the required_output (`floor_slabs`, `walls_with_openings`) was absent, despite `west_metric` being generated. The hypothesis: **submission acceptance depends on the presence of the required_output in the inventory**, not just intermediate outputs like `west_metric`. Resource costs were minimal (1 work unit, 1 call) but critical for processing completion.
