# L1 Skill Library

## FP08-001

The failure of resolve_door_positions is not conclusively due to missing prerequisites, as counterexamples show the action succeeded with similar available_outputs. The exact prerequisite remains unresolved, and the failure could stem from unobserved factors. The skill's claim lacks consistent support across examples, leaving uncertainty about direct dependencies.

## FP08-002

The hypothesis that 'walls_with_openings' was a missing prerequisite for 'trace_rooms' is contradicted by multiple counterexamples where 'trace_rooms' succeeded without it. The tool's definition does not list 'walls_with_openings' as a required input, yet its absence was cited as the failure cause. This infers an unspoken dependency not stated in the tool's rules. The skill's claim cannot be universally applied, as successful executions occurred with and without 'walls_with_openings'. The true prerequisite remains uncertain without explicit dependency definitions linking 'walls_with_openings' to 'trace_rooms'.

## FP08-003

stitch_sheets with work_order_id floor-plan-FP08-training-R06

Immediate effect: processing_completed. Added output: assembled_plan. Removed: none. State changes: remaining_calls decreased by 1 (14→13), work_units decreased by 1 (12→11). Pre-call inventory: source_sheets. Post-call inventory: source_sheets, assembled_plan. Hypothesis: The presence of source_sheets in the pre-call inventory enabled successful execution of stitch_sheets, producing assembled_plan as required for the 'Deliver the walls with all scheduled openings cut' target. Testable via verification of source_sheets availability and assembled_plan creation.

## FP08-004

The action 'resolve_door_positions' requires 'wall_axes' and 'assembled_plan' as prerequisites. When these are present, it produces 'door_positions' with 'processing_completed' status. The contradiction arises when 'candidate_void' status is recorded alongside 'door_positions' in available_outputs, indicating an invalid operation. This suggests the tool's output depends on correct prerequisite presence, and voided operations should not generate outputs. The skill must ensure prerequisite validation before execution to prevent such inconsistencies.

## FP08-005

The action 'build_floor_slabs' was executed with work_order_id 'floor-plan-FP08-training-R02', adding 'floor_slabs' to available_outputs. This operation consumed 1 remaining call and 1 work unit, transitioning the state from {'available_outputs': ['assembled_plan', 'metric_mosaic', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network']} to {'available_outputs': ['assembled_plan', 'floor_slabs', 'metric_mosaic', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network']}, with processing status 'processing_completed' and no irreversible failure.

## FP08-006

Calibrate the assembled drawing to produce metric_mosaic, reducing remaining calls and work units by 1 each, and adding metric_mosaic to available_outputs. This action was processed successfully without failure, maintaining the integrity of the inventory for subsequent steps.

## FP08-007

The action 'trace_rooms' was executed with work_order_id 'floor-plan-FP08-training-R01', adding 'room_boundaries' to available_outputs. This consumed 1 call and 1 work unit, aligning with consistent state_diff across cases (R01-R17) where 'room_boundaries' was newly introduced post-processing. The operation_status remained 'processing_completed' with no irreversible failures, confirming successful execution without prerequisite conflicts.

## FP08-008

The action 'split_intersections' was executed with work_order_id 'floor-plan-FP08-training-R01' (and others), adding 'split_axes' to available_outputs. This processed operation consumed 1 work unit and 1 remaining call, reducing work_units from 10 to 9 and remaining_calls from 12 to 11. The pre-call inventory included 'assembled_plan', 'metric_mosaic', 'source_sheets', and 'wall_axes', with no prior 'split_axes'. The operation_status is processing_completed, confirming 'split_axes' as a new output. This aligns with consistent outcomes across cases R01-R18, where 'split_axes' was added post-action.

## FP08-009

extract_wall_axes was executed with work_order_id floor-plan-FP08-training-R01, adding wall_axes to available_outputs. This operation consumed 1 call and 1 work unit. The pre-call inventory included assembled_plan, metric_mosaic, and source_sheets, which satisfied the tool's requirements. The hypothesis is that the presence of these outputs and sufficient resources enabled successful processing, as evidenced by the added wall_axes and reduced resource counts across all cases.

## FP08-010

build_wall_footprints was executed across multiple work orders (R01-R18), adding 'wall_footprints' to available_outputs in all cases. The action consumed 1 call and 1 work unit, reducing remaining_calls and work_units by 1 in each instance. The operation_status was consistently 'processing_completed' with no failures recorded. The output 'wall_footprints' became available in all 12 cases, confirming successful execution without prerequisites missing. The inventory delta shows 'wall_footprints' added, while other outputs remained unchanged. No subsequent publication acceptance or rejection was directly tied to this action's output.

## FP08-011

The action 'weld_endpoints' reliably produces 'wall_network' by joining 'wall_axes' and 'split_axes' when both are present in available_outputs. This operation consumes 1 work unit and adds 'wall_network' to the inventory, transitioning to 'processing_completed' status. The prerequisite 'wall_axes' is confirmed in pre-call inventory, with no resource depletion. While 11/12 executions show consistent success, one case shows null prediction, indicating uncertainty in contexts where inputs might be ambiguous or incomplete. The operation's dependency on 'split_axes' remains unobserved in some scenarios, leaving its necessity partially uncertain.

## FP08-012

The action 'extrude_walls' was executed, producing 'wall_solids' and consuming 1 work unit and 1 call. The immediate effect added 'wall_solids' to available_outputs, reducing remaining_calls by 1 and work_units by 1. This operation succeeded across multiple work orders (R03, R05, R07, etc.), relying on pre-existing inputs like 'assembled_plan', 'metric_mosaic', and 'wall_network'. A testable hypothesis: the presence of wall axes and footprints in the inventory enabled successful extrusion, as evidenced by consistent 'processing_completed' status and addition of 'wall_solids' across cases.

## FP08-013

The action 'cut_openings' was executed with work_order_id 'floor-plan-FP08-training-R03', producing 'walls_with_openings' by cutting scheduled openings in wall solids. This added 'walls_with_openings' to available_outputs, reducing remaining_calls by 1 and work_units by 1. The operation succeeded (processing_completed) with no failures, relying on prior outputs like 'door_positions' and 'wall_solids' from the inventory. The result is a critical intermediate step toward final deliverables like 'complete_model', though publication outcomes varied across cases.
