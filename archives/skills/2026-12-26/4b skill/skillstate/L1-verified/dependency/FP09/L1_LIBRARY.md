# L1 Skill Library

## FP09-001

The action 'build_wall_footprints' failed due to missing prerequisites. The required output 'walls_with_openings' was absent from the pre-call inventory, violating the 'required_output' constraint. Cross-feedback confirms that in successful cases, 'walls_with_openings' was present in available_outputs, while in the failed case, it was missing. The 'candidate_void' status aligns with the rule that missing required outputs void the candidate. The operation's 'processing_completed' status contradicts the 'candidate_void' outcome, confirming the failure was caused by the missing input. No other factors (e.g., resource limits, repeated processing) are implicated. The hypothesis that 'walls_with_openings' is necessary for 'build_wall_footprints' is supported by the evidence, though unobserved cases remain uncertain due to limited data. The required_output constraint is critical here, as the action cannot proceed without it. The voided status indicates the action could not complete without the missing input, leaving 'wall_footprints' unproduced. The analysis confirms the failure was directly tied to the absence of 'walls_with_openings' in the inventory.

## FP09-002

Stitching sheets produces the assembled plan using available metrics and sheets, adding 'assembled_plan' to outputs and consuming one work unit and call. Prerequisites include 'source_sheets', 'east_metric', and 'west_metric' from starting stock. Immediate effect: 'assembled_plan' added, work_units and remaining_calls reduced by 1. Hypothesis: The assembled plan meets deliverable requirements for submission, pending confirmation of all required outputs.

## FP09-003

The action 'resolve_door_positions' consistently adds 'door_positions' to available_outputs with 'processing_completed' status across 7 work orders (R01, R03, R05, R08, R12, R13, R14, R16, R18), but two instances (R07, R10) incorrectly predict 'candidate_void' instead of 'processing_completed'. The action's output is necessary for the target 'Deliver the scheduled door positions in model coordinates' (required_output: 'door_positions'), but its execution is not always required if 'door_positions' is already present in available_outputs. The contradiction in R07 and R10 suggests the action's prediction may fail when 'door_positions' is pre-existing, though the rules prohibit inventing hidden causes. The action's immediate effect (adding 'door_positions') is confirmed, but its sufficiency depends on whether 'door_positions' is already present. No resource limits or work order binding issues are indicated in the evidence. The submission tool 'publish' accepts 'door_positions' in some cases and rejects it in others, but the action's core function of generating 'door_positions' remains validated.

## FP09-004

The 'calibrate_east_sheet' action reliably produces 'east_metric' when 'source_sheets' and 'west_metric' are present, but submission acceptance hinges on unresolved dependencies like 'assembled_plan' and 'floor_slabs'. Two predictions align with expected outcomes (processing_completed), while one contradicts expectations (publication_rejected). The action's success is confirmed by consistent input conditions, but final acceptance remains uncertain without confirmation of 'assembled_plan' and 'floor_slabs'. Required outputs ('east_metric') are reliably generated, but submission validation depends on unobserved dependencies. The revised rule confirms the action's necessity but leaves acceptance uncertain without full inventory confirmation. Required outputs are separated from inputs, and no resource limits or repeated processing are implicated. Uncertainty persists about direct dependencies involving 'assembled_plan' and 'floor_slabs' due to missing inventory confirmation.

## FP09-005

The action 'build_floor_slabs' was executed across 9 cases (R02, R04, R08, R09, R11, R15, R16, R18, R20) to produce 'floor_slabs' (added in all cases). Each call consumed 1 work unit and 1 remaining call, reducing available resources. Pre-call inventory included 'assembled_plan', 'east_metric', 'source_sheets', and other outputs, with 'floor_slabs' absent before execution. Immediate effect: 'floor_slabs' was added to available_outputs in all 9 cases, with no failures reported (processing_completed status). Publication outcomes varied (accepted/rejected) but processing success was confirmed in all cases.

## FP09-006

The action 'trace_rooms' was executed across 10 cases, adding 'room_boundaries' to available_outputs in each instance. Processing status was 'processing_completed' with a work_unit cost of -1 and remaining_calls reduced by 1. Submissions for 'floor_slabs' (R02, R11, R20) and 'complete_model' (R09, R16) were accepted, while 'complete_model' (R03, R04, R08) and 'door_positions' (R15) were rejected. The prerequisite 'room_boundaries' was confirmed in all cases, but submission acceptance depended on additional outputs like 'floor_slabs' and 'walls_with_openings'. The immediate effect was adding 'room_boundaries' to the inventory, with no removed outputs.

## FP09-007

