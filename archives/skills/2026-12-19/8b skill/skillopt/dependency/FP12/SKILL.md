

## Floor Slabs Rule
If required_output is 'floor_slabs' and 'room_boundaries' is missing from starting_stock, then trace_rooms must be performed before build_floor_slabs.

## Walls with Openings Rule
If required_output is 'walls_with_openings' and 'wall_solids' is missing from starting_stock, then build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings must precede publish.

## Step Ordering Rule
Operations must follow dependencies: weld_endpoints before trace_rooms if 'wall_network' is missing, and extrude_walls before cut_openings if 'wall_solids' is missing.

Ordered decisions: If required_output == 'walls_with_openings', then [extrude_walls, resolve_door_positions, cut_openings, publish] must execute in sequence. If required_output == 'complete_model', then [build_floor_slabs, build_wall_footprints, extrude_walls, resolve_door_positions, cut_openings, publish] must execute in sequence. publish is only valid when 'walls_with_openings' is in available_outputs.
