# L1 Skill Library

## FP12-001

The action 'build_wall_footprints' failed with status 'candidate_void' because the required output 'walls_with_openings' depends on 'cut_openings', which requires 'wall_solids' and 'door_positions' as prerequisites. These were absent from the available_outputs ['assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network'], confirming the operation could not proceed. The void status reflects missing dependencies for the deliverable, not a direct failure of 'build_wall_footprints' itself. The hypothesis: absence of 'wall_solids' and 'door_positions' in the inventory rules out 'cut_openings', making 'walls_with_openings' unattainable, hence the void.

## FP12-002

The action resolve_door_positions was executed but failed due to missing prerequisites, leading to candidate_void. However, cross_feedback reveals that resolve_door_positions produces door_positions (added to inventory post-execution), contradicting the hypothesis that door_positions was absent. The void likely resulted from unexecuted cut_openings, which requires walls_solids (missing in the original inventory). The revised rule confirms that resolve_door_positions does not require door_positions as input, and the failure stemmed from missing walls_solids, not door_positions. The deliverable walls_with_openings remains unaccepted due to incomplete prerequisites.

## FP12-003

The action **stitch_sheets** was executed with the argument `work_order_id: floor-plan-FP12-training-R06`, requiring the input `source_sheets` (present in the initial inventory) to produce `assembled_plan`. This added `assembled_plan` to the inventory while consuming 1 call and 1 work unit. The operation succeeded (`processing_completed`), confirming the prerequisite `source_sheets` was met. No outputs were removed. Submission via `publish` remains pending, as the required output `walls_with_openings` has not yet been generated.

## FP12-004

The action `resolve_door_positions` successfully adds `door_positions` to inventory but does not guarantee publication acceptance. Publication status depends on whether all required_output artifacts (e.g., `walls_with_openings`, `floor_slabs`, `complete_model`) are confirmed in inventory before `publish` is called. However, examples show inconsistent outcomes: some cases with all required outputs still resulted in `publication_rejected`, while others with partial inventory achieved `processing_completed`. This suggests that while presence of required artifacts is necessary, additional unobserved conditions (e.g., resource limits, work order binding) may also affect publication. Uncertainty remains about whether missing artifacts or other factors caused rejections in cases where required outputs were present.

## FP12-005