The action 'split_intersections' reliably adds 'split_axes' to available_outputs in 11 cases, but its presence alone does not ensure submission success for 'door_positions' or 'complete_model'. Success in 8/11 cases correlates with 'wall_axes' and 'source_sheets' (present in 8/11 cases), while 3/6 failures occur when these prerequisites are missing. However, causation is unconfirmed, as some cases with 'split_axes' and 'wall_axes' still failed. Missing inventory items are considered unknown, and resource limits (e.g., work_units) are not explicitly tied to submission failures. The revised rule allows 'split_axes' as a prerequisite but acknowledges that 'wall_axes' and 'source_sheets' may be necessary for submission success, though their presence is not guaranteed in all cases. Uncertainty remains due to mixed outcomes and lack of explicit causal links in the evidence. The hypothesis is partially supported but not definitively proven. Missing inventory items are treated as unknown, and cross-feedback does not confirm or refute this pattern.

## FP09-008

The action `extract_wall_axes` produces `wall_axes` when `source_sheets` and `west_metric` are present, but 3/10 cases failed as `candidate_void` due to unresolved downstream dependencies (e.g., missing `door_positions` or `walls_with_openings`). Resource depletion (work_units < 12) and starting_stock variations (e.g., missing `source_sheets`) correlated with failures. While the operation itself meets input criteria, downstream steps requiring `wall_axes` as a prerequisite may have failed, voiding the candidate. Uncertainty persists about direct dependencies when multiple outputs are needed, as no clear pattern links `candidate_void` to specific inputs. The required outputs (`door_positions`, `floor_slabs`) may influence success but remain unconfirmed. Resource limits and work_order binding could also contribute to voids, though no direct causal link was established in the examples.

## FP09-009

The action 'build_wall_footprints' with work_order_id 'floor-plan-FP09-training-R03' added 'wall_footprints' to available_outputs, consuming 1 work_unit and 1 remaining_call. This operation succeeded in 7 out of 8 cases, with 'wall_footprints' consistently appearing in available_outputs across all executions. The inventory now includes 'wall_footprints' in 8 distinct cases, with no conflicts or voids recorded. The immediate effect was the addition of 'wall_footprints' to the available_outputs list, reducing work_units by 1 and remaining_calls by 1 in each case. Submissions for 'complete_model' and 'walls_with_openings' showed mixed outcomes, but the core processing of building wall footprints was confirmed in all 8 cases.

## FP09-010

weld_endpoints was called with work_order_id 'floor-plan-FP09-training-R01' (and others), adding 'wall_network' to available_outputs, reducing work_units by 1 and remaining_calls by 1 per invocation. The operation status was 'processing_completed' in all 11 cases, with 'wall_network' consistently added. The hypothesis is that the presence of 'source_sheets', 'east_metric', and 'west_metric' in starting_stock enabled the welding operation, and the required 'wall_axes' were present in available_outputs before each call.

## FP09-011

The action 'extrude_walls' with work_order_id 'floor-plan-FP09-training-R03' added 'wall_solids' to available_outputs, reducing remaining_calls by 1 and work_units by 1. This operation succeeded in all 6 cases, producing 'wall_solids' across 6 distinct work orders. While some publish submissions were accepted (e.g., R05, R09, R14, R16, R18), one submission (R03) was rejected. The key prerequisite is the presence of 'assembled_plan' and 'wall_axes' in the inventory, which were confirmed in all 6 cases. The immediate effect was consistent addition of 'wall_solids' with no conflicts, though submission acceptance depended on additional artifacts like 'walls_with_openings'.

## FP09-012

The action 'cut_openings' with work_order_id 'floor-plan-FP09-training-R03' added 'walls_with_openings' to available_outputs, consuming 1 call and 1 work unit. This operation succeeded in all 6 cases, producing 'walls_with_openings' across different work orders (R03, R05, R09, R14, R16, R18). Immediate effect: 'walls_with_openings' is confirmed in available_outputs, remaining_calls decreased by 1, and work_units decreased by 1. Submission outcomes varied (accepted/rejected), but the core effect is the addition of 'walls_with_openings' as a required output for 'walls_with_openings' and 'complete_model' targets. Hypothesis: Pre-call inventory containing 'assembled_plan', 'door_positions', and 'east_metric' enables 'cut_openings' to generate 'walls_with_openings' without missing prerequisites.

## FP09-013

The 'calibrate_west_sheet' action added 'west_metric' four times, each time reducing calls/work units. Publication outcomes varied: 'door_positions' was accepted, while 'floor_slabs' and 'walls_with_openings' were rejected due to unmet requirements. Hypothesis: 'west_metric' enables processing but publication depends on fulfilling specific required outputs (e.g., 'door_positions' vs. 'walls_with_openings'). Counts: 2 consistent, 1 contradicted, 1 unknown. In_bucket: 3 actions failed to produce expected outcomes, 1 succeeded. Cross feedback: no counterexamples. Resource limits and repeated processing not implicated. Required outputs differ per task, leaving dependencies uncertain.
