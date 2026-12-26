

If required_output is 'complete_model' and 'door_positions' not in starting_stock, then resolve_door_positions must be performed before cut_openings.

If required_output is 'walls_with_openings' and 'door_positions' not in starting_stock, then resolve_door_positions must be performed before cut_openings.

cut_openings must be performed before publish, and publish is only allowed when all required outputs are in available_outputs.

If target is complete_model, then trace_rooms → build_floor_slabs → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish
