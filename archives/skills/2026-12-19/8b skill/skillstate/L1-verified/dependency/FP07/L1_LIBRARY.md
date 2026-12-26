# L1 Skill Library

## FP07-001

resolve_door_positions failed due to missing prerequisite 'door_positions'. Action 'resolve_door_positions' with work_order_id 'floor-plan-FP07-training-R11' produced 'candidate_void' status. Pre-call inventory included ['assembled_plan','east_metric','source_sheets','split_axes','wall_axes','wall_network','west_metric'] but lacked 'door_positions' input. This voided the candidate, reducing remaining_calls by 1 and work_units by 1. The required_output 'door_positions' was not generated from available_outputs, which did not contain the necessary dependencies for this processing step.

## FP07-002

trace_rooms failed due to missing prerequisites. The action 'trace_rooms' resulted in a 'candidate_void' status, indicating the required inputs were absent. The pre-call inventory included ['assembled_plan','east_metric','source_sheets','split_axes','wall_axes','wall_network','west_metric'], but 'room_boundaries' (a prerequisite for 'walls_with_openings') was missing. This voided the candidate, reducing remaining_calls by 1 and work_units by 1. The operation could not proceed without the necessary outputs to identify room boundaries for accurate opening placement.

## FP07-003

The action 'stitch_sheets' requires 'east_metric', 'source_sheets', and 'west_metric' as inputs to produce 'assembled_plan'. This output enabled 'floor_slabs' publication acceptance but failed for other deliverables due to missing dependencies. Pre-call conditions include these three inputs and sufficient work units (≥1). The status 'processing_completed' confirms successful execution, while 'publication_accepted' indicates output sufficiency for specific targets. Uncertainty remains about other deliverables' prerequisites, as 'assembled_plan' alone was insufficient for 'door_positions' or 'walls_with_openings' without additional outputs like 'room_boundaries' or 'wall_solids'.

## FP07-004

resolve_door_positions

## FP07-005

calibrate_east_sheet with work_order_id: floor-plan-FP07-training-R05, floor-plan-FP07-training-R11, floor-plan-FP07-training-R15, floor-plan-FP07-training-R19

Immediate effect: Added 'east_metric' to available_outputs; remaining_calls decreased by 1 (from 14 to 13), work_units decreased by 1 (from 12 to 11). Pre-call inventory included 'source_sheets' (always present) and 'west_metric' (present in R11/R15/R19 but not R05). Processing completed without failure, producing 'east_metric' as required for all four work orders. Hypothesis: The presence of 'source_sheets' and successful calibration of east fragment (via calibrate_east_sheet) enabled 'east_metric' creation, satisfying prerequisites for subsequent operations like stitch_sheets or resolve_door_positions.

## FP07-006

The action 'build_floor_slabs' consistently produces 'floor_slabs' across multiple work orders without failure, consuming 1 work unit and reducing remaining calls by 1. It requires no specific prerequisites beyond the presence of the prerequisite inventory (e.g., 'assembled_plan', 'east_metric', 'west_metric') in pre-call states. The single instance of 'publication_rejected' does not contradict this pattern, as it may involve a different deliverable ('complete_model') or external factors. The operation's success is tied to the availability of the starting_stock and adherence to the workflow, with no irreversible failures recorded.

## FP07-007

The action 'trace_rooms' produces 'room_boundaries' but may fail if prerequisites like 'assembled_plan' or 'wall_axes' are absent. While it consistently adds 'room_boundaries' to available_outputs, one counterexample shows 'candidate_void' status despite this output, suggesting missing dependencies. The tool likely requires specific inputs (e.g., wall axes or assembled plans) not always present in starting_stock. Uncertainty remains about exact dependencies, as success depends on inventory composition beyond the action's explicit inputs. The failure in the counterexample highlights that 'room_boundaries' alone is insufficient for valid execution without complementary artifacts. Pre-call conditions must include critical intermediate outputs for reliable processing outcomes. The tool's success hinges on unobserved dependencies tied to inventory completeness rather than its direct parameters.

## FP07-008

