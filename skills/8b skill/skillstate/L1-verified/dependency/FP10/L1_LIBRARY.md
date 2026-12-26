# L1 Skill Library

## FP10-001

The failure to produce walls_with_openings arises from missing prerequisites wall_solids and door_positions, not build_wall_footprints. Cross_feedback confirms build_wall_footprints executed successfully in counterexamples, proving it is not the root cause. Available_outputs lack wall_solids, which is required for cut_openings, and door_positions alone insufficient. The hypothesis incorrectly attributes failure to build_wall_footprints, conflating tool prerequisites. Testable condition: walls_with_openings requires wall_solids and door_positions, both absent in the inventory. No counterexamples refute this, while two counterexamples validate the corrected claim. Uncertainty remains about whether door_positions alone could suffice if wall_solids existed, but evidence shows both are needed. The error stems from misidentifying the failing action as build_wall_footprints instead of cut_openings, which depends on these missing outputs.

## FP10-002

stitch_sheets was executed with work_order_id 'floor-plan-FP10-training-R08'. The action added 'assembled_plan' to available_outputs, consumed 1 work unit, and decremented remaining_calls by 1. Pre-call inventory contained ['source_sheets'], post-call inventory includes ['assembled_plan', 'source_sheets']. Processing completed without failure, yielding a process_score of 0.0909 and reward of 1. No outputs were removed. The action's product 'assembled_plan' remains in the inventory for subsequent processing or submission.

## FP10-003

The action 'resolve_door_positions' was executed with the argument binding `work_order_id`: 'floor-plan-FP10-training-R01' (and similar across cases). It produced the output 'door_positions', which was added to available_outputs, while consuming 1 call and 1 work unit. The immediate effect confirmed 'processing_completed' status, with no outputs removed. Pre-call inventory included 'assembled_plan', 'metric_mosaic', and other foundational outputs, enabling the action's success. The hypothesis is that the presence of 'assembled_plan' and 'metric_mosaic' (shared across all cases) and the absence of conflicting states (e.g., missing 'wall_solids' in some cases) allowed the action to complete without voiding the candidate. The recorded operation status aligns with the addition of 'door_positions' and the observed resource deltas.

## FP10-004

build_floor_slabs executed across multiple work orders, adding 'floor_slabs' to available_outputs while consuming 1 call and 1 work unit. The action succeeded in 8/12 cases, with 4 instances showing publication_rejected for downstream deliverables. Pre-call inventory consistently included 'room_boundaries', 'wall_network', and 'metric_mosaic' as dependencies. The hypothesis is that 'floor_slabs' generation requires these spatial references and sufficient work_units (≥7) to avoid candidate_void, with publication success dependent on concurrent 'walls_with_openings' availability.

## FP10-005

Calibrate the assembled drawing to produce metric_mosaic, leveraging the existing assembled_plan and source_sheets from starting_stock. The action 'calibrate_mosaic' was executed with no explicit arguments, relying on the prerequisite 'assembled_plan' (confirmed in available_outputs) to generate 'metric_mosaic' (added to available_outputs). This operation consumed 1 call and 1 work unit, reducing remaining_calls to 13 and work_units to 11. The processing_completed status confirms successful calibration without voiding candidates or requiring additional prerequisites. The hypothesis is that the presence of 'assembled_plan' in the pre-call inventory (before calibrate_mosaic) directly enables the production of 'metric_mosaic' as observed in both R01 and R08 case outcomes.

## FP10-006

The action 'trace_rooms' was executed with work_order_id 'floor-plan-FP10-training-R02', adding 'room_boundaries' to available_outputs. This operation consumed 1 call and 1 work unit, reducing remaining_calls from 11 to 10 and work_units from 9 to 8. The processing completed successfully, confirming room boundaries without prerequisites missing, though publication was later rejected due to incomplete deliverables.

## FP10-007

The action 'split_intersections' generates 'split_axes' but is neither sufficient nor necessary alone for publication success. While 'split_axes' consistently appears in available_outputs after execution, publication outcomes depend on additional prerequisites like 'door_positions', 'floor_slabs', and 'walls_with_openings'. The hypothesis is that 'split_axes' enables progress but does not fulfill all required conditions for final acceptance. Six cases showed 'publication_rejected' despite 'split_axes', while one case had no prediction. Two unknown outcomes suggest missing dependencies or unobserved factors. The action consumes 1 call and 1 work unit, but its completion alone does not guarantee submission success.

## FP10-008

extract_wall_axes with work_order_id floor-plan-FP10-training-R01, floor-plan-FP10-training-R06, floor-plan-FP10-training-R08, floor-plan-FP10-training-R09, floor-plan-FP10-training-R16

Immediate effect: processing_completed added wall_axes to available_outputs. Pre-call inventory: assembled_plan, metric_mosaic, source_sheets. Post-call inventory: assembled_plan, metric_mosaic, source_sheets, wall_axes. Resource costs: remaining_calls -1, work_units -1. Operation status: processing_completed (no irreversible failure). Feedback: process_score 0.1-0.33, reward 1. All cases show identical output addition and resource consumption patterns.

## FP10-009

The action 'build_wall_footprints' consistently produces 'wall_footprints' when executed with sufficient inputs, but its success depends on the presence of specific prerequisites. While 11 out of 12 cases showed 'processing_completed' with 'wall_footprints' added, one counterexample failed with 'candidate_void' status and the output missing. Pre-call inventories in successful cases included items like 'assembled_plan', 'metric_mosaic', and 'wall_axes', whereas the failed case had only 'source_sheets'. This suggests the action requires certain foundational elements not always present. The exact prerequisites remain uncertain due to limited contrasting examples, but the operation's status directly correlates with output presence. The action consumes 1 call and 1 work unit, with no resource limits cited in failures. Publication depends on 'wall_footprints' being available, but its absence in the counterexample voids subsequent steps.

## FP10-010

Join coincident endpoints into a wall network using weld_endpoints action with work_order_id floor-plan-FP10-training-R01, adding wall_network to available_outputs while consuming 1 work unit and 1 call. The operation succeeded with processing_completed status, maintaining existing outputs assembled_plan, metric_mosaic, source_sheets, split_axes, wall_axes.

## FP10-011

The action 'extrude_walls' produces 'wall_solids', adding it to available outputs and consuming 1 work unit and 1 call. This operation was consistently applied across multiple work orders (R02, R04, R05, etc.), successfully generating 'wall_solids' as a required intermediate output for subsequent tasks like 'cut_openings' and 'publish'.

## FP10-012

cut_openings with work_order_id floor-plan-FP10-training-R04

Immediate effect: processing_completed added 'walls_with_openings' to available_outputs, reduced remaining_calls by 1 (from 9 to 8) and work_units by 1 (from 7 to 6). Pre-call inventory confirmed 'door_positions', 'wall_solids', 'split_axes', 'wall_axes', 'assembled_plan', 'wall_network', 'metric_mosaic' existed. Hypothesis: 'cut_openings' succeeds when 'door_positions' and 'wall_solids' are present, producing 'walls_with_openings' with 1 work unit cost and 1 call reduction.
