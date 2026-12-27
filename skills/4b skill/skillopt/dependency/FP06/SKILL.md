

## Required Output Generation Rule
If the task requires output X, then the corresponding tool (e.g., build_floor_slabs for floor_slabs) must be used to generate X before submission.

## Submission Condition Rule
Publish is only allowed when all required outputs are present in the confirmed inventory. If any required output is missing, publication is rejected.

## Tool-Output Mapping
- floor_slabs → build_floor_slabs
- door_positions → resolve_door_positions
- complete_model → requires both floor_slabs and walls_with_openings

## Inventory Check Rule
Before publishing, verify that all required outputs from the task's "required_output" field are present in the available_outputs list.

## Processing Dependency Rules
- If required_output is 'floor_slabs', then build_floor_slabs must be executed. Otherwise, publication is rejected.
- If required_output is 'door_positions', then resolve_door_positions must be executed. Otherwise, publication is rejected.
- If required_output is 'walls_with_openings', then cut_openings must be executed. Otherwise, publication is rejected.
- trace_rooms can only be executed if cut_openings has been completed. Otherwise, candidate is voided.

## Conditional Execution Rules
If required_output is walls_with_openings, then cut_openings must be executed after extrude_walls and build_wall_footprints.

If required_output is floor_slabs, then trace_rooms must be executed before build_floor_slabs.

If required_output is complete_model, then resolve_door_positions and cut_openings must be executed, with trace_rooms before build_floor_slabs and extrude_walls before cut_openings.
