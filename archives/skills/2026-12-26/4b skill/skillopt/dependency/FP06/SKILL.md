

### Required Output Generation

**If the target requires `door_positions`**, then `resolve_door_positions` must be executed before `publish`.

**If the target requires `floor_slabs`**, then `build_floor_slabs` must be executed before `publish`.

**If the target requires `walls_with_openings`**, then `cut_openings` must be executed before `publish`.

**Publication is only allowed** when all required outputs from the target are present in `available_outputs` and `work_units >= 1`.

### Processing Order Constraints

**`resolve_door_positions`** must be executed before `trace_rooms`.

**`build_floor_slabs`** must be executed before `publish`.

**`cut_openings`** must be executed before `trace_rooms`.

**`split_intersections`** must be executed before `weld_endpoints`.

**If starting_stock contains `wall_network`, then `extract_wall_axes` can be omitted**.

### Conditional Dependencies

If required_output == 'walls_with_openings' and 'wall_solids' in available_outputs, then `cut_openings` must be performed after `extrude_walls`.

If required_output == 'floor_slabs' and 'room_boundaries' in available_outputs, then `trace_rooms` must be performed before `build_floor_slabs`.

If required_output == 'door_positions', then sequence: `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions` → `publish`.

If required_output == 'complete_model', then `build_floor_slabs` must be executed.

If required_output == 'walls_with_openings', then sequence: `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.
