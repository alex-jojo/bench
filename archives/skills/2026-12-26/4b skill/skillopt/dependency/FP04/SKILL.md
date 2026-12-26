

If required_output is 'floor_slabs', then build_floor_slabs must be called.

If required_output is 'door_positions', resolve_door_positions must be executed.

If required_output is 'walls_with_openings', cut_openings must be executed.

If required_output is 'complete_model', then cut_openings and resolve_door_positions must be executed.

### Rule: Required Output Availability
If required_output not in available_outputs when publishing, publication is rejected.

### Rule: Composite Output Components
All constituent outputs must be present in available_outputs for composite outputs.

cut_openings requires wall_solids and door_positions.

resolve_door_positions must precede cut_openings.

extrude_walls is needed if wall_solids not in starting_stock.

publish only allowed when required_output is in available_outputs.

If required_output is floor_slabs: extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs → publish.

If required_output is walls_with_openings: extrude_walls → resolve_door_positions → cut_openings → publish.
