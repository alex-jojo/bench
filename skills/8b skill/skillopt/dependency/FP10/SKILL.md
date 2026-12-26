

## Floor Slabs Rule
To build_floor_slabs, require room_boundaries and wall_network. Order: weld_endpoints → trace_rooms → build_floor_slabs. Publish only when floor_slabs is in available_outputs.

**Conditions**: `room_boundaries` ∈ `available_outputs` → `build_floor_slabs` can be executed.

## Door Positions Rule
To resolve_door_positions, require split_axes and wall_network. Order: calibrate_mosaic → extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions. Publish only when door_positions is in available_outputs.

**Conditions**: If `door_positions` ∉ `starting_stock`, execute `resolve_door_positions` before `cut_openings`.

## Cut Openings Dependency
`cut_openings` requires `wall_solids` and `door_positions` in inventory. If `door_positions` is missing, `resolve_door_positions` must be executed first.

**Conditions**: `wall_solids` ∈ `available_outputs` → `cut_openings` can be executed.

## Wall Extrusion Precedence
`extrude_walls` must be executed before `cut_openings` to generate required `wall_solids`.

**Conditions**: `wall_solids` ∉ `starting_stock` → `extrude_walls` must be executed before `cut_openings`.
