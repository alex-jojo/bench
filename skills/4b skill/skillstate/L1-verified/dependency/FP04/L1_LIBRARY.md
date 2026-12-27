# L1 Skill Library

## FP04-001

Resolve door positions in the wall model, but the action failed due to missing prerequisites.

**Action**: `resolve_door_positions` with `work_order_id` "floor-plan-FP04-training-R08".

**Immediate effect**: Operation status is `candidate_void` (voided). Pre-call inventory included `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network`, but required inputs like `wall_solids` (needed for door positioning) were missing. The action failed because `wall_solids` and `wall_axes` were not confirmed in the inventory, preventing the resolution of door positions. No outputs were added, removed, or replaced. The work order ended with `candidate_voided`: true, consuming 1 work unit and 1 remaining call.

**Analysis**: Across 11 counterexamples, `wall_solids` was consistently absent when `resolve_door_positions` failed, confirming its necessity. However, one case showed `wall_solids` present with successful completion, indicating it is a prerequisite but not the sole determinant. The skill’s failure hinges on missing inputs, aligning with the public context’s rule that single-use processing voids if prerequisites are unmet. Uncertainty remains about whether other factors (e.g., resource limits or workflow dependencies) could also trigger failure in unobserved cases.

## FP04-002

The action 'stitch_sheets' was executed, producing 'assembled_plan' and adding it to available_outputs. Remaining_calls and work_units each decreased by 1. Pre-action inventory included 'source_sheets'; post-action, 'assembled_plan' and 'source_sheets' are available. Processing succeeded (processing_completed), with no output removals. The required output 'walls_with_openings' remains unmet, but 'assembled_plan' is now a confirmed artifact. Next steps depend on whether 'walls_with_openings' is resolved before submission.

## FP04-003

Resolve scheduled door positions in model coordinates using 'resolve_door_positions' with work_order_id 'floor-plan-FP04-training-R01' (case R01), adding 'door_positions' to available_outputs and consuming 1 work unit. This action succeeded in 10/12 cases, with 2 publish submissions rejected (R02, R04) due to missing dependencies. The immediate effect is 'door_positions' added to available_outputs across all cases, with work_units reduced by 1 and remaining_calls decreased by 1 in each. Hypothesis: 'door_positions' is a prerequisite for 'walls_with_openings' (R02, R05, R14, R19, R20) but not for 'complete_model' (R04, R09, R10, R12, R16, R19).

## FP04-004

The 'build_floor_slabs' action reliably produces 'floor_slabs' in 8/8 cases, consuming 1 work unit per call and reducing remaining_calls. Submissions for 'floor_slabs' (R03, R11) succeeded, while 'complete_model' (R09, R17) and 'walls_with_openings' (R02, R17) submissions were rejected. The output 'floor_slabs' became a confirmed artifact in all cases, with no missing prerequisites. One case (R17) incorrectly predicted 'candidate_void' instead of 'processing_completed', though no counterexamples exist. The action’s success depends on available_outputs like 'assembled_plan' and 'metric_mosaic', but submission acceptance depends on additional factors not fully explained. Uncertainty remains about why 'complete_model' submissions failed, as no conflicting evidence exists. The action’s core requirement is 'floor_slabs' presence, but submission outcomes may depend on unobserved conditions. Key uncertainty: the 'candidate_void' prediction in R17, which aligns with no known exceptions. No hidden causes or exceptions are inferred.

## FP04-005

The action 'calibrate_mosaic' was executed with work_order_id 'floor-plan-FP04-training-R01', producing 'metric_mosaic' and consuming 1 call/work unit. The pre-call inventory included 'assembled_plan' and 'source_sheets', with 12 work units and 14 remaining calls. The operation succeeded, adding 'metric_mosaic' to available_outputs and reducing work_units to 11 and remaining_calls to 13. This aligns with the shared prerequisite of 'assembled_plan' in both cases R01 and R08, confirming the tool's validity when 'source_sheets' are present. A testable hypothesis: if 'assembled_plan' and 'source_sheets' are in the inventory, 'calibrate_mosaic' will add 'metric_mosaic' with 1 call/work unit cost, provided no prior 'metric_mosaic' exists.

## FP04-006

The 'trace_rooms' action was executed across 14 cases, adding 'room_boundaries' to available_outputs in each instance. Processing consumed 1 work unit and 1 remaining call per case, with all operations marked as 'processing_completed'. Submissions for 'door_positions' (R01, R13) and 'complete_model' (R04, R09, R10, R12, R18) varied in acceptance: 3 submissions were 'publication_accepted' (R01, R14, R11), 4 were 'publication_rejected' (R02, R04, R09, R15), and 1 was 'publication_rejected' (R18). The consistent addition of 'room_boundaries' across all cases confirms its generation as a direct output of the 'trace_rooms' processing, despite differing submission outcomes for deliverables requiring it.

