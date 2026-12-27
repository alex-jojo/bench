# L1 Skill Library

## FP01-001

The action 'stitch_sheets' was executed across 9 cases, adding 'assembled_plan' to available_outputs in each instance. Each call reduced remaining_calls by 1 and work_units by 1, with no failures. The consistent effect aligns with the tool's description of registering fragments in a common frame. Pre-call inventory included 'east_metric', 'source_sheets', and 'west_metric' in all cases, confirming the required inputs. The hypothesis is that 'stitch_sheets' successfully merges fragments into 'assembled_plan' when these three metrics are present, with no missing prerequisites.

## FP01-002

The resolve_door_positions action was executed across multiple work orders (R01, R03, R04, R05, R08, R09, R10, R14, R15, R16, R18), adding the output 'door_positions' to available_outputs in each case. Each call consumed 1 call and 1 work unit, with processing_completed status. However, submissions for 'complete_model' (R03, R04, R08) and 'floor_slabs' (R15) were rejected due to missing dependencies, while 'walls_with_openings' (R05, R14, R18) and 'door_positions' (R01, R16) were accepted. The action's success relied on pre-existing outputs like 'assembled_plan', 'east_metric', and 'source_sheets', but final acceptance hinged on additional processing steps like 'walls_with_openings' and 'complete_model'.

## FP01-003

The action 'calibrate_east_sheet' was executed with work_order_id 'floor-plan-FP01-training-R02' (case R02), adding 'east_metric' to available_outputs and reducing remaining_calls (14→13) and work_units (12→11). This processing completed successfully, confirming 'east_metric' as a new output. Other cases (R07, R11, R19) also used this action, but only R02's processing was confirmed as completed. The immediate effect includes 'east_metric' in available_outputs, with no removed outputs. Resource costs (1 call, 1 work unit) were applied, and no prerequisites were missing, as 'source_sheets' and 'west_metric' were present in pre-call inventory.

## FP01-004

The action 'build_floor_slabs' was executed across seven cases (R02, R04, R08, R09, R10, R12, R20), adding 'floor_slabs' to available_outputs in each. Each call consumed 1 remaining_call and 1 work_unit, reducing inventory counts by 1 for both. Four submissions (R02, R09, R10, R12) were accepted (publication_accepted), while three (R04, R08, R20) had varying outcomes: R04 failed (publication_rejected), R08 failed (publication_rejected), and R20 succeeded (publication_accepted). The immediate effect confirmed 'floor_slabs' as a valid output in all cases, with no conflicts or voids. The skill aligns with producing 'floor_slabs' using starting_stock and confirmed resources, but requires subsequent validation for final submission.

## FP01-005

The action 'trace_rooms' was executed across seven cases (R02, R04, R08, R09, R10, R12, R20) to identify room boundaries. Each invocation added 'room_boundaries' to available_outputs, consuming 1 work unit and 1 remaining_call per execution. The operation status was 'processing_completed' in all cases, with varying feedback scores (0.25–1.0). The action succeeded in six cases (R02, R08, R09, R10, R12, R20) but failed in one (R04) due to missing dependencies. The output 'room_boundaries' was confirmed in all post-execution states, with no conflicts or replacements. The immediate effect was the addition of 'room_boundaries' to available_outputs, aligning with the required_output 'floor_slabs' and 'complete_model' in multiple work orders.

## FP01-006

The action 'split_intersections' was executed with work_order_id 'floor-plan-FP01-training-R01', adding 'split_axes' to available_outputs. This operation consumed 1 work unit and 1 remaining call, confirming the creation of 'split_axes' across 12 cases. The immediate effect included the addition of 'split_axes' to the inventory, reducing work_units from 9 to 8 and remaining_calls from 11 to 10 in each case. All 12 instances of 'split_intersections' resulted in 'processing_completed' with no failures, indicating successful splitting of axes at crossings. The output 'split_axes' is now confirmed in the inventory for all cases, enabling subsequent processing steps like 'weld_endpoints' and 'extrude_walls' that depend on intersecting wall networks.

## FP01-007

extract_wall_axes

## FP01-008

The action 'build_wall_footprints' was executed across seven cases (R03, R05, R09, R13, R14, R15, R18) with work_order_id parameters, adding 'wall_footprints' to available_outputs in each. Immediate effects included processing_completed (costing 1 work unit and 1 call) and varying submission outcomes: three submissions (R05, R14, R18) were accepted for 'walls_with_openings', while others (R03, R09, R15) were rejected for 'complete_model' or 'floor_slabs'. The action's success depended on pre-existing outputs like 'assembled_plan', 'split_axes', and 'wall_axes', but failed to meet deliverable criteria in some cases due to missing dependencies or conflicting requirements. The key prerequisite was 'wall_axes' in all cases, though 'room_boundaries' and 'source_sheets' were absent in some workflows.

## FP01-009

The action 'weld_endpoints' was executed 12 times across 12 distinct work orders, each time adding 'wall_network' to the available_outputs list while consuming 1 work_unit and 1 remaining_call. All 12 executions resulted in 'processing_completed' status, confirming the successful joining of coincident endpoints into a wall network. The immediate effect included 12 additions of 'wall_network' (duplicated across cases) and 12 decrements of work_units and remaining_calls, with no removed outputs. The action's success was validated by 9 successful publications (R01, R02, R12, R14, R16, R18, R20) and 3 rejections (R03, R08, R19), but the welding operation itself was consistently confirmed as completed.

## FP01-010

The action 'extrude_walls' was executed seven times across different work orders (R03, R05, R09, R10, R14, R15, R18), each time producing 'wall_solids' and consuming 1 work unit and 1 remaining call. The immediate effect added 'wall_solids' to available_outputs in all cases, with no removals. Submissions for 'complete_model' (R03, R09, R10) and 'walls_with_openings' (R05, R14, R18) varied: three submissions were accepted (R05, R09, R10, R14, R18) while two were rejected (R03, R15). The key prerequisite was 'wall_solids' being present in the inventory for subsequent steps like 'cut_openings' and 'resolve_door_positions', though some cases lacked required outputs like 'room_boundaries' or 'floor_slabs' for acceptance.

## FP01-011

cut_openings successfully added 'walls_with_openings' to available_outputs, reducing remaining_calls by 1 and work_units by 1. The action's immediate effect was confirmed in 6 cases, with 4 submissions accepted (R05, R09, R10, R14, R18) and 1 rejected (R03), indicating that 'walls_with_openings' is a required output for 'walls_with_openings' targets but not sufficient for 'complete_model' targets. The hypothesis is that 'walls_with_openings' in available_outputs (confirmed in all 6 cases) predicts processing_success, but submission acceptance depends on additional outputs like 'floor_slabs' (present in R09, R10) and 'room_boundaries' (present in R05).

## FP01-012

The action 'calibrate_west_sheet' added 'west_metric' to available_outputs, reducing remaining_calls and work_units by 1 each. This operation succeeded in all four cases (R01, R06, R11, R17), but only R01's publication was accepted (task_success: true), while others (R06, R11, R17) failed publication (task_success: false). The 'west_metric' output is a shared prerequisite for deliverables like 'door_positions' and 'floor_slabs', but its presence alone does not guarantee acceptance of the required_output. The immediate effect confirms 'west_metric' is now available, but publication outcomes depend on unobserved acceptance criteria.
