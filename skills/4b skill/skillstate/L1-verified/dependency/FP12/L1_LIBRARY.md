# L1 Skill Library

## FP12-001

The action 'build_wall_footprints' with work_order_id 'floor-plan-FP12-training-R06' failed as 'candidate_void' due to missing prerequisites. Pre-call inventory included 'assembled_plan', 'metric_mosaic', 'source_sheets', 'split_axes', 'wall_axes', and 'wall_network'. The failure status indicates unresolved dependencies, likely missing input 'walls_with_openings' required for subsequent processing. Immediate effect: candidate_voided=True, remaining_calls=8, work_units=6. Hypothesis: The absence of 'walls_with_openings' in available_outputs (required for 'cut_openings') precludes valid processing, confirming that the candidate_void status is tied to unmet input requirements rather than resource depletion or repeated operations.

## FP12-002

The action 'resolve_door_positions' failed due to the absence of 'walls_with_openings', a prerequisite for the action, despite the tool not explicitly listing inputs. The skill rules explicitly state that missing prerequisites void the candidate, and inventory evidence confirms 'walls_with_openings' was missing in all counterexamples, directly causing the 'candidate_void' status and work order end. The required output 'door_positions' was not generated, leaving 'walls_with_openings' as an unresolved dependency. The failure aligns with the skill's explicit statement that missing prerequisites void the candidate, regardless of tool input listings. All counterexamples confirm this causal chain, with no contradictions or unknowns in the evidence. The action's failure is definitively tied to the missing prerequisite, as per the skill's rules and inventory records.

## FP12-003

The action 'stitch_sheets' with work_order_id 'floor-plan-FP12-training-R06' successfully combined source_sheets into assembled_plan, adding it to available_outputs. This used 1 work_unit and 1 remaining_call, leaving 11 work_units and 13 calls. The operation succeeded, confirming no missing prerequisites (source_sheets were present in starting_stock). The output 'assembled_plan' is now confirmed, while 'source_sheets' remains in inventory. This aligns with the target to 'Deliver the walls with all scheduled openings cut' through assembled_plan creation.

## FP12-004

The action 'resolve_door_positions' was executed 13 times across 13 cases, each time adding 'door_positions' to the available_outputs and consuming 1 work_unit and 1 remaining_call. The immediate effect of the action was successful in 10 cases (R01, R05, R10, R12, R13, R18, R19, R20) where 'door_positions' was added, while 3 cases (R02, R04, R09) failed submission. The pre-call inventory required 'assembled_plan' and 'source_sheets' as starting_stock, with 'door_positions' being a required_output in 7 cases. The action's success depended on the presence of 'wall_axes' and 'split_axes' in 11 cases, and the availability of 12 work_units in all cases. The hypothesis is that the addition of 'door_positions' is validated by the presence of 'assembled_plan' and 'source_sheets' in the pre-call inventory, with 12 work_units available for processing.

## FP12-005

The action 'build_floor_slabs' was executed across 8 cases (R02, R03, R09, R10, R12, R14, R15, R17) to generate 'floor_slabs', which were added to available_outputs in all instances. The operation consumed 1 work unit and 1 remaining call per execution. However, submissions for 'floor_slabs' (R03, R15) and 'complete_model' (R09, R10, R12, R17) were accepted (R03: 1.0 reward, R15: 1.0 reward) or rejected (R09: 0.6 reward, R17: 0.777 reward), depending on whether required outputs like 'walls_with_openings' or 'door_positions' were present. The success of publication hinges on the completeness of associated outputs, as evidenced by R02 (rejected) and R14 (rejected) lacking required dependencies. A testable hypothesis: 'floor_slabs' submission succeeds only when 'walls_with_openings' and 'door_positions' are confirmed in available_outputs.

## FP12-006

Calibrate the assembled drawing (metric_mosaic) using work_order_id 'floor-plan-FP12-training-R01' with starting_stock ['assembled_plan', 'source_sheets']. This action consumes 1 call and 1 work unit, producing 'metric_mosaic' (added). The operation_status is 'processing_completed' with no failures. Immediate effect: 'metric_mosaic' is added to available_outputs, remaining_calls drops from 14→13, work_units from 12→11. No outputs removed. Prerequisites: 'assembled_plan' and 'source_sheets' are present. Testable hypothesis: The presence of 'assembled_plan' and 'source_sheets' in pre-call inventory, combined with the specified work_order_id, predicts 'processing_completed' status for 'calibrate_mosaic'.

## FP12-007

