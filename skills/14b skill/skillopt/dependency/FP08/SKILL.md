

**Submission Dependency Rules**
`publish` requires all artifacts in `required_output` to be present in `available_outputs`. For `complete_model`: requires `floor_slabs` AND `walls_with_openings`. For `floor_slabs`: requires `room_boundaries`. For `door_positions`: requires `door_positions`.

**Core Dependency Rules**
- `cut_openings` requires `wall_solids` (from `extrude_walls`/starting_stock) and `door_positions` (from `resolve_door_positions`)
- `floor_slabs` requires `wall_network` (from `weld_endpoints`) and `room_boundaries` (from `trace_rooms`)
- `trace_rooms` must execute before `build_floor_slabs`, `resolve_door_positions`, and `build_wall_footprints`
- `weld_endpoints` must precede `build_wall_footprints`
- `resolve_door_positions` must execute before `cut_openings`

**Processing Order Constraints**
- `cut_openings` must follow both `extrude_walls` and `resolve_door_positions`
- `trace_rooms` must follow `weld_endpoints`
- `resolve_door_positions` requires `walls_with_openings` to be available (from success group, not failure group's conflicting rule)

**Stock Optimization Rules**
- Skip `extrude_walls` if `wall_solids` in starting_stock
- Skip `trace_rooms` if `room_boundaries` in starting_stock
- Skip `build_floor_slabs` if `floor_slabs` in starting_stock
- `calibrate_mosaic` required if `metric_mosaic` missing from starting_stock
- `extract_wall_axes` required if `wall_axes` missing from starting_stock

**Execution Constraints**
- `resolve_door_positions` must complete before `cut_openings`
- `weld_endpoints` must complete before `build_wall_footprints`
- `trace_rooms` must complete before any room-boundary-dependent operations
- `publish` is valid only when `required_output` matches confirmed `available_outputs`

**Resource Management**
- All processing steps consume 1 work unit and 1 remaining_call
- `inspect` and `publish` consume no work units but require valid inventory states
- `cut_openings` adds `walls_with_openings` to available_outputs
- `build_floor_slabs` adds `floor_slabs` to available_outputs
- `extrude_walls` adds `wall_solids` to available_outputs if not already present
