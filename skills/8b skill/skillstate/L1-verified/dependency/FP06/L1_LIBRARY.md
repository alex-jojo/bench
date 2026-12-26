# L1 Skill Library

## FP06-001

trace_rooms with work_order_id floor-plan-FP06-training-R08 resulted in candidate_void status. The action removed available_outputs ['assembled_plan','metric_mosaic','source_sheets','split_axes','wall_axes','wall_network'], ended the work_order_ended flag, and voided the candidate_voided flag. Resource costs decreased by 1 work_unit and 1 remaining_call. The operation failed without explicit prerequisite failure, leaving the required_output 'walls_with_openings' unproduced.

## FP06-002

stitch_sheets was executed with work_order_id 'floor-plan-FP06-training-R08'. The action successfully produced 'assembled_plan' by registering the two drawing fragments in a common frame. This added 'assembled_plan' to the available_outputs, consumed 1 call and 1 work unit. The pre-call inventory contained 'source_sheets' (starting_stock), which was retained. The operation_status is processing_completed with no failures. The required_output 'walls_with_openings' remains unmet, requiring subsequent processing. Inventory changes: added 'assembled_plan', removed none. Resource costs: 1 call, 1 work unit.

## FP06-003

resolve_door_positions was executed across multiple work orders (R01-R17), adding 'door_positions' to available_outputs in all cases. The action consumed 1 work unit and 1 call, reducing remaining_calls and work_units by 1. Pre-call inventory included 'assembled_plan', 'metric_mosaic', 'source_sheets', and other intermediate outputs like 'split_axes' or 'wall_network' depending on the work_order. The operation_status was 'processing_completed' in all instances, with no failures recorded. The output 'door_positions' became available in all affected work orders, enabling subsequent publication steps for deliverables like 'complete_model' or 'walls_with_openings'.

## FP06-004

The action 'build_floor_slabs' consistently produces 'floor_slabs' (7/8 cases) with 'processing_completed' status, adding the output to available_outputs across work orders. It reliably enables deliverables like 'complete_model' and 'floor_slabs' by supplementing existing inventories with the required output. One case (R20) shows a null prediction despite expected 'processing_completed', creating uncertainty about its outcome. The inventory now includes 'floor_slabs' alongside 'assembled_plan', 'metric_mosaic', and 'walls_with_openings', supporting multiple deliverables. No counterexamples exist, leaving the single inconsistent case unresolved. The action consumes 1 work unit and reduces remaining_calls by 1, with no inventory removals. The prerequisite 'floor_slabs' is always added, but its necessity for deliverables like 'complete_model' remains unobserved in some contexts.

## FP06-005

The action 'calibrate_mosaic' with argument binding {"work_order_id": "floor-plan-FP06-training-R01"} processed successfully, adding 'metric_mosaic' to available_outputs. Pre-call inventory included 'assembled_plan' and 'source_sheets'; post-call inventory includes 'assembled_plan', 'metric_mosaic', and 'source_sheets'. Resource costs: -1 call, -1 work unit. Hypothesis: The calibration operation succeeded due to the presence of 'assembled_plan' and sufficient work units, producing 'metric_mosaic' as expected.

## FP06-006

trace_rooms

## FP06-007

The action 'split_intersections' was executed with work_order_id 'floor-plan-FP06-training-R01', producing 'split_axes' and consuming 1 call and 1 work unit. This operation added 'split_axes' to the available_outputs, which previously included 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'wall_axes'. The processing completed successfully, with no irreversible failures, and the inventory now includes the newly added output. The action's effect aligns with the prerequisite inventory and resource availability, as evidenced by the state_diff and observations. One case remains uncertain due to a null prediction, but no counterexamples exist to contradict the rule. The required prerequisite 'wall_axes' was present in all valid cases, making it necessary for the operation.

## FP06-008

extract_wall_axes was executed with work_order_id: floor-plan-FP06-training-R01. The operation succeeded with 'assembled_plan' and 'metric_mosaic' as prerequisites, adding 'wall_axes' to available_outputs. Four of five cases showed identical state_diff patterns, confirming dependency on these inputs. The fifth case, with only 'source_sheets' in starting_stock, remains uncertain due to lack of contrasting examples. No failures or missing prerequisites were detected, aligning with 4/5 consistent outcomes. The hypothesis is that 'assembled_plan' and 'metric_mosaic' are required, while 'source_sheets' is not strictly necessary for this operation.

## FP06-009

The action 'build_wall_footprints' reliably produces 'wall_footprints' across 13 work orders, consuming 1 work unit and 1 call. It consistently adds 'wall_footprints' to available_outputs without failures, establishing it as a foundational prerequisite for tasks like wall extrusion and opening cuts. One instance shows a null prediction despite expected 'processing_completed', introducing uncertainty about that specific case. The operation's reliability is confirmed by repeated successful execution, with no contradictions in the majority of cases. The exact status 'processing_completed' is consistently achieved, validating its role as a standard workflow step.

## FP06-010

weld_endpoints with arguments {"work_order_id":"floor-plan-FP06-training-R01"} produced "wall_network" (added to available_outputs), consumed 1 work unit and 1 call. Pre-call inventory included assembled_plan, metric_mosaic, source_sheets, split_axes, wall_axes. Hypothesis: Presence of wall_axes and split_axes in available_outputs, combined with sufficient work_units (≥10) and remaining_calls (≥11) predicts successful processing of weld_endpoints to generate wall_network.

## FP06-011

The action 'extrude_walls' reliably produces 'wall_solids' as a prerequisite for 'cut_openings' and 'publish', but publication success depends on additional factors beyond its presence. While 11 instances show 'processing_completed' with 'wall_solids' added, one case shows 'publication_rejected' despite 'processing_completed', indicating missing dependencies (e.g., 'door_positions') or resource constraints. The exact conditions enabling 'publish' remain uncertain due to insufficient examples correlating 'wall_solids' with acceptance. No clear pattern links 'wall_solids' to publication outcomes beyond its necessary role in the workflow. The required_output 'walls_with_openings' and 'complete_model' may depend on 'wall_solids' coexisting with other artifacts like 'door_positions' and 'split_axes', but this is not consistently documented in the evidence.

## FP06-012

The action 'cut_openings' with work_order_id 'floor-plan-FP06-training-R03' successfully produced 'walls_with_openings', adding it to available_outputs. This operation consumed 1 work unit and 1 call, reducing remaining_calls from 8 to 7 and work_units from 6 to 5. The output 'walls_with_openings' is now confirmed in the inventory, fulfilling prerequisites for subsequent steps like wall openings validation or model completion.
