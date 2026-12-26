

publish is only allowed when all required outputs are present in available_outputs.

If target requires `walls_with_openings`, `cut_openings` must be executed before `publish`. If target requires `floor_slabs`, `build_floor_slabs` must be executed before `publish`. If target requires `door_positions`, `resolve_door_positions` must be executed before `publish`.

If required_output is walls_with_openings, then extrude_walls must be completed before resolve_door_positions, which must be completed before cut_openings.

resolve_door_positions must be executed before cut_openings in any valid sequence
