

Ordered decisions: 
- If required_output is 'complete_model' and starting_stock contains 'assembled_plan', 'east_metric', 'source_sheets', 'split_axes', 'wall_axes', 'wall_network', 'west_metric', then build_wall_footprints → extrude_walls → trace_rooms → build_floor_slabs → resolve_door_positions → cut_openings → publish (precedence: 100)
- If required_output is 'door_positions' and starting_stock contains 'source_sheets', 'west_metric', then calibrate_east_sheet → stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → resolve_door_positions → publish (precedence: 90)
- If required_output is 'floor_slabs' and starting_stock contains 'assembled_plan', 'east_metric', 'source_sheets', 'wall_axes', 'west_metric', then split_intersections → weld_endpoints → trace_rooms → build_floor_slabs → publish (precedence: 80)

Dependencies: 
- publish requires all required_outputs to be in available_outputs (acceptance condition: 'required_output' in available_outputs)
- build_floor_slabs requires 'room_boundaries' to be in available_outputs (acceptance condition: 'room_boundaries' in available_outputs)
- resolve_door_positions requires 'room_boundaries' to be in available_outputs (acceptance condition: 'room_boundaries' in available_outputs)

### Required Output Generation
- **door_positions**: Must be produced by `resolve_door_positions` before `publish`
- **floor_slabs**: Must be produced by `build_floor_slabs` before `publish`
- **walls_with_openings**: Must be produced by `cut_openings` before `publish`

### Submission Rule
- `publish` is only allowed when all required outputs are present in the confirmed inventory

### Processing Dependency
- `resolve_door_positions` is a prerequisite for `publish` when `door_positions` is required
- `build_floor_slabs` is a prerequisite for `publish` when `floor_slabs` is required
- `cut_openings` is a prerequisite for `publish` when `walls_with_openings` is required
