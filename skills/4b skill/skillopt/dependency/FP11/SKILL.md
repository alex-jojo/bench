

Before publishing, verify all required outputs are present in available_outputs.

Always perform axis splitting (split_intersections) before wall network creation (weld_endpoints) to ensure proper geometric foundation.

## Sequence: extract_wall_axes → split_intersections → weld_endpoints → trace_rooms

When required_output is 'walls_with_openings', perform build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish
