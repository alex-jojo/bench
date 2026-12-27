

### Rule: Processing Order
Processing steps must be performed in order: split_intersections -> weld_endpoints -> trace_rooms -> build_floor_slabs -> resolve_door_positions -> cut_openings. [R09, R19]

### Rule: Ordered Decisions
- complete_model: build_floor_slabs → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish
- door_positions: calibrate_east_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions → publish
- floor_slabs: split_intersections → weld_endpoints → trace_rooms → build_floor_slabs → publish (requires wall_network from weld_endpoints)
- walls_with_openings: build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish

### Rule: Required Output Availability
If the required_output is not in available_outputs, then the publish action is rejected.

**Conditions**: 
- `required_output` must be in `available_outputs` list
- `publish` action is attempted

**Effect**: 
- Publication is rejected if `required_output` not present

### Rule: Floor Slab Dependency
If the required_output is 'floor_slabs', then trace_rooms must precede build_floor_slabs. [R13, R20]
