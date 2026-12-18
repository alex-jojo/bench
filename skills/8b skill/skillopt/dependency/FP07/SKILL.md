

## Dependency Rules
- `resolve_door_positions` requires `trace_rooms` and `wall_network` to be available
- `build_floor_slabs` requires `trace_rooms` and `wall_footprints` to be available
- `cut_openings` requires `door_positions` and `wall_solids` to be available
- `publish` requires `required_output` to be in available_outputs and `work_units` ≥ 0
- `extract_wall_axes` must precede `split_intersections` and `weld_endpoints` in all valid sequences

## Rule: Final Publication
If required_output is in available_outputs and all dependencies for required_output are satisfied, then execute publish. This ends the work order with publication_accepted status.

## Rule: Floor Slabs Production
If required_output == 'floor_slabs' and available_outputs contains 'room_boundaries' and 'wall_footprints', then execute build_floor_slabs. This produces floor_slabs required for task completion.

## Rule: Wall Openings Creation
If required_output == 'walls_with_openings' and available_outputs contains 'door_positions' and 'wall_solids', then execute cut_openings. This produces walls_with_openings required for task completion.