The action `build_floor_slabs` was executed with the prerequisite inventory containing `assembled_plan`, `metric_mosaic`, `room_boundaries`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network`. It produced `floor_slabs` and consumed 1 work unit and 1 remaining call. Submission acceptance for `floor_slabs` (e.g., in R03, R15) required only `floor_slabs` in inventory, while `complete_model` (e.g., R10, R12) required additional outputs like `walls_with_openings` and `door_positions`. A hypothesis: **Submission succeeds only if all required_output artifacts (e.g., `walls_with_openings`, `floor_slabs`) are confirmed in inventory, with no missing inputs or repeated operations.**

## FP12-006

The action **calibrate_mosaic** was executed with prerequisites **assembled_plan** and **source_sheets** in the inventory. It produced **metric_mosaic**, consuming 1 work unit and 1 remaining call. The hypothesis is that **calibrate_mosaic** requires **assembled_plan** and **source_sheets** to succeed, adding **metric_mosaic** to the inventory while decrementing resources. This aligns with observed outcomes in cases R01 and R06, where **metric_mosaic** was added to available_outputs after processing, with no failures or voids recorded.

## FP12-007

The action 'trace_rooms' consistently generates 'room_boundaries' from 'assembled_plan' and 'wall_network', but submission acceptance depends on prerequisites like 'door_positions', 'walls_with_openings', and 'floor_slabs'. Failed submissions (e.g., R02, R08) occur when these dependencies are missing. 'trace_rooms' adds 'room_boundaries' to inventory regardless of other states, but 'publish' requires all required outputs to be confirmed. The unknown case (prediction null) leaves uncertainty about 'trace_rooms' outcomes in incomplete contexts. No contradictions exist, but one case remains unobserved. Submission success hinges on inventory completeness, not direct dependencies of 'trace_rooms' itself.

## FP12-008

The action `split_intersections` was executed with the argument binding `work_order_id` to various training cases (e.g., `floor-plan-FP12-training-R01`). It required `wall_axes` in the inventory and produced `split_axes`, adding this output to the available inventory. Each call consumed 1 work unit and 1 remaining call. Submissions (via `publish`) succeeded only when the required output (e.g., `door_positions`, `floor_slabs`, or `complete_model`) was explicitly present in the inventory before publication. For example, in **R01**, submission succeeded because `door_positions` was available, while in **R02**, submission failed due to missing `walls_with_openings`. The hypothesis is: `split_intersections` requires `wall_axes` and produces `split_axes`, which is a prerequisite for downstream operations but not a deliverable itself. Submission success depends on the presence of the exact `required_output` (e.g., `door_positions`) in the inventory, independent of `split_axes`.

## FP12-009

The action `extract_wall_axes` was executed with no explicit input requirements, adding `wall_axes` to the inventory. It consumed 1 work unit and 1 remaining call, succeeding in all cases where `assembled_plan` and `source_sheets` were present in the pre-call available_outputs. The output `wall_axes` was confirmed added, and no outputs were removed. Submissions were handled separately via `publish`, with acceptance dependent on deliverable completeness. The hypothesis is that `extract_wall_axes` requires `assembled_plan` and `source_sheets` in the inventory to succeed, as these were consistently present in pre-call states across cases.

## FP12-010

The action `build_wall_footprints` requires `assembled_plan`, `wall_axes`, and `metric_mosaic` in starting_stock to produce `wall_footprints` successfully. When these prerequisites are present, processing completes without failure, adding `wall_footprints` to inventory and reducing work_units by 1. However, if starting_stock lacks these inputs (e.g., only `source_sheets`), the operation fails, voiding the candidate and leaving `wall_footprints` unproduced. Submission acceptance depends on all required outputs (like `walls_with_openings`) being confirmed in inventory, which may require subsequent steps like `cut_openings` after `wall_footprints` is available. The counterexample highlights that missing prerequisites in starting_stock directly cause failure, while consistent cases confirm the necessity of these inputs. Uncertainty remains about unobserved cases where starting_stock completeness is unknown.

## FP12-011

The action 'weld_endpoints' successfully generates 'wall_network' when prerequisites include 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', and 'wall_axes' in available_outputs. This consumes 1 work unit and 1 remaining call. Submissions (via 'publish') succeed only if the required_output (e.g., 'door_positions', 'floor_slabs', 'complete_model') is explicitly present in available_outputs. For example, R01/R10/R15 achieved 'publication_accepted' by including the target output, while others failed due to missing required_output despite 'wall_network' being added. The hypothesis: 'weld_endpoints' completes when its inputs are confirmed, and 'publish' succeeds only if the work_order's required_output is in available_outputs at submission time.

## FP12-012

The action `extrude_walls` reliably produces `wall_solids`, a prerequisite for `cut_openings` and `walls_with_openings`, but submission success depends on additional dependencies like `door_positions` and `floor_slabs`. Contradictions arise when `extrude_walls` runs but these outputs are absent, showing `wall_solids` alone is insufficient. Uncertainties persist about whether `resolve_door_positions` and `build_floor_slabs` are explicitly required prerequisites, as some cases execute `extrude_walls` without confirming them. The rule holds when all dependencies are present, but unobserved cases with missing dependencies may void candidates or fail submissions. Pre-call conditions must verify `door_positions` and `floor_slabs` availability alongside `wall_solids` for valid submission.

## FP12-013

The action `cut_openings` successfully generates `walls_with_openings` by cutting scheduled openings in wall solids, consuming 1 work unit and 1 remaining call. This operation is prerequisites-free when `wall_solids` is present in the inventory (confirmed in all cases). The immediate effect adds `walls_with_openings` to available outputs, but submission acceptance depends on the required_output: publication is accepted only if `walls_with_openings` (R05, R13, R18) or `complete_model` (R10, R12, R19, R20) is fully satisfied. Cases where `floor_slabs` was missing (e.g., R04, R16) resulted in rejected submissions for `complete_model`, revealing that `floor_slabs` is an implicit prerequisite for `complete_model` but not for `walls_with_openings`. Hypothesis: Submission acceptance for `complete_model` requires both `walls_with_openings` and `floor_slabs` to be present in the inventory.
