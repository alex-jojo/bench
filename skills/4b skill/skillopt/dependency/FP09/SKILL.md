

### Rule: Required Output Preprocessing
To produce `walls_with_openings`, `cut_openings` must be executed after `extrude_walls`.
To produce `floor_slabs`, `build_floor_slabs` must be executed before publish.
To produce `complete_model`, both `floor_slabs` and `walls_with_openings` must be in available_outputs.

If required_output is `walls_with_openings`, `cut_openings` is required; `build_wall_footprints` is invalid.
If required_output is `floor_slabs`, `build_floor_slabs` is required; `resolve_door_positions` is invalid.
If required_output is `complete_model`, missing `floor_slabs` or `walls_with_openings` voids submission.

### Rule: Ordered Decisions
stitch_sheets -> extract_wall_axes -> split_intersections -> weld_endpoints -> (build_floor_slabs if required_output=floor_slabs else resolve_door_positions) -> publish

if wall_network not in available_outputs: weld_endpoints
if door_positions not in available_outputs: resolve_door_positions
if room_boundaries not in available_outputs: trace_rooms
publish only when floor_slabs and walls_with_openings are in available_outputs

### Rule: Tool Specificity
If required_output is 'door_positions', 'resolve_door_positions' must be used.
If required_output is 'floor_slabs', 'build_floor_slabs' must be used.
If required_output is 'walls_with_openings', 'cut_openings' must be used.

weld_endpoints produces wall_network
trace_rooms produces room_boundaries
build_floor_slabs produces floor_slabs
resolve_door_positions produces door_positions
extrude_walls produces wall_solids
cut_openings produces walls_with_openings

### Rule: Conditional Dependencies
if available_outputs contains 'door_positions' and 'wall_network' and 'room_boundaries', then resolve_door_positions is required before cut_openings
if available_outputs contains 'split_axes' and 'wall_axes' and 'source_sheets', then extract_wall_axes is required before split_intersections
if available_outputs contains 'assembled_plan' and 'east_metric' and 'west_metric', then stitch_sheets is required before extract_wall_axes