The 'trace_rooms' action was successfully executed across multiple work orders (R01, R02, R03, R07, R08, R09, R10, R12, R14, R15, R17), adding 'room_boundaries' to available_outputs in each case. This operation consumed 1 work unit and 1 remaining call per execution, with no conflicts or failures. While some subsequent publish attempts failed (e.g., R02, R07, R08, R09, R14, R17), the trace_rooms processing itself was consistently confirmed as 'processing_completed' with no inventory conflicts. The immediate effect was the addition of 'room_boundaries' to the available_outputs set in all 11 cases, indicating successful room boundary identification across different work orders.

## FP12-008

The action 'split_intersections' was executed across 9 cases, adding 'split_axes' to available_outputs in each. Each call consumed 1 work_unit and 1 remaining_call, reducing work_units from 12 to 5 and remaining_calls from 14 to 6. The prerequisite 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'wall_axes' were present in all pre-call inventories. Immediate effect: 'split_axes' added (9 instances), work_units decreased by 7, and remaining_calls decreased by 8. A testable hypothesis: If 'assembled_plan' and 'wall_axes' are in available_outputs, 'split_intersections' will add 'split_axes' and decrement resources as observed.

## FP12-009

extract_wall_axes

## FP12-010

The action 'build_wall_footprints' was executed across multiple cases (R02, R04, R08, R10, R12, R13, R14, R16, R17, R18, R20), each time adding 'wall_footprints' to the available_outputs. Each call consumed 1 work unit and 1 remaining_call, with processing status 'processing_completed' in all instances. The immediate effect confirmed 'wall_footprints' as a new output, while 'wall_network' and other existing outputs remained. Subsequent publish attempts varied in outcome, but the core action successfully generated the required wall footprints across all cases.

## FP12-011

The action 'weld_endpoints' with work_order_id 'floor-plan-FP12-training-R01' successfully added 'wall_network' to available_outputs. This processing reduced remaining_calls by 1 (from 14 to 13) and work_units by 1 (from 12 to 11). The operation status was 'processing_completed', confirming no failures. The 'wall_network' output is now confirmed in the inventory, supporting subsequent tasks requiring wall connectivity. A testable hypothesis: if 'wall_network' is present in available_outputs and remaining_calls ≥ 1, 'weld_endpoints' will complete without error, as evidenced by 12 successful executions across 12 work orders. The two unknown cases (in_bucket[6] and in_bucket[10]) involve null predictions but confirmed 'wall_network' additions, suggesting the action completed successfully despite unexplained prediction failures. The hypothesis remains valid under the given constraints, as all 12 work orders show consistent processing outcomes with no contradictions. Uncertainty persists regarding the exact conditions triggering prediction nulls, but the core skill is supported by 10 consistent cases and 2 unresolved instances. The 'wall_network' addition is necessary for subsequent tasks, but its presence alone is not sufficient for other operations beyond 'weld_endpoints'.

## FP12-012

The action 'extrude_walls' consistently produces 'wall_solids' (added to available_outputs) but fails to resolve publication rejections when critical prerequisites like 'door_positions' or 'floor_slabs' are missing. Out of 12 executions, 4 submissions failed (R02, R04, R14, R17) due to unmet dependencies, while 8 succeeded (R05, R10, R12, R13, R18, R19, R20). A hypothesis: 'wall_solids' is a foundational prerequisite, but 'door_positions' and 'floor_slabs' must also be present for successful 'publish' submissions. Missing 'floor_slabs' in R16/R17 (where 'wall_solids' was present) likely caused rejections. However, 'door_positions' is not always confirmed in available_outputs, creating uncertainty about its necessity. Repeated 'extrude_walls' calls (12 times) suggest 'wall_solids' is a required intermediate output, but other dependencies remain unresolved. The critical uncertainty is whether 'door_positions' is a mandatory prerequisite or simply present in some cases. This leaves unobserved cases open where 'wall_solids' exists but other outputs are missing.

## FP12-013

The 'cut_openings' action reliably produces 'walls_with_openings' when 'wall_solids' and 'room_boundaries' are present, with consistent processing success across 8 cases. However, 'complete_model' submissions depend on additional factors beyond 'walls_with_openings', as one case (R04) showed a mismatch between predicted 'publication_accepted' and expected 'processing_completed'. 'Floor_slabs' require explicit starting_stock inclusion. While 'walls_with_openings' and 'room_boundaries' are necessary for 'complete_model' success, their sufficiency remains unproven. Resource constraints (work_units: 8-10, remaining_calls: 9-11) and inventory changes (e.g., 'floor_slabs' in starting_stock) affect outcomes. Uncertainty persists about direct dependencies for 'complete_model' acceptance, with one contradictory case (R04) highlighting potential hidden variables. The hypothesis aligns with 8 cases but fails in one, leaving 'complete_model' submission success partially unresolved.
