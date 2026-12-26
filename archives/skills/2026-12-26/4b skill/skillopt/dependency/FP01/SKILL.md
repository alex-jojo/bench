

Publication is only allowed when all required outputs from starting_stock and executed steps are present in available_outputs.

If the required_output is produced by a specific tool (e.g., build_floor_slabs for floor_slabs), and that tool is not executed, then the required_output is considered missing and publication is rejected.

If target is complete_model, then floor_slabs must be produced by build_floor_slabs and walls_with_openings must be produced by cut_openings.

If target is walls_with_openings, then walls_with_openings must be produced by cut_openings.

If target is door_positions, then door_positions must be produced by resolve_door_positions.

if required_output == 'floor_slabs' then [weld_endpoints, trace_rooms, build_floor_slabs, publish]

if required_output == 'door_positions' then [split_intersections, weld_endpoints, resolve_door_positions, publish]
