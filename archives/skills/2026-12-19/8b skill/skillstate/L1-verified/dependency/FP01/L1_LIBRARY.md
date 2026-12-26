# L1 Skill Library

## FP01-001

The action 'stitch_sheets' was executed with work_order_id 'floor-plan-FP01-training-R01', producing 'assembled_plan' by combining 'east_metric', 'source_sheets', and 'west_metric'. This operation consumed 1 call and 1 work unit, reducing remaining_calls to 12 and work_units to 10. The hypothesis is that the availability of the three metric sheets enabled successful registration of fragments, as evidenced by the added 'assembled_plan' in the inventory. Publication acceptance for 'door_positions' and 'floor_slabs' in other cases suggests this step was a prerequisite for downstream deliverables.

## FP01-002

The action 'resolve_door_positions' produces 'door_positions' when called with a work_order_id, reducing calls and work_units by 1. It succeeds if 'assembled_plan' and 'wall_axes' are in available_outputs, as seen in 7/10 cases. However, 3/10 entries show conflicting inventory states or null predictions, indicating uncertainty about dependencies beyond these inputs. The tool requires 'door_positions' as a required_output in the opening definition, but its success depends on unseen prerequisites. No counterexamples exist, leaving uncertainty about exact conditions for failure or success beyond the observed patterns.

## FP01-003

Calibrate the east fragment to produce east_metric, consuming 1 call and 1 work unit. The action added 'east_metric' to available_outputs, reducing remaining_calls to 13 and work_units to 11. This processing step was successfully completed without failure, with no outputs removed or replaced.

## FP01-004

The action 'build_floor_slabs' was executed across multiple work orders (R02, R04, R08, R09, R10, R12, R20), adding 'floor_slabs' to available_outputs in all cases. Each call consumed 1 work unit and 1 remaining call, reducing work_units and remaining_calls by 1. Immediate effects included 'processing_completed' status with 'floor_slabs' added to inventory. Publication outcomes varied: R02, R12, R20 were accepted (publication_accepted), while R04, R08 were rejected (publication_rejected), and R09, R10 were accepted. The action's prerequisite 'floor_slabs' was consistently produced, but publication success depended on additional outputs like 'walls_with_openings' or 'complete_model' being present in the inventory.

## FP01-005

The action 'trace_rooms' was executed with work_order_id 'floor-plan-FP01-training-R02', producing 'room_boundaries' and consuming 1 call and 1 work unit. This added 'room_boundaries' to available_outputs, enabling subsequent deliverables like 'floor_slabs' (published successfully) while maintaining resource counts (work_units: 6, remaining_calls: 8). The hypothesis is that 'room_boundaries' in available_outputs, combined with valid work_order_id, ensures processing completion, as evidenced by 7/7 cases showing 'processing_completed' status before publication attempts.

## FP01-006

The action 'split_intersections' was executed with work_order_id 'floor-plan-FP01-training-R01', producing 'split_axes' and consuming 1 call and 1 work unit. The pre-call inventory included ['assembled_plan', 'east_metric', 'source_sheets', 'wall_axes', 'west_metric'], and the post-call inventory added 'split_axes'. This aligns with the tool's output and resource cost rules. Hypothesis: The presence of 'wall_axes' and sufficient work units (9 → 8) enabled successful processing, as observed in 12 cases with identical pre-call states.

## FP01-007

The action 'extract_wall_axes' was executed with work_order_id 'floor-plan-FP01-training-R01', adding 'wall_axes' to available_outputs. This operation consumed 1 call and 1 work unit, reducing remaining_calls from 12 to 11 and work_units from 10 to 9. The inventory now includes 'wall_axes', with no failures recorded. The prerequisite outputs 'assembled_plan', 'east_metric', 'source_sheets', and 'west_metric' were present, enabling successful processing. The operation_status is 'processing_completed', and no subsequent submissions were triggered for this step.

## FP01-008

The action 'build_wall_footprints' was executed across multiple work orders (R03, R05, R09, R13, R14, R15, R18), each time producing 'wall_footprints' and consuming 1 call and 1 work unit. It added 'wall_footprints' to available_outputs, reducing remaining_calls and work_units by 1 in each case. The operation status was 'processing_completed' in all instances, with no failures recorded. The action's effect was consistent across cases, though publication outcomes varied (accepted/rejected) depending on the target deliverable. The pre-call inventory included shared outputs like 'assembled_plan', 'wall_axes', and 'west_metric', with 'wall_footprints' being a newly added artifact in each execution.

## FP01-009

The action 'weld_endpoints' succeeds when inventory contains ['assembled_plan','split_axes','wall_axes'] and optionally ['east_metric','west_metric','source_sheets'], producing 'wall_network' with 1 work unit and 1 call. The exact status is 'processing_completed' with no uncertainties, as all 11 executions showed consistent completion without inventory changes. Prerequisites are fully verified across cases with no resource failures. The output 'wall_network' is added to available_outputs without removals, confirming successful processing. No counterexamples exist, and the required_output is directly produced by the tool.

## FP01-010

The action 'extrude_walls' consistently consumes 1 call and 1 work unit to produce 'wall_solids' across 6 cases, but one case showed a null prediction while expecting 'processing_completed'. The operation requires wall-related inputs (e.g., 'wall_axes', 'wall_network') from starting_stock, though exact prerequisites remain uncertain due to varying inventory compositions. Successful execution depends on available resources and correct input presence, but the precise dependencies are not definitively established across all examples.

## FP01-011

The action 'cut_openings' requires 'door_positions' and 'wall_solids' as prerequisites. It produces 'walls_with_openings' when executed with a valid work_order_id, consuming 1 work unit and reducing remaining_calls by 1. The operation succeeds (processing_completed) if these inputs are present in available_outputs. One instance showed a prediction mismatch (publication_accepted vs expected processing_completed), but no counterexamples exist to contradict the general rule. The exact status 'processing_completed' confirms successful output addition, while 'publication_accepted' remains an unexplained variant. Testable pre-call conditions: 'door_positions' and 'wall_solids' must be in available_outputs; work_units ≥1; remaining_calls ≥1. Uncertainty persists about the single conflicting prediction.

## FP01-012

The action 'calibrate_west_sheet' executed successfully, producing 'west_metric' and consuming 1 work unit. Pre-call inventory included 'east_metric' and 'source_sheets'; post-call, 'west_metric' was added. Status was 'processing_completed', matching expectations. Prediction of 'publication_rejected' was contradicted by success. Resource counts remained consistent (11 work units, 13 calls). Output 'west_metric' is available for subsequent steps. Uncertainty persists regarding conflicting predictions but no counterexamples were observed.
