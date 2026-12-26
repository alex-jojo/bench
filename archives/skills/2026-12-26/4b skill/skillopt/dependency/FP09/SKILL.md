

### Rule: Required Output Production
If required_output is 'walls_with_openings', then cut_openings must be executed before publish. [Trajectory 1, 3, 4]

If required_output is 'floor_slabs', then build_floor_slabs must be executed before publish. [Trajectory 2, 4]

If required_output is 'door_positions', then resolve_door_positions must be executed before publish.

publish can only be executed when all required_outputs are present in available_outputs.

If required_output == 'walls_with_openings', then split_intersections must be executed before weld_endpoints, which must be executed before resolve_door_positions, which must be executed before trace_rooms, which must be executed before build_wall_footprints, which must be executed before extrude_walls, which must be executed before cut_openings, which must be executed before publish.

If required_output == 'complete_model', then build_floor_slabs must be executed before build_wall_footprints, which must be executed before extrude_walls, which must be executed before resolve_door_positions, which must be executed before cut_openings, which must be executed before publish.

publish is only allowed when all required outputs are in available_outputs and no irreversibly failed operations exist.
