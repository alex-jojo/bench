# L1 Skill Library

## FP04-001

The action 'resolve_door_positions' failed due to missing prerequisite 'walls_with_openings'. The failure is confirmed by multiple counterexamples in cross_feedback where 'walls_with_openings' was absent, leading to candidate_void and processing failure. The hypothesis aligns with evidence showing that 'walls_with_openings' is a required input for the action, as its absence directly violates the 'prerequisite availability' rule. However, one case in cross_feedback shows 'walls_with_openings' was present and the action succeeded, confirming sufficiency. The remaining uncertainty is whether 'walls_with_openings' is always necessary (required) or if its presence is simply a condition in some cases. The skill concludes that the failure was directly caused by the missing prerequisite, as stated in the error message and supported by the evidence.

## FP04-002

The action 'stitch_sheets' with work_order_id 'floor-plan-FP04-training-R08' successfully produced 'assembled_plan' (added) and consumed 1 call/work_unit. Pre-call inventory included 'source_sheets'; post-action outputs now include 'assembled_plan' and 'source_sheets'. The operation status was 'processing_completed' with no failures. This confirms that the two fragments were merged into a unified plan, fulfilling the requirement for an assembled drawing. Hypothesis: The presence of 'source_sheets' in pre-call inventory and the use of 'stitch_sheets' tool directly enabled the creation of 'assembled_plan' without missing prerequisites.

## FP04-003

resolve_door_positions added door_positions to available_outputs, consuming 1 call and 1 work_unit per invocation. The action was executed across 12 cases (R01-R20), each time adding 'door_positions' to the inventory and decrementing remaining_calls and work_units. Immediate effect: 'door_positions' is now present in available_outputs for all 12 cases, with no removals or replacements. Processing succeeded in 8 cases (publication_accepted) and failed in 4 (publication_rejected), but the action's direct effect remains the addition of 'door_positions' as a product.

## FP04-004

The action 'build_floor_slabs' was executed across 8 cases (R02–R17), adding 'floor_slabs' to available_outputs in all instances (delta: +1 work_units, -1 remaining_calls). Immediate effects: 6 cases (R03, R10, R11, R12, R16) completed processing successfully, while 2 cases (R02, R17) failed to publish due to unresolved acceptance criteria. Key outputs: 'floor_slabs' (added in all 8 cases), 'walls_with_openings' (present in 5 cases), and 'complete_model' (required in 4 cases). Resource costs: 12 work_units consumed across 8 cases, with 7 remaining_calls after processing. Hypothesis: Successful 'build_floor_slabs' depends on prior 'wall_axes' and 'source_sheets' availability, but submission success hinges on concurrent 'walls_with_openings' completion.

## FP04-005

Calibrate the assembled drawing to produce metric_mosaic, reducing work_units by 1 and remaining_calls by 1. The action successfully added 'metric_mosaic' to available_outputs in both cases (R01 and R08), with no removed outputs. The operation status was 'processing_completed' for both instances, confirming the calibration of the mosaic as a valid, single-use processing step. The hypothesis is that if the initial inventory includes 'assembled_plan' and 'source_sheets', calibrating the mosaic will yield 'metric_mosaic' with the observed resource depletion.

## FP04-006

The action 'trace_rooms' consistently adds 'room_boundaries' to the inventory when executed, consuming 1 work unit and 1 remaining call per call. However, in 2 out of 14 cases, the predicted outcome ('candidate_void' or 'publication_rejected') contradicted the expected 'processing_completed' status, suggesting potential missing prerequisites or context-specific dependencies. The tool's reliability is confirmed in 8 cases, but 4 instances remain uncertain due to inconsistent predictions or missing inventory elements (e.g., 'split_axes' or 'wall_axes' not always present). The 'room_boundaries' output is reliably added, but the required outputs for each context (e.g., 'door_positions', 'walls_with_openings') vary, indicating that 'trace_rooms' may depend on prior steps like 'split_intersections' or 'weld_endpoints'. No clear counterexamples exist, leaving uncertainty about whether the tool's success depends on unobserved factors or inventory state. The work unit and call count decrements are consistent, but the tool's applicability remains ambiguous in 4 cases.

## FP04-007

The action 'split_intersections' was executed across 9 work orders (R01-R18), adding 'split_axes' to available_outputs in all cases. This operation consumed 1 work unit and 1 remaining call per instance, reducing work_units by 1-10 and remaining_calls by 1-13. Submissions for 'door_positions' (R01, R06) and 'complete_model' (R09, R18) were rejected (publication_rejected), while 'floor_slabs' (R03) and 'walls_with_openings' (R02, R17) had mixed outcomes. The immediate effect confirmed 'split_axes' as a critical intermediate output, but submission failures suggest unresolved dependencies on 'wall_axes', 'source_sheets', or 'metric_mosaic' for deliverables like 'complete_model'. A hypothesis: split_axes is necessary for wall intersections, but missing prerequisites (e.g., 'wall_network' or 'room_boundaries') cause submission rejections despite processed outputs.

## FP04-008

The action `extract_wall_axes` was executed across five work orders (R01, R03, R08, R09, R17) with varying `work_order_id`s, producing `wall_axes` in each case. Each invocation added `wall_axes` to available_outputs, reduced remaining_calls by 1, and consumed 1 work_unit. The operation status was `processing_completed` in all instances, confirming no failure or repetition. The prerequisite inventory included `assembled_plan`, `metric_mosaic`, and `source_sheets` from starting_stock. Immediate effect: `wall_axes` added, remaining_calls=12→13, work_units=12→11. Publication status varied (accepted/rejected) but the action itself succeeded. Hypothesis: `wall_axes` is a required intermediate for `door_positions` and `walls_with_openings` in subsequent steps.

## FP04-009

The action 'build_wall_footprints' was executed across 10 cases (R02, R06, R07, R10, R12, R13, R16, R17, R18, R19), each time adding 'wall_footprints' to available_outputs and consuming 1 work unit/remaining_call. The operation status was consistently 'processing_completed' with no failures. However, publication outcomes varied: 4 work orders (R02, R06, R13, R17) failed submission (publication_rejected), while 3 (R10, R12, R16) succeeded (publication_accepted). The 'wall_footprints' output was confirmed in all 10 cases, but the final 'complete_model' submission remained unresolved due to conflicting acceptance statuses.

## FP04-010

The action 'weld_endpoints' successfully generates the 'wall_network' output across multiple cases, adding it to available_outputs while consuming 1 work unit and 1 remaining call. This operation is repeated in 12 distinct work orders (R01-R18), each time confirming 'wall_network' as a confirmed output. The immediate effect is the addition of 'wall_network' to the inventory, with no failures recorded. This output is a prerequisite for subsequent processing steps like 'cut_openings' and 'extrude_walls' in cases where wall connectivity is required. The hypothesis is that 'wall_network' enables accurate wall modeling, but its absence would prevent progress in tasks dependent on wall continuity.

## FP04-011

The action 'extrude_walls' was executed 13 times across 13 cases, each producing 'wall_solids' and reducing remaining_calls by 1 and work_units by 1. 'wall_solids' was added to available_outputs in all cases, but publication acceptance varied: 7 cases failed (e.g., R02, R04, R07, R13, R17, R18, R15) due to missing prerequisites like 'walls_with_openings' or 'door_positions', while 6 cases succeeded (R10, R12, R14, R16, R19, R20) when required outputs were present. The key prerequisite for successful publication is the presence of 'walls_with_openings' (produced by 'cut_openings') and 'door_positions' (produced by 'resolve_door_positions'), which were missing in 7 cases. Hypothesis: If 'walls_with_openings' and 'door_positions' are present in the inventory before 'publish', the operation will succeed.

## FP04-012

The action 'cut_openings' was successfully executed across multiple cases (R04, R05, R10, R12, R14, R16, R19, R20) with the work_order_id 'floor-plan-FP04-training-RXX' (XX=04,05,10,12,14,16,19,20). Each invocation added 'walls_with_openings' to available_outputs, reduced remaining_calls by 1, and consumed 1 work unit. Immediate effect: 'walls_with_openings' was added to the inventory in all 8 cases. Submission outcomes varied: 4 cases (R04, R10, R12, R16, R19) had publication_rejected, while 4 others (R05, R14, R19, R20) achieved publication_accepted. The hypothesis is that the presence of 'assembled_plan', 'metric_mosaic', and 'wall_solids' in starting_stock enabled the processing, but submission acceptance depended on alignment with required_output ('complete_model' vs 'walls_with_openings') and other unobserved validation checks.