## FP04-007

The action 'split_intersections' reliably generates 'split_axes' in 9 cases, but 3 instances resulted in 'candidate_void' despite its production. This suggests 'split_axes' is necessary but not sufficient for deliverables like 'walls_with_openings' or 'complete_model', which require additional inputs (e.g., 'wall_solids', 'openings') not fully integrated. The voids likely stem from unobserved prerequisites, as no input conflicts were detected. While 'split_axes' is consistently added, subsequent steps depend on unresolved factors, leaving uncertainty about why some cases failed. The revised rule confirms 'split_intersections' produces 'split_axes' reliably but highlights dependencies on other outputs not fully validated in the evidence. No counterexamples exist, but unobserved cases remain open.

## FP04-008

The action 'extract_wall_axes' added 'wall_axes' to available_outputs, confirming its necessity for subsequent steps like 'resolve_door_positions' and 'cut_openings' (confirmed in 5 cases). A testable hypothesis: 'wall_axes' is a required prerequisite for spatial alignment tasks, as its presence in 5 cases directly enables these operations. However, one case remains unobserved, leaving uncertainty about its universal necessity. The immediate effect of 'extract_wall_axes' is validated by consistent addition of 'wall_axes' across 4 cases, with no failures or resource depletion. The remaining unknown case suggests potential exceptions, but no counterexamples were observed. 'wall_axes' is treated as a required input for dependent tools, though its absence in one scenario indicates unresolved dependencies. This aligns with the rule to leave unobserved cases open when only one group (consistent cases) is present.

## FP04-009

The 'build_wall_footprints' tool consistently added 'wall_footprints' to available_outputs across 10 cases, reducing remaining_calls and work_units by 1 per invocation. All cases met prerequisites (assembled_plan, metric_mosaic, wall_axes) and produced expected outputs. However, one case predicted 'candidate_void' instead of 'processing_completed', conflicting with the expected outcome. This discrepancy likely stems from a submission rejection (R17) rather than a tool failure, as the output 'wall_footprints' was added in all cases. The tool’s execution was valid, but submission acceptance varied due to external factors. Prerequisites were sufficient and present in all cases, though the submission tool’s rejection in one instance remains unexplained. No contradictions in inventory changes or resource usage were observed. The uncertainty lies in why 'candidate_void' was predicted for one case, as the tool’s processing was consistent and correct.

## FP04-010

The action 'weld_endpoints' with work_order_id 'floor-plan-FP04-training-R01' reliably adds 'wall_network' to available_outputs, reducing remaining_calls by 1 (from 11 to 10) and work_units by 1 (from 9 to 8). This operation succeeded in 9/12 cases, confirming 'wall_network' as a new output. The hypothesis is supported by consistent addition across 9 cases, with 3 unknown cases where the action's outcome was not explicitly predicted. No contradictions exist, and the action's parameters (work_order_id) align with the required input. The output 'wall_network' is newly generated, not present in starting_stock, and its addition is directly tied to the action's execution. However, repeated processing of 'weld_endpoints' (as shown in 12 cases) may violate the 'single-use' rule, though the data shows no failure in these cases. Uncertainty remains about the necessity of 'weld_endpoints' in cases where 'wall_network' was not explicitly predicted (3 instances). The skill holds under the given constraints, but the repeated action's validity is untested.

## FP04-011

The 'extrude_walls' action consistently produces 'wall_solids' when required inputs (e.g., 'assembled_plan', 'metric_mosaic', 'source_sheets') and resources (work_units ≥1) are present. However, 9/13 cases incorrectly predicted 'candidate_void' instead of 'processing_completed', suggesting flawed logic in determining prerequisites. The action's success depends on available outputs and resource counts, but system predictions sometimes failed to account for existing inventory. Required outputs like 'wall_solids' were added in 13 cases, confirming the action's validity when prerequisites were met. Uncertainty remains about why 9 cases misclassified the action's status, as no contradictions in inventory or resource limits were observed. The action's execution is tied to the presence of foundational outputs and sufficient work units, but the system's prediction mechanism appears unreliable in some contexts.

## FP04-012

The action 'cut_openings' requires both 'wall_solids' and 'split_axes' to be present in the inventory for successful execution. In 7 out of 8 cases, these prerequisites were confirmed, leading to 'processing_completed' with 'walls_with_openings' added. However, one case (third entry) failed due to missing 'wall_solids' in the starting_stock, resulting in 'candidate_void'. The hypothesis is validated by consistent presence of prerequisites in successful cases, but the contradiction highlights uncertainty when 'wall_solids' is absent. Testable condition: If 'wall_solids' and 'split_axes' are present, 'cut_openings' will add 'walls_with_openings' to available_outputs. Resource usage (1 work unit) and call counts align with the action's single-use constraint. The contradiction in the third case remains unexplained, leaving the necessity of 'wall_solids' uncertain without further evidence.