split_intersections was executed across multiple work orders, producing 'split_axes' and consuming 1 call/work unit. The action added 'split_axes' to available_outputs across all cases, reducing remaining_calls and work_units by 1. Processing completed successfully with no failures, preserving prerequisite inventory and enabling subsequent operations like door position resolution and wall model completion.

## FP07-009

extract_wall_axes with work_order_id floor-plan-FP07-training-R01, floor-plan-FP07-training-R05, floor-plan-FP07-training-R07, floor-plan-FP07-training-R08, floor-plan-FP07-training-R11, floor-plan-FP07-training-R12, floor-plan-FP07-training-R15, floor-plan-FP07-training-R17, floor-plan-FP07-training-R19

Immediate effect: operation_status=processing_completed, added=["wall_axes"], removed=[], delta_remaining_calls=-1, delta_work_units=-1

Pre-call inventory: available_outputs=["assembled_plan","east_metric","source_sheets","west_metric"]

Hypothesis: The extraction of wall axes succeeded across all work orders due to shared starting_stock containing source_sheets and metric sheets, with no missing prerequisites or resource depletion detected in pre-call inventory.

## FP07-010

The action 'build_wall_footprints' was executed with work_order_id 'floor-plan-FP07-training-R01', resulting in the addition of 'wall_footprints' to available_outputs. This operation consumed 1 call and 1 work unit, achieving 'processing_completed' status. The inventory now includes 'wall_footprints', while other outputs like 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', and 'west_metric' remain unchanged. No errors or voids were recorded, and the work_order_ended status remains false.

## FP07-011

The action 'weld_endpoints' was executed with work_order_id 'floor-plan-FP07-training-R01', producing 'wall_network' and consuming 1 call and 1 work unit. Immediate effect: 'wall_network' added to available_outputs, remaining_calls reduced from 11 to 10, work_units from 9 to 8. Prerequisites included 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'west_metric'. Hypothesis: Presence of wall axes and assembled plan enabled successful endpoint welding, predicting processing_completion based on shared inventory and tool compatibility.

## FP07-012

extrude_walls was executed with work_order_id 'floor-plan-FP07-training-R02'. The action added 'wall_solids' to available_outputs, consumed 1 work unit, and reduced remaining_calls by 1. Pre-call inventory included 'assembled_plan', 'wall_axes', 'wall_network', and 'west_metric' (among others), satisfying the tool's implicit prerequisite of wall axes and footprints. The operation succeeded without irreversible failure, producing the required wall solids for subsequent openings processing.

## FP07-013

The action 'cut_openings' was executed with work_order_id 'floor-plan-FP07-training-R02', producing 'walls_with_openings' and consuming 1 work unit and 1 call. The pre-call inventory included 'assembled_plan', 'door_positions', 'east_metric', 'room_boundaries', 'source_sheets', 'split_axes', 'wall_axes', 'wall_footprints', 'wall_network', 'wall_solids', and 'west_metric'. The operation succeeded, adding 'walls_with_openings' to available_outputs, reducing remaining_calls from 9 to 8 and work_units from 7 to 6. Hypothesis: The action succeeded because the required inputs were present in the pre-call inventory, and no irreversible failures occurred, as evidenced by the 'processing_completed' status and the addition of the output.

## FP07-014

The action 'calibrate_west_sheet' produced 'west_metric' as expected, consuming 1 work unit and call, with pre-call inventory containing 'east_metric' and 'source_sheets'. This confirms the tool's output as a valid prerequisite for subsequent operations. The fourth in_bucket prediction remains uncertain due to a null status, though no counterexamples exist to contradict the general consistency of 3/4 cases. No inventory discrepancies or resource limits were observed, and the action aligns with the described processing_completed status without errors. The work_order_ended and candidate_voided flags remain false, indicating ongoing processing. The exact output 'west_metric' was added without removals, maintaining the inventory's integrity. Publication acceptance depends on subsequent steps, as the submission_tool is not yet invoked. The skill's validity hinges on the consistent production of 'west_metric' and the absence of conflicting evidence. Uncertainty persists regarding the fourth prediction's null status, but no cross_feedback or counterexamples challenge the overall pattern. The action's necessity is confirmed by its role in advancing the workflow toward deliverables like 'walls_with_openings' and 'floor_slabs'.
