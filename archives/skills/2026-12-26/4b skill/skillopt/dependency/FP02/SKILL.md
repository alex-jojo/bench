

### Required Output Presence Rule
If the required_output is not in available_outputs at submission, publication is rejected.

### Tool Output Dependency Rule
The required_output must be explicitly produced by a tool's 'produces' field. If not, the required_output is not considered valid.

### State Transition Rule
Before publishing, the required_output must be in available_outputs. If not, publication is rejected with status 'publication_rejected'.

If required_output is floor_slabs, then build_floor_slabs must be executed.

If required_output is door_positions, then resolve_door_positions must be executed.

If required_output is complete_model, then build_floor_slabs and cut_openings must both be executed.

If target is 'walls_with_openings' and starting_stock contains 'wall_network', then execute build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish

If required_output is "walls_with_openings", then execute [split_intersections, weld_endpoints, build_wall_footprints, extrude_walls, resolve_door_positions, cut_openings, publish] in any order as long as all outputs are present in available_outputs.
